import html
import streamlit as st
from ui.topology import build_topology_dot
from ui.findings import build_findings,render_findings_html

def render_results(results):
    summary=results.get("summary",{})
    st.markdown('<div class="kicker">[ 04 ] / RECONNAISSANCE OUTPUT</div><div class="section-title">Assessment overview</div>',unsafe_allow_html=True)
    metrics=st.columns(5)
    for col,label,key in zip(metrics,["RESOLVED IPS","OPEN PORTS","SUBDOMAINS","WEB PATHS","WARNINGS"],["resolved_ips","open_ports","subdomains","paths","errors"]): col.metric(label,summary.get(key,0))
    st.caption(f"TARGET {results.get('target','')}  |  PROFILE {results.get('profile','Standard')}  |  DURATION {results.get('duration_seconds',0)}s")
    tabs=st.tabs(["NETWORK MAP","PORTS & SERVICES","WEB INTELLIGENCE","SECURITY POSTURE","RAW EVIDENCE"])
    with tabs[0]:
        st.markdown("**Observed network relationships**")
        st.caption("Solid links show DNS resolution. Dashed links show subdomain-to-address matches and target-level port checks; ports have not been independently attributed to each IP.")
        st.graphviz_chart(build_topology_dot(results),use_container_width=True,height=520)
        if not results.get("resolved_ips"): st.info("No IP addresses resolved for this target. The topology contains no downstream host nodes.")
        left,right=st.columns(2)
        with left:
            st.markdown("**Resolved addresses**")
            st.dataframe([{"IP address":x} for x in results.get("resolved_ips",[])],use_container_width=True,hide_index=True)
        with right:
            st.markdown("**Discovered subdomains**")
            subs=results.get("subdomains",[])
            if subs: st.dataframe(subs,use_container_width=True,hide_index=True)
            elif results.get("config",{}).get("subdomains") is False: st.info("Subdomain discovery was not enabled.")
            else: st.info(f"0 subdomains found from {len(results.get('config',{}).get('subdomain_wordlist') or [])} labels tested.")
    with tabs[1]:
        ports=results.get("ports",[])
        if ports:
            st.markdown("**Observed service distribution**")
            counts={}
            for item in ports: counts[item.get("service","unknown")]=counts.get(item.get("service","unknown"),0)+1
            st.bar_chart(counts,color="#39ff88")
            st.markdown("**Open TCP endpoints**")
            rows=[]
            for item in ports:
                port=html.escape(str(item.get("port","")))
                service=html.escape(str(item.get("service","unknown")))
                state=html.escape(str(item.get("state","observed")))
                rows.append(f'<tr><td>{port}</td><td><span class="service-badge">{service}</span></td><td class="status-ok">{state.upper()}</td></tr>')
            table='<table class="service-table"><thead><tr><th>PORT</th><th>SERVICE</th><th>STATE</th></tr></thead><tbody>'+"".join(rows)+'</tbody></table>'
            st.markdown(table,unsafe_allow_html=True)
        else: st.info("No open ports were returned by the selected TCP checks. This is not a complete port inventory.")
    with tabs[2]:
        web=results.get("http",{}); a,b,c=st.columns(3)
        a.metric("HTTP STATUS",web.get("status_code","Not observed")); b.metric("SERVER HEADER",web.get("server_header") or "Not disclosed"); c.metric("CONTENT TYPE",web.get("content_type") or "Unknown")
        st.markdown("**Technology indicators**")
        tech=results.get("technologies",[])
        if tech: st.dataframe(tech,use_container_width=True,hide_index=True)
        else: st.info("No technology indicators matched the available response headers or HTML sample.")
        st.markdown("**Discovered paths**")
        paths=results.get("paths",[])
        if paths: st.dataframe(paths,use_container_width=True,hide_index=True)
        elif results.get("config",{}).get("paths") is False: st.info("Directory discovery was not enabled.")
        else: st.info(f"No reported paths from {len(results.get('config',{}).get('wordlist') or [])} supplied candidates.")
    with tabs[3]:
        security=results.get("security_headers",{}); present=len(security.get("present",{})); missing=len(security.get("missing",[])); total=present+missing; score=round((present/total)*100) if total else 0
        a,b,c=st.columns(3); a.metric("HEADER COVERAGE",f"{score}%" if total else "N/A"); b.metric("PRESENT",present); c.metric("NOT OBSERVED",missing)
        if total: st.progress(present/total,text="Selected security-header coverage (not a vulnerability score)")
        left,right=st.columns(2)
        with left: st.markdown("**Present**"); st.json(security.get("present",{}))
        with right: st.markdown("**Not observed**"); st.write(security.get("missing",[]))
        tls=results.get("tls",{}); st.divider(); st.markdown("**TLS certificate**")
        if tls:
            days=tls.get("days_until_expiry"); x,y,z=st.columns(3); x.metric("TLS VERSION",tls.get("tls_version") or "Unknown"); y.metric("DAYS TO EXPIRY",days if days is not None else "Unknown"); z.metric("CERTIFICATE VERIFIED","Yes" if tls.get("verified") else "No")
            st.json({k:v for k,v in tls.items() if k!="days_until_expiry"})
        else: st.info("TLS certificate details were not returned. Check whether TLS inspection was enabled for an HTTPS target on port 443.")
        st.divider(); st.markdown("**Prioritised observations and suggested fixes**")
        st.markdown(render_findings_html(build_findings(results)) or "No additional observations were generated.",unsafe_allow_html=True)
    with tabs[4]: st.json(results)
