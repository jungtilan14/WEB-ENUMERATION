from concurrent.futures import ThreadPoolExecutor,as_completed
from urllib.parse import urljoin,urlparse
import requests
SECURITY_HEADERS=["strict-transport-security","content-security-policy","x-content-type-options","x-frame-options","referrer-policy","permissions-policy"]
USER_AGENT="WebEnumerationX/2.0 (authorised security assessment)"

def _session():
    s=requests.Session(); s.headers.update({"User-Agent":USER_AGENT}); return s

def inspect_web(base_url:str,timeout:int=4)->dict:
    response=_session().get(base_url,timeout=timeout,allow_redirects=False,stream=True)
    body=b""
    try:
        for chunk in response.iter_content(chunk_size=4096):
            body+=chunk
            if len(body)>=32768: break
    finally: response.close()
    return {"status_code":response.status_code,"final_url":response.url,"redirect_location":response.headers.get("Location"),"redirect_count":0,"headers":dict(response.headers),"content_type":response.headers.get("Content-Type",""),"server_header":response.headers.get("Server",""),"body_sample":body.decode(response.encoding or "utf-8",errors="replace")[:12000]}

def fingerprint_technologies(data:dict)->list[dict]:
    headers={k.lower():str(v).lower() for k,v in data.get("headers",{}).items()}; body=data.get("body_sample","").lower()
    checks=[("nginx","server","nginx"),("Apache","server","apache"),("Microsoft IIS","server","microsoft-iis"),("PHP","x-powered-by","php"),("ASP.NET","x-powered-by","asp.net"),("WordPress","body","wp-content"),("Drupal","body","drupal.settings"),("Joomla","body","joomla"),("React","body","react"),("Next.js","body","__next"),("Vue.js","body","vue"),("Bootstrap","body","bootstrap")]
    found=[]
    for name,source,needle in checks:
        if needle in (body if source=="body" else headers.get(source,"")): found.append({"technology":name,"evidence":source})
    return found

def check_security_headers(headers:dict)->dict:
    normalized={k.lower():v for k,v in headers.items()}
    present={h:normalized[h] for h in SECURITY_HEADERS if h in normalized}
    missing=[h for h in SECURITY_HEADERS if h not in normalized]
    return {"present":present,"missing":missing,"note":"Header absence is an observation, not proof of a vulnerability."}

def discover_paths(base_url:str,wordlist:list[str],timeout:int=4,workers:int=4)->list[dict]:
    root=urlparse(base_url).hostname
    paths=[p.strip().lstrip("/") for p in wordlist if p.strip() and not p.startswith("#")][:2000]
    def check(path):
        url=urljoin(base_url.rstrip("/")+"/",path); parsed=urlparse(url)
        if parsed.hostname!=root or parsed.scheme not in ("http","https"): return None
        try:
            r=_session().get(url,timeout=timeout,allow_redirects=False,stream=True)
            item={"path":"/"+path,"status":r.status_code,"content_length":r.headers.get("Content-Length","")}
            r.close()
            return item if item["status"] in (200,204,301,302,307,308,401,403) else None
        except requests.RequestException: return None
    found=[]
    with ThreadPoolExecutor(max_workers=max(1,min(workers,4))) as pool:
        futures=[pool.submit(check,p) for p in paths]
        for f in as_completed(futures):
            item=f.result()
            if item: found.append(item)
    return sorted(found,key=lambda x:x["path"])
