import dns.resolver
RECORD_TYPES=("A","AAAA","MX","NS","TXT")
DEFAULT_SUBDOMAINS=["www","mail","api","dev","staging","test","blog","shop","portal","vpn","cdn","app"]
def dns_records(host,timeout=4):
    resolver=dns.resolver.Resolver(); resolver.timeout=timeout; resolver.lifetime=timeout; results={}
    for kind in RECORD_TYPES:
        try:
            answer=resolver.resolve(host,kind,raise_on_no_answer=False); results[kind]=[record.to_text() for record in answer] if answer.rrset else []
        except (dns.resolver.NXDOMAIN,dns.resolver.NoAnswer): results[kind]=[]
        except Exception as exc: results[kind]=[]; results.setdefault("warnings",[]).append(f"{kind}: {type(exc).__name__}")
    return results
def find_subdomains(root,timeout=4,workers=6,wordlist=None,progress_callback=None):
    resolver=dns.resolver.Resolver(); resolver.timeout=timeout; resolver.lifetime=timeout
    labels=wordlist if wordlist is not None else DEFAULT_SUBDOMAINS
    names=[f"{label.strip().lower()}.{root}" for label in labels if label.strip() and "." not in label.strip()][:500]; found=[]; total=len(names)
    for done,name in enumerate(names,1):
        try:
            answer=resolver.resolve(name,"A"); found.append({"hostname":name,"addresses":[record.to_text() for record in answer]})
        except Exception: pass
        if progress_callback: progress_callback(done,total,name)
    return sorted(found,key=lambda item:item["hostname"])
