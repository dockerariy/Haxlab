# [BOX NAME] — HackTheBox / TryHackMe Writeup
**by dockerariy**  
**Difficulty:** Easy / Medium / Hard  
**OS:** Linux / Windows  
**Date:** [DATE]  

---

## Summary

> One-paragraph overview of the attack chain.  
> e.g. "Enumerated a Node.js web app with a NoSQL injection vulnerability to bypass login, found credentials in a config file, escalated via a SUID binary to root."

**Attack Chain:**
```
Recon → [VULN] → Initial Access → [PRIVESC METHOD] → Root/System
```

---

## Enumeration

### Nmap

```bash
nmap -sC -sV -oA nmap/initial 10.10.10.X
```

```
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1
80/tcp open  http    Apache 2.4.41
```

### Web Enumeration

```bash
gobuster dir -u http://10.10.10.X -w /usr/share/wordlists/dirb/common.txt
```

```
/admin     (Status: 301)
/uploads   (Status: 200)
/config    (Status: 403)
```

---

## Foothold

### Vulnerability Found

[Describe what vulnerability you found and where]

### Exploitation

```bash
# Commands used to exploit
```

```
# Output / evidence
```

---

## Privilege Escalation

### Enumeration

```bash
sudo -l
find / -perm -4000 -type f 2>/dev/null
```

### Exploit

```bash
# PrivEsc commands
```

---

## Flags

```
user.txt : [REDACTED]
root.txt : [REDACTED]
```

---

## Key Takeaways

- [Lesson 1]
- [Lesson 2]
- [Lesson 3]

---

## Tools Used

- nmap, gobuster, burpsuite, [others]
