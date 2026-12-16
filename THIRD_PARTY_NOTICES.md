# Third-Party Notices

IUKBOT is licensed under the AGPL v3 (see `LICENSE`). It bundles or derives from the third-party
material below, which remains under its own license. Please verify licenses at the sources before
redistributing outside of this project.

## Bundled code (documentation site)

| Component | File(s) | License |
|---|---|---|
| tablesort 5.2.1 | `docs/javascripts/tablesort.min.js` | MIT (stated in file header) |
| Vega 5, Vega-Lite 5, Vega-Embed 6 | `docs/javascripts/vega*.js` | BSD-3-Clause (upstream: https://github.com/vega) |

## Code adapted from other projects

| Project | Where | Notes |
|---|---|---|
| SprayingToolkit (byt3bl33d3r), via TREVORspray | `iukbot/core/helpers/ntlm.py` | NTLM decoder; see source repositories for their licenses |
| GCPBucketBrute (Rhino Security Labs) | `iukbot/modules/bucket_google.py` | adapted; see source repository for its license |
| HUNT (Bugcrowd) | `iukbot/modules/hunt.py` | adapted; see source repository for its license |
| BBOT (Black Lantern Security and contributors) | whole project | AGPL-3.0, see `NOTICE.md` |

## Data files (`iukbot/wordlists/`)

| File | Origin |
|---|---|
| `nameservers.txt` | list of validated public DNS servers originally pulled from public-dns.info (2022-09-01) |
| `paramminer_*.txt` | wordlists for parameter/header/cookie discovery inherited from BBOT; derived from community wordlists such as Param Miner |
| `raft-small-extensions-lowercase_CLEANED.txt` | cleaned RAFT wordlist (as distributed in SecLists) |
| `top_open_ports_nmap.txt` | common port ranking derived from Nmap's frequency data |
| `wordninja_dns.txt.gz`, `devops_mutations.txt`, `ms_on_prem_subdomains.txt`, `valid_url_schemes.txt` | generated or inherited from BBOT |

These files are plain word and number lists. If you are the rights holder of any item and want it
credited differently or removed, please open an issue at https://github.com/iqbalsound/iukbot/issues.

## Runtime dependencies

Installed from PyPI under their own licenses (see each package), including the open-source libraries
`blasthttp`, `blastdns`, `cloudcheck` and `radixtarget` created by Black Lantern Security.
External services contacted at runtime, only when the relevant feature is used: RIPEstat (RIPE NCC) for
ASN data, and the third-party APIs of any module you enable and configure with your own API keys.
