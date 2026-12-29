<!--
  WEB ENUMERATION X
  Local-first reconnaissance console for authorised security assessments.
-->

<div align="center">

# WEB ENUMERATION X

### [ RECONNAISSANCE CONSOLE / 03 ]

**MAP THE SURFACE. READ THE SIGNAL.**

A cyberpunk-inspired, local-first web reconnaissance workspace built with Python and Streamlit.

![Python](https://img.shields.io/badge/Python-3.10%2B-39ff88?style=for-the-badge&logo=python&logoColor=05080d)
![Streamlit](https://img.shields.io/badge/Streamlit-Console-22d3ee?style=for-the-badge&logo=streamlit&logoColor=05080d)
![Security](https://img.shields.io/badge/Use-Authorised%20Testing-ffbf47?style=for-the-badge)
![License](https://img.shields.io/badge/Status-Educational%20Project-a879ff?style=for-the-badge)

</div>

---

## > SYSTEM OVERVIEW

Web Enumeration X is a Python-based reconnaissance tool for learning, mapping and reviewing the externally observable surface of web systems. It brings common discovery tasks into one desktop-local dashboard, with structured results, a scan history and exportable evidence.

```text
┌──────────────────────────────────────────────────────────────────┐
│  WEB ENUMERATION X                                    LOCAL MODE  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│   [ TARGET ] ──> [ DNS ] ──> [ SUBDOMAINS ]                       │
│        │                                                         │
│        ├────────> [ TCP SERVICES ]                                │
│        │                                                         │
│        └────────> [ HTTP / TLS ] ──> [ SECURITY OBSERVATIONS ]    │
│                                      │                           │
│                                      v                           │
│                             [ REPORT / HISTORY ]                  │
│                                                                  │
│  STATUS: EVIDENCE-LED  |  LOCAL-FIRST  |  SCOPE-AWARE             │
└──────────────────────────────────────────────────────────────────┘
```

> **Authorisation required:** Run active checks only against systems you own or have explicit permission to assess. This project is intended for education and authorised security work.

## > CAPABILITIES

| Module | What it does |
|---|---|
| **DNS intelligence** | Looks up A, AAAA, MX, NS and TXT records. |
| **Subdomain discovery** | Tests supplied subdomain labels using DNS resolution. |
| **TCP port checks** | Performs bounded TCP-connect checks against a curated common-port list. |
| **HTTP / HTTPS inspection** | Records response status, selected headers and content type. |
| **Technology indicators** | Uses simple response-header and HTML clues to suggest technologies. |
| **Security headers** | Reports the presence or absence of selected HTTP security headers. |
| **TLS certificate** | Inspects the certificate and expiry on standard HTTPS port 443. |
| **Directory discovery** | Optionally checks a user-supplied list of paths. |
| **Evidence and history** | Saves scan summaries locally and exports HTML / JSON reports. |

## > INTERFACE

- Dark operations-console theme with neon green and cyan accents.
- Radar-inspired command-centre home and local assessment totals.
- Module-card configuration and a visible scan plan.
- Timestamped events and stage progress based on actual scanner callbacks.
- Network relationship graph, service observations and security posture views.
- Local SQLite scan history.

All displayed scan values are derived from scanner output or saved local history. Decorative radar effects are visual only; they do not represent live network activity.

## > QUICK START // WINDOWS

**Requirements:** Python 3.10 or newer and Git.

```powershell
git clone --branch feature/web-dashboard-upgrade --single-branch https://github.com/jungtilan14/WEB-ENUMERATION.git WEB-ENUMERATION-X
cd WEB-ENUMERATION-X

python -m venv .venv
..venvScriptsActivate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
```

Open the local address printed by Streamlit, normally:

http://localhost:8501

### Update an existing clone

```powershell
git pull origin feature/web-dashboard-upgrade
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Your local scan history is stored in web_enum_history.sqlite3. Keep this file when updating if you want to preserve saved assessments. It is local application data and should not be committed to a public repository.

## > QUICK START // LINUX / MACOS

```bash
git clone --branch feature/web-dashboard-upgrade --single-branch https://github.com/jungtilan14/WEB-ENUMERATION.git WEB-ENUMERATION-X
cd WEB-ENUMERATION-X

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
```

## > PROJECT STRUCTURE

```text
WEB-ENUMERATION/
├── app.py
├── theme.py
├── requirements.txt
├── web_enum/
│   ├── core.py
│   ├── storage.py
│   ├── reporting.py
│   └── modules/
│       ├── dns_enum.py
│       ├── port_scan.py
│       ├── web_checks.py
│       └── tls_check.py
├── ui/
│   ├── boot.py
│   ├── cards.py
│   ├── findings.py
│   ├── history.py
│   ├── radar.py
│   ├── results.py
│   ├── terminal.py
│   └── topology.py
├── tests/
└── .github/
    └── workflows/
```

## > TESTS

Run the automated test suite from the project root:

```powershell
python -m pytest -q
```

The tests cover core target validation, reporting escaping, topology labels and history presentation. Passing automated tests does not replace manual testing against a controlled environment.

## > SCOPE / SAFETY / LIMITATIONS

- Use only on assets you own or have explicit written permission to assess.
- Confirm the permitted domains, IP ranges, timing and allowed modules before scanning.
- The tool does not exploit vulnerabilities, brute-force credentials, bypass authentication or attempt stealth.
- TCP results are connect observations, not a complete port inventory or proof of vulnerability.
- The topology distinguishes target-level port observations from per-host DNS relationships; it does not claim that each port was independently tested on every resolved IP.
- Technology identification is heuristic and may be incomplete or incorrect.
- Missing security headers are review prompts, not automatic vulnerability findings.
- Subdomain discovery is limited to the labels supplied by the operator.
- TLS inspection currently checks standard HTTPS port 443.
- Directory discovery only tests the supplied path list and reports selected response statuses.
- Scan history is stored locally; protect the machine and exported reports accordingly.

## > DATA HANDLING

Scan results are stored in a local SQLite database. HTML report fields and custom HTML elements escape target-controlled text before rendering. JSON evidence preserves structured scan output. Do not publish reports containing information you are not authorised to disclose.

## > CONTRIBUTING

Issues, suggestions and pull requests are welcome. Please include:
1. A clear description of the change.
2. Reproduction steps for bug reports.
3. Test results where relevant.
4. Confirmation that new active checks remain bounded and intended for authorised use.

---

<div align="center">

**WEB ENUMERATION X**  
LOCAL-FIRST / EVIDENCE-LED / AUTHORISED TESTING ONLY

*Built as a cybersecurity learning and portfolio project.*

</div>
