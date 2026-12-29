import socket,ssl
from datetime import datetime,timezone

def inspect_tls(host:str,timeout:int=4)->dict:
    context=ssl.create_default_context()
    with socket.create_connection((host,443),timeout=timeout) as raw:
        with context.wrap_socket(raw,server_hostname=host) as conn:
            cert=conn.getpeercert(); cipher=conn.cipher(); end=cert.get("notAfter")
            expiry=datetime.strptime(end,"%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc) if end else None
            return {"hostname":host,"tls_version":conn.version(),"cipher":cipher[0] if cipher else None,"subject":cert.get("subject"),"issuer":cert.get("issuer"),"not_before":cert.get("notBefore"),"not_after":end,"days_until_expiry":(expiry-datetime.now(timezone.utc)).days if expiry else None,"verified":True}
