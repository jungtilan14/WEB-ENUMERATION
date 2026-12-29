import streamlit as st
from datetime import datetime

def _format_history(rows):
    formatted=[]
    for row in rows:
        value=dict(row)
        created=str(value.get("Created",""))
        try:
            dt=datetime.fromisoformat(created.replace("Z","+00:00"))
            value["DATE / TIME"]=dt.astimezone().strftime("%Y-%m-%d %H:%M:%S")
        except (ValueError,TypeError):
            value["DATE / TIME"]=created
        value["TARGET"]=value.pop("Target", "—")
        value["SCAN ID"]=value.pop("ID", "—")
        value["IPS"]=value.pop("resolved_ips",0)
        value["OPEN PORTS"]=value.pop("open_ports",0)
        value["SUBDOMAINS"]=value.pop("subdomains",0)
        value["PATHS"]=value.pop("paths",0)
        value["HEADER GAPS"]=value.pop("security_headers_missing",0)
        value["WARNINGS"]=value.pop("errors",0)
        value.pop("Created",None)
        formatted.append(value)
    return formatted
