```
██████╗  ██████╗  ██████╗██╗  ██╗███████╗██████╗  █████╗ ██████╗ ██╗██╗   ██╗
██╔══██╗██╔═══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗██╔══██╗██╔══██╗██║╚██╗ ██╔╝
██║  ██║██║   ██║██║     █████╔╝ █████╗  ██████╔╝███████║██████╔╝██║ ╚████╔╝ 
██║  ██║██║   ██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗██╔══██║██╔══██╗██║  ╚██╔╝  
██████╔╝╚██████╔╝╚██████╗██║  ██╗███████╗██║  ██║██║  ██║██║  ██║██║   ██║   
╚═════╝  ╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝   ╚═╝  
                                                                                
              [ H A X L A B ]  —  by  d o c k e r a r i y
         ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              offensive security • red team • ctf • research
```

<div align="center">

![Static Badge](https://img.shields.io/badge/author-dockerariy-00ff41?style=for-the-badge&logo=hackaday&logoColor=black)
![Static Badge](https://img.shields.io/badge/purpose-education_only-ff0000?style=for-the-badge)
![Static Badge](https://img.shields.io/badge/docker-required-2496ED?style=for-the-badge&logo=docker)
![Static Badge](https://img.shields.io/badge/level-advanced-purple?style=for-the-badge)
![Static Badge](https://img.shields.io/badge/labs-dynamic_%2B_static-00ff41?style=for-the-badge)

</div>

---

> ⚠️ **LEGAL DISCLAIMER** — All tools, techniques, and labs in this repository are for **educational and authorized testing purposes ONLY**. Never use any of this on systems you do not own or have explicit written permission to test. The author (`dockerariy`) is not responsible for any misuse.

---

## 🧠 What is HaxLab?

A fully self-contained offensive security research environment. Two lab modes:

| Mode | Description |
|------|-------------|
| 🔴 **Static Labs** | DVWA + OWASP Juice Shop + WebGoat — classic intentionally vulnerable apps |
| 🎲 **Dynamic Labs** | Auto-generates a **random vulnerable Flask app** every run — new CVE patterns each time |

---

## 📁 Repo Structure

```
dockerariy-haxlab/
│
├── 🐳 labs/
│   ├── static/           → DVWA, JuiceShop, WebGoat via Docker Compose
│   └── dynamic/          → Random vuln app generator (the magic ✨)
│       ├── generator.py  → Core engine
│       ├── vulns/        → Vulnerability modules
│       └── templates/    → Base app templates
│
├── 🔍 recon/             → OSINT & passive recon scripts
├── 💣 web-attacks/       → Attack PoC scripts (SQLi, XSS, SSRF, etc.)
├── 🪜 privesc/           → Linux & Windows privilege escalation notes
├── 🏁 ctf-writeups/      → HackTheBox, TryHackMe, PicoCTF solutions
├── 📄 reports/           → Professional pentest report templates
└── 📚 resources/         → Roadmaps, cheatsheets, certification guides
```

---

## ⚡ Quick Start

### Prerequisites
```bash
docker --version    # >= 24.x
docker compose version  # >= 2.x
python3 --version   # >= 3.10
```

### 🔴 Static Labs (DVWA + JuiceShop + WebGoat)
```bash
cd labs/static
docker compose up -d
```
| App | URL | Creds |
|-----|-----|-------|
| DVWA | http://localhost:8080 | admin / password |
| OWASP Juice Shop | http://localhost:3000 | — |
| WebGoat | http://localhost:8888/WebGoat | guest / guest |

### 🎲 Dynamic Lab (Random Vulnerable App)
```bash
cd labs/dynamic
python3 generator.py          # generate + run a random vuln app
python3 generator.py --seed 42  # reproducible seed
python3 generator.py --list     # list available vuln modules
```

---

## 🎲 Dynamic Lab — How It Works

Every time you run `generator.py`, it:

1. **Randomly picks** 3–6 vulnerability classes from the pool
2. **Injects** them into a base Flask web app
3. **Builds** a Docker container on the fly
4. **Starts** the app at `http://localhost:1337`
5. **Prints** a challenge card — what vulns are hidden, difficulty rating

**Available Vulnerability Modules:**
```
[SQLi]     Classic & Blind SQL Injection
[XSS]      Reflected, Stored, DOM-based XSS
[SSRF]     Server-Side Request Forgery
[IDOR]     Insecure Direct Object Reference
[CMD]      OS Command Injection
[AUTH]     Broken Authentication / JWT attacks
[FILE]     Local File Inclusion / Path Traversal
[UPLOAD]   Unrestricted File Upload
[XXE]      XML External Entity Injection
[CSRF]     Cross-Site Request Forgery
```

---

## 🛠 Tools Used in This Repo

```
nmap · sqlmap · gobuster · ffuf · nikto · burpsuite
hydra · john · hashcat · metasploit · linpeas · winpeas
```

---

## 🏁 CTF Platforms

- [HackTheBox](https://hackthebox.com)
- [TryHackMe](https://tryhackme.com)
- [PicoCTF](https://picoctf.org)
- [VulnHub](https://vulnhub.com)

---

## 📜 License

MIT — for educational use only.

---

<div align="center">
<code>[ root@haxlab ~ ]# _</code>
</div>
