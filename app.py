from __future__ import annotations
import json
from datetime import datetime, timezone
import streamlit as st
from web_enum.core import ScanConfig, run_scan
from web_enum.storage import init_db, save_scan, recent_scans
from web_enum.reporting import build_html_report

st.set_page_config(page_title="Web Enumeration X", page_icon="🛰️", layout="wide")
init_db()
st.markdown("""
<style>
[data-testid="stAppViewContainer"]{background:radial-gradient(circle at 80% 0%,#172b4d 0,#0b1220 45%,#080d17 100%)}
[data-testid="stSidebar"]{background:#101a2b;border-right:1px solid #24344d}
.block-container{padding-top:2rem;max-width:1450px}
.hero{padding:1.5rem 1.7rem;border:1px solid #263b59;border-radius:18px;background:linear-gradient(120deg,#142a46,#0d1828);margin-bottom:1.2rem}
.hero h1{margin:0;letter-spacing:.04em;font-size:2.1rem}.hero p{color:#9fb3cc;margin:.45rem 0 0}
div[data-testid="stMetric"]{background:#111e30;border:1px solid #253953;padding:1rem;border-radius:14px}
</style>
<div class="hero"><h1>🛰️ WEB ENUMERATION X</h1><p>Web reconnaissance and security configuration assessment · authorised targets only</p></div>
""",unsafe_allow_html=True)
with st.sidebar:
    st.markdown("### CONTROL CENTER")
    page=st.radio("Workspace",["New assessment","Scan history","About & safety"],label_visibility="collapsed")
    st.divider()
    st.caption("WEB ENUMERATION X · v2.0")
    st.caption("Passive discovery + rate-limited active checks")

if page=="New assessment":
    st.subheader("Assessment configuration")
    with st.form("scan_form"):
        target=st.text_input("Target domain or URL",placeholder="example.com or https://example.com")
        c1,c2,c3=st.columns(3)
        with c1: profile=st.selectbox("Scan profile",["Quick","Standard","Comprehensive"],index=1)
        with c2: timeout=st.slider("Timeout (seconds)",1,10,4)
        with c3: workers=st.slider("Concurrency",1,16,6)
        st.markdown("**Modules**")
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
        words=st.text_area("Directory wordlist (one path per line)",value="admin\nlogin\nrobots.txt\nsitemap.xml\napi\nbackup",height=90) if paths else ""
        authorised=st.checkbox("I own this target or have explicit written permission to assess it.")
        submitted=st.form_submit_button("▶ Start assessment",type="primary",use_container_width=True)
    if submitted:
        if not target.strip(): st.error("Enter a target domain or URL.")
        elif not authorised: st.error("Confirm authorisation before running active checks.")
        elif paths and not words.strip(): st.error("Provide at least one path.")
        else:
            cfg=ScanConfig(target=target.strip(),timeout=timeout,max_workers=workers,dns=dns,subdomains=subs,ports=ports,http=http,paths=paths,technologies=tech,headers=headers,tls=tls,wordlist=[x.strip().lstrip("/") for x in words.splitlines() if x.strip()][:2000],profile=profile)
            progress=st.progress(0,text="Preparing assessment…")
            try:
                results=run_scan(cfg)
                results["profile"]=profile
                results["completed_at"]=datetime.now(timezone.utc).isoformat()
                scan_id=save_scan(results)
                progress.progress(100,text="Assessment complete")
                st.session_state["last_results"]=results
                st.session_state["last_scan_id"]=scan_id
                st.success(f"Assessment complete · ID {scan_id}")
            except Exception as exc:
                st.error(f"Assessment could not be completed: {exc}")
    results=st.session_state.get("last_results")
    if results:
        st.divider()
        st.subheader("Assessment results")
        summary=results.get("summary",{})
        x1,x2,x3,x4=st.columns(4)
        x1.metric("Resolved IPs",summary.get("resolved_ips",0))
        x2.metric("Open TCP ports",summary.get("open_ports",0))
        x3.metric("Subdomains",summary.get("subdomains",0))
        x4.metric("HTTP paths",summary.get("paths",0))
        st.caption(f"Target: {results['target']} · Duration: {results.get('duration_seconds',0)} seconds")
        tabs=st.tabs(["Overview","DNS & subdomains","Ports","Web","Security","Raw JSON"])
        with tabs[0]:
            st.json(summary)
            st.write("Resolved addresses",results.get("resolved_ips",[]))
            if results.get("errors"): st.warning("\n".join(results["errors"]))
        with tabs[1]:
            st.json(results.get("dns",{}))
            st.dataframe(results.get("subdomains",[]),use_container_width=True)
        with tabs[2]: st.dataframe(results.get("ports",[]),use_container_width=True)
        with tabs[3]:
            st.json({k:v for k,v in results.get("http",{}).items() if k!="body_sample"})
            st.dataframe(results.get("paths",[]),use_container_width=True)
            st.json(results.get("technologies",[]))
        with tabs[4]:
            st.json(results.get("security_headers",{}))
            st.json(results.get("tls",{}))
        with tabs[5]: st.json(results)
        st.download_button("⬇ Download HTML report",build_html_report(results),file_name=f"web-enum-{st.session_state.get('last_scan_id','report')}.html",mime="text/html")
        st.download_button("⬇ Download JSON",json.dumps(results,indent=2),file_name="web-enum-results.json",mime="application/json")
elif page=="Scan history":
    st.subheader("Assessment history")
    rows=recent_scans()
    st.dataframe(rows,use_container_width=True,hide_index=True) if rows else st.info("No assessments saved yet.")
else:
    st.subheader("About Web Enumeration X")
    st.write("A modular Python web reconnaissance dashboard for authorised security assessments.")
    st.markdown("""
**Included checks:** DNS A/AAAA/MX/NS/TXT, wordlist-based subdomains, common TCP ports, HTTP inspection, technology indicators, security headers, TLS certificate checks, optional directory discovery, local history and HTML/JSON reports.

**Safety:** Use only assets you own or have explicit written permission to assess. Stay within the approved scope. The tool does not exploit vulnerabilities, bypass authentication, brute-force credentials or attempt stealth. Active checks use bounded timeouts and concurrency.
""")
