<!-- WEB ENUMERATION X | Proprietary source-available project -->

<div align="center">

# WEB ENUMERATION X

### [ RECONNAISSANCE CONSOLE / 03 ]

**MAP THE SURFACE. READ THE SIGNAL.**

A cyberpunk-inspired, local-first web reconnaissance workspace built with Python and Streamlit.

![Python](https://img.shields.io/badge/Python-3.10%2B-39ff88?style=for-the-badge&logo=python&logoColor=05080d)
![Streamlit](https://img.shields.io/badge/Streamlit-Console-22d3ee?style=for-the-badge&logo=streamlit&logoColor=05080d)
![Use](https://img.shields.io/badge/Use-Authorised%20Testing-ffbf47?style=for-the-badge)
![License](https://img.shields.io/badge/License-Proprietary-red?style=for-the-badge)

</div>

---

## > SYSTEM OVERVIEW

Web Enumeration X is a Python-based reconnaissance tool for learning, mapping and reviewing the externally observable surface of web systems. It brings common discovery tasks into one local dashboard, with structured results, scan history and exportable evidence.
<img width="1916" height="805" alt="Screenshot 2026-12-29 211057" src="https://github.com/user-attachments/assets/d7972154-1139-4260-b2ce-a059bdb39bc4" />

~~~text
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
~~~

> **Authorisation required:** Run active checks only against systems you own or have explicit permission to assess.

## > CAPABILITIES

| Module | What it does |
|---|---|
| **DNS intelligence** | Looks up A, AAAA, MX, NS and TXT records. |
| **Subdomain discovery** | Tests supplied subdomain labels using DNS resolution. |
| **TCP port checks** | Performs bounded TCP-connect checks against a curated common-port list. |
| **HTTP / HTTPS inspection** | Records response status, selected headers and content type. |
| **Technology indicators** | Uses response-header and HTML clues to suggest technologies. |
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

~~~powershell
git clone --recurse-submodules https://github.com/jungtilan14/WEB-ENUMERATION.git
cd WEB-ENUMERATION

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
~~~

Open the local address printed by Streamlit, normally http://localhost:8501.

### Update an existing clone

~~~powershell
git pull origin master
python -m pip install -r requirements.txt
python -m streamlit run app.py
~~~

Your local scan history is stored in web_enum_history.sqlite3. Keep this file when updating if you want to preserve saved assessments. It is local application data and should not be committed to the public repository.

## > QUICK START // LINUX / MACOS

~~~bash
git clone --recurse-submodules https://github.com/jungtilan14/WEB-ENUMERATION.git
cd WEB-ENUMERATION

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
~~~

## > PROJECT STRUCTURE

~~~text
WEB-ENUMERATION/
├── app.py
├── theme.py
├── requirements.txt
├── web_enum/
│   ├── core.py
│   ├── storage.py
│   ├── reporting.py
│   └── modules/
├── ui/
├── tests/
├── .streamlit/
└── .github/
~~~

## > TESTS

Run the automated test suite from the project root:

~~~powershell
python -m pytest -q
~~~

Passing automated tests does not replace manual testing against a controlled environment.

## > SCOPE / SAFETY / LIMITATIONS

- Use only on assets you own or have explicit written permission to assess.
- Confirm permitted domains, IP ranges, timing and allowed modules before scanning.
- The tool does not exploit vulnerabilities, brute-force credentials, bypass authentication or attempt stealth.
- TCP results are connect observations, not a complete port inventory or proof of vulnerability.
- The topology distinguishes target-level port observations from per-host DNS relationships.
- Technology identification is heuristic and may be incomplete or incorrect.
- Missing security headers are review prompts, not automatic vulnerability findings.
- Subdomain discovery is limited to labels supplied by the operator.
- TLS inspection currently checks standard HTTPS port 443.
- Directory discovery only tests the supplied path list and reports selected response statuses.
- Scan history is stored locally; protect the machine and exported reports accordingly.

## > DATA HANDLING

Scan results are stored in a local SQLite database. HTML report fields and custom HTML elements escape target-controlled text before rendering. JSON evidence preserves structured scan output. Do not publish reports containing information you are not authorised to disclose.

## > PROPRIETARY LICENSE / PERMISSION REQUESTS

**Web Enumeration X is proprietary, source-available software.** The public repository allows visitors to inspect the source and download a copy for review and evaluation. It does not grant permission to use, copy, modify, adapt, redistribute, sublicense, commercially exploit, deploy as part of another service, or integrate the software into another system.

All rights are reserved by the copyright holder, except for rights that cannot be restricted under applicable law. No licence is granted by implication, estoppel or otherwise.

For permission to integrate, modify, redistribute or otherwise use this software beyond viewing the public source, contact the repository owner through the [GitHub profile](https://github.com/jungtilan14) and obtain written permission **before** doing so.

Third-party packages and the SecLists submodule remain subject to their own respective licences and terms. This proprietary notice does not replace or override those third-party licences.

See the repository's LICENSE file for the full notice.

---

<div align="center">

**WEB ENUMERATION X**  
LOCAL-FIRST / EVIDENCE-LED / AUTHORISED TESTING ONLY

*Built as a cybersecurity learning and portfolio project.*

</div>
