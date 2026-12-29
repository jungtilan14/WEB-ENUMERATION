from __future__ import annotations
import json
from datetime import datetime, timezone
import streamlit as st
from web_enum.core import ScanConfig, run_scan
from web_enum.storage import init_db, save_scan, recent_scans
from web_enum.reporting import build_html_report

st.set_page_config(page_title="WEB ENUMERATION X", page_icon="◈", layout="wide", initial_sidebar_state="expanded")
init_db()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#080d18;--panel:#101a2b;--panel2:#142239;--line:#243650;--muted:#91a4bd;--text:#eaf1fb;--cyan:#50e3d2;--blue:#6b9cff;--green:#70e1a1}
html,body,[class*="css"]{font-family:'Manrope',sans-serif}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 76% -10%,rgba(39,91,150,.26),transparent 38%),radial-gradient(ellipse at 5% 25%,rgba(29,103,117,.13),transparent 32%),var(--bg);color:var(--text)}
[data-testid="stHeader"]{background:rgba(8,13,24,.75)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0e192a,#0a1220);border-right:1px solid var(--line)}
[data-testid="stSidebar"]>div{padding-top:1.4rem}
.block-container{max-width:1500px;padding-top:2rem;padding-bottom:3rem}
h1,h2,h3{letter-spacing:-.035em;color:var(--text)}
p, label, .stMarkdown{color:var(--text)}
small,.muted{color:var(--muted)}
.brandmark{display:flex;align-items:center;gap:12px;padding:8px 6px 24px}
.brandicon{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#1c5365,#1b3b66);border:1px solid #39778b;display:grid;place-items:center;color:#72f3e3;font-size:23px;box-shadow:0 0 28px rgba(80,227,210,.14)}
.brandname{font-weight:800;letter-spacing:.08em;font-size:14px;color:#f0f6ff}.brandtag{font-family:'DM Mono';font-size:9px;letter-spacing:.18em;color:#78a2c6;margin-top:3px}
.eyebrow{font-family:'DM Mono';font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--cyan);margin-bottom:8px}
.hero{position:relative;overflow:hidden;padding:30px 34px;border:1px solid #29445f;border-radius:22px;background:linear-gradient(112deg,rgba(19,43,68,.97),rgba(13,25,43,.96) 60%,rgba(17,49,62,.88));box-shadow:0 18px 55px rgba(0,0,0,.22);margin-bottom:24px}
.hero:after{content:"";position:absolute;width:280px;height:280px;border:1px solid rgba(80,227,210,.16);border-radius:50%;right:5%;top:-150px;box-shadow:0 0 0 26px rgba(80,227,210,.025),0 0 0 54px rgba(80,227,210,.02)}
.hero h1{font-size:clamp(28px,3vw,42px);font-weight:800;margin:0;color:#f4f8ff}.hero p{font-size:14px;color:#a9bdd4;margin:10px 0 0;max-width:660px}
.hero-meta{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}.pill{font:10px 'DM Mono';letter-spacing:.08em;border:1px solid #35516d;color:#b9d4e8;padding:7px 10px;border-radius:99px;background:rgba(8,18,32,.35)}
.section-kicker{font:10px 'DM Mono';letter-spacing:.18em;color:#79a2c4;text-transform:uppercase;margin:0 0 7px}
.section-title{font-size:21px;font-weight:800;margin:0 0 16px}
div[data-testid="stMetric"]{background:linear-gradient(145deg,#14243a,#101a2b);border:1px solid #293f5b;padding:17px 18px;border-radius:16px;box-shadow:0 8px 22px rgba(0,0,0,.12)}
div[data-testid="stMetricLabel"]{color:#9db3cd!important;font-size:12px}
div[data-testid="stMetricValue"]{color:#eaf7ff!important;font-weight:800}
div[data-testid="stMetricDelta"]{font-family:'DM Mono'}
.stButton>button,.stDownloadButton>button{border-radius:11px;border:1px solid #31516b;background:linear-gradient(120deg,#164c5b,#1b4770);color:#efffff;font-weight:700;min-height:43px;transition:all .18s ease}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--cyan);box-shadow:0 0 20px rgba(80,227,210,.13);color:white;transform:translateY(-1px)}
button[kind="primary"]{background:linear-gradient(120deg,#087f83,#2367a5)!important;border:1px solid #3eafb0!important}
input,textarea,[data-baseweb="select"]>div{background:#0e1929!important;border-color:#2a405b!important;border-radius:10px!important;color:#eaf1fb!important}
[data-testid="stForm"]{background:linear-gradient(145deg,rgba(18,32,51,.9),rgba(12,23,39,.92));border:1px solid var(--line);border-radius:18px;padding:22px}
[data-testid="stTabs"] button{font-weight:700;color:#91a4bd}
[data-testid="stTabs"] button[aria-selected="true"]{color:var(--cyan)!important}
[data-testid="stDataFrame"],[data-testid="stJson"]{border:1px solid var(--line);border-radius:13px;overflow:hidden}
hr{border-color:#243650!important}
div[data-testid="stAlert"]{border-radius:12px}
.sidebar-status{padding:12px;border:1px solid #253b55;border-radius:12px;background:#101d30;margin-top:20px}
.sidebar-status span{font:10px 'DM Mono';color:#8fa9c5;letter-spacing:.12em}
.sidebar-status b{display:block;color:#75e4b0;font-size:12px;margin-top:5px}
.footer{color:#6f849d;font:10px 'DM Mono';letter-spacing:.1em;padding-top:20px}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="brandmark"><div class="brandicon">◈</div><div><div class="brandname">WEB ENUMERATION X</div><div class="brandtag">RECONNAISSANCE SUITE · 2.1</div></div></div>',unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">WORKSPACE</div>',unsafe_allow_html=True)
    page=st.radio("Navigation",["New assessment","Scan history","About & safety"],label_visibility="collapsed",format_func=lambda x:{"New assessment":"⌁   New assessment","Scan history":"◷   Scan history","About & safety":"◇   About & safety"}[x])
    st.markdown('<div class="sidebar-status"><span>SYSTEM STATUS</span><b>● READY FOR ASSESSMENT</b></div>',unsafe_allow_html=True)
    st.markdown('<div class="footer">LOCAL-FIRST · AUTHORISED TESTING ONLY</div>',unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div class="eyebrow">WEB RECONNAISSANCE / SECURITY POSTURE</div>
 <h1>See your attack surface.<br>Understand your exposure.</h1>
 <p>A focused reconnaissance workspace for mapping domains, services and web security configurations — with clear findings and exportable evidence.</p>
 <div class="hero-meta"><span class="pill">DNS INTELLIGENCE</span><span class="pill">TCP DISCOVERY</span><span class="pill">WEB FINGERPRINTING</span><span class="pill">TLS & HEADERS</span></div>
</div>
""",unsafe_allow_html=True)

if page=="New assessment":
    st.markdown('<div class="section-kicker">01 / CONFIGURE</div><div class="section-title">Assessment workspace</div>',unsafe_allow_html=True)
    with st.form("scan_form",border=False):
        st.markdown("**Target**")
        target=st.text_input("Domain or URL",placeholder="example.com  ·  https://example.com",label_visibility="collapsed")
        st.caption("Enter a domain or URL within your approved testing scope.")
        c1,c2,c3=st.columns([1.1,1,1])
        with c1: profile=st.selectbox("Assessment profile",["Quick","Standard","Comprehensive"],index=1)
        with c2: timeout=st.slider("Request timeout",1,10,4,help="Maximum seconds per network operation.")
        with c3: workers=st.slider("Parallel workers",1,12,5,help="Keep concurrency low on production systems.")
        st.divider()
        st.markdown("**Select intelligence modules**")
        a,b,c=st.columns(3)
        with a:
            dns=st.checkbox("DNS records",True)
            subs=st.checkbox("Subdomain discovery",profile!="Quick")
            ports=st.checkbox("Common TCP ports",True)
        with b:
            http=st.checkbox("HTTP / HTTPS inspection",True)
            paths=st.checkbox("Directory discovery",False)
            tech=st.checkbox("Technology fingerprinting",True)
        with c:
            headers=st.checkbox("Security headers",True)
            tls=st.checkbox("TLS certificate",True)
        if subs:
            subwords=st.text_area("Subdomain labels (one per line)",value="www\nmail\napi\ndev\nstaging\ntest\nblog\nshop\nportal\ncdn\napp",height=100)
        else: subwords=""
        if paths:
            words=st.text_area("Directory paths (one per line)",value="robots.txt\nsitemap.xml\nadmin\nlogin\napi\nbackup",height=100)
        else: words=""
        st.divider()
        authorised=st.checkbox("I own this target or have explicit written permission to assess it.")
        submitted=st.form_submit_button("▶   RUN AUTHORISED ASSESSMENT",type="primary",use_container_width=True)
    if submitted:
        if not target.strip(): st.error("Enter a target domain or URL.")
        elif not authorised: st.error("Confirm authorisation before running active checks.")
        elif paths and not words.strip(): st.error("Provide at least one directory path.")
        elif subs and not subwords.strip(): st.error("Provide at least one subdomain label.")
        else:
            cfg=ScanConfig(target=target.strip(),timeout=timeout,max_workers=workers,dns=dns,subdomains=subs,ports=ports,http=http,paths=paths,technologies=tech,headers=headers,tls=tls,wordlist=[x.strip().lstrip("/") for x in words.splitlines() if x.strip()][:2000],subdomain_wordlist=[x.strip() for x in subwords.splitlines() if x.strip()][:500],profile=profile)
            try:
                with st.status("Running authorised assessment…",expanded=True) as status:
                    st.write("Validating target and resolving host…")
                    results=run_scan(cfg)
                    st.write("Collecting selected module results…")
                    results["profile"]=profile
                    results["completed_at"]=datetime.now(timezone.utc).isoformat()
                    scan_id=save_scan(results)
                    status.update(label="Assessment complete",state="complete",expanded=False)
                st.session_state["last_results"]=results
                st.session_state["last_scan_id"]=scan_id
                st.success(f"Assessment complete · report ID {scan_id}")
            except Exception as exc: st.error(f"Assessment could not be completed: {exc}")
    results=st.session_state.get("last_results")
    if results:
        st.markdown('<div class="section-kicker">02 / FINDINGS</div><div class="section-title">Assessment overview</div>',unsafe_allow_html=True)
        summary=results.get("summary",{})
        x1,x2,x3,x4,x5=st.columns(5)
        x1.metric("Resolved IPs",summary.get("resolved_ips",0))
        x2.metric("Open ports",summary.get("open_ports",0))
        x3.metric("Subdomains",summary.get("subdomains",0))
        x4.metric("Web paths",summary.get("paths",0))
        x5.metric("Warnings",summary.get("errors",0))
        st.caption(f"TARGET  {results['target']}     ·     PROFILE  {results.get('profile','Standard')}     ·     DURATION  {results.get('duration_seconds',0)}s")
        tabs=st.tabs(["◈ Overview","DNS & subdomains","TCP services","Web intelligence","Security posture","Raw data"])
        with tabs[0]:
            l,r=st.columns([1,1])
            with l:
                st.markdown("**Resolved addresses**")
                st.dataframe([{"IP address":x} for x in results.get("resolved_ips",[])],use_container_width=True,hide_index=True)
            with r:
                st.markdown("**Assessment summary**")
                st.json(summary)
            if results.get("errors"): st.warning("\n".join(results["errors"]))
        with tabs[1]:
            st.markdown("**DNS record set**"); st.json(results.get("dns",{}))
            st.markdown("**Discovered subdomains**"); st.dataframe(results.get("subdomains",[]),use_container_width=True,hide_index=True)
        with tabs[2]: st.dataframe(results.get("ports",[]),use_container_width=True,hide_index=True)
        with tabs[3]:
            web=results.get("http",{})
            w1,w2,w3=st.columns(3)
            w1.metric("HTTP status",web.get("status_code","—"))
            w2.metric("Server header",web.get("server_header") or "Not disclosed")
            w3.metric("Content type",web.get("content_type") or "Unknown")
            st.markdown("**Technology indicators**"); st.dataframe(results.get("technologies",[]),use_container_width=True,hide_index=True)
            st.markdown("**Discovered paths**"); st.dataframe(results.get("paths",[]),use_container_width=True,hide_index=True)
        with tabs[4]:
            l,r=st.columns(2)
            with l: st.markdown("**HTTP security headers**"); st.json(results.get("security_headers",{}))
            with r: st.markdown("**TLS certificate**"); st.json(results.get("tls",{}))
        with tabs[5]: st.json(results)
        d1,d2=st.columns(2)
        with d1: st.download_button("↓  DOWNLOAD HTML REPORT",build_html_report(results),file_name=f"web-enum-{st.session_state.get('last_scan_id','report')}.html",mime="text/html",use_container_width=True)
        with d2: st.download_button("↓  DOWNLOAD JSON EVIDENCE",json.dumps(results,indent=2),file_name="web-enum-results.json",mime="application/json",use_container_width=True)
elif page=="Scan history":
    st.markdown('<div class="section-kicker">03 / RECORDS</div><div class="section-title">Assessment history</div>',unsafe_allow_html=True)
    rows=recent_scans()
    if rows: st.dataframe(rows,use_container_width=True,hide_index=True)
    else: st.info("No assessments saved yet. Your completed local scans will appear here.")
else:
    st.markdown('<div class="section-kicker">REFERENCE</div><div class="section-title">About this platform</div>',unsafe_allow_html=True)
    st.markdown("""
**WEB ENUMERATION X** is a local-first Python reconnaissance dashboard designed to organise observations from authorised security assessments.

| Module | What it observes |
|---|---|
| DNS intelligence | A, AAAA, MX, NS and TXT records |
| Subdomain discovery | DNS resolution of supplied labels |
| TCP discovery | Connect results for a curated common-port list |
| Web inspection | HTTP response, headers and content type |
| Technology indicators | Heuristic clues from response headers and HTML |
| Security posture | Presence or absence of selected HTTP headers |
| TLS inspection | Certificate identity, validity and negotiated TLS |
| Reporting | Local scan history and HTML / JSON evidence |

**Responsible use:** Run active checks only against assets you own or have explicit written permission to assess. Follow the agreed scope and rules of engagement. The tool does not exploit vulnerabilities, brute-force credentials, bypass access controls or attempt stealth.

**Interpret findings carefully:** Open ports do not prove a vulnerability. Technology fingerprints are heuristic. Missing headers are observations, not automatic vulnerability verdicts. TLS inspection currently checks standard HTTPS port 443.
""")
st.markdown('<div class="footer">WEB ENUMERATION X · BUILT FOR TRANSPARENCY, CONTROL AND RESPONSIBLE SECURITY TESTING</div>',unsafe_allow_html=True)
