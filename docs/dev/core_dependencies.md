# Core Dependencies

IUKBOT is built on top of several purpose-built open-source libraries, several of which were created by Black Lantern Security for BBOT (the project IUKBOT is forked from). They are installed from PyPI as ordinary dependencies. Understanding these will help you navigate the codebase and avoid reinventing things that already exist.

Libraries marked with **BLS** are maintained by Black Lantern Security, not by the IUKBOT maintainer.

## blasthttp (BLS)

[blasthttp](https://github.com/blacklanternsecurity/blasthttp) is a Rust-backed HTTP client built for speed. It handles all of IUKBOT's outbound HTTP traffic, including module API calls, web spidering, and brute-forcing.

Module authors don't typically interact with blasthttp directly. Instead, use `self.helpers.request()`:

```python
response = await self.helpers.request("https://example.com/api")
if response and response.status_code == 200:
    data = response.json()
```

The shared blasthttp client is accessible at `self.helpers.blasthttp` and respects the global `web.http_rate_limit` config.

## blastdns (BLS)

[blastdns](https://github.com/blacklanternsecurity/blastdns) is a Rust-backed async DNS resolver. It powers all of IUKBOT's DNS resolution with built-in caching, retries, and per-resolver parallelism. IUKBOT keeps up to `dns.threads` queries in flight per resolver in `/etc/resolv.conf`, up to `dns.max_concurrency` in total, so adding more resolvers speeds up scans until that total is reached.

Accessed via `self.helpers.dns`:

```python
# resolve a hostname
results = await self.helpers.resolve("example.com", rdtype="A")

# resolve with full record details
results = await self.helpers.resolve_full("example.com", rdtype="CNAME")
```

## cloudcheck (BLS)

[cloudcheck](https://github.com/blacklanternsecurity/cloudcheck) identifies which cloud provider (if any) owns a given IP or domain. It maintains a regularly-updated database of IP ranges for AWS, Azure, GCP, Cloudflare, and dozens of other providers. IUKBOT uses it to tag events with cloud provider info (e.g. `cloud-aws`, `cdn-cloudflare`).

Accessed via `self.helpers.cloudcheck`:

```python
result = await self.helpers.cloudcheck.lookup("1.2.3.4")
# CloudCheckResult with provider name, type (cdn, cloud, waf, etc.)
```

## radixtarget (BLS)

[radixtarget](https://github.com/blacklanternsecurity/radixtarget) is a high-performance radix tree for IP/DNS lookups. It is the data structure behind IUKBOT's target, seed, and blacklist storage, enabling fast scope checks against large target lists with CIDR and subdomain matching.

```python
from radixtarget import RadixTarget

rt = RadixTarget()
rt.insert("10.0.0.0/8")
rt.search("10.1.2.3")  # True
```

## ASN lookups (RIPEstat)

ASN data (AS number, holder, announced prefixes) comes from the public [RIPEstat Data API](https://stat.ripe.net/docs/data_api) operated by the RIPE NCC. It is free and needs no API key. IUKBOT uses it to enrich events with ASN metadata and to support ASN targets (e.g. `iukbot -t AS15169`). The client lives in `iukbot/core/helpers/asn.py` (`ASNClient`).

Accessed via `self.helpers.asn`:

```python
result = await self.helpers.asn.ip_to_subnets("8.8.8.8")
# {"asn": 15169, "name": "GOOGLE", "description": "GOOGLE - Google LLC", "subnets": [...], "country": ""}
```

## Other Key Dependencies

| Library | What IUKBOT uses it for |
|---------|----------------------|
| [pydantic](https://docs.pydantic.dev/) | Preset/config validation, module config schemas (`BaseModuleConfig`) |
| [ansible-runner](https://ansible-runner.readthedocs.io/) | Module dependency installation (`deps_apt`, `deps_ansible`) |
| [yara-python](https://yara.readthedocs.io/) | Pattern matching in `excavate` (secret/credential extraction from HTTP responses) |
