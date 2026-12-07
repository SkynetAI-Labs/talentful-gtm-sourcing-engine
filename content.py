# Talentful case study: Senior GTM Recruiter (12-month FTC). Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"

def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"



BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for Talentful · GTM Recruiter</span><br>'
    '<span class="tag ctag">Embedded sourcing partner · GTM hiring · UK &amp; EMEA</span>'
    '<div class="btitle"><span class="pl">GTM sourcing engine</span>, embedded with a <span class="co">global technology leader</span></div>'
    '<div class="bsub">How I would fill the top of the funnel for a Talentful client: deep sourcing, passive outreach, clean shortlists and interview logistics that never slip, with AI speeding up the research and people making the calls</div>'
    '<div class="by"><b>Adam Baig</b> · GTM Recruiter · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("120+", "GTM hires, mostly passive candidates"), ("10–15", "Live roles sourced at once"),
        ("25%+", "Target reply rate on passive outreach"), ("48 hrs", "Maximum wait for any candidate update")]) + "</div>"

S = []

S.append(("Executive summary", p("This plan shows how I would run the top of the GTM hiring funnel as a GTM Recruiter embedded with one of Talentful's technology clients: where the right people sit today, how I would find and engage them, how I would hand them over, and how I would keep every interview running on time.")
 + cards([
    ("The opportunity", "Tech employers are hiring more of their GTM talent directly rather than through agencies. That is the embedded model Talentful runs, and it needs strong sourcing at its core."),
    ("The challenge", "The best sellers and Solutions Engineers are not applying. They are busy hitting quota and hearing from every recruiter on LinkedIn."),
    ("The plan", "Tight calibration, a named talent map, Boolean and X-ray searches, sourcing beyond LinkedIn, short personal outreach, clean handovers and a daily logistics tracker."),
 ])
 + stats([
    ("Week 1", "Calibrated profiles", "Five profiles, yes/no/why"),
    ("4 in 5", "Calibration target", "Profiles the hiring manager wants to meet"),
    ("25%+", "Outreach reply target", "Tracked by channel and message"),
    ("24 hrs", "Feedback turnaround", "Chased after every interview"),
 ])))

S.append(("The brief", p(
    "<b>The scenario.</b> I am embedded with one of Talentful's global technology clients, sitting inside their talent team, using their tools and working to their hiring bar. "
    "A senior recruiter owns the process from screen to offer. My job is the top of the funnel: find the right passive people, get them interested, hand over a clean shortlist and keep interview logistics running smoothly. "
    "This plan uses public information only. No real candidates or client data are used.")
 + cards([
    ("Roles in scope", ul(["Enterprise Account Executive, UK&amp;I", "Solutions Engineer, EMEA", "SDR Team Lead, London", "Customer Success Manager, UK"])),
    ("My role", ul(["Deep sourcing and talent mapping", "Passive outreach and first conversations", "Shortlist handover with notes", "Interview scheduling and logistics"])),
    ("How success is measured", ul(["Calibrated profiles delivered each week", "Reply and interview conversion", "Shortlist-to-hire ratio", "Hiring manager and candidate feedback"])),
 ]) + note("Embedded means working as part of the client's team: their brand, their ATS, their hiring bar. I represent the client to every candidate.")))

S.append(("Who Talentful is", p("Talentful was founded in London in 2015 to change how fast-growing technology companies hire. Instead of working at arm's length like an agency, Talentful embeds experienced recruiters and sourcers inside its clients' talent teams, using the client's brand, tools and hiring bar. It now has a global team across Europe and the US, with offices in London, Berlin and New York, and has worked with brands including Alphabet, Microsoft and Adobe.")
 + flow(["2015 · Founded in London", "Embedded talent model", "Offices in London, Berlin, New York", "350+ talent experts", "AI-enabled delivery"])
 + table(["Item", "Detail"], [
    ["Model", "Embedded recruitment process outsourcing (RPO): recruiters and sourcers work in-house, one client at a time"],
    ["Clients", "High-growth technology businesses from scale-ups to global enterprises, including Alphabet, Microsoft, Adobe, Pinterest, Atlassian, Expedia, Instacart and Miro"],
    ["Services", "Embedded recruiters and sourcers, talent advisory, reporting and AI-supported matching"],
    ["Headquarters", "Great Portland Street, London"],
    ["Leadership view", "CEO Chris Abbass has said that what matters now is not how many people companies hire, but who, and into which roles"],
 ])
 + note("What this means for the role: Talentful sells quality, not volume. A GTM Recruiter earns trust by sending fewer, better-matched people, and by making the senior recruiter's job easier every week.")))

S.append(("Market and demand: GTM hiring in UK tech", p("UK tech hiring is growing again, and more of it is being done in-house. Demand is strongest for proven enterprise sellers and technical pre-sales, the hardest people to find.")
 + stats([
    ("126,861", "UK tech vacancies advertised in Q2 2026, up 4.3% year on year", "APSCo, CV-Library and Lightcast"),
    ("+19.8%", "Growth in employer-direct tech hiring, while agency volumes fell", "APSCo, Q3 2026 report"),
    ("£80k", "Median advertised salary for UK Sales Account Executives", "ITJobsWatch, 6 months to Jan 2026"),
    ("72%", "of employers report difficulty hiring", "ManpowerGroup, 2026"),
 ])
 + charts(
    chart("UK tech vacancies advertised, Q2 2026 (000s)", vbar([("All UK", 126.9), ("London", 33.3)], fmt="{:.1f}"), "APSCo, CV-Library and Lightcast, Q2 2026"),
    chart("Year-on-year change, UK tech hiring (%)", hbar([("AI-related vacancies", 41.8), ("Employer-direct hiring", 19.8), ("All tech vacancies", 4.3, True)], suffix="%", label_w=200), "APSCo, CV-Library and Lightcast, 2026"),
 )
 + note("The sourcing implication: the people clients want most are not on job boards. They have to be found, mapped and approached one by one. That is the GTM Recruiter's job.")))

S.append(("Roles in scope and what great looks like", table(["Role", "Where they sit today", "Signals I look for on a profile"], [
    ["Enterprise Account Executive", "Enterprise software, cloud, data and security vendors", "New-logo wins, named accounts, C-level buyers, President's Club"],
    ["Solutions Engineer", "Pre-sales teams at platform and API-led companies", "Demos, proofs of concept, cloud or data skills, published technical content"],
    ["SDR / BDR Team Lead", "Sales development teams at SaaS scale-ups", "Promoted from SDR, coaching others, pipeline targets met"],
    ["Customer Success Manager", "CS teams at subscription businesses", "Renewals and expansion numbers, enterprise accounts, onboarding"],
    ["RevOps Analyst", "Revenue operations at scaling SaaS companies", "Salesforce or HubSpot, forecasting, territory and comp planning"],
 ])))

S.append(("Intake and calibration", p("Before I write a single search string, I sit in the intake with the senior recruiter and hiring manager and agree what good looks like.")
 + table(["Question", "Why it matters for sourcing"], [
    ["What did your best hire do in their first six months?", "Tells me which signals to look for on a profile"],
    ["New logo or expansion? Deal size and cycle?", "Separates true hunters from account managers"],
    ["Which companies have people who would succeed here?", "Builds the target company list"],
    ["Which backgrounds have not worked before?", "Stops the wrong profiles reaching the hiring manager"],
    ["Must-haves and nice-to-haves", "Keeps the search wide enough to fill"],
 ]) + p("<b>Calibration loop.</b> In week one I send five profiles for quick yes, no and why feedback, tune the search, and repeat until at least four in five are a yes.")))

S.append(("Talent map: target companies and markets", p("Where proven sellers, Solutions Engineers and SDR leaders sit today, and how I would approach each group. Indicative, and always checked against Talentful's client list and the client's own non-solicit rules before any approach.")
 + table(["Tier", "Target companies", "Titles to source", "Approach and watch-outs"], [
    ["1. Enterprise software and cloud", "Salesforce, AWS, Oracle, SAP, ServiceNow, Workday, Cisco, IBM", "Enterprise AEs, Solutions Engineers, Account Managers", "Strong process and big-deal experience. Lead with scope, pace and impact"],
    ["2. High-growth data, AI and security", "Datadog, Snowflake, Databricks, MongoDB, Elastic, CrowdStrike, Palo Alto Networks, Okta, Cloudflare, Zscaler", "Enterprise AEs, Solutions Engineers, CSMs", "The most in-demand profiles. Expect counter-offers; move quickly"],
    ["3. SaaS scale-ups", "HubSpot, Deel, Rippling, Personio, Pleo, Intercom", "Mid-Market AEs, SDR and BDR Leads, CSMs, RevOps", "Builders who like pace. Strong fit for fast-growing teams"],
    ["4. AI-native companies", "ElevenLabs, Synthesia, Cohere, Mistral AI, Harvey", "Founding AEs, Solutions Engineers, GTM Leads", "Hands-on AI selling. Check appetite for structure and scale"],
    ["5. UK fintech and platforms", "Revolut, Monzo, Wise, Checkout.com, Stripe", "Partnerships and Enterprise Sales, Account Managers, RevOps", "Regulated, complex selling; strong London talent pool"],
    ["6. Step-up talent", "Top performers across tiers 1 to 5", "Senior SDRs, strong Mid-Market AEs, Sales Engineers ready to step up", "Ready for the next level. Higher acceptance and strong first-year performance"],
 ])
 + charts(chart("Target companies mapped by tier", hbar([("Enterprise software and cloud", 8), ("Data, AI and security", 10, True), ("SaaS scale-ups", 6), ("AI-native", 5, True), ("UK fintech and platforms", 5)], label_w=230), "Target map in this plan; validated with live market data before any approach"), cols=1)
 + table(["Market", "Hubs", "Why it matters"], [
    ["UK &amp; Ireland · phase 1", "London, Dublin, Manchester, Edinburgh", "London alone advertised over 33,000 tech roles in Q2 2026; Dublin hosts many EMEA sales headquarters"],
    ["Western Europe · phase 2", "Amsterdam, Berlin, Paris", "Language-specific sellers for DACH, Benelux and France; Talentful has an office in Berlin"],
    ["Southern Europe and Nordics · as needed", "Madrid, Barcelona, Stockholm", "Growing EMEA sales hubs for scale-ups"],
 ])
 + cards([
    ("Off-limits first", "Talentful's own clients, such as Alphabet, Microsoft, Adobe, Pinterest, Atlassian, Expedia, Instacart and Miro, are never targeted, and every firm is checked against the client's non-solicit agreements before any approach."),
    ("Diverse slates", "Target lists deliberately cover a wide range of backgrounds, so shortlists reflect the full talent pool."),
    ("Language and market", "German, French and Dutch-speaking sellers mapped separately for EMEA territories."),
 ])))

S.append(("Boolean and X-ray search strings", p("Starting points, refined after calibration. I test different titles, skills and synonyms each week and keep what returns the right people.")
 + code("LinkedIn Recruiter · Enterprise AE, UK&amp;I",
   '("enterprise account executive" OR "strategic account executive" OR "enterprise account manager" OR "named account")\nAND (SaaS OR cloud OR "data platform" OR security OR AI)\nAND ("C-level" OR "multi-threaded" OR MEDDICC OR "new logo")\nNOT (recruiter OR "talent acquisition" OR intern)')
 + code("Google X-ray · Solutions Engineer, EMEA",
   'site:linkedin.com/in ("solutions engineer" OR "sales engineer" OR "pre-sales" OR "solutions consultant")\n(London OR Dublin OR Amsterdam OR Berlin) (API OR "cloud architecture" OR Kubernetes OR "data platform") -jobs -recruiter')
 + code("LinkedIn Recruiter · SDR Team Lead, London",
   '("SDR" OR "BDR" OR "sales development") AND ("team lead" OR "manager" OR "player coach" OR "President\'s Club")\nAND London NOT (recruiter OR recruitment)')
 + code("GitHub X-ray · technical Solutions Engineers",
   'site:github.com ("solutions engineer" OR "sales engineer") (demo OR integration OR "proof of concept") (London OR UK)')))

S.append(("Sourcing beyond LinkedIn", p("The best people are often the ones every other recruiter has already messaged on LinkedIn. So I widen the net.")
 + cards([
    ("Leaderboards and awards", "President's Club lists, sales award shortlists and company posts celebrating top sellers."),
    ("Events and communities", "Speaker lists at AWS Summit London, Snowflake Summit and KubeCon; RevGenius and Pavilion communities."),
    ("Referrals", "Every strong candidate and every new hire is asked who the best sellers they have worked with are."),
    ("Silver medallists", "Strong finalists from past searches in the client's ATS, re-engaged first."),
    ("Alumni and boomerangs", "Former employees who left on good terms and may want to come back."),
    ("Technical content", "Solutions Engineers who publish demos, blogs and integration code on GitHub."),
 ])
 + charts(chart("Planned sourcing mix by channel (%)", donut([("LinkedIn Recruiter and X-ray", 50), ("Referrals", 20), ("ATS silver medallists", 15), ("Events, content and communities", 15)], "4", "channels", h=300), "Planned mix; adjusted weekly on reply and shortlist rates"), cols=1)))

S.append(("Passive candidate engagement", p("Short, personal and specific to the person. Three touches across two channels, then a final note on day 10 to close the loop.")
 + flow(["Day 1 · InMail", "Day 4 · Email", "Day 8 · Short follow-up", "Day 10 · Close the loop"])
 + table(["Principle", "Why"], [
    ["Lead with something specific and public about them", "Shows the research has been done"],
    ["Under 80 words", "Read on a phone between meetings"],
    ["One clear ask", "A short call, not a CV"],
    ["Represent the client's brand accurately", "Every candidate forms a view of the client from the first message"],
    ["Track replies by channel and message", "Change what is not working each week"],
 ])))

S.append(("Shortlist handover to the senior recruiter", p("Every profile reaches the senior recruiter with enough context to move straight to a screen.")
 + table(["Field", "Example"], [
    ["Candidate", "Enterprise AE, UK public sector, six years closing"],
    ["Why them", "Above quota for the last two years; multi-threaded deals with C-level buyers"],
    ["Gaps or risks", "No direct cloud data experience; three-month notice period"],
    ["Motivation", "Wants bigger accounts and a clearer path to management"],
    ["Compensation", "Current on-target earnings and expectations noted"],
    ["Next step", "Screen with the senior recruiter; available Tuesday and Thursday afternoons"],
 ]) + note("If a profile is turned down, I ask why and adjust the search the same day.")))

S.append(("Interview scheduling and logistics", p("One tracker, updated daily, so nothing slips and every candidate knows what happens next.")
 + table(["Candidate", "Stage", "Interviewers", "Date and time zone", "Status"], [
    ["Candidate A", "Hiring manager", "Head of Enterprise UK", "Tue 10:00 GMT", "Confirmed"],
    ["Candidate B", "Panel and pitch", "VP Sales, SE Lead", "Thu 14:00 CET", "Invite sent"],
    ["Candidate C", "Final", "Regional VP (US)", "Mon 16:00 GMT / 11:00 ET", "Awaiting slot"],
    ["Candidate D", "Screen", "Senior recruiter", "Wed 12:30 GMT", "Confirmed"],
 ]) + ul(["Calendar invites with joining details, interviewer names and what to prepare",
          "Reminders 24 hours before; reschedules handled the same day",
          "Travel and on-site arrangements booked and confirmed in writing",
          "Feedback chased within 24 hours of every interview"])
 + note("I have organised interviews, travel and logistics for around 170 people joining international projects at short notice.")))

S.append(("Candidate experience", p("Candidates judge the client by how they are treated. I work to a few clear standards.")
 + cards([
    ("No black holes", "Every candidate hears back within 48 hours, including a clear no."),
    ("Honest from the start", "Role, team, process and pay range shared early."),
    ("Ready to perform", "Each candidate knows who they will meet and what to prepare."),
    ("Respect their time", "Flexible slots across time zones and minimal rescheduling."),
    ("Useful feedback", "Specific feedback after interviews where the client allows it."),
    ("Close the loop", "Ask candidates for feedback on the process and act on it."),
 ])))

S.append(("Weekly sourcing funnel and reporting", p("An example week for an Enterprise AE search. I share these numbers with the senior recruiter and the Talentful lead every Friday.")
 + bars([("Profiles reviewed", 100, "180"), ("Approached", 50, "90"), ("Replied", 15, "27"),
         ("Interested", 9, "16"), ("Shortlisted", 4, "7"), ("Hiring manager yes", 2, "3")])
 + table(["Weekly", "Monthly"], [
    ["Pipeline by role and stage", "Shortlist-to-hire ratio by role"],
    ["Reply rate by channel and message", "Source of hire across channels"],
    ["Interview feedback turnaround", "Market insight: pay, competitor moves and talent supply"],
 ])
 + note("If replies drop below 25%, I change the message or the target list. If shortlist approval drops, I go back to calibration.")))

S.append(("PeachBox.: applied AI in sourcing", '<div class="pb">' + p("<b>PeachBox.</b> is the AI sourcing platform I designed and built. It turns a plain-English brief into a ranked shortlist, explains why each person matches, and drafts outreach that I approve before anything is sent.")
 + ul(["Brief to ranked shortlist with a \"why this match\" panel",
       "Outreach drafts personalised from each profile, recruiter in control",
       "Six-stage pipeline with conversion by stage and channel",
       "UK GDPR consent records built in"])
 + p('Watch the demo: <a href="https://peachbox-demo.streamlit.app">peachbox-demo.streamlit.app</a>') + "</div>"
 + note("Inside a client I would always use the client's approved tools and data rules. PeachBox. shows how I think about sourcing speed and quality.")))

S.append(("First 30-day plan", table(["When", "What I deliver"], [
    ["Week 1", "Learn the client's teams, tools and hiring bar; intake for each role; first five calibration profiles"],
    ["Week 2", "Talent maps and search strings finalised; outreach live; first shortlists handed over"],
    ["Week 3", "Interviews running; logistics tracker in place; first weekly funnel report"],
    ["Week 4", "Review what is working by channel; refresh strings and messages; referral asks running"],
 ])))

S.append(("Summary of fit", cards([
    ("Sourcing first", "Every hire I have made came from a pipeline I built myself, using Boolean, mapping and referrals."),
    ("GTM depth", "SDRs, AEs, Solutions Engineers, PMMs, CSMs, RevOps and sales leaders across the UK, Europe and the US."),
    ("Embedded mindset", "Used to working alongside VPs of Sales and Managing Directors, and representing their brand to candidates."),
    ("Organised at volume", "10–15 live roles at once, interviews across time zones and logistics for around 170 people."),
    ("Candidate care", "Honest, timely updates; 90–95% of the offers I have managed were accepted."),
    ("AI-fluent", "Built PeachBox.; Google AI, Cloud and Cybersecurity certified, so I speak the language of the products being sold."),
], "two")))



def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for Talentful (GTM Recruiter) · London, UK · Built on public information only · '
          '<a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
