<p align="center"><img src="docs/iukbot-logo-1024.png" alt="IUKBOT logo" width="220"></p>

# IUKBOT

[![Python Version](https://img.shields.io/badge/python-3.11+-7C3AED)](https://www.python.org) [![License](https://img.shields.io/badge/license-AGPLv3-7C3AED.svg)](LICENSE) [![Free and Open Source](https://img.shields.io/badge/free%20%26%20open%20source-yes-39FF14)](#license)

### **IUKBOT** is a free and open source multipurpose scanner for **OSINT**, **Recon**, **Bug Bounties** and **Attack Surface Management**.

IUKBOT is a modified fork of [BBOT](https://github.com/blacklanternsecurity/bbot) 3.1.0, originally created by Black Lantern Security and contributors, maintained independently by **Iqbal Uddin Khan**. It is licensed under the **GNU AGPL v3** (see [License](#license) and [NOTICE.md](NOTICE.md)).

## Installation

IUKBOT supports **Linux**. On Windows or macOS, use Docker.

```bash
# install straight from GitHub
pipx install git+https://github.com/iqbalsound/iukbot.git

# or clone and install locally
git clone https://github.com/iqbalsound/iukbot.git && cd iukbot
pipx install .

iukbot --help
```

Docker: build the image locally (`docker build -t iukbot:stable .`). See [Getting Started](https://iqbalsound.github.io/iukbot/) for details.

> **Speed tip:** IUKBOT's DNS resolver ([blastdns](https://github.com/blacklanternsecurity/blastdns)) spins up multiple threads per resolver in `/etc/resolv.conf`. Adding more unfiltered resolvers dramatically speeds up scans. See the [sample resolv.conf](docs/data/resolv-sample.conf) and [Tips and Tricks](https://iqbalsound.github.io/iukbot/scanning/tips_and_tricks/#speed-up-scans-with-more-dns-resolvers) for details.

## Example Commands

### 1) Subdomain Finder

Passive API sources plus a recursive DNS brute-force with target-specific subdomain mutations.

```bash
# find subdomains of evilcorp.com
iukbot -t evilcorp.com -p subdomain-enum

# passive sources only
iukbot -t evilcorp.com -p subdomain-enum -rf passive
```

<!-- IUKBOT SUBDOMAIN-ENUM PRESET EXPANDABLE -->

<details>
<summary><b><code>subdomain-enum.yml</code></b></summary>

```yaml
description: Enumerate subdomains via APIs, brute-force

flags:
  # enable every module with the subdomain-enum flag
  - subdomain-enum

output_modules:
  # output unique subdomains to TXT file
  - subdomains

config:
  dns:
    brute_threads: 1000
  # put your API keys here
  # modules:
  #   github:
  #     api_key: ""
  #   chaos:
  #     api_key: ""
  #   securitytrails:
  #     api_key: ""

```

</details>

<!-- END IUKBOT SUBDOMAIN-ENUM PRESET EXPANDABLE -->



### 2) Web Spider

```bash
# crawl evilcorp.com, extracting emails and other goodies
iukbot -t evilcorp.com -p spider
```

<!-- IUKBOT SPIDER PRESET EXPANDABLE -->

<details>
<summary><b><code>spider.yml</code></b></summary>

```yaml
description: Recursive web spider

modules:
  - http

blacklist:
  # Prevent spider from invalidating sessions by logging out
  - "RE:/.*(sign|log)[_-]?out"

config:
  web:
    # how many links to follow in a row
    spider_distance: 2
    # don't follow links whose directory depth is higher than 4
    spider_depth: 4
    # maximum number of links to follow per page
    spider_links_per_page: 25

```

</details>

<!-- END IUKBOT SPIDER PRESET EXPANDABLE -->

### 3) Email Gatherer

```bash
# quick email enum with free APIs + scraping
iukbot -t evilcorp.com -p email-enum

# pair with subdomain enum + web spider for maximum yield
iukbot -t evilcorp.com -p email-enum subdomain-enum spider
```

<!-- IUKBOT EMAIL-ENUM PRESET EXPANDABLE -->

<details>
<summary><b><code>email-enum.yml</code></b></summary>

```yaml
description: Enumerate email addresses from APIs, web crawling, etc.

flags:
  - email-enum

output_modules:
  - emails

```

</details>

<!-- END IUKBOT EMAIL-ENUM PRESET EXPANDABLE -->

### 4) Web Scanner

```bash
# run a light web scan against www.evilcorp.com
iukbot -t www.evilcorp.com -p web

# run a heavy web scan against www.evilcorp.com
iukbot -t www.evilcorp.com -p web-heavy
```

<!-- IUKBOT WEB PRESET EXPANDABLE -->

<details>
<summary><b><code>web.yml</code></b></summary>

```yaml
description: Quick web scan

include:
  - iis-shortnames

flags:
  - web

```

</details>

<!-- END IUKBOT WEB PRESET EXPANDABLE -->

<!-- IUKBOT WEB-HEAVY PRESET EXPANDABLE -->

<details>
<summary><b><code>web-heavy.yml</code></b></summary>

```yaml
description: Aggressive web scan

include:
  # include the web preset
  - web

flags:
  - web-heavy

```

</details>

<!-- END IUKBOT WEB-HEAVY PRESET EXPANDABLE -->

### 5) Everything Everywhere All at Once

```bash
# everything everywhere all at once
iukbot -t evilcorp.com -p kitchen-sink

# roughly equivalent to:
iukbot -t evilcorp.com -p subdomain-enum cloud-enum code-enum email-enum spider web paramminer webbrute web-screenshots
```

<!-- IUKBOT KITCHEN-SINK PRESET EXPANDABLE -->

<details>
<summary><b><code>kitchen-sink.yml</code></b></summary>

```yaml
description: Everything everywhere all at once

include:
  - subdomain-enum
  - cloud-enum
  - code-enum
  - email-enum
  - spider
  - web
  - paramminer
  - webbrute
  - web-screenshots
  - baddns-heavy

config:
  modules:
    dnsbrute:
      recursive_mutations: true
    dnscommonsrv:
      recursive_mutations: true
    webbrute:
      avoid_wafs: False
    wayback:
      urls: True
      parameters: True
      archive: True

```

</details>

<!-- END IUKBOT KITCHEN-SINK PRESET EXPANDABLE -->

## How it Works

IUKBOT is recursive and modular: modules consume and emit events, and every new discovery is fed back into the scan. See [How it Works](https://iqbalsound.github.io/iukbot/how_it_works/) for the full explanation.

## Output Modules

- [Neo4j](docs/scanning/output.md#neo4j)
- [Teams](docs/scanning/output.md#teams)
- [Discord](docs/scanning/output.md#discord)
- [Slack](docs/scanning/output.md#slack)
- [Postgres](docs/scanning/output.md#postgres)
- [MySQL](docs/scanning/output.md#mysql)
- [SQLite](docs/scanning/output.md#sqlite)
- [Splunk](docs/scanning/output.md#splunk)
- [Elasticsearch](docs/scanning/output.md#elasticsearch)
- [CSV](docs/scanning/output.md#csv)
- [JSON](docs/scanning/output.md#json)
- [HTTP](docs/scanning/output.md#http)
- [Websocket](docs/scanning/output.md#websocket)

...and [more](docs/scanning/output.md)!

## IUKBOT as a Python Library

#### Synchronous
```python
from iukbot.scanner import Scanner

if __name__ == "__main__":
    scan = Scanner("evilcorp.com", presets=["subdomain-enum"])
    for event in scan.start():
        print(event)
```

#### Asynchronous
```python
from iukbot.scanner import Scanner


async def main():
    scan = Scanner("evilcorp.com", presets=["subdomain-enum"])
    async for event in scan.async_start():
        print(event.json())


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
```

## Feature Overview

- Support for Multiple Targets
- Web Screenshots
- Suite of Offensive Web Modules
- NLP-powered Subdomain Mutations
- Native Output to Neo4j (and more)
- Automatic dependency install with Ansible
- Search entire attack surface with custom YARA rules
- Python API + Developer Documentation

## Targets

IUKBOT accepts an unlimited number of targets via `-t`. You can specify targets either directly on the command line or in files (or both!):

```bash
iukbot -t evilcorp.com evilcorp.org 1.2.3.0/24 -p subdomain-enum
```

Targets can be any of the following:

- DNS Name (`evilcorp.com`)
- IP Address (`1.2.3.4`)
- IP Range (`1.2.3.0/24`)
- Open TCP Port (`192.168.0.1:80`)
- URL (`https://www.evilcorp.com`)
- Email Address (`bob@evilcorp.com`)
- Organization (`ORG:evilcorp`)
- Username (`USER:bobsmith`)
- Filesystem (`FILESYSTEM:/tmp/asdf`)
- Mobile App (`MOBILE_APP:https://play.google.com/store/apps/details?id=com.evilcorp.app`)

For more information, see [Targets](https://iqbalsound.github.io/iukbot/scanning/#targets-t). To learn how IUKBOT handles scope, see [Scope](https://iqbalsound.github.io/iukbot/scanning/#scope).

## API Keys

Similar to Amass or Subfinder, IUKBOT supports API keys for various third-party services such as SecurityTrails, etc.

The standard way to do this is to enter your API keys in **`~/.config/iukbot/secrets.yml`**. Note that multiple API keys are allowed:
```yaml
modules:
  shodan_dns:
    api_key: 4f41243847da693a4f356c0486114bc6
  c99:
    # multiple API keys
    api_key:
      - 21a270d5f59c9b05813a72bb41707266
      - ea8f243d9885cf8ce9876a580224fd3c
      - 5bc6ed268ab6488270e496d3183a1a27
  virustotal:
    api_key: dd5f0eee2e4a99b71a939bded450b246
  securitytrails:
    api_key: d9a05c3fd9a514497713c54b4455d0b0
```

If you like, you can also specify them on the command line:
```bash
iukbot -c modules.virustotal.api_key=dd5f0eee2e4a99b71a939bded450b246
```

For details, see [Configuration](https://iqbalsound.github.io/iukbot/scanning/configuration/).

## Complete Lists of Modules, Flags, etc.

- Complete list of [Modules](https://iqbalsound.github.io/iukbot/modules/list_of_modules/).
- Complete list of [Flags](https://iqbalsound.github.io/iukbot/scanning/#list-of-flags).
- Complete list of [Presets](https://iqbalsound.github.io/iukbot/scanning/presets_list/).
    - Complete list of [Global Config Options](https://iqbalsound.github.io/iukbot/scanning/configuration/#global-config-options).
    - Complete list of [Module Config Options](https://iqbalsound.github.io/iukbot/scanning/configuration/#module-config-options).

## Documentation

<!-- IUKBOT DOCS TOC -->
- **User Manual**
    - **Basics**
        - [Getting Started](https://iqbalsound.github.io/iukbot/)
        - [How it Works](https://iqbalsound.github.io/iukbot/how_it_works)
        - [Comparison to Other Tools](https://iqbalsound.github.io/iukbot/comparison)
    - **Scanning**
        - [Scanning Overview](https://iqbalsound.github.io/iukbot/scanning/)
        - **Presets**
            - [Overview](https://iqbalsound.github.io/iukbot/scanning/presets)
            - [List of Presets](https://iqbalsound.github.io/iukbot/scanning/presets_list)
        - [Events](https://iqbalsound.github.io/iukbot/scanning/events)
        - [Output](https://iqbalsound.github.io/iukbot/scanning/output)
        - [Tips and Tricks](https://iqbalsound.github.io/iukbot/scanning/tips_and_tricks)
        - [Advanced Usage](https://iqbalsound.github.io/iukbot/scanning/advanced)
        - [Configuration](https://iqbalsound.github.io/iukbot/scanning/configuration)
        - [Scan Sanity](https://iqbalsound.github.io/iukbot/scanning/scan_sanity)
    - **Modules**
        - [List of Modules](https://iqbalsound.github.io/iukbot/modules/list_of_modules)
        - [Internal Modules](https://iqbalsound.github.io/iukbot/modules/internal_modules)
        - [Nuclei](https://iqbalsound.github.io/iukbot/modules/nuclei)
        - [Wayback](https://iqbalsound.github.io/iukbot/modules/wayback)
        - [Custom YARA Rules](https://iqbalsound.github.io/iukbot/modules/custom_yara_rules)
        - [Lightfuzz](https://iqbalsound.github.io/iukbot/modules/lightfuzz)
        - [Webbrute](https://iqbalsound.github.io/iukbot/modules/webbrute)
    - **Migration**
        - [3.0 → 3.1 Breaking Changes](https://iqbalsound.github.io/iukbot/migration/3.1_breaking_changes)
        - [2.x → 3.0 Breaking Changes](https://iqbalsound.github.io/iukbot/migration/3.0_breaking_changes)
    - **Misc**
        - [Contribution](https://iqbalsound.github.io/iukbot/contribution)
        - [Release History](https://iqbalsound.github.io/iukbot/release_history)
        - [Troubleshooting](https://iqbalsound.github.io/iukbot/troubleshooting)
- **Developer Manual**
    - [Development Overview](https://iqbalsound.github.io/iukbot/dev/)
    - [Setting Up a Dev Environment](https://iqbalsound.github.io/iukbot/dev/dev_environment)
    - [Core Dependencies](https://iqbalsound.github.io/iukbot/dev/core_dependencies)
    - [IUKBOT Internal Architecture](https://iqbalsound.github.io/iukbot/dev/architecture)
    - [How to Write a IUKBOT Module](https://iqbalsound.github.io/iukbot/dev/module_howto)
    - [Validating & Inspecting Presets](https://iqbalsound.github.io/iukbot/dev/preset_validation)
    - [Unit Tests](https://iqbalsound.github.io/iukbot/dev/tests)
    - [Discord Bot Example](https://iqbalsound.github.io/iukbot/dev/discord_bot)
    - **Code Reference**
        - [Scanner](https://iqbalsound.github.io/iukbot/dev/scanner)
        - [Presets](https://iqbalsound.github.io/iukbot/dev/presets)
        - [Event](https://iqbalsound.github.io/iukbot/dev/event)
        - [Target](https://iqbalsound.github.io/iukbot/dev/target)
        - [BaseModule](https://iqbalsound.github.io/iukbot/dev/basemodule)
        - [IUKBOTCore](https://iqbalsound.github.io/iukbot/dev/core)
        - **Helpers**
            - [Overview](https://iqbalsound.github.io/iukbot/dev/helpers/)
            - [Command](https://iqbalsound.github.io/iukbot/dev/helpers/command)
            - [DNS](https://iqbalsound.github.io/iukbot/dev/helpers/dns)
            - [Interactsh](https://iqbalsound.github.io/iukbot/dev/helpers/interactsh)
            - [Miscellaneous](https://iqbalsound.github.io/iukbot/dev/helpers/misc)
            - [Web](https://iqbalsound.github.io/iukbot/dev/helpers/web)
            - [Word Cloud](https://iqbalsound.github.io/iukbot/dev/helpers/wordcloud)
<!-- END IUKBOT DOCS TOC -->

## Contributing

Issues, ideas and pull requests are welcome at [github.com/iqbalsound/iukbot](https://github.com/iqbalsound/iukbot). Please read the [contribution guide](docs/contribution.md). By contributing you agree your work is licensed under the AGPL v3 (no CLA required).

## Responsible Use

IUKBOT includes active scanning and web testing modules. Only scan targets you own or have explicit written permission to test. You are responsible for complying with applicable laws and the terms of any third-party services whose API keys you use.

## License

IUKBOT is free and open source software, licensed under the [GNU Affero General Public License v3.0](LICENSE). You may use, study, modify and redistribute it under those terms; if you run a modified version as a network service you must offer its source to its users. Third-party components keep their own licenses, see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Author and Maintainer

**Iqbal Uddin Khan**
Assistant Professor | DIT | FEST - HU
Email: [iqbalsound@yahoo.com](mailto:iqbalsound@yahoo.com)
GitHub: [@iqbalsound](https://github.com/iqbalsound)

## Credits

IUKBOT would not exist without **BBOT**, created by [Black Lantern Security](https://github.com/blacklanternsecurity) and its [contributors](https://github.com/blacklanternsecurity/bbot/graphs/contributors). Special thanks to the original BBOT team, including @TheTechromancer and @liquidsec, and to everyone credited in the upstream project. BBOT itself was inspired by Steve Micallef's [Spiderfoot](https://github.com/smicallef/spiderfoot). "BBOT" and "Black Lantern Security" are names of their respective owners; IUKBOT is an independent project and is not affiliated with or endorsed by them.
