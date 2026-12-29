# Web Enumeration X

A modular Python web reconnaissance dashboard for **authorised security assessments**. It evolves the original project from a menu-driven/Tkinter tool into a Streamlit web interface with reusable Python modules.

## Features
- DNS A, AAAA, MX, NS and TXT lookups
- Wordlist-based subdomain discovery (conservative built-in list)
- Concurrent TCP checks against a curated common-port list
- HTTP/HTTPS response inspection
- Lightweight technology indicators from headers and HTML
- HTTP security-header presence analysis
- TLS certificate and expiry inspection
- Optional directory discovery using a supplied wordlist (maximum 2,000 entries)
- SQLite scan history
- Downloadable HTML and JSON reports
- Unit tests and GitHub Actions CI

## Quick start
Python 3.10+ is recommended.

    python -m venv .venv
    # Windows PowerShell
    .venv\Scripts\Activate.ps1
    # macOS/Linux
    source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

Open the local URL printed by Streamlit, normally http://localhost:8501.

## Project structure
    app.py
    web_enum/
      core.py
      storage.py
      reporting.py
      modules/
        dns_enum.py
        port_scan.py
        web_checks.py
        tls_check.py
    tests/

## Responsible use
Run active checks only against assets you own or have explicit written permission to assess. Confirm the authorised scope and follow the owner's rules of engagement. This tool does not exploit vulnerabilities, brute-force credentials, bypass access controls or attempt stealth. Keep concurrency and wordlists modest. Directory discovery does not follow redirects.

## Limitations
- Port checks are TCP-connect observations, not a full service/version scanner.
- Technology results are heuristic and may be incomplete or incorrect.
- Missing security headers are not automatically vulnerabilities.
- TLS inspection checks standard HTTPS port 443.
- Subdomain discovery uses a conservative built-in wordlist.
- Scan history is local to the machine running the app.

## Tests
    pip install -r requirements.txt pytest
    pytest -q
