#!/usr/bin/env python3
"""
dockerariy-haxlab | recon/subdomain_enum.py
Passive subdomain enumeration using crt.sh + DNS resolution
Usage: python3 subdomain_enum.py -d example.com
"""

import argparse
import json
import socket
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime


C_GREEN  = "\033[92m"
C_RED    = "\033[91m"
C_YELLOW = "\033[93m"
C_CYAN   = "\033[96m"
C_DIM    = "\033[2m"
C_BOLD   = "\033[1m"
C_RESET  = "\033[0m"


def banner():
    print(f"""
{C_GREEN}{C_BOLD}[ dockerariy-haxlab | subdomain_enum ]{C_RESET}
{C_DIM}passive recon via crt.sh + DNS resolution{C_RESET}
""")


def query_crtsh(domain: str) -> list[str]:
    """Fetch subdomains from crt.sh certificate transparency logs."""
    url = f"https://crt.sh/?q=%.{domain}&output=json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "haxlab/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
        subs = set()
        for entry in data:
            name = entry.get("name_value", "")
            for sub in name.split("\n"):
                sub = sub.strip().lstrip("*.")
                if sub.endswith(domain) and sub != domain:
                    subs.add(sub.lower())
        return sorted(subs)
    except Exception as e:
        print(f"{C_RED}[!] crt.sh error: {e}{C_RESET}")
        return []


def resolve(subdomain: str) -> tuple[str, str | None]:
    """Resolve a subdomain to IP. Returns (subdomain, ip_or_None)."""
    try:
        ip = socket.gethostbyname(subdomain)
        return subdomain, ip
    except socket.gaierror:
        return subdomain, None


def run(domain: str, resolve_dns: bool, threads: int, output: str | None):
    banner()
    print(f"{C_CYAN}[*] Target: {C_BOLD}{domain}{C_RESET}")
    print(f"{C_CYAN}[*] Source: crt.sh (certificate transparency){C_RESET}\n")

    print(f"{C_YELLOW}[~] Querying crt.sh...{C_RESET}")
    subdomains = query_crtsh(domain)
    print(f"{C_GREEN}[+] Found {len(subdomains)} unique subdomains{C_RESET}\n")

    if not subdomains:
        print(f"{C_RED}[-] No results. Try a more popular domain.{C_RESET}")
        return

    results = []

    if resolve_dns:
        print(f"{C_YELLOW}[~] Resolving DNS ({threads} threads)...{C_RESET}\n")
        with ThreadPoolExecutor(max_workers=threads) as ex:
            futures = {ex.submit(resolve, s): s for s in subdomains}
            for future in as_completed(futures):
                sub, ip = future.result()
                status = f"{C_GREEN}✓ {ip:<18}{C_RESET}" if ip else f"{C_DIM}✗ NXDOMAIN       {C_RESET}"
                print(f"  {status}  {sub}")
                results.append({"subdomain": sub, "ip": ip})
    else:
        for s in subdomains:
            print(f"  {C_GREEN}●{C_RESET} {s}")
            results.append({"subdomain": s, "ip": None})

    if output:
        with open(output, "w") as f:
            json.dump({
                "domain": domain,
                "timestamp": datetime.now().isoformat(),
                "count": len(results),
                "results": results
            }, f, indent=2)
        print(f"\n{C_GREEN}[✓] Results saved → {output}{C_RESET}")


def main():
    p = argparse.ArgumentParser(description="Passive subdomain enumeration")
    p.add_argument("-d", "--domain",  required=True, help="Target domain")
    p.add_argument("-r", "--resolve", action="store_true", help="Resolve DNS")
    p.add_argument("-t", "--threads", type=int, default=20, help="DNS threads (default: 20)")
    p.add_argument("-o", "--output",  help="Save JSON output to file")
    args = p.parse_args()
    run(args.domain, args.resolve, args.threads, args.output)


if __name__ == "__main__":
    main()
