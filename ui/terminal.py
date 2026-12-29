from html import escape

def render_event_terminal(events):
    lines=[]
    for event in events[-100:]:
        stamp=escape(str(event.get("timestamp",""))); message=escape(str(event.get("message","")))
        lines.append(f'<div><span style="color:#22d3ee">[{stamp}]</span> <span style="color:#39ff88">{message}</span></div>')
    body="".join(lines) or '<div style="color:#8296a5">No assessment events yet.</div>'
    return f'<div class="terminal">{body}</div>'
