import logging

from iukbot.errors import ASNResolutionError
from iukbot.core.helpers.async_helpers import NamedLock

log = logging.getLogger("iukbot.core.helpers.asn")


class ASNClient:
    """Minimal ASN lookup client backed by the public RIPEstat Data API (RIPE NCC).

    https://stat.ripe.net/docs/data_api - free, no API key required.
    Responses are normalized to a dict with keys: asn, asn_name, org, country, subnets
    """

    BASE_URL = "https://stat.ripe.net/data"
    SOURCE_APP = "iukbot"

    def __init__(self, parent_helper, verify=True):
        self.parent_helper = parent_helper
        self.verify = verify
        self._asn_cache = {}

    async def _get(self, endpoint, resource):
        url = f"{self.BASE_URL}/{endpoint}/data.json"
        r = await self.parent_helper.request(
            url,
            params={"resource": resource, "sourceapp": self.SOURCE_APP},
            raise_error=True,
            timeout=30,
        )
        if r is None:
            raise RuntimeError(f"No response from RIPEstat ({endpoint})")
        r.raise_for_status()
        return (r.json() or {}).get("data") or {}

    async def lookup_asn(self, asn, include_subnets=True):
        asn = int(str(asn).lower().lstrip("as"))
        cached = self._asn_cache.get(asn)
        if cached is not None and (cached["subnets"] or not include_subnets):
            return dict(cached)
        overview = await self._get("as-overview", f"AS{asn}")
        holder = overview.get("holder") or ""
        subnets = []
        if include_subnets:
            announced = await self._get("announced-prefixes", f"AS{asn}")
            subnets = [p["prefix"] for p in announced.get("prefixes", []) if p.get("prefix")]
        name = holder.split(" - ", 1)[0].strip()
        result = {"asn": asn, "asn_name": name, "org": holder, "country": "", "subnets": subnets}
        if include_subnets:
            self._asn_cache[asn] = result
        return dict(result)

    async def lookup_ip(self, ip, include_subnets=True):
        data = await self._get("prefix-overview", str(ip))
        asns = data.get("asns") or []
        if not asns:
            return None
        asn = int(asns[0]["asn"])
        result = await self.lookup_asn(asn, include_subnets=include_subnets)
        if include_subnets and not result["subnets"] and data.get("resource"):
            result["subnets"] = [data["resource"]]
        if not result["org"]:
            result["org"] = asns[0].get("holder") or ""
            result["asn_name"] = result["org"].split(" - ", 1)[0].strip()
        return result

    async def cleanup(self):
        self._asn_cache.clear()


class ASNHelper:
    """ASN lookups through the public RIPEstat API (see ASNClient).

    Adds a circuit breaker and retries, and normalizes response dicts to the IUKBOT-internal format with keys:
        asn, subnets, name, description, country
    """

    UNKNOWN_ASN = {
        "asn": 0,
        "subnets": [],
        "name": "Unknown",
        "description": "Unknown ASN",
        "country": "Unknown",
    }

    FAILURE_THRESHOLD = 5
    MAX_RETRIES = 3
    RETRY_DELAY = 3

    def __init__(self, parent_helper):
        self.parent_helper = parent_helper
        self._client = None
        self._consecutive_failures = 0
        self._circuit_broken = False
        # serialize ASN requests so concurrent callers don't stampede the rate-limited API
        self._request_lock = NamedLock()

    @property
    def client(self):
        if self._client is None:
            ssl_verify = self.parent_helper.web_config.get("ssl_verify_infrastructure", True)
            self._client = ASNClient(self.parent_helper, verify=ssl_verify)
        return self._client

    def _normalize(self, response):
        """Convert ASN client response dict to IUKBOT internal format."""
        if response is None or response.get("asn", 0) == 0:
            return self.UNKNOWN_ASN
        return {
            "asn": int(response.get("asn", 0)),
            "subnets": response.get("subnets", []),
            "name": response.get("asn_name") or response.get("name") or "",
            "description": response.get("org") or response.get("description") or "",
            "country": response.get("country") or "",
        }

    def _record_failure(self):
        self._consecutive_failures += 1
        if self._consecutive_failures >= self.FAILURE_THRESHOLD and not self._circuit_broken:
            self._circuit_broken = True
            log.critical(
                "ASN lookups disabled for the rest of this scan after %d consecutive failures. "
                "The RIPEstat ASN API could not be reached (this may be due to regional network restrictions). "
                "ASN enrichment data will not be available.",
                self.FAILURE_THRESHOLD,
            )

    async def ip_to_subnets(self, ip):
        """Return ASN info for an IP address."""
        if self._circuit_broken:
            return self.UNKNOWN_ASN
        try:
            async with self._request_lock.lock("asn"):
                response = await self.client.lookup_ip(str(ip), include_subnets=True)
        except Exception as e:
            log.warning(f"ASN lookup failed for IP {ip}: {e}")
            self._record_failure()
            return self.UNKNOWN_ASN
        self._consecutive_failures = 0
        return self._normalize(response)

    async def asn_to_subnets(self, asn):
        """Resolve an ASN number to its subnets, retrying on transient failure.

        Used by ASN-as-target seed expansion, which cannot degrade gracefully:
        without the ASN's subnets there is nothing to scan. Raises
        ASNResolutionError if the ASN can't be resolved after MAX_RETRIES so the
        scan aborts with guidance instead of silently scanning nothing.
        """
        asn = int(str(asn).lower().lstrip("as"))
        last_error = None
        for attempt in range(1, self.MAX_RETRIES + 1):
            try:
                async with self._request_lock.lock("asn"):
                    response = await self.client.lookup_asn(asn, include_subnets=True)
                return self._normalize(response)
            except Exception as e:
                last_error = e
                log.warning(f"ASN resolution attempt {attempt}/{self.MAX_RETRIES} failed for AS{asn}: {e}")
                if attempt < self.MAX_RETRIES:
                    await self.parent_helper.sleep(self.RETRY_DELAY)
        raise ASNResolutionError(f"AS{asn}: {last_error}")

    async def cleanup(self):
        """Clean up the ASN client."""
        if self._client is not None:
            try:
                await self._client.cleanup()
            except Exception:
                pass
            self._client = None
