#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║          dockerariy-haxlab | Dynamic Vuln Generator          ║
║          Generates a random vulnerable Flask app             ║
║          Every run = new challenge. No two alike.            ║
╚══════════════════════════════════════════════════════════════╝

Usage:
  python3 generator.py              # random seed, 3-6 vulns
  python3 generator.py --seed 42    # reproducible
  python3 generator.py --count 3    # exactly 3 vulns
  python3 generator.py --list       # list all vuln modules
  python3 generator.py --no-docker  # just generate code, don't run
"""

import argparse
import importlib
import os
import random
import shutil
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from datetime import datetime

# ── ANSI Colors ───────────────────────────────────────────────
class C:
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    BOLD   = "\033[1m"
    DIM    = "\033[2m"
    RESET  = "\033[0m"
    BLINK  = "\033[5m"

BANNER = f"""
{C.GREEN}{C.BOLD}
  ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗ 
  ██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗
  ██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝
  ██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗
  ╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║
   ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝
{C.RESET}{C.DIM}                     by dockerariy | haxlab dynamic engine{C.RESET}
"""

# ── Vulnerability Registry ────────────────────────────────────
VULN_MODULES = {
    "sqli":   {"name": "SQL Injection",                "severity": "CRITICAL", "owasp": "A03:2021"},
    "xss":    {"name": "Cross-Site Scripting (XSS)",   "severity": "HIGH",     "owasp": "A03:2021"},
    "ssrf":   {"name": "Server-Side Request Forgery",  "severity": "HIGH",     "owasp": "A10:2021"},
    "idor":   {"name": "Insecure Direct Object Ref",   "severity": "HIGH",     "owasp": "A01:2021"},
    "cmdi":   {"name": "OS Command Injection",         "severity": "CRITICAL", "owasp": "A03:2021"},
    "auth":   {"name": "Broken Authentication",        "severity": "CRITICAL", "owasp": "A07:2021"},
    "lfi":    {"name": "Local File Inclusion",         "severity": "HIGH",     "owasp": "A01:2021"},
    "upload": {"name": "Unrestricted File Upload",     "severity": "HIGH",     "owasp": "A04:2021"},
    "xxe":    {"name": "XML External Entity (XXE)",    "severity": "HIGH",     "owasp": "A05:2021"},
    "csrf":   {"name": "Cross-Site Request Forgery",   "severity": "MEDIUM",   "owasp": "A01:2021"},
}

SEVERITY_COLOR = {
    "CRITICAL": C.RED + C.BOLD,
    "HIGH":     C.YELLOW,
    "MEDIUM":   C.CYAN,
}

BUILD_DIR = Path("/tmp/haxlab_dynamic_build")
PORT = 1337


def print_banner():
    print(BANNER)


def list_modules():
    print(f"\n{C.BOLD}{'─'*60}{C.RESET}")
    print(f"  {C.CYAN}Available Vulnerability Modules{C.RESET}")
    print(f"{C.BOLD}{'─'*60}{C.RESET}")
    for key, info in VULN_MODULES.items():
        sev = SEVERITY_COLOR.get(info["severity"], "")
        print(f"  [{C.GREEN}{key:<8}{C.RESET}]  {info['name']:<38}  "
              f"{sev}{info['severity']:<8}{C.RESET}  {C.DIM}{info['owasp']}{C.RESET}")
    print(f"{C.BOLD}{'─'*60}{C.RESET}\n")


def pick_vulns(seed: int | None, count: int) -> list[str]:
    rng = random.Random(seed)
    keys = list(VULN_MODULES.keys())
    n = count if count else rng.randint(3, 6)
    return rng.sample(keys, min(n, len(keys)))


def print_challenge_card(vulns: list[str], seed: int | None):
    print(f"\n{C.GREEN}{'═'*60}{C.RESET}")
    print(f"  {C.BOLD}🎲 CHALLENGE CARD  —  dockerariy haxlab{C.RESET}")
    print(f"{C.GREEN}{'═'*60}{C.RESET}")
    print(f"  Seed      : {C.YELLOW}{seed if seed else 'random'}{C.RESET}")
    print(f"  Generated : {C.DIM}{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{C.RESET}")
    print(f"  Target    : {C.CYAN}http://localhost:{PORT}{C.RESET}")
    print(f"\n  {C.BOLD}Injected Vulnerabilities ({len(vulns)}){C.RESET}")
    print(f"  {'─'*50}")

    difficulty = 0
    for v in vulns:
        info = VULN_MODULES[v]
        sev = info["severity"]
        sc = SEVERITY_COLOR.get(sev, "")
        difficulty += {"CRITICAL": 3, "HIGH": 2, "MEDIUM": 1}.get(sev, 1)
        print(f"  ● {C.GREEN}{info['name']:<38}{C.RESET} {sc}{sev}{C.RESET}")

    stars = "★" * min(difficulty, 5) + "☆" * (5 - min(difficulty, 5))
    print(f"\n  Difficulty : {C.RED}{stars}{C.RESET}  ({difficulty} pts)")
    print(f"{C.GREEN}{'═'*60}{C.RESET}\n")


def generate_flask_app(vulns: list[str]) -> str:
    """Generates the full Flask app source code with injected vulns."""

    # Load each vuln module's route code
    vuln_routes = []
    vuln_nav = []
    for v in vulns:
        mod_path = Path(__file__).parent / "vulns" / f"{v}.py"
        if mod_path.exists():
            code = mod_path.read_text()
            vuln_routes.append(f"\n# ── {VULN_MODULES[v]['name']} ──\n{code}")
            vuln_nav.append(f"<a href='/{v}'>/{v}</a>")
        else:
            print(f"{C.YELLOW}[WARN] Vuln module not found: {v}.py — skipping{C.RESET}")

    nav_html = " | ".join(vuln_nav)
    vuln_list_html = "".join(
        f"<li><a href='/{v}'><b>{VULN_MODULES[v]['name']}</b></a> "
        f"<span class='sev {VULN_MODULES[v]['severity'].lower()}'>"
        f"{VULN_MODULES[v]['severity']}</span></li>"
        for v in vulns
    )

    routes_code = "\n".join(vuln_routes)

    return textwrap.dedent(f"""
        from flask import Flask, request, render_template_string, redirect, url_for
        import sqlite3, os, subprocess, hashlib, xml.etree.ElementTree as ET
        import urllib.request, re

        app = Flask(__name__)
        app.secret_key = "haxlab-insecure-key-do-not-use-in-prod"

        DB = "/tmp/haxlab.db"

        def init_db():
            conn = sqlite3.connect(DB)
            c = conn.cursor()
            c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, user_id INTEGER, content TEXT)")
            c.execute("DELETE FROM users")
            c.execute("DELETE FROM notes")
            c.executemany("INSERT INTO users VALUES (?,?,?,?)", [
                (1, 'admin', 'admin123', 'admin'),
                (2, 'alice', 'alice456', 'user'),
                (3, 'bob',   'bob789',   'user'),
            ])
            c.executemany("INSERT INTO notes VALUES (?,?,?)", [
                (1, 1, 'FLAG{{sqli_union_select_ftw}}'),
                (2, 2, 'Meeting at 3pm'),
                (3, 3, 'Remember to patch the server'),
            ])
            conn.commit()
            conn.close()

        BASE_STYLE = '''
        <style>
          * {{ box-sizing: border-box; margin: 0; padding: 0; }}
          body {{ background: #0d0d0d; color: #00ff41; font-family: "Courier New", monospace; padding: 20px; }}
          h1 {{ color: #00ff41; border-bottom: 1px solid #00ff41; padding-bottom: 8px; margin-bottom: 16px; }}
          h2 {{ color: #39ff14; margin: 16px 0 8px; }}
          a {{ color: #00bfff; text-decoration: none; }} a:hover {{ color: #39ff14; }}
          input, textarea {{ background: #1a1a1a; border: 1px solid #00ff41; color: #00ff41;
                             padding: 6px 10px; font-family: monospace; width: 100%; margin: 4px 0; }}
          button, input[type=submit] {{ background: #003300; border: 1px solid #00ff41;
                                        color: #00ff41; padding: 8px 20px; cursor: pointer;
                                        font-family: monospace; width: auto; }}
          button:hover {{ background: #00ff41; color: #000; }}
          .result {{ background: #1a1a1a; border-left: 3px solid #00ff41;
                     padding: 10px; margin: 10px 0; white-space: pre-wrap; }}
          .warn {{ border-left-color: #ff4444; color: #ff4444; }}
          .nav {{ margin-bottom: 20px; padding: 10px; background: #111;
                  border: 1px solid #333; font-size: 0.85em; }}
          .sev {{ padding: 2px 6px; border-radius: 2px; font-size: 0.75em; font-weight: bold; }}
          .critical {{ background: #ff000033; color: #ff4444; border: 1px solid #ff4444; }}
          .high {{ background: #ff880033; color: #ffaa00; border: 1px solid #ffaa00; }}
          .medium {{ background: #0088ff33; color: #00bfff; border: 1px solid #00bfff; }}
          ul {{ padding-left: 20px; }} li {{ margin: 6px 0; }}
        </style>
        '''

        NAV = f\"\"\"<div class='nav'>[ dockerariy haxlab ] &nbsp;|&nbsp; {nav_html} &nbsp;|&nbsp; <a href='/'>home</a></div>\"\"\"

        @app.route('/')
        def index():
            return render_template_string(BASE_STYLE + NAV + f\"\"\"
            <h1>🎯 dockerariy haxlab — Dynamic Lab</h1>
            <p style='margin:12px 0;color:#aaa'>This app is intentionally vulnerable. Find all the bugs.</p>
            <h2>Active Vulnerabilities</h2>
            <ul>{vuln_list_html}</ul>
            \"\"\")

        {routes_code}

        if __name__ == '__main__':
            init_db()
            print("\\033[92m[*] haxlab target running → http://localhost:{PORT}\\033[0m")
            app.run(host='0.0.0.0', port={PORT}, debug=False)
    """).strip()


def build_docker(build_dir: Path, app_code: str):
    """Write app and Dockerfile, build and run container."""
    build_dir.mkdir(parents=True, exist_ok=True)

    # Write app.py
    (build_dir / "app.py").write_text(app_code)

    # Write requirements
    (build_dir / "requirements.txt").write_text("flask>=3.0\nrequests>=2.31\n")

    # Write Dockerfile
    dockerfile = textwrap.dedent(f"""
        FROM python:3.12-slim
        WORKDIR /app
        COPY requirements.txt .
        RUN pip install --no-cache-dir -r requirements.txt
        COPY app.py .
        EXPOSE {PORT}
        CMD ["python", "app.py"]
    """).strip()
    (build_dir / "Dockerfile").write_text(dockerfile)

    print(f"{C.CYAN}[*] Building Docker image...{C.RESET}")
    subprocess.run(
        ["docker", "build", "-t", "haxlab-dynamic:latest", "."],
        cwd=build_dir, check=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )

    # Stop any existing container
    subprocess.run(["docker", "rm", "-f", "haxlab_dynamic"],
                   capture_output=True)

    print(f"{C.CYAN}[*] Starting container...{C.RESET}")
    subprocess.run([
        "docker", "run", "-d",
        "--name", "haxlab_dynamic",
        "-p", f"{PORT}:{PORT}",
        "--network", "bridge",
        "haxlab-dynamic:latest"
    ], check=True, capture_output=True)

    time.sleep(2)
    print(f"{C.GREEN}[✓] Target is live → http://localhost:{PORT}{C.RESET}")


def main():
    print_banner()

    parser = argparse.ArgumentParser(description="dockerariy haxlab dynamic generator")
    parser.add_argument("--seed",      type=int,  default=None, help="Random seed for reproducibility")
    parser.add_argument("--count",     type=int,  default=0,    help="Number of vuln modules to inject")
    parser.add_argument("--list",      action="store_true",     help="List all available vuln modules")
    parser.add_argument("--no-docker", action="store_true",     help="Generate code only, don't build/run")
    parser.add_argument("--output",    type=str,  default=None, help="Save generated app.py to path")
    args = parser.parse_args()

    if args.list:
        list_modules()
        return

    seed = args.seed if args.seed else random.randint(0, 999999)
    vulns = pick_vulns(seed, args.count)

    print_challenge_card(vulns, seed)

    print(f"{C.CYAN}[*] Generating vulnerable app with modules: {C.YELLOW}{', '.join(vulns)}{C.RESET}")
    app_code = generate_flask_app(vulns)

    if args.output:
        Path(args.output).write_text(app_code)
        print(f"{C.GREEN}[✓] App saved to {args.output}{C.RESET}")

    if args.no_docker:
        preview = Path("/tmp/haxlab_preview_app.py")
        preview.write_text(app_code)
        print(f"{C.GREEN}[✓] Preview app saved to {preview}{C.RESET}")
        print(f"{C.DIM}    Run with: python3 {preview}{C.RESET}")
        return

    try:
        build_docker(BUILD_DIR, app_code)
        print(f"\n{C.GREEN}{'─'*50}")
        print(f"  Happy hacking, dockerariy! 🔴")
        print(f"  Stop: docker rm -f haxlab_dynamic")
        print(f"{'─'*50}{C.RESET}\n")
    except subprocess.CalledProcessError as e:
        print(f"{C.RED}[✗] Docker build failed: {e}{C.RESET}")
        print(f"{C.YELLOW}    Try: python3 generator.py --no-docker --output app.py{C.RESET}")
        sys.exit(1)
    except FileNotFoundError:
        print(f"{C.RED}[✗] Docker not found. Install Docker first.{C.RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
