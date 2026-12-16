# Getting Started


## Installation

!!! info "Supported Platforms"

    Only **Linux** is supported at this time. **Windows** and **macOS** are *not* supported. If you use one of these platforms, consider using [Docker](#docker).

IUKBOT can be installed with **pipx / pip** (from GitHub) or built as a **Docker** image. If you're looking to tinker or write your own module, see [Setting up a Dev Environment](./dev/dev_environment.md).

### Python (pip / pipx)

???+ note inline end

    `pipx` installs IUKBOT inside its own virtual environment.

```bash
# install straight from GitHub
pipx install git+https://github.com/iqbalsound/iukbot.git

# or clone and install locally
git clone https://github.com/iqbalsound/iukbot.git && cd iukbot
pipx install .

# execute iukbot command
iukbot --help
```

### Docker

Build the image locally from the repository (a `Dockerfile` and a `Dockerfile.full` are provided). The helper script `iukbot-docker.sh` runs it and persists your scan data. The `-full` image is larger and has all of IUKBOT's module dependencies preinstalled (wordlists, pip packages, etc.).

Scans are output to `~/.iukbot/scans` (the usual place for IUKBOT scan data).

```bash
git clone https://github.com/iqbalsound/iukbot.git && cd iukbot

# standard image
docker build -t iukbot:stable .
docker run -it iukbot:stable --help

# full image (all module dependencies preinstalled)
docker build -f Dockerfile.full -t iukbot:stable-full .
docker run -it iukbot:stable-full --help

# helper script
./iukbot-docker.sh --help
```

Note: If you need to pass in a custom preset, you can do so by mapping the preset into the container:

```bash
# use the preset `my_preset.yml` from the current directory
docker run --rm -it \
  -v "$HOME/.iukbot/scans:/root/.iukbot/scans" \
  -v "$PWD/my_preset.yml:/my_preset.yml" \
  iukbot:stable -p /my_preset.yml
```

## Example Commands

Below are some examples of common scans.

<!-- IUKBOT EXAMPLE COMMANDS -->
**Subdomains:**

```bash
# Perform a full subdomain enumeration on evilcorp.com
iukbot -t evilcorp.com -p subdomain-enum
```

**Subdomains (passive only):**

```bash
# Perform a passive-only subdomain enumeration on evilcorp.com
iukbot -t evilcorp.com -p subdomain-enum -rf passive
```

**Subdomains + port scan + web screenshots:**

```bash
# Port-scan every subdomain, screenshot every webpage, output to current directory
iukbot -t evilcorp.com -p subdomain-enum -m portscan gowitness -n my_scan -o .
```

**Subdomains + basic web scan:**

```bash
# A basic web scan includes robots.txt, storage buckets, IIS shortnames, and other non-intrusive web modules
iukbot -t evilcorp.com -p subdomain-enum web
```

**Web spider:**

```bash
# Crawl www.evilcorp.com up to a max depth of 2, automatically extracting emails, secrets, etc.
iukbot -t www.evilcorp.com -p spider -c web.spider_distance=2 web.spider_depth=2
```

**Everything everywhere all at once:**

```bash
# Subdomains, emails, cloud buckets, port scan, basic web, web screenshots, nuclei
iukbot -t evilcorp.com -p kitchen-sink
```
<!-- END IUKBOT EXAMPLE COMMANDS -->

## API Keys

IUKBOT works just fine without API keys. However, there are certain modules that need them to function. If you have API keys and want to make use of these modules, you can place them either in your preset:

```yaml title="my_preset.yml"
description: My custom subdomain enum preset

include:
  - subdomain-enum
  - cloud-enum

config:
  modules:
    shodan_dns:
      api_key: deadbeef
    virustotal:
      api_key: cafebabe
```

...in IUKBOT's global secrets file (`~/.config/iukbot/secrets.yml`):

Note: this will ensure the API keys are used in all scans, regardless of preset.

```yaml title="~/.config/iukbot/secrets.yml"
modules:
  shodan_dns:
    api_key: deadbeef
  virustotal:
    api_key: cafebabe
```

...or directly on the command-line:

```bash
# specify API key with -c
iukbot -t evilcorp.com -f subdomain-enum -c modules.shodan_dns.api_key=deadbeef modules.virustotal.api_key=cafebabe
```

For more information, see [Configuration](./scanning/configuration.md). For a full list of modules, including which ones require API keys, see [List of Modules](./modules/list_of_modules.md).

[Next Up: Scanning -->](./scanning/index.md){ .md-button .md-button--primary }
