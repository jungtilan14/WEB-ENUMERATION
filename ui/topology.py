import json
import ipaddress

def _wrap_label(value, width=24):
    text = str(value)
    if len(text) <= width:
        return text
    # Keep labels readable in the fixed-height topology panel.
    if ":" in text:
        chunks = []
        current = ""
        for part in text.split(":"):
            candidate = (current + ":" + part) if current else part
            if len(candidate) > width and current:
                chunks.append(current + ":")
                current = part
            else:
                current = candidate
        if current:
            chunks.append(current)
        return "\\n".join(chunks)
    return "\\n".join(text[i:i + width] for i in range(0, len(text), width))

def build_topology_dot(results):
    target = str(results.get("target", "target"))
    lines = [
        "digraph reconnaissance {",
        'graph [bgcolor="transparent", rankdir=TB, pad="0.18", nodesep="0.28", ranksep="0.42", splines=polyline, newrank=true, compound=true];',
        'node [shape=box, style="rounded,filled", fontname="JetBrains Mono", fontsize=9, color="#24513f", fillcolor="#0a1714", fontcolor="#d8fff0", margin="0.12,0.08"];',
        'edge [color="#22d3ee88", penwidth=1.15, arrowsize=0.6, fontname="JetBrains Mono", fontsize=8, fontcolor="#8296a5"];',
    ]
    lines.append(f'root [label={json.dumps(_wrap_label(target))}, color="#39ff88", penwidth=2.2, fontsize=11];')

    resolved = results.get("resolved_ips", [])
    subdomains = results.get("subdomains", [])
    ports = results.get("ports", [])

    # Group observed records into horizontal tiers so the chart remains compact.
    lines.append("subgraph cluster_ips { label=\"RESOLVED ADDRESSES\"; color=\"#174554\"; fontcolor=\"#22d3ee\"; fontsize=8;")
    if resolved:
        for i, ip in enumerate(resolved):
            try:
                label = _wrap_label(str(ipaddress.ip_address(str(ip))), 20)
            except ValueError:
                label = _wrap_label(str(ip), 20)
            lines.append(f'ip{i} [label={json.dumps("IP\\n" + label)}, color="#22d3ee"];')
        lines.append("{rank=same; " + "; ".join(f"ip{i}" for i in range(len(resolved))) + ";}")
    else:
        lines.append('ip_none [label="No addresses resolved", color="#ffbf47"];')
    lines.append("}")

    lines.append("subgraph cluster_subdomains { label=\"DISCOVERED SUBDOMAINS\"; color=\"#5c4720\"; fontcolor=\"#ffbf47\"; fontsize=8;")
    if subdomains:
        for i, sub in enumerate(subdomains):
            name = _wrap_label(sub.get("hostname", "subdomain"), 24)
            lines.append(f'sub{i} [label={json.dumps(name)}, color="#ffbf47"];')
        lines.append("{rank=same; " + "; ".join(f"sub{i}" for i in range(len(subdomains))) + ";}")
    else:
        lines.append('sub_none [label="No subdomains observed", color="#8296a5"];')
    lines.append("}")

    lines.append("subgraph cluster_ports { label=\"TARGET-LEVEL TCP OBSERVATIONS\"; color=\"#45346a\"; fontcolor=\"#b99aff\"; fontsize=8;")
    if ports:
        for i, item in enumerate(ports):
            label = f"Port {item.get('port', '?')}\\n{item.get('service', 'unknown')}"
            lines.append(f'port{i} [label={json.dumps(label)}, color="#a879ff"];')
        lines.append("{rank=same; " + "; ".join(f"port{i}" for i in range(len(ports))) + ";}")
    else:
        lines.append('port_none [label="No open ports observed", color="#8296a5"];')
    lines.append("}")

    for i in range(len(resolved)):
        lines.append(f"root -> ip{i};")
    for i in range(len(subdomains)):
        lines.append(f"root -> sub{i};")
        for j, address in enumerate(subdomains[i].get("addresses", [])):
            # Link to an already-present resolved-address node when the value matches.
            if address in resolved:
                lines.append(f"sub{i} -> ip{resolved.index(address)} [style=dashed, color=\"#ffbf4777\"];")
    for i in range(len(ports)):
        # The current scanner checks ports against the hostname, not each IP separately.
        lines.append(f"root -> port{i} [style=dashed, color=\"#a879ff77\"];")
    lines.append("}")
    return "\n".join(lines)
