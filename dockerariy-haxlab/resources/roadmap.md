# 📚 Ethical Hacking Resources & Roadmap
**dockerariy-haxlab**

---

## 🗺️ Learning Roadmap

```
BEGINNER
  └── Networking basics (TCP/IP, DNS, HTTP)
  └── Linux command line
  └── Python scripting
  └── TryHackMe — Pre-Security path
        ↓
INTERMEDIATE
  └── Web App hacking (OWASP Top 10)
  └── Network scanning (Nmap, Wireshark)
  └── Burp Suite
  └── HackTheBox — Starting Point
  └── CTF competitions (PicoCTF)
        ↓
ADVANCED
  └── Active Directory attacks
  └── Buffer overflows / Binary exploitation
  └── Malware analysis / Reverse engineering
  └── Cloud pentesting (AWS/Azure/GCP)
  └── HackTheBox Pro Labs / Offshore
        ↓
PROFESSIONAL
  └── OSCP (OffSec Certified Professional)
  └── CRTO (Red Team Ops)
  └── BSCP (Burp Suite Certified Practitioner)
  └── CEH / PNPT
```

---

## 🏁 Practice Platforms

| Platform | Level | Focus |
|----------|-------|-------|
| [TryHackMe](https://tryhackme.com) | Beginner → Mid | Guided paths |
| [HackTheBox](https://hackthebox.com) | Mid → Advanced | Realistic machines |
| [PicoCTF](https://picoctf.org) | Beginner | CTF challenges |
| [VulnHub](https://vulnhub.com) | All | Local VMs |
| [PortSwigger Web Academy](https://portswigger.net/web-security) | All | Web app only |
| [Root-Me](https://root-me.org) | All | Varied challenges |
| [PWNABLE.KR](https://pwnable.kr) | Advanced | Binary exploitation |

---

## 🛠️ Essential Tools

### Recon
```
nmap          — port scanner
masscan       — fast port scanner
amass         — subdomain enum
shodan        — internet-wide scanner
theHarvester  — email/domain OSINT
```

### Web App
```
burpsuite     — intercept proxy (essential)
ffuf          — web fuzzer
gobuster      — dir/subdomain brute
nikto         — web vuln scanner
sqlmap        — automated SQLi
nuclei        — template-based scanner
```

### Password
```
hashcat       — GPU hash cracking
john          — hash cracker
hydra         — network brute force
medusa        — parallel brute force
```

### Post-Exploitation
```
metasploit    — exploit framework
impacket      — Windows/AD attacks
bloodhound    — AD attack paths
mimikatz      — credential dumping
linpeas/winpeas — privesc enumeration
```

### Reversing / Binary
```
ghidra        — NSA decompiler (free)
radare2       — reverse engineering
gdb + pwndbg  — debugger
pwntools      — CTF exploit framework
binwalk       — firmware analysis
```

---

## 📖 Must-Read Books

| Book | Focus |
|------|-------|
| *The Web Application Hacker's Handbook* | Web attacks |
| *Hacking: The Art of Exploitation* | Binary/low-level |
| *Red Team Development and Operations* | Red teaming |
| *The Hacker Playbook 3* | Pentesting methodology |
| *Penetration Testing* (Georgia Weidman) | Beginner-friendly |

---

## 🔗 Key References

- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) — payload lists
- [GTFOBins](https://gtfobins.github.io) — Unix binary exploits
- [LOLBAS](https://lolbas-project.github.io) — Windows living-off-the-land
- [HackTricks](https://book.hacktricks.xyz) — technique reference
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — web vuln standard
- [ExplainShell](https://explainshell.com) — understand shell commands
- [CyberChef](https://gchq.github.io/CyberChef/) — encode/decode/transform

---

## 🎓 Certifications Path

```
Entry Level
  └── CompTIA Security+
  └── eJPT (eLearnSecurity Junior Penetration Tester)

Mid Level
  └── CEH (Certified Ethical Hacker)
  └── PNPT (Practical Network Penetration Tester)
  └── BSCP (Burp Suite Certified Practitioner)

Advanced / Industry Gold Standard
  └── OSCP (OffSec — most respected hands-on cert)
  └── CRTO (Red Team Ops with Cobalt Strike)
  └── OSED / OSEP / OSWE (OffSec specializations)

Expert
  └── CISSP (management/architecture)
  └── GXPN (GIAC Exploit Researcher)
```

---

## ⚖️ Legal Frameworks

Always get **written authorization** before testing. Key frameworks:

- **Bug Bounty** — HackerOne, Bugcrowd, Intigriti
- **CVD** — Coordinated Vulnerability Disclosure
- **Computer Fraud and Abuse Act (CFAA)** — US law
- **Computer Misuse Act** — UK law
- **GDPR** — EU data regulations apply to pentest findings

> 🔴 **Never test systems without explicit written permission.**
