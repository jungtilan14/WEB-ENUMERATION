# Web Enumeration X

A local-first Streamlit reconnaissance console for **authorised security assessments**. The original command-line and Tkinter tools are retained while the web interface is organised into reusable components.

## Interface
- Command-centre home with CSS radar, local scan totals and recent assessment history
- Module-card configuration with a live scan plan
- Real timestamped scanner events and stage / module progress
- Network relationship graph, service table, web intelligence and security posture panels
- HTML and JSON evidence exports
- Local SQLite scan history with readable timestamps and compact column labels

## Reconnaissance modules
- DNS A, AAAA, MX, NS and TXT lookups
- Supplied-label subdomain discovery
- Concurrent TCP connect checks against a curated common-port list
- HTTP/HTTPS response inspection
- Heuristic technology indicators
- Selected HTTP security-header presence checks
- TLS certificate and expiry inspection on standard HTTPS port 443
- Optional directory discovery using a supplied wordlist

## Quick start (Windows PowerShell)
    git clone --branch feature/web-dashboard-upgrade --single-branch https://github.com/jungtilan14/WEB-ENUMERATION.git WEB-ENUMERATION-X
    cd WEB-ENUMERATION-X
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Open the local URL printed by Streamlit, normally http://localhost:8501.

## Updating an existing clone
    git pull origin feature/web-dashboard-upgrade
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

The local history database is `web_enum_history.sqlite3`. Keep this file when updating if you want to retain saved scan history. Do not commit it to a public repository.

## Testing
    python -m pytest -q

## Safety and limitations
Run active checks only against assets you own or have explicit written permission to assess. Confirm the authorised scope and follow the owner's rules of engagement. The tool does not exploit vulnerabilities, brute-force credentials, bypass access controls or attempt stealth.

Port checks are TCP-connect observations, not a complete port inventory. The graph links target-level port observations to the domain; it does not claim that each port was independently verified on every resolved IP. Technology results are heuristic. Missing security headers are review prompts, not automatic vulnerability verdicts. Subdomain discovery is limited to supplied labels. TLS inspection checks standard HTTPS port 443.

## Data handling
Scan history is stored locally in SQLite. Target-controlled values are escaped in custom HTML elements and exported HTML reports. Structured evidence uses Streamlit's native data renderers.
