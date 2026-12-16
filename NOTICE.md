# NOTICE

**IUKBOT** is a modified version of **BBOT** (BEE·bot), version 3.1.0 (stable branch),
originally developed by Black Lantern Security and contributors:
https://github.com/blacklanternsecurity/bbot

- Original work: Copyright (C) Black Lantern Security and BBOT contributors.
- Modifications: Copyright (C) 2026 Iqbal Uddin Khan <iqbalsound@yahoo.com>,
  Assistant Professor | DIT | FEST - HU. https://github.com/iqbalsound/iukbot

Both the original work and the modifications are licensed under the
GNU Affero General Public License, version 3 (see `LICENSE`). IUKBOT is free and open source software.

## Statement of changes (AGPLv3 section 5a)

This is a modified version, first modified in December 2026 (relative to BBOT 3.1.0). Principal changes:

- Project, Python package (`bbot` -> `iukbot`), CLI command, environment variables (`BBOT_*` -> `IUKBOT_*`),
  config/data directories and documentation renamed; new logo and README.
- ASN lookups reimplemented on the public RIPEstat Data API (RIPE NCC); the `asndb` dependency and the
  `bbot_io_api_key` option were removed.
- DNS brute-forcing defaults to the resolver list bundled in `iukbot/wordlists/nameservers.txt`.
- `webbrute_shortnames` no longer downloads models from the upstream project; model paths are user-supplied.
- Upstream CI, CLA, funding, release and submodule configuration removed; new tests/docs GitHub Actions added.
- Maintainer metadata updated.

## Notes

- The original copyright notices, license text and attributions in the source files are retained.
- "BBOT" and "Black Lantern Security" are names of their respective owners. IUKBOT is an independent project
  and is not affiliated with or endorsed by them.
- Under the AGPLv3, if you run a modified version as a network service you must offer its corresponding
  source code to its users.
- Third-party components keep their own licenses; see `THIRD_PARTY_NOTICES.md`.
