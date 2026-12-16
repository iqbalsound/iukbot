# Comparison to Other Tools

IUKBOT does a lot more than just subdomain enumeration. However, subdomain enumeration is arguably the most important part of OSINT, and since there are so many subdomain enumeration tools out there, they are the easiest class of tool to compare it to.

Thanks to IUKBOT's recursive nature (and its `dnsbrute_mutations` module with its NLP-powered subdomain mutations), the BBOT project it is forked from reported finding roughly 20-50% more subdomains than other tools such as `Amass` or `theHarvester`, especially on larger targets (1000+ subdomains).

!!! note "About these numbers"

    Those figures come from benchmarks published by the upstream BBOT project (see [Subdomain Enumeration Tool Face-Off](https://blog.blacklanternsecurity.com/p/subdomain-enumeration-tool-face-off-4e5)) and have not been independently re-run for IUKBOT. Results vary by target, API keys, resolvers and network. Run your own comparison before relying on them.

## How to run your own comparison

```bash
# IUKBOT: passive + active subdomain enumeration
iukbot -t example.com -p subdomain-enum -o ./results

# count unique subdomains found
cat ./results/*/subdomains.txt | sort -u | wc -l
```

Run the other tools against the same target, with the same API keys configured, and compare the number of unique in-scope subdomains and the runtime.
