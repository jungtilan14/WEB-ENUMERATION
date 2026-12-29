from html import escape

def build_findings(results):
    findings=[]; security=results.get("security_headers",{})
    for header in security.get("missing",[]):
        findings.append({"priority":"Review","title":f"Header not observed: {header}","detail":"This response did not include the selected header. Review whether it is appropriate for this application and configure it at the web server or application layer if needed.","class":"warn"})
    tls=results.get("tls",{}); days=tls.get("days_until_expiry")
    if isinstance(days,int):
        if days<0: findings.append({"priority":"Critical","title":"TLS certificate appears expired","detail":f"The observed certificate expiry is {abs(days)} day(s) in the past. Renew it and verify the full certificate chain.","class":"critical"})
        elif days<=30: findings.append({"priority":"Warning","title":"TLS certificate nearing expiry","detail":f"The observed certificate expires in {days} day(s). Schedule renewal and verify automated renewal is working.","class":"warn"})
        else: findings.append({"priority":"Info","title":"TLS certificate validity observed","detail":f"The certificate has {days} day(s) remaining at the time of assessment.","class":""})
    elif results.get("config",{}).get("tls"):
        findings.append({"priority":"Info","title":"TLS certificate not assessed","detail":"No verified certificate result was returned. Check target scheme, port and TLS connectivity.","class":""})
    if results.get("config",{}).get("paths") is False:
        findings.append({"priority":"Info","title":"Directory discovery not enabled","detail":"No directory paths were tested because this module was disabled in the assessment configuration.","class":""})
    elif not results.get("paths"):
        count=len(results.get("config",{}).get("wordlist") or [])
        findings.append({"priority":"Info","title":"No candidate paths matched the reporting filter","detail":f"Directory discovery tested {count} supplied path(s); none returned a status included in the results filter.","class":""})
    if results.get("config",{}).get("subdomains") and not results.get("subdomains"):
        count=len(results.get("config",{}).get("subdomain_wordlist") or [])
        findings.append({"priority":"Info","title":"No subdomains resolved from supplied labels","detail":f"0 subdomains found from {count} labels tested. This does not establish that no other subdomains exist.","class":""})
    return findings

def render_findings_html(findings):
    blocks=[]
    for item in findings:
        cls=escape(str(item.get("class",""))); priority=escape(str(item.get("priority","Info")))
        title=escape(str(item.get("title",""))); detail=escape(str(item.get("detail","")))
        blocks.append(f'<div class="finding {cls}"><div class="small-label">{priority.upper()}</div><div class="finding-title">{title}</div><div class="finding-body">{detail}</div></div>')
    return "".join(blocks)
