"""Tema 'Hotel malam' untuk INN Insight: palet, CSS, latar SVG, komponen HTML."""
import base64, random
import streamlit as st

NAVY0, NAVY1, NAVY2 = "#07121F", "#0E2236", "#14304A"
GOLD, GOLD2 = "#D4AF5A", "#F0D58A"
TEAL, VIOLET, SKY, LILAC = "#4FD1C5", "#A98BF5", "#7C9CF5", "#D6A8F0"
TXT, MUTED = "#EAF0F6", "#9FB3C8"
COLORWAY = [GOLD, TEAL, VIOLET, SKY, LILAC, GOLD2]

ICONS = {
 "calendar": '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "x": '<circle cx="12" cy="12" r="9"/><path d="M15 9l-6 6M9 9l6 6"/>',
 "tag": '<path d="M3 12l9-9h9v9l-9 9z"/><circle cx="16.5" cy="7.5" r="1.2"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "moon": '<path d="M21 12.8A9 9 0 1111.2 3 7 7 0 0021 12.8z"/>',
 "coin": '<circle cx="12" cy="12" r="9"/><path d="M14.5 9a2.5 2 0 00-2.5-1.5c-1.4 0-2.5.8-2.5 2s1 1.7 2.5 2 2.5.8 2.5 2-1.1 2-2.5 2A2.5 2 0 019.5 15M12 6v1.5M12 16.5V18"/>',
 "users": '<path d="M17 21v-2a4 4 0 00-4-4H7a4 4 0 00-4 4v2"/><circle cx="10" cy="7" r="4"/><path d="M21 21v-2a4 4 0 00-3-3.9M16 3.1a4 4 0 010 7.8"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
}

def skyline_svg() -> str:
    r = random.Random(11)
    W, H = 1600, 400
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">']
    s.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040A13"/><stop offset=".55" stop-color="#0E2740"/><stop offset=".9" stop-color="#2A3358"/><stop offset="1" stop-color="#3F4672"/></linearGradient>'
             '<radialGradient id="moon" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF4D6"/><stop offset=".35" stop-color="#F6E3A8"/><stop offset="1" stop-color="#F6E3A8" stop-opacity="0"/></radialGradient>'
             '<radialGradient id="haze" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#D4AF5A" stop-opacity=".45"/><stop offset="1" stop-color="#D4AF5A" stop-opacity="0"/></radialGradient>'
             '<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1B2B"/><stop offset="1" stop-color="#050C14"/></linearGradient>'
             '<linearGradient id="door" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A8"/><stop offset="1" stop-color="#D4AF5A"/></linearGradient></defs>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    for _ in range(150):
        s.append(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,230):.0f}" r="{r.uniform(.5,1.6):.1f}" fill="#fff" opacity="{r.uniform(.25,.9):.2f}"/>')
    s.append('<circle cx="1390" cy="85" r="95" fill="url(#moon)" opacity=".55"/><circle cx="1390" cy="85" r="30" fill="#FFF1C9"/>')
    # gedung latar
    x = -20
    while x < W:
        w = r.randint(50, 110); h = r.randint(70, 210)
        s.append(f'<rect x="{x}" y="{360-h}" width="{w}" height="{h}" fill="#0B2036" opacity=".95"/>')
        for wx in range(x+8, x+w-8, 14):
            for wy in range(360-h+10, 350, 18):
                if r.random() < .16:
                    s.append(f'<rect x="{wx}" y="{wy}" width="5" height="8" fill="#F3D27A" opacity="{r.uniform(.35,.8):.2f}"/>')
        x += w + r.randint(4, 24)
    s.append('<ellipse cx="800" cy="300" rx="420" ry="150" fill="url(#haze)"/>')
    def block(x0, y0, w, h, cols, rows, prob):
        s.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#12304A" stroke="#D4AF5A" stroke-opacity=".35"/>')
        cw, ch = w/cols, h/rows
        for i in range(cols):
            for j in range(rows):
                lit = r.random() < prob
                col = "#F3D27A" if lit else "#1B4263"
                op = r.uniform(.6, 1) if lit else .9
                s.append(f'<rect x="{x0+i*cw+cw*.22:.1f}" y="{y0+j*ch+ch*.2:.1f}" width="{cw*.56:.1f}" height="{ch*.6:.1f}" fill="{col}" opacity="{op:.2f}"/>')
    block(430, 235, 190, 125, 8, 6, .5)
    block(985, 250, 205, 110, 8, 5, .5)
    block(625, 165, 350, 195, 14, 9, .58)
    block(690, 120, 220, 45, 9, 2, .6)
    s.append('<line x1="800" y1="120" x2="800" y2="62" stroke="#D4AF5A" stroke-width="2"/><circle cx="800" cy="60" r="3.5" fill="#F0D58A"/>')
    s.append('<rect x="745" y="92" width="110" height="26" rx="3" fill="#0A1A2B" stroke="#D4AF5A" stroke-width="1.5"/>'
             '<text x="800" y="111" text-anchor="middle" font-family="Georgia,serif" font-size="19" letter-spacing="7" fill="#F0D58A">INN</text>')
    s.append('<rect x="735" y="326" width="130" height="8" fill="#D4AF5A"/><rect x="750" y="334" width="100" height="26" fill="url(#door)" opacity=".92"/>')
    s.append('<rect x="0" y="358" width="1600" height="42" fill="url(#gnd)"/><rect x="700" y="360" width="200" height="40" fill="#D4AF5A" opacity=".10"/>')
    def palm(px, ph, sc):
        s.append(f'<path d="M{px} 360 Q{px+8*sc} {360-ph/2} {px+3*sc} {360-ph}" stroke="#06101A" stroke-width="{5*sc}" fill="none"/>')
        for ang in (-70, -35, 0, 35, 70, 150, 210):
            s.append(f'<ellipse cx="{px+3*sc}" cy="{360-ph}" rx="{34*sc}" ry="{6*sc}" fill="#06101A" transform="rotate({ang} {px+3*sc} {360-ph})"/>')
    for px, ph, sc in ((330, 120, 1.1), (560, 95, .9), (1050, 100, .95), (1260, 130, 1.15)): palm(px, ph, sc)
    s.append('</svg>')
    return "".join(s)

def _b64(svg: str) -> str:
    return base64.b64encode(svg.encode()).decode()

def inject_css():
    bg = _b64(skyline_svg())
    css = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
:root{{--gold:{GOLD};--gold2:{GOLD2};--navy0:{NAVY0};--navy1:{NAVY1};--txt:{TXT};--muted:{MUTED};--violet:{VIOLET};--teal:{TEAL};}}
html,body,[class*="css"],.stApp{{font-family:Inter,'Segoe UI',system-ui,sans-serif;color:var(--txt);}}
.stApp{{background:linear-gradient(180deg,rgba(7,18,31,.93) 0%,rgba(7,18,31,.86) 55%,rgba(7,18,31,.72) 100%),url("data:image/svg+xml;base64,{bg}") center bottom/100% auto fixed no-repeat,{NAVY0};}}
#MainMenu,footer{{visibility:hidden;}}
header[data-testid="stHeader"]{{background:transparent;}}
.block-container{{padding-top:1.1rem;max-width:1440px;}}
[data-testid="stSidebar"]{{background:linear-gradient(180deg,#0B1C2E 0%,#07121F 100%);border-right:1px solid rgba(212,175,90,.25);}}
[data-testid="stSidebar"] *{{color:var(--txt);}}
h1,h2,h3{{font-family:'Playfair Display',Georgia,serif;letter-spacing:.2px;}}
h3{{color:var(--gold2);}}
.brand{{display:flex;align-items:center;gap:.7rem;padding:.4rem .2rem 1rem .2rem;}}
.brand .logo{{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#F0D58A,#B8892E);display:grid;place-items:center;color:#07121F;font-family:Georgia,serif;font-weight:700;font-size:1.05rem;letter-spacing:1px;box-shadow:0 6px 18px rgba(212,175,90,.35);}}
.brand b{{font-family:'Playfair Display',Georgia,serif;font-size:1.25rem;color:var(--gold2);display:block;line-height:1.1;}}
.brand span{{font-size:.72rem;color:var(--muted);letter-spacing:.14em;text-transform:uppercase;}}
.hero{{position:relative;border-radius:22px;overflow:hidden;border:1px solid rgba(212,175,90,.35);box-shadow:0 18px 50px rgba(0,0,0,.45);margin-bottom:1.1rem;background:url("data:image/svg+xml;base64,{bg}") center bottom/cover no-repeat,{NAVY1};animation:fade .6s ease both;}}
.hero::before{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,18,31,.92) 0%,rgba(7,18,31,.55) 55%,rgba(7,18,31,.15) 100%);}}
.hero .in{{position:relative;padding:1.6rem 2rem;}}
.hero.tall .in{{padding:2.6rem 2.2rem 2.4rem 2.2rem;}}
.hero .eyebrow{{color:var(--gold);font-size:.74rem;letter-spacing:.28em;text-transform:uppercase;font-weight:600;}}
.hero h1{{margin:.25rem 0 .35rem 0;font-size:2.5rem;line-height:1.1;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.6);}}
.hero.slim h1{{font-size:1.75rem;}}
.hero p{{margin:0;color:#D5E1EC;max-width:640px;font-size:1rem;}}
.chips{{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem;}}
.chip{{padding:.28rem .75rem;border-radius:999px;border:1px solid rgba(212,175,90,.45);background:rgba(7,18,31,.55);color:var(--gold2);font-size:.78rem;backdrop-filter:blur(6px);}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:.85rem;margin:.2rem 0 1.1rem 0;}}
.kpi{{position:relative;padding:1rem 1.1rem;border-radius:16px;background:linear-gradient(160deg,rgba(20,48,74,.85),rgba(10,26,43,.85));border:1px solid rgba(212,175,90,.22);border-left:3px solid var(--gold);backdrop-filter:blur(8px);box-shadow:0 8px 24px rgba(0,0,0,.28);transition:transform .2s ease,border-color .2s ease;animation:fade .6s ease both;}}
.kpi:hover{{transform:translateY(-3px);border-color:rgba(212,175,90,.6);}}
.kpi .ic{{position:absolute;right:.85rem;top:.8rem;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:rgba(212,175,90,.12);}}
.kpi .ic svg{{width:19px;height:19px;stroke:var(--gold2);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}}
.kpi .lb{{font-size:.68rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);padding-right:2.3rem;overflow-wrap:normal;word-break:normal;hyphens:none;min-height:2.1em;}}
.kpi .vl{{font-family:'Playfair Display',Georgia,serif;font-size:1.7rem;font-weight:700;color:#fff;margin:.15rem 0;font-variant-numeric:tabular-nums;}}
.kpi .sb{{font-size:.78rem;color:var(--muted);}}
.kpi .sb.good{{color:var(--teal);}} .kpi .sb.bad{{color:#CDB8FF;}}
.kpi.bad{{border-left-color:var(--violet);}}
[class*="st-key-card"]{{background:linear-gradient(160deg,rgba(14,34,54,.80),rgba(8,22,37,.80));border:1px solid rgba(212,175,90,.20);border-radius:18px;padding:1rem 1.15rem;box-shadow:0 10px 30px rgba(0,0,0,.3);backdrop-filter:blur(8px);margin-bottom:.9rem;}}
.sec{{display:flex;align-items:baseline;gap:.7rem;margin:.4rem 0 .5rem 0;}}
.sec h3{{margin:0;font-size:1.15rem;}} .sec span{{color:var(--muted);font-size:.82rem;}}
.insight{{display:flex;gap:.7rem;padding:.65rem .8rem;border-radius:12px;background:rgba(212,175,90,.07);border:1px solid rgba(212,175,90,.18);margin-bottom:.5rem;font-size:.92rem;}}
.insight i{{flex:0 0 8px;border-radius:4px;background:var(--gold);}}
.risk{{display:inline-block;padding:.3rem .9rem;border-radius:999px;font-weight:700;letter-spacing:.08em;font-size:.85rem;}}
.risk.low{{background:rgba(79,209,197,.15);color:var(--teal);border:1px solid var(--teal);}}
.risk.mid{{background:rgba(212,175,90,.15);color:var(--gold2);border:1px solid var(--gold);}}
.risk.high{{background:rgba(169,139,245,.16);color:#CDB8FF;border:1px solid var(--violet);}}
.note{{font-size:.8rem;color:var(--muted);}}
.stTabs [data-baseweb="tab-list"]{{gap:.3rem;border-bottom:1px solid rgba(212,175,90,.2);}}
.stTabs [data-baseweb="tab"]{{border-radius:10px 10px 0 0;padding:.5rem 1rem;color:var(--muted);}}
.stTabs [aria-selected="true"]{{color:var(--gold2)!important;background:rgba(212,175,90,.10);}}
.stTabs [data-baseweb="tab-highlight"]{{background:var(--gold);}}
.stButton>button[kind="primary"],.stDownloadButton>button[kind="primary"]{{background:linear-gradient(135deg,#F0D58A,#C9982F);color:#07121F;border:0;font-weight:700;border-radius:12px;box-shadow:0 6px 18px rgba(212,175,90,.3);}}
.stButton>button,.stDownloadButton>button{{border-radius:12px;border:1px solid rgba(212,175,90,.4);}}
[data-testid="stDataFrame"]{{border-radius:12px;overflow:hidden;border:1px solid rgba(212,175,90,.18);}}
@keyframes fade{{from{{opacity:0;transform:translateY(8px);}}to{{opacity:1;transform:none;}}}}
@media (prefers-reduced-motion:reduce){{.hero,.kpi{{animation:none;transition:none;}}}}
@media (max-width:900px){{.hero h1{{font-size:1.8rem;}}.hero.tall .in{{padding:1.6rem 1.2rem;}}.kpi .vl{{font-size:1.5rem;}}}}
</style>"""
    st.markdown(css, unsafe_allow_html=True)

def hero(title, sub, chips=(), tall=False, eyebrow="INN Insight · Hotel Booking Intelligence"):
    ch = "".join(f'<span class="chip">{c}</span>' for c in chips)
    st.markdown(f'<div class="hero {"tall" if tall else "slim"}"><div class="in"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{sub}</p><div class="chips">{ch}</div></div></div>', unsafe_allow_html=True)

def kpi(label, value, sub="", icon="calendar", tone=""):
    cls = {"good": "good", "bad": "bad"}.get(tone, "")
    box = "bad" if tone == "bad" else ""
    return (f'<div class="kpi {box}"><div class="ic"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg></div><div class="lb">{label}</div>'
            f'<div class="vl">{value}</div><div class="sb {cls}">{sub}</div></div>')

def kpi_row(items):
    st.markdown('<div class="kpis">' + "".join(items) + "</div>", unsafe_allow_html=True)

def section(title, sub=""):
    st.markdown(f'<div class="sec"><h3>{title}</h3><span>{sub}</span></div>', unsafe_allow_html=True)

def style_fig(fig, h=360):
    fig.update_layout(height=h, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Segoe UI, sans-serif", color=TXT, size=12), margin=dict(l=8, r=8, t=44, b=8),
        colorway=COLORWAY, legend=dict(orientation="h", y=-0.2, bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor=NAVY1, font_color="#fff", bordercolor=GOLD),
        title=dict(font=dict(family="Playfair Display, Georgia, serif", size=16, color=GOLD2), x=0.01))
    fig.update_xaxes(gridcolor="rgba(255,255,255,.07)", zeroline=False, linecolor="rgba(255,255,255,.15)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,.07)", zeroline=False)
    return fig
