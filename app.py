from __future__ import annotations
import json
import streamlit as st
from theme import inject_theme
from ui.radar import render_radar
from ui.cards import module_card
from ui.terminal import render_event_terminal
from ui.results import render_results
from web_enum.core import ScanConfig,run_scan
from web_enum.storage import init_db,save_scan,recent_scans,history_totals
from web_enum.reporting import build_html_report

st.set_page_config(page_title="WEB ENUMERATION X | Recon Console",page_icon="[X]",layout="wide",initial_sidebar_state="expanded")
init_db()
inject_theme(st)

if "boot_complete" not in st.session_state: st.session_state.boot_complete=False
if "last_results" not in st.session_state: st.session_state.last_results=None
if not st.session_state.boot_complete:
    st.markdown('<div class="boot"><div style="font:600 16px Orbitron;color:#39ff88">WEB ENUMERATION X</div><div>LOCAL RECONNAISSANCE WORKSPACE</div><div>Interface assets loaded. Scanner modules available.</div><div style="color:#8296a5">No network assessment has been started.</div></div>',unsafe_allow_html=True)
    if st.button("ENTER CONSOLE / SKIP INTRO",type="primary"):
        st.session_state.boot_complete=True
        st.rerun()
    st.stop()

with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-icon">X</div><div><div class="brand-name">WEB ENUMERATION X</div><div class="brand-sub">RECONNAISSANCE CONSOLE / 03</div></div></div>',unsafe_allow_html=True)
    st.markdown('<div class="kicker">[ NAVIGATION ]</div>',unsafe_allow_html=True)
    page=st.radio("Workspace",["Command center","New assessment","Scan history","About & safety"],label_visibility="collapsed")
    st.markdown('<div class="panel"><div class="small-label">LOCAL ENGINE</div><div style="color:#39ff88;font-size:11px;margin-top:7px">● READY</div><div class="small-label" style="margin-top:6px">AUTHORISED SCOPE ONLY</div></div>',unsafe_allow_html=True)
    st.caption("LOCAL-FIRST / NO CLOUD SCAN STORAGE")

if page=="Command center":
    left,right=st.columns([1.7,1],gap="large")
    with left:
        st.markdown('<div class="hero"><div class="hero-tag">[ SECURITY OPERATIONS / RECON INTELLIGENCE ]</div><h1><span>MAP THE SURFACE.</span><span>READ THE SIGNAL.</span></h1><div class="hero-copy">A local reconnaissance console for understanding domains, exposed services and web security posture. Evidence-led. Scope-aware. Built for authorised testing.</div><div class="hud">ENGINE READY / SELECT NEW ASSESSMENT TO BEGIN</div></div>',unsafe_allow_html=True)
    with right: render_radar()
    totals=history_totals()
    st.markdown('<div class="kicker">[ 01 ] / LOCAL ACTIVITY TOTALS</div>',unsafe_allow_html=True)
    cols=st.columns(4)
    cols[0].metric("SAVED ASSESSMENTS",totals["scans"])
    cols[1].metric("UNIQUE TARGETS",totals["targets"])
    cols[2].metric("OPEN PORT OBSERVATIONS",totals["open_ports"])
    cols[3].metric("RESOLVED IP OBSERVATIONS",totals["resolved_ips"])
    st.markdown('<div class="kicker">[ 02 ] / MODULE STATUS</div>',unsafe_allow_html=True)
    mods=st.columns(4)
    for col,name in zip(mods,["DNS RECORDS","SUBDOMAIN ENUM","TCP CONNECT","HTTP / TLS"]):
        col.markdown(f'<div class="metric-card"><div class="metric-label">{name}</div><div class="metric-value" style="font-size:14px">READY</div><div class="metric-note">Module available locally</div></div>',unsafe_allow_html=True)
    st.markdown('<div class="kicker" style="margin-top:22px">[ 03 ] / RECENT ASSESSMENTS</div>',unsafe_allow_html=True)
    history=recent_scans(8)
    if history: st.dataframe(history,use_container_width=True,hide_index=True)
    else: st.info("No saved assessments yet. Start an authorised assessment to populate local activity history.")
    st.caption("Totals are calculated from the most recent 500 locally saved assessments; the table shows the latest 8.")

elif page=="New assessment":
    st.markdown('<div class="kicker">[ 01 ] / MISSION CONFIGURATION</div><div class="section-title">Configure assessment</div>',unsafe_allow_html=True)
    target=st.text_input("TARGET DOMAIN / URL",placeholder="example.com or https://example.com",key="target_input")
    a,b,c=st.columns(3)
    with a: profile=st.selectbox("ASSESSMENT PROFILE",["Quick","Standard","Comprehensive"],index=1)
    with b: timeout=st.slider("REQUEST TIMEOUT / SEC",1,10,4)
    with c: workers=st.slider("PARALLEL WORKERS",1,12,5)
    st.markdown('<div class="kicker">[ 02 ] / INTELLIGENCE MODULES</div>',unsafe_allow_html=True)
    x,y,z=st.columns(3)
    with x:
        dns=module_card("DNS RECORDS","A, AAAA, MX, NS and TXT records","mod_dns",True,"[D]")
        subs=module_card("SUBDOMAIN DISCOVERY","Resolve supplied DNS labels","mod_subs",profile!="Quick","[S]")
        ports=module_card("TCP PORT CHECKS","Curated common TCP ports","mod_ports",True,"[P]")
    with y:
        http=module_card("HTTP INSPECTION","Response status and headers","mod_http",True,"[H]")
        tech=module_card("TECH FINGERPRINT","Heuristic stack indicators","mod_tech",True,"[T]")
        paths=module_card("DIRECTORY DISCOVERY","Check a supplied path list","mod_paths",False,"[R]")
    with z:
        headers=module_card("SECURITY HEADERS","Presence of selected headers","mod_headers",True,"[X]")
        tls=module_card("TLS CERTIFICATE","Certificate and expiry details","mod_tls",True,"[L]")
        st.markdown('<div class="module-card"><div class="module-title">[i] SCOPE GUARD</div><div class="module-desc">Active checks require explicit authorisation confirmation.</div><div class="small-label status-ok">ENFORCED</div></div>',unsafe_allow_html=True)
    plan=[name for enabled,name in [(dns,"DNS records"),(subs,"Subdomain discovery"),(ports,"TCP port checks"),(http,"HTTP inspection"),(tech,"Technology fingerprinting"),(paths,"Directory discovery"),(headers,"Security headers"),(tls,"TLS certificate")] if enabled]
    pleft,pright=st.columns([1.4,1])
    with pleft:
        if subs: subwords=st.text_area("SUBDOMAIN LABELS / ONE PER LINE",value="www\nmail\napi\ndev\nstaging\ntest\nblog\nshop\nportal\ncdn\napp",height=100)
        else: subwords=""
        if paths: words=st.text_area("DIRECTORY WORDLIST / ONE PATH PER LINE",value="robots.txt\nsitemap.xml\nadmin\nlogin\napi\nbackup",height=100)
        else: words=""
    with pright:
        st.markdown('<div class="panel"><div class="kicker">[ LIVE ] / SCAN PLAN</div><div style="font:600 12px Orbitron;color:#39ff88">MODULES SELECTED</div>',unsafe_allow_html=True)
        st.write(f"{len(plan)} of 8 modules enabled")
        for item in plan: st.markdown(f"<div style='font-size:10px;color:#c7d8d2;padding:4px 0'>+ {item}</div>",unsafe_allow_html=True)
        st.markdown('</div>',unsafe_allow_html=True)
    authorised=st.checkbox("I own this target or have explicit written permission to assess it.")
    run=st.button("START AUTHORISED ASSESSMENT",type="primary",use_container_width=True,disabled=not bool(plan))
    if run:
        if not target.strip(): st.error("Enter a target domain or URL.")
        elif not authorised: st.error("Confirm authorisation before running active checks.")
        elif subs and not subwords.strip(): st.error("Provide at least one subdomain label.")
        elif paths and not words.strip(): st.error("Provide at least one directory path.")
        else:
            config=ScanConfig(target=target.strip(),timeout=timeout,max_workers=workers,dns=dns,subdomains=subs,ports=ports,http=http,paths=paths,technologies=tech,headers=headers,tls=tls,wordlist=[v.strip().lstrip("/") for v in words.splitlines() if v.strip()][:2000],subdomain_wordlist=[v.strip() for v in subwords.splitlines() if v.strip()][:500],profile=profile)
            events=[]
            terminal=st.empty()
            stagebar=st.empty()
            activebar=st.empty()
            counters=st.empty()
            selected_stages=len(plan)
            completed=set()
            def on_event(event):
                events.append(event)
                et=event.get("type")
                stage=event.get("stage")
                if et in ("stage_complete","stage_skipped","stage_error") and stage:
                    completed.add(stage)
                    activebar.empty()
                elif et=="stage_start":
                    activebar.progress(0.0,text=f"ACTIVE MODULE: {event.get('message','')}")
                elif et in ("port_progress","subdomain_progress") and event.get("total"):
                    fraction=min(event.get("done",0)/max(1,event.get("total",1)),1.0)
                    activebar.progress(fraction,text=f"ACTIVE MODULE: {event.get('done',0)} / {event.get('total',0)} checks completed")
                terminal.markdown(render_event_terminal(events),unsafe_allow_html=True)
                stagebar.progress(min(len(completed)/max(1,selected_stages),1.0),text=f"Completed modules: {len(completed)} / {selected_stages}")
                latest=event.get("message","")
                open_count=sum(1 for item in events if item.get("type")=="port_progress" and item.get("open"))
                counters.caption(f"LIVE EVENT: {latest} | OPEN PORTS OBSERVED: {open_count}")
            st.markdown('<div class="kicker">[ 03 ] / LIVE SCAN TELEMETRY</div>',unsafe_allow_html=True)
            with st.spinner("Assessment running. Progress below reflects completed work and actual scan events."):
                results=run_scan(config,event_callback=on_event)
            results["profile"]=profile
            scan_id=save_scan(results)
            st.session_state.last_results=results
            st.session_state.last_scan_id=scan_id
            st.session_state.last_events=events
            st.success(f"Assessment complete. Local report ID: {scan_id}")
            render_results(results)
            st.download_button("DOWNLOAD HTML REPORT",build_html_report(results),file_name=f"web-enum-{scan_id}.html",mime="text/html")
            st.download_button("DOWNLOAD JSON EVIDENCE",json.dumps(results,indent=2),file_name=f"web-enum-{scan_id}.json",mime="application/json")
    if st.session_state.last_results and not run:
        st.divider()
        st.markdown('<div class="kicker">[ LAST COMPLETED ] / SAVED IN THIS SESSION</div>',unsafe_allow_html=True)
        render_results(st.session_state.last_results)
        rid=st.session_state.get("last_scan_id","latest")
        d1,d2=st.columns(2)
        d1.download_button("DOWNLOAD HTML REPORT",build_html_report(st.session_state.last_results),file_name=f"web-enum-{rid}.html",mime="text/html")
        d2.download_button("DOWNLOAD JSON EVIDENCE",json.dumps(st.session_state.last_results,indent=2),file_name=f"web-enum-{rid}.json",mime="application/json")

elif page=="Scan history":
    st.markdown('<div class="kicker">[ 05 ] / LOCAL ARCHIVE</div><div class="section-title">Assessment history</div>',unsafe_allow_html=True)
    totals=history_totals()
    a,b,c,d=st.columns(4)
    a.metric("SCANS",totals["scans"]); b.metric("TARGETS",totals["targets"]); c.metric("OPEN PORT OBSERVATIONS",totals["open_ports"]); d.metric("RESOLVED IP OBSERVATIONS",totals["resolved_ips"])
    rows=recent_scans(100)
    if rows:
        from ui.history import _format_history
        st.dataframe(_format_history(rows),use_container_width=True,hide_index=True)
    else: st.info("No local assessment history is available yet.")
else:
    st.markdown('<div class="kicker">[ REFERENCE ] / PLATFORM & SAFETY</div><div class="section-title">About Web Enumeration X</div>',unsafe_allow_html=True)
    st.write("A local-first Python reconnaissance console for authorised security assessments.")
    st.markdown("""**Included modules:** DNS A/AAAA/MX/NS/TXT, supplied-label subdomain discovery, curated TCP connect checks, HTTP response inspection, heuristic technology indicators, security-header presence, TLS certificate inspection, optional supplied-wordlist directory discovery, SQLite history and HTML/JSON reporting.

**Responsible use:** Assess only assets you own or have explicit written permission to test. Follow the agreed scope. The application does not exploit vulnerabilities, brute-force credentials, bypass authentication or attempt stealth.

**Interpretation:** Open ports are observations, not proof of vulnerabilities. Technology fingerprints are heuristic. Missing headers are review prompts, not automatic findings of a vulnerability. Subdomain results are limited to the supplied labels.""")
st.markdown('<div class="hud">WEB ENUMERATION X / LOCAL-FIRST / EVIDENCE-LED / AUTHORISED TESTING ONLY</div>',unsafe_allow_html=True)
