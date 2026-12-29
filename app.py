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
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@500;600;700&display=swap');
:root{--bg:#070b16;--panel:#0c1425;--panel2:#111e34;--line:#233b5b;--muted:#8da5c3;--text:#eaf6ff;--cyan:#52f4e5;--blue:#438dff;--violet:#a879ff;--green:#64f5ae;--red:#ff557c}
html,body,[class*="css"]{font-family:'Rajdhani',sans-serif}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 76% 0%,rgba(26,87,171,.22),transparent 34%),radial-gradient(ellipse at 12% 32%,rgba(26,211,207,.09),transparent 30%),linear-gradient(135deg,#070b16,#090f1e 55%,#080c19);color:var(--text)}
[data-testid="stAppViewContainer"] .main{background-image:linear-gradient(rgba(82,244,229,.025) 1px,transparent 1px),linear-gradient(90deg,rgba(82,244,229,.025) 1px,transparent 1px);background-size:42px 42px}
[data-testid="stHeader"]{background:rgba(7,11,22,.82)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0b1527,#080e1c);border-right:1px solid #203754}
[data-testid="stSidebar"]>div{padding-top:1.2rem}
.block-container{max-width:1500px;padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{letter-spacing:.01em;color:var(--text);font-family:'Rajdhani',sans-serif}
p,label,.stMarkdown{color:var(--text)}
.brandmark{display:flex;align-items:center;gap:12px;padding:8px 6px 24px}
.brandicon{width:44px;height:44px;border-radius:12px;background:linear-gradient(145deg,#102c4c,#102a39);border:1px solid #3adfd5;display:grid;place-items:center;color:#73fff1;font-size:25px;box-shadow:0 0 12px rgba(82,244,229,.38),inset 0 0 16px rgba(82,244,229,.12);animation:iconPulse 3s ease-in-out infinite}
.brandname{font-family:'Orbitron',sans-serif;font-weight:700;letter-spacing:.08em;font-size:12px;color:#f1fbff}.brandtag{font:9px 'DM Mono';letter-spacing:.16em;color:#72a8d1;margin-top:5px}
.eyebrow,.section-kicker{font:10px 'DM Mono';letter-spacing:.2em;text-transform:uppercase;color:var(--cyan);margin:0 0 8px}
.section-title{font-size:23px;font-weight:700;margin:0 0 16px}
.cyber-hero{position:relative;overflow:hidden;padding:32px 36px;border:1px solid #24516b;border-radius:18px;background:linear-gradient(112deg,rgba(10,28,51,.98),rgba(9,20,39,.97) 58%,rgba(12,37,53,.95));box-shadow:0 0 0 1px rgba(82,244,229,.06),0 18px 55px rgba(0,0,0,.28),0 0 36px rgba(38,166,255,.08);margin-bottom:24px}
.cyber-hero:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 50%,rgba(82,244,229,.035) 51%,transparent 53%);background-size:100% 8px;opacity:.4;pointer-events:none}
.cyber-hero:after{content:"";position:absolute;right:8%;top:-160px;width:340px;height:340px;border:1px solid rgba(82,244,229,.28);border-radius:50%;box-shadow:0 0 0 18px rgba(82,244,229,.035),0 0 0 42px rgba(67,141,255,.035),inset 0 0 55px rgba(82,244,229,.08);animation:orbitGlow 7s ease-in-out infinite}
.cyber-hero h1{position:relative;z-index:1;font:700 clamp(28px,3.2vw,44px) 'Orbitron',sans-serif;line-height:1.25;margin:8px 0 12px;color:#f1fbff;text-shadow:0 0 22px rgba(82,244,229,.22)}
.cyber-hero p{position:relative;z-index:1;font-size:16px;color:#a9c4df;margin:0;max-width:700px}
.hero-meta{position:relative;z-index:1;display:flex;gap:9px;flex-wrap:wrap;margin-top:22px}
.pill{font:9px 'DM Mono';letter-spacing:.1em;border:1px solid #28536e;color:#9cefe9;padding:7px 11px;border-radius:4px;background:rgba(6,20,36,.72);box-shadow:inset 0 0 12px rgba(82,244,229,.04)}
.hud-status{position:relative;z-index:1;margin-top:20px;color:#64f5ae;font:10px 'DM Mono';letter-spacing:.13em}
.hud-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#64f5ae;box-shadow:0 0 12px #64f5ae;margin-right:8px;animation:blink 1.5s infinite}
div[data-testid="stMetric"]{background:linear-gradient(145deg,rgba(16,34,58,.96),rgba(9,19,35,.96));border:1px solid #294765;padding:16px 18px;border-radius:12px;box-shadow:inset 0 0 20px rgba(67,141,255,.035),0 8px 22px rgba(0,0,0,.16)}
div[data-testid="stMetricLabel"]{color:#9bb9d5!important;font:11px 'DM Mono'}
div[data-testid="stMetricValue"]{color:#eafaff!important;font:700 28px 'Orbitron',sans-serif}
.stButton>button,.stDownloadButton>button{border-radius:6px;border:1px solid #2c6a83;background:linear-gradient(110deg,#0b394c,#123b69);color:#eaffff;font:600 13px 'DM Mono';letter-spacing:.04em;min-height:43px;transition:all .2s ease}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--cyan);box-shadow:0 0 18px rgba(82,244,229,.24);color:white;transform:translateY(-1px)}
button[kind="primary"]{background:linear-gradient(100deg,#087f87,#1554a0)!important;border:1px solid #51e9dc!important;box-shadow:0 0 18px rgba(40,219,218,.16)}
input,textarea,[data-baseweb="select"]>div{background:#0a1527!important;border-color:#294765!important;border-radius:6px!important;color:#eaf6ff!important}
[data-testid="stForm"]{background:linear-gradient(145deg,rgba(13,27,47,.97),rgba(8,17,32,.97));border:1px solid #29415e;border-radius:14px;padding:22px;box-shadow:0 12px 35px rgba(0,0,0,.16)}
[data-testid="stTabs"] button{font:600 13px 'DM Mono';color:#8fa9c6}
[data-testid="stTabs"] button[aria-selected="true"]{color:var(--cyan)!important}
[data-testid="stDataFrame"],[data-testid="stJson"]{border:1px solid #29415e;border-radius:9px;overflow:hidden}
hr{border-color:#243b59!important}
div[data-testid="stAlert"]{border-radius:8px}
.sidebar-status{padding:13px;border:1px solid #27445f;border-radius:9px;background:linear-gradient(120deg,#0d1b2e,#0b1627);margin-top:20px;box-shadow:inset 0 0 18px rgba(82,244,229,.035)}
.sidebar-status span{font:9px 'DM Mono';color:#8fa9c5;letter-spacing:.15em}
.sidebar-status b{display:block;color:#64f5ae;font:10px 'DM Mono';margin-top:7px}
.footer{color:#627f9e;font:9px 'DM Mono';letter-spacing:.12em;padding-top:20px}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes iconPulse{0%,100%{box-shadow:0 0 12px rgba(82,244,229,.28),inset 0 0 16px rgba(82,244,229,.1)}50%{box-shadow:0 0 22px rgba(82,244,229,.48),inset 0 0 20px rgba(82,244,229,.18)}}
@keyframes orbitGlow{0%,100%{transform:scale(1);opacity:.8}50%{transform:scale(1.045);opacity:1}}
@media(max-width:800px){.cyber-hero{padding:24px 20px}.cyber-hero:after{right:-180px;opacity:.35}.cyber-hero h1{font-size:27px}}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="brandmark"><div class="brandicon">◈</div><div><div class="brandname">WEB ENUMERATION X</div><div class="brandtag">RECONNAISSANCE SUITE · 2.1</div></div></div>',unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">WORKSPACE</div>',unsafe_allow_html=True)
    page=st.radio("Navigation",["New assessment","Scan history","About & safety"],label_visibility="collapsed",format_func=lambda x:{"New assessment":"⌁   New assessment","Scan history":"◷   Scan history","About & safety":"◇   About & safety"}[x])
    st.markdown('<div class="sidebar-status"><span>SYSTEM STATUS</span><b>● READY FOR ASSESSMENT</b></div>',unsafe_allow_html=True)
    st.markdown('<div class="footer">LOCAL-FIRST · AUTHORISED TESTING ONLY</div>',unsafe_allow_html=True)

st.markdown("""
<div class="cyber-hero">
 <div class="eyebrow">[ WEB RECONNAISSANCE / SECURITY POSTURE ]</div>
 <h1>MAP THE SURFACE.<br>OWN THE INTELLIGENCE.</h1>
 <p>A reconnaissance command centre for discovering domains, services and web security posture — with evidence you can inspect, compare and export.</p>
 <div class="hero-meta"><span class="pill">01 / DNS INTELLIGENCE</span><span class="pill">02 / TCP DISCOVERY</span><span class="pill">03 / WEB FINGERPRINTING</span><span class="pill">04 / TLS ANALYSIS</span></div>
 <div class="hud-status"><span class="hud-dot"></span>SYSTEM ONLINE &nbsp; / &nbsp; LOCAL ASSESSMENT MODE &nbsp; / &nbsp; AUTHORISED TARGETS ONLY</div>
</div>
""",unsafe_allow_html=True)

if page=="New assessment":
    st.markdown('<div class="section-kicker">[ 01 ] / MISSION CONFIGURATION</div><div class="section-title">Assessment workspace</div>',unsafe_allow_html=True)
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
        st.markdown('<div class="section-kicker">[ 02 ] / INTELLIGENCE OUTPUT</div><div class="section-title">Assessment overview</div>',unsafe_allow_html=True)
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
        with tabs[2]:
            ports_found=results.get("ports",[])
            if ports_found:
                st.markdown("**Service distribution**")
                service_counts={}
                for item in ports_found:
                    service=item.get("service","unknown")
                    service_counts[service]=service_counts.get(service,0)+1
                st.bar_chart(service_counts, color="#52F4E5")
            st.markdown("**Open TCP endpoints**")
            st.dataframe(ports_found,use_container_width=True,hide_index=True)
        with tabs[3]:
            web=results.get("http",{})
            w1,w2,w3=st.columns(3)
            w1.metric("HTTP status",web.get("status_code","—"))
            w2.metric("Server header",web.get("server_header") or "Not disclosed")
            w3.metric("Content type",web.get("content_type") or "Unknown")
            st.markdown("**Technology indicators**"); st.dataframe(results.get("technologies",[]),use_container_width=True,hide_index=True)
            st.markdown("**Discovered paths**"); st.dataframe(results.get("paths",[]),use_container_width=True,hide_index=True)
        with tabs[4]:
            security=results.get("security_headers",{})
            present=len(security.get("present",{})); missing=len(security.get("missing",[]))
            h1,h2=st.columns(2)
            h1.metric("Headers present",present)
            h2.metric("Headers not observed",missing)
            l,r=st.columns(2)
            with l: st.markdown("**HTTP security headers**"); st.json(security)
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
