THEME_CSS = r'''
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Orbitron:wght@500;600;700&display=swap');
:root{--bg:#05080d;--panel:#0a111a;--panel2:#0e1925;--line:#203343;--green:#39ff88;--cyan:#22d3ee;--amber:#ffbf47;--red:#ff5577;--text:#e7f2f7;--muted:#8296a5}
html,body,[class*="css"]{font-family:'JetBrains Mono',monospace}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 75% 0%,rgba(34,211,238,.10),transparent 34%),radial-gradient(ellipse at 8% 25%,rgba(57,255,136,.06),transparent 28%),var(--bg);color:var(--text)}
[data-testid="stAppViewContainer"] .main{background-image:linear-gradient(rgba(34,211,238,.025) 1px,transparent 1px),linear-gradient(90deg,rgba(34,211,238,.025) 1px,transparent 1px);background-size:36px 36px}
[data-testid="stHeader"]{background:rgba(5,8,13,.86)}
[data-testid="stSidebar"]{background:#070d14;border-right:1px solid var(--line)}
.block-container{max-width:1500px;padding-top:1.1rem;padding-bottom:2.5rem}
h1,h2,h3{font-family:'Orbitron',sans-serif;letter-spacing:.02em;color:var(--text)}
p,label,.stMarkdown{color:var(--text)}
.brand{display:flex;gap:11px;align-items:center;padding:8px 4px 22px}.brand-icon{width:42px;height:42px;display:grid;place-items:center;border:1px solid var(--green);color:var(--green);clip-path:polygon(12% 0,88% 0,100% 12%,100% 88%,88% 100%,12% 100%,0 88%,0 12%);box-shadow:0 0 16px #39ff8840;font-size:22px}.brand-name{font:700 11px 'Orbitron';letter-spacing:.08em}.brand-sub{font-size:9px;color:var(--muted);margin-top:5px;letter-spacing:.12em}
.kicker{font-size:10px;letter-spacing:.14em;color:var(--cyan);margin-bottom:7px}.section-title{font:600 19px 'Orbitron';margin:0 0 14px}
.panel{background:linear-gradient(145deg,rgba(10,17,26,.97),rgba(9,17,26,.95));border:1px solid var(--line);padding:15px;position:relative;clip-path:polygon(0 0,calc(100% - 12px) 0,100% 12px,100% 100%,12px 100%,0 calc(100% - 12px))}
.panel:before{content:'';position:absolute;top:0;left:0;width:34px;height:2px;background:var(--green);box-shadow:0 0 12px var(--green)}
.hero{padding:25px 27px;border:1px solid #254456;background:linear-gradient(110deg,#0a1821,#0a111a 60%,#0c1d25);position:relative;overflow:hidden;min-height:260px}
.hero h1{font-size:clamp(23px,2.6vw,36px);line-height:1.3;margin:8px 0 12px;text-shadow:0 0 18px #39ff8830}.hero h1 span{display:block;overflow:hidden;white-space:nowrap;width:0;animation:typeLine 1.15s steps(22,end) forwards}.hero h1 span+span{animation-delay:1.05s}.hero-copy{color:#a9bec9;font-size:12px;max-width:630px;line-height:1.8}.hero-tag{font-size:9px;color:var(--green);letter-spacing:.16em}.hud{font-size:9px;color:var(--muted);letter-spacing:.12em;margin-top:17px}
.radar-wrap{display:flex;align-items:center;justify-content:center;min-height:260px;background:radial-gradient(circle,#0b2626 0,#09141c 58%,transparent 70%);border:1px solid #1e3b42;position:relative;overflow:hidden}
.radar{width:210px;height:210px;border:1px solid #39ff8870;border-radius:50%;position:relative;background:repeating-radial-gradient(circle,transparent 0 34px,#39ff8820 35px 36px),linear-gradient(90deg,transparent 49.7%,#39ff8830 50%,transparent 50.3%),linear-gradient(transparent 49.7%,#39ff8830 50%,transparent 50.3%);box-shadow:0 0 35px #39ff8815,inset 0 0 30px #39ff8810}
.radar:before{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,transparent 0 78%,#39ff8840 92%,transparent 100%);animation:radar 4s linear infinite}.radar:after{content:'';position:absolute;width:7px;height:7px;left:64%;top:30%;border-radius:50%;background:var(--green);box-shadow:0 0 12px var(--green),0 0 28px var(--green)}
.radar-label{position:absolute;bottom:13px;font-size:9px;color:var(--green);letter-spacing:.15em}
.metric-card{background:#0a111a;border:1px solid #1f3545;padding:13px 15px;min-height:86px;position:relative}.metric-label{font-size:9px;color:var(--muted);letter-spacing:.12em;text-transform:uppercase}.metric-value{font:600 23px 'Orbitron';color:var(--green);margin-top:8px}.metric-note{font-size:9px;color:var(--muted);margin-top:3px}
.module-card{border:1px solid #203747;background:#0a111a;padding:12px 13px;min-height:105px;transition:border-color .18s,box-shadow .18s}.module-card:hover{border-color:var(--cyan);box-shadow:0 0 16px #22d3ee16}.module-title{font-size:11px;color:var(--text);font-weight:600}.module-desc{font-size:9px;color:var(--muted);line-height:1.5;margin:5px 0}
.stButton>button,.stDownloadButton>button{background:#0b2025;border:1px solid #286047;border-radius:3px;color:var(--green);font:600 10px 'JetBrains Mono';letter-spacing:.07em;min-height:38px}.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--green);box-shadow:0 0 15px #39ff8826;color:white}.stButton>button[kind="primary"],button[kind="primary"]{background:#123326!important;border:1px solid var(--green)!important;color:#dffff0!important;box-shadow:0 0 14px #39ff8820}
input,textarea,[data-baseweb="select"]>div{background:#07111a!important;border-color:#294252!important;border-radius:2px!important;color:var(--text)!important}
div[data-testid="stMetric"]{background:#0a111a;border:1px solid #203747;border-radius:2px;padding:12px}div[data-testid="stMetricLabel"]{font-size:9px;color:var(--muted)!important}div[data-testid="stMetricValue"]{font:600 22px 'Orbitron';color:var(--green)!important}
[data-testid="stTabs"] button{font-size:10px;color:var(--muted)}[data-testid="stTabs"] button[aria-selected="true"]{color:var(--green)!important;border-bottom-color:var(--green)!important}
[data-testid="stDataFrame"],[data-testid="stJson"]{border:1px solid #203747;border-radius:2px;overflow:hidden}hr{border-color:#203343!important}
.service-table{width:100%;border-collapse:collapse;font-size:10px}.service-table th{text-align:left;color:var(--muted);font-size:9px;letter-spacing:.12em;padding:9px;border-bottom:1px solid var(--line)}.service-table td{padding:10px 9px;border-bottom:1px solid #172633}.service-badge{display:inline-block;border:1px solid #2a4e60;background:#0c2028;color:var(--cyan);padding:3px 7px;font-size:9px}
.status-ok{color:var(--green)}.status-warn{color:var(--amber)}.status-bad{color:var(--red)}.small-label{font-size:9px;color:var(--muted);letter-spacing:.12em}
.terminal{background:#03070b;border:1px solid #1e4536;padding:12px;height:260px;overflow:auto;color:#9eb8aa;font:10px/1.7 'JetBrains Mono';white-space:pre-wrap}
.finding{border:1px solid #203747;border-left:3px solid var(--cyan);background:#0a111a;padding:12px;margin:8px 0}.finding.warn{border-left-color:var(--amber)}.finding.critical{border-left-color:var(--red)}.finding-title{font-size:11px;font-weight:600}.finding-body{font-size:10px;color:#9eb1bd;line-height:1.6;margin-top:5px}
.boot{border:1px solid #28513d;background:#06110d;padding:24px;font:11px/2 'JetBrains Mono';color:var(--green);box-shadow:0 0 28px #39ff8810}
@keyframes radar{to{transform:rotate(360deg)}}@keyframes typeLine{to{width:100%}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
@media(max-width:900px){.hero{padding:18px}.radar{width:160px;height:160px}}
'''
def inject_theme(st):
    st.markdown(f"<style>{THEME_CSS}</style>",unsafe_allow_html=True)
