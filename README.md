# Web Enumeration X

A local-first Streamlit reconnaissance console for **authorised security assessments**. The original command-line and Tkinter tools are retained while the web interface is organised into reusable components.

## Interface
- Command-centre home with animated CSS radar, local scan totals and recent assessment history
- Module-card configuration with a live scan plan
- Real event terminal and stage tracker driven by scanner callbacks
- Network relationship graph, service table, web intelligence and security posture panels
- HTML and JSON evidence exports
- Local SQLite scan history

## Reconnaissance modules
- DNS A, AAAA, MX, NS and TXT lookups
- Supplied-label subdomain discovery
- Concurrent TCP connect checks against a curated common-port list
- HTTP/HTTPS response inspection
- Heuristic technology indicators
- Selected HTTP security-header presence checks
- TLS certificate and expiry inspection on standard HTTPS port 443
- Optional directory discovery using a supplied wordlist

## Quick start
Python 3.10+ is recommended.

    python -m venv .venv
    # Windows PowerShell
    .venv\Scripts\Activate.ps1
    # macOS/Linux
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Open the local URL printed by Streamlit, normally http://localhost:8501.

## Testing

    python -m unittest discover -s tests -v

## Safety and limitations
Run active checks only against assets you own or have explicit written permission to assess. Confirm the authorised scope and follow the owner's rules of engagement. The tool does not exploit vulnerabilities, brute-force credentials, bypass access controls or attempt stealth.

Port checks are TCP-connect observations, not a complete port inventory. The graph links target-level port observations to the domain; it does not claim that each port was independently verified on every resolved IP. Technology results are heuristic. Missing security headers are review prompts, not automatic vulnerability verdicts. Subdomain discovery is limited to supplied labels. TLS inspection checks standard HTTPS port 443.

## Data handling
Scan history is stored in a local SQLite database. Target-controlled values are escaped in the HTML report and before insertion into custom HTML interface elements. Streamlit's native data renderers are used for structured evidence.
