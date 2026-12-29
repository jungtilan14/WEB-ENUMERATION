import json

def build_topology_dot(results):
    target = str(results.get("target", "target"))
    lines = [
        "digraph reconnaissance {",
        'graph [bgcolor="transparent", rankdir=LR, pad="0.25", nodesep="0.35", ranksep="0.7"];',
        'node [shape=box, style="rounded,filled", fontname="JetBrains Mono", fontsize=10, color="#24513f", fillcolor="#0a1714", fontcolor="#bfffe0", margin="0.12,0.08"];',
        'edge [color="#22d3ee66", penwidth=1.2, arrowsize=0.65];',
    ]
    lines.append(f'root [label={json.dumps(target)}, color="#39ff88", penwidth=2];')
    for i, ip in enumerate(results.get("resolved_ips", [])):
        node = f"ip{i}"
        lines.append(f'{node} [label={json.dumps("IP " + str(ip))}, color="#22d3ee"]; root -> {node};')
    # Port observations belong to the target-level scan, not independently to every resolved IP.
    for j, port in enumerate(results.get("ports", [])):
        node = f"port{j}"
        label = f"Port {port.get('port', '?')} / {port.get('service', 'unknown')}"
        lines.append(f'{node} [label={json.dumps(label)}, color="#a879ff"]; root -> {node};')
    for i, sub in enumerate(results.get("subdomains", [])):
        name = str(sub.get("hostname", "subdomain"))
        node = f"sub{i}"
        lines.append(f'{node} [label={json.dumps(name)}, color="#ffbf47"]; root -> {node};')
        for j, ip in enumerate(sub.get("addresses", [])):
            inode = f"subip{i}_{j}"
            lines.append(f'{inode} [label={json.dumps("IP " + str(ip))}, color="#22d3ee"]; {node} -> {inode};')
    lines.append("}")
    return "\n".join(lines)
