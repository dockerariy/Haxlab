# 🎲 Dynamic Vulnerable App Generator
**by dockerariy**

Every run spawns a **freshly generated Flask app** with randomized vulnerabilities — like a CTF that reinvents itself.

## Usage

```bash
# Install deps
pip install flask requests

# Random challenge (3-6 vulns)
python3 generator.py

# Reproducible (same seed = same vulns)
python3 generator.py --seed 1337

# Specific count
python3 generator.py --count 5

# List all available modules
python3 generator.py --list

# Generate code only (no Docker)
python3 generator.py --no-docker --output app.py
```

## How Vulns Are Injected

```
generator.py
  └── picks random vuln IDs (e.g. ['sqli', 'xss', 'cmdi'])
       └── loads vulns/sqli.py + vulns/xss.py + vulns/cmdi.py
            └── injects Flask routes into base app template
                 └── builds Docker image → runs on :1337
```

## Adding Your Own Vuln Module

Create `vulns/myvuln.py` with a Flask route:

```python
@app.route('/myvuln', methods=['GET', 'POST'])
def myvoln():
    # your vulnerable code here
    return render_template_string(BASE_STYLE + NAV + "<h1>My Vuln</h1>")
```

Then register it in `generator.py`:

```python
VULN_MODULES = {
    ...
    "myvoln": {"name": "My Custom Vuln", "severity": "HIGH", "owasp": "A03:2021"},
}
```
