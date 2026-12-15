#!/usr/bin/env python3
"""Convert DustinWin mihomo .list rule-sets to Shadowrocket format.

Domain sets: mihomo "+.example.com" (suffix) -> ".example.com" for
Shadowrocket DOMAIN-SET; bare domains stay exact-match.
IP sets: bare CIDR -> classical IP-CIDR/IP-CIDR6 lines with no-resolve,
for Shadowrocket RULE-SET.
"""
import os
import urllib.request

BASE = "https://github.com/DustinWin/ruleset_geodata/releases/download/mihomo-ruleset/"
DOMAIN_SETS = [
    "fakeip-filter", "ads", "private", "trackerslist",
    "microsoft-cn", "apple-cn", "google-cn", "games-cn", "games",
    "netflix", "disney", "max", "primevideo", "appletv", "youtube",
    "tiktok", "bilibili", "spotify", "media", "ai", "networktest",
    "tld-proxy", "gfw", "proxy", "cn-lite",
]
IP_SETS = ["privateip", "cnip", "telegramip", "netflixip"]
OUT = os.path.join(os.path.dirname(__file__), "..", "rules")


def fetch(name):
    req = urllib.request.Request(BASE + name + ".list",
                                 headers={"User-Agent": "shadowrocket-rules-convert"})
    return urllib.request.urlopen(req, timeout=120).read().decode(errors="ignore")


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in DOMAIN_SETS:
        lines = []
        for raw in fetch(name).splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("+."):
                line = line[1:]  # +.example.com -> .example.com
            lines.append(line)
        header = f"# {name} converted from DustinWin/ruleset_geodata mihomo-ruleset/{name}.list\n"
        with open(os.path.join(OUT, name + ".list"), "w") as f:
            f.write(header + "\n".join(lines) + "\n")
        print(name, len(lines))
    for name in IP_SETS:
        lines = []
        for raw in fetch(name).splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            kind = "IP-CIDR6" if ":" in line else "IP-CIDR"
            lines.append(f"{kind},{line},no-resolve")
        header = f"# {name} converted from DustinWin/ruleset_geodata mihomo-ruleset/{name}.list\n"
        with open(os.path.join(OUT, name + ".list"), "w") as f:
            f.write(header + "\n".join(lines) + "\n")
        print(name, len(lines))


if __name__ == "__main__":
    main()
