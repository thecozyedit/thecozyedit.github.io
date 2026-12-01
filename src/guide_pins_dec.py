import asyncio, sys
from playwright.async_api import async_playwright
sys.path.insert(0, "/home/claude/pd")

FONTS = """
@font-face{font-family:F;font-weight:600;src:url(node_modules/@fontsource/fraunces/files/fraunces-latin-600-normal.woff2)}
@font-face{font-family:F;font-weight:400;font-style:italic;src:url(node_modules/@fontsource/fraunces/files/fraunces-latin-400-italic.woff2)}
@font-face{font-family:I;font-weight:500;src:url(node_modules/@fontsource/inter/files/inter-latin-500-normal.woff2)}
@font-face{font-family:I;font-weight:700;src:url(node_modules/@fontsource/inter/files/inter-latin-700-normal.woff2)}
@font-face{font-family:H;font-weight:600;src:url(node_modules/@fontsource/caveat/files/caveat-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1000px;height:1500px;overflow:hidden}
.pin{width:1000px;height:1500px;position:relative;overflow:hidden;font-family:I,sans-serif}
.brand{font-family:F;font-size:40px;font-weight:600}.brand em{font-weight:400}
"""

# ---------------- style A scenes (1000x640) ----------------
def scene_armchair(c):
    return f'''<ellipse cx="470" cy="600" rx="420" ry="40" fill="{c['shade']}"/>
  <rect x="150" y="250" width="440" height="300" rx="70" fill="#B86B3C"/><rect x="190" y="200" width="360" height="230" rx="60" fill="#C97C48"/>
  <rect x="110" y="330" width="110" height="230" rx="50" fill="#A65E33"/><rect x="520" y="330" width="110" height="230" rx="50" fill="#A65E33"/>
  <rect x="200" y="420" width="340" height="120" rx="30" fill="#C97C48"/>
  <rect x="160" y="550" width="26" height="40" rx="8" fill="#5A3520"/><rect x="555" y="550" width="26" height="40" rx="8" fill="#5A3520"/>
  <path d="M330 210 h170 v300 q-85 30 -170 0z" fill="#8E2F2A"/>
  <g stroke="#F3E9D8" stroke-opacity=".35" stroke-width="10"><line x1="372" y1="210" x2="372" y2="520"/><line x1="458" y1="210" x2="458" y2="520"/><line x1="330" y1="280" x2="500" y2="280"/><line x1="330" y1="380" x2="500" y2="380"/><line x1="330" y1="470" x2="500" y2="470"/></g>
  <g stroke="#1F3126" stroke-opacity=".35" stroke-width="4"><line x1="415" y1="210" x2="415" y2="525"/><line x1="330" y1="330" x2="500" y2="330"/><line x1="330" y1="425" x2="500" y2="425"/></g>
  <rect x="690" y="400" width="210" height="22" rx="8" fill="#E9B97A"/><rect x="770" y="420" width="18" height="170" fill="#C99A5C"/><rect x="725" y="580" width="140" height="16" rx="8" fill="#C99A5C"/>
  <rect x="735" y="320" width="90" height="82" rx="14" fill="#F3E9D8"/><path d="M825 340 q34 0 34 26 q0 26 -34 26" fill="none" stroke="#F3E9D8" stroke-width="12"/>
  <path d="M760 300 q-16 -24 0 -46 q16 -22 0 -44 M800 300 q-16 -24 0 -46 q16 -22 0 -44" fill="none" stroke="#F3E9D8" stroke-opacity=".6" stroke-width="8" stroke-linecap="round"/>
  <g fill="#6E4A33"><ellipse cx="300" cy="610" rx="70" ry="24"/><ellipse cx="420" cy="618" rx="70" ry="24"/></g><g fill="#E8DCC6"><ellipse cx="275" cy="603" rx="40" ry="15"/><ellipse cx="395" cy="611" rx="40" ry="15"/></g>'''

def scene_mug(c):
    return f'''<ellipse cx="500" cy="600" rx="400" ry="38" fill="{c['shade']}"/>
  <rect x="140" y="560" width="720" height="30" rx="12" fill="#6B3A26"/>
  <path d="M300 300 h300 v200 q0 70 -70 70 h-160 q-70 0 -70 -70z" fill="#F6EBDD"/>
  <path d="M600 340 q90 0 90 70 q0 70 -90 70" fill="none" stroke="#F6EBDD" stroke-width="34"/>
  <rect x="300" y="380" width="300" height="36" fill="#E2A33B"/>
  <ellipse cx="450" cy="300" rx="150" ry="22" fill="#5A2E1C"/>
  <path d="M390 260 q-26 -40 0 -80 q26 -40 0 -80 M450 260 q-26 -40 0 -80 q26 -40 0 -80 M510 260 q-26 -40 0 -80 q26 -40 0 -80" fill="none" stroke="#F6EBDD" stroke-opacity=".7" stroke-width="12" stroke-linecap="round"/>
  <g transform="translate(720,470)"><rect x="0" y="0" width="70" height="90" rx="8" fill="#3B2116"/><rect x="10" y="-30" width="50" height="34" rx="6" fill="#E9B97A"/><text x="35" y="58" text-anchor="middle" font-family="I" font-weight="700" font-size="16" fill="#E9B97A">BEANS</text></g>
  <g fill="#3B2116"><ellipse cx="200" cy="545" rx="16" ry="11"/><ellipse cx="235" cy="552" rx="16" ry="11"/><ellipse cx="180" cy="555" rx="16" ry="11"/></g>'''

def scene_house(c):
    return f'''<ellipse cx="500" cy="610" rx="430" ry="34" fill="{c['shade']}"/>
  <path d="M240 330 L500 150 L760 330 Z" fill="#8E2F2A"/>
  <rect x="280" y="320" width="440" height="280" fill="#F3E6D3"/>
  <rect x="620" y="170" width="50" height="110" fill="#6B3A26"/>
  <path d="M640 160 q-18 -30 0 -60 q18 -30 0 -60" fill="none" stroke="#F3E6D3" stroke-opacity=".7" stroke-width="10" stroke-linecap="round"/>
  <rect x="455" y="450" width="90" height="150" rx="45" fill="#4E6B45"/><circle cx="525" cy="530" r="7" fill="#E2A33B"/>
  <rect x="320" y="390" width="100" height="90" rx="8" fill="#FFD98A"/><rect x="580" y="390" width="100" height="90" rx="8" fill="#FFD98A"/>
  <path d="M370 390 v90 M320 435 h100 M630 390 v90 M580 435 h100" stroke="#8E2F2A" stroke-width="6"/>
  <circle cx="500" cy="270" r="34" fill="#4E6B45"/><circle cx="500" cy="270" r="18" fill="#F3E6D3"/>
  <g fill="#4E6B45"><circle cx="230" cy="560" r="44"/><circle cx="775" cy="565" r="40"/><circle cx="200" cy="585" r="32"/><circle cx="810" cy="590" r="28"/></g>'''

def scene_nook(c):
    return f'''<ellipse cx="480" cy="605" rx="420" ry="36" fill="{c['shade']}"/>
  <line x1="720" y1="140" x2="720" y2="590" stroke="#2A2A2A" stroke-width="10"/><ellipse cx="720" cy="595" rx="60" ry="12" fill="#2A2A2A"/>
  <path d="M640 140 h160 l-30 -90 h-100z" fill="#E2A33B"/><path d="M650 140 L560 380 H880 L790 140z" fill="#FFE7A8" opacity=".35"/>
  <rect x="120" y="470" width="420" height="120" rx="20" fill="#D9C7AE"/>
  <rect x="140" y="380" width="380" height="110" rx="30" fill="#C9B394"/>
  <rect x="330" y="400" width="160" height="200" rx="14" fill="#B4483F" transform="rotate(-8 410 500)"/>
  <g transform="translate(560,500)"><rect width="150" height="26" rx="4" fill="#4E6B45"/><rect y="-26" width="130" height="26" rx="4" fill="#B4483F" x="10"/><rect y="-52" width="140" height="26" rx="4" fill="#E2A33B"/></g>
  <rect x="595" y="410" width="60" height="44" rx="8" fill="#F6EBDD"/><path d="M655 420 q22 0 22 12 q0 12 -22 12" fill="none" stroke="#F6EBDD" stroke-width="8"/>
  <path d="M615 400 q-10 -18 0 -34 M635 400 q-10 -18 0 -34" fill="none" stroke="#F6EBDD" stroke-opacity=".7" stroke-width="6" stroke-linecap="round"/>'''

def style_a(c):
    return f"""<style>.pa{{background:{c['bg']};color:{c['ink']}}}
.pa .top{{padding:90px 80px 0}}.pa h1{{font-family:F;font-weight:600;font-size:{c.get('size',150)}px;line-height:.92;letter-spacing:-3px}}
.pa h1 em{{font-weight:400;color:{c['acc']}}}.pa .sub{{font-size:38px;line-height:1.3;margin-top:34px;max-width:780px;opacity:.85}}
.pa .note{{position:absolute;right:70px;top:{c.get('notetop',640)}px;font-family:H;font-size:54px;color:{c['acc']};transform:rotate(-6deg);text-align:center;line-height:1}}
.pa svg.scene{{position:absolute;left:0;bottom:150px}}
.pa .foot{{position:absolute;bottom:0;left:0;right:0;height:150px;background:{c['bar']};display:flex;justify-content:space-between;align-items:center;padding:0 80px;font-size:30px}}
.pa .foot b{{font-weight:700;color:{c['acc']}}}</style>
<div class="pin pa"><div class="top"><h1>{c['h1']}</h1><p class="sub">{c['sub']}</p></div><div class="note">{c['note']}</div>
<svg class="scene" width="1000" height="640" viewBox="0 0 1000 640">{c['scene'](c)}</svg>
<div class="foot"><span class="brand"><em>the</em> Cozy Edit</span><span><b>See the guide</b> · thecozyedit.github.io</span></div></div>"""

# ---------------- style B objects (330x470) ----------------
def obj_bottle(c):
    return '''<rect x="135" y="10" width="60" height="60" rx="10" fill="#B4483F"/><rect x="120" y="60" width="90" height="40" rx="10" fill="#8E3530"/>
  <path d="M60 120 q105 -40 210 0 q40 20 40 80 v190 q0 60 -60 60 h-170 q-60 0 -60 -60 v-190 q0 -60 40 -80z" fill="#FBF1EA"/>
  <g stroke="#E3A79A" stroke-width="12" stroke-linecap="round" fill="none"><path d="M90 170 q20 25 0 50 q-20 25 0 50 q20 25 0 50 q-20 25 0 50"/><path d="M165 160 q20 25 0 50 q-20 25 0 50 q20 25 0 50 q-20 25 0 50 q20 25 0 50"/><path d="M240 170 q20 25 0 50 q-20 25 0 50 q20 25 0 50 q-20 25 0 50"/></g>
  <path d="M120 230 c0 -30 45 -30 45 0 c0 -30 45 -30 45 0 c0 40 -45 60 -45 80 c0 -20 -45 -40 -45 -80z" fill="#B4483F"/>'''
def obj_candles(c):
    a = c['acc']
    return f'''<ellipse cx="165" cy="440" rx="160" ry="20" fill="{c['ink']}" opacity=".12"/>
  <rect x="20" y="230" width="90" height="210" rx="10" fill="#FBF1EA"/><rect x="120" y="150" width="100" height="290" rx="10" fill="{a}"/><rect x="230" y="270" width="80" height="170" rx="10" fill="#FBF1EA"/>
  <g stroke="{c['ink']}" stroke-width="5"><line x1="65" y1="230" x2="65" y2="212"/><line x1="170" y1="150" x2="170" y2="132"/><line x1="270" y1="270" x2="270" y2="252"/></g>
  <g fill="#F07D2F"><path d="M65 210 q-14 -20 0 -44 q14 24 0 44z"/><path d="M170 130 q-16 -22 0 -50 q16 28 0 50z"/><path d="M270 250 q-14 -20 0 -44 q14 24 0 44z"/></g>
  <g fill="#FFD98A"><path d="M65 205 q-6 -10 0 -22 q6 12 0 22z"/><path d="M170 125 q-7 -12 0 -26 q7 14 0 26z"/><path d="M270 245 q-6 -10 0 -22 q6 12 0 22z"/></g>
  <path d="M30 330 h70 M130 260 h80 M240 350 h60" stroke="{c['ink']}" stroke-opacity=".2" stroke-width="8"/>'''
def obj_gift(c):
    a = c['acc']
    return f'''<rect x="40" y="200" width="250" height="230" rx="12" fill="{a}"/><rect x="25" y="160" width="280" height="60" rx="10" fill="{c['ink']}"/>
  <rect x="148" y="160" width="34" height="270" fill="#FFD98A"/>
  <path d="M165 160 q-80 -70 -60 -100 q30 -30 60 100 q30 -130 60 -100 q20 30 -60 100" fill="none" stroke="#FFD98A" stroke-width="14" stroke-linecap="round"/>
  <circle cx="250" cy="90" r="58" fill="#FBF1EA" stroke="{c['ink']}" stroke-width="8"/><path d="M250 55 v38 l24 16" fill="none" stroke="{c['ink']}" stroke-width="8" stroke-linecap="round"/>'''
def obj_robe(c):
    a = c['acc']
    return f'''<path d="M165 20 q-20 0 -20 20 q0 16 20 20" fill="none" stroke="{c['ink']}" stroke-width="7" stroke-linecap="round"/>
  <path d="M60 80 h210" stroke="{c['ink']}" stroke-width="8" stroke-linecap="round"/><line x1="165" y1="60" x2="165" y2="80" stroke="{c['ink']}" stroke-width="7"/>
  <path d="M90 90 q75 -20 150 0 l60 120 l-40 20 l-20 -40 v240 h-190 v-240 l-20 40 l-40 -20z" fill="#FBF1EA"/>
  <path d="M130 90 l35 120 l35 -120" fill="none" stroke="{a}" stroke-width="14"/><rect x="70" y="280" width="190" height="20" fill="{a}"/>
  <path d="M120 300 q-10 50 -20 70 M210 300 q10 50 20 70" stroke="{a}" stroke-width="10" fill="none" stroke-linecap="round"/>'''

def style_b(c):
    lis = "".join(f"<li>{x}</li>" for x in c['items'])
    return f"""<style>.pb{{background:{c['bg']};color:{c['ink']}}}
.pb .band{{position:absolute;left:0;right:0;top:0;height:300px}}
.pb .tag{{position:absolute;left:80px;top:150px;background:{c['ink']};color:{c['bg']};font-weight:700;font-size:28px;letter-spacing:2px;padding:16px 28px;border-radius:40px}}
.pb h1{{position:absolute;left:80px;right:80px;top:330px;font-family:F;font-weight:600;font-size:{c.get('size',120)}px;line-height:.98;letter-spacing:-2px}}.pb h1 em{{font-weight:400}}
.pb .hand{{position:absolute;left:84px;top:{c.get('handtop',820)}px;font-family:H;font-size:58px;color:{c['acc']};transform:rotate(-3deg)}}
.pb ul{{position:absolute;left:84px;top:{c.get('handtop',820)+110}px;list-style:none;font-size:36px;line-height:1.7;font-weight:500}}
.pb ul li:before{{content:"";display:inline-block;width:18px;height:18px;border-radius:50%;background:{c['acc']};margin-right:20px;vertical-align:middle}}
.pb svg.obj{{position:absolute;right:50px;top:880px}}
.pb .foot{{position:absolute;bottom:60px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:30px;border-top:3px solid {c['ink']}33;padding-top:36px}}</style>
<div class="pin pb"><svg class="band" width="1000" height="300" viewBox="0 0 1000 300"><defs><pattern id="k" width="60" height="70" patternUnits="userSpaceOnUse">
<path d="M5 0 q25 35 25 70 M55 0 q-25 35 -25 70" fill="none" stroke="{c['bg']}" stroke-opacity=".55" stroke-width="10" stroke-linecap="round"/></pattern></defs>
<rect width="1000" height="300" fill="{c['band']}"/><rect width="1000" height="300" fill="url(#k)"/>
<path d="M0 290 q50 20 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" fill="{c['bg']}"/></svg>
<div class="tag">GIFT GUIDE</div><h1>{c['h1']}</h1><div class="hand">{c['hand']}</div><ul>{lis}</ul>
<svg class="obj" width="330" height="470" viewBox="0 0 330 470">{c['obj'](c)}</svg>
<div class="foot"><span class="brand"><em>the</em> Cozy Edit</span><span>thecozyedit.github.io</span></div></div>"""

# ---------------- style C icons ----------------
R, Y, G, D = "#B3322B", "#E2A33B", "#2E4636", "#4A1B16"
ICON = {
 'cocoa': f'<rect x="-38" y="-30" width="62" height="62" rx="10" fill="{R}"/><path d="M24 -14 q26 0 26 18 q0 18 -26 18" fill="none" stroke="{R}" stroke-width="9"/><circle cx="-22" cy="-36" r="12" fill="#fff" stroke="#E9C9A8" stroke-width="3"/><circle cx="-2" cy="-40" r="12" fill="#fff" stroke="#E9C9A8" stroke-width="3"/>',
 'candle': f'<rect x="-34" y="-20" width="68" height="64" rx="8" fill="{Y}"/><rect x="-34" y="-20" width="68" height="14" fill="{R}"/><line x1="0" y1="-20" x2="0" y2="-34" stroke="{D}" stroke-width="4"/><path d="M0 -36 q-12 -16 0 -34 q12 18 0 34z" fill="#F07D2F"/>',
 'puzzle': f'<path d="M-40 -40 h30 a12 12 0 1 1 20 0 h30 v30 a12 12 0 1 1 0 20 v30 h-30 a12 12 0 1 0 -20 0 h-30z" fill="{G}"/>',
 'socks': f'<path d="M-30 -48 h34 v50 q0 18 -16 30 l-20 14 q-22 10 -30 -8 q-6 -16 10 -26 l22 -14z" fill="{R}"/><rect x="-30" y="-48" width="34" height="14" fill="#FFF6E4" stroke="{R}" stroke-width="3"/><path d="M8 -38 h30 v48 q0 16 -14 26 l-16 12 q-18 8 -24 -6" fill="none" stroke="{G}" stroke-width="10" stroke-linecap="round"/>',
 'tea': f'<path d="M-40 -10 h70 q0 50 -35 50 q-35 0 -35 -50z" fill="{G}"/><path d="M30 0 q22 0 20 16 q-2 14 -24 12" fill="none" stroke="{G}" stroke-width="8"/><line x1="-5" y1="-10" x2="10" y2="-48" stroke="{D}" stroke-width="3"/><rect x="4" y="-62" width="20" height="18" fill="{Y}"/>',
 'book': f'<path d="M-48 -30 q24 -12 48 0 v64 q-24 -12 -48 0z" fill="{R}"/><path d="M48 -30 q-24 -12 -48 0 v64 q24 -12 48 0z" fill="{Y}"/><line x1="0" y1="-30" x2="0" y2="34" stroke="{D}" stroke-width="3"/>',
 'mug': f'<rect x="-36" y="-30" width="60" height="66" rx="10" fill="{G}"/><path d="M24 -16 q26 0 26 18 q0 18 -26 18" fill="none" stroke="{G}" stroke-width="9"/><rect x="-36" y="-2" width="60" height="12" fill="{Y}"/><path d="M-16 -40 q-8 -12 0 -24 M4 -40 q-8 -12 0 -24" fill="none" stroke="{D}" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/>',
 'pillow': f'<path d="M-50 -30 q50 -14 100 0 q-8 30 0 60 q-50 14 -100 0 q8 -30 0 -60z" fill="#E9C9C9"/><path d="M-30 -8 q30 -8 60 0" stroke="#fff" stroke-width="5" fill="none"/>',
 'robe': f'<path d="M-26 -44 q26 -8 52 0 l26 44 l-16 8 l-8 -14 v50 h-56 v-50 l-8 14 l-16 -8z" fill="#E9C9C9"/><path d="M-12 -44 l12 40 l12 -40" fill="none" stroke="{R}" stroke-width="6"/><rect x="-28" y="8" width="56" height="8" fill="{R}"/>',
 'frame': f'<rect x="-44" y="-38" width="88" height="70" rx="6" fill="{D}"/><rect x="-34" y="-28" width="68" height="50" fill="#BFD8E8"/><path d="M-34 22 l22 -26 l16 16 l12 -12 l18 22z" fill="{G}"/><circle cx="18" cy="-14" r="7" fill="{Y}"/><rect x="-8" y="32" width="16" height="12" fill="{D}"/>',
 'box': f'<rect x="-42" y="-12" width="84" height="50" rx="6" fill="{R}"/><path d="M-46 -12 q46 -46 92 0z" fill="#C9473F"/><circle cx="0" cy="12" r="7" fill="{Y}"/>',
 'lips': f'<path d="M-46 0 q20 -32 46 -16 q26 -16 46 16 q-20 34 -46 34 q-26 0 -46 -34z" fill="{R}"/><path d="M-46 0 q46 12 92 0" stroke="#7A1F1F" stroke-width="4" fill="none"/>',
 'blanket': f'<rect x="-46" y="-36" width="92" height="66" rx="8" fill="{R}"/><g stroke="#FFF6E4" stroke-width="5" stroke-opacity=".7"><line x1="-16" y1="-36" x2="-16" y2="30"/><line x1="16" y1="-36" x2="16" y2="30"/><line x1="-46" y1="-4" x2="46" y2="-4"/></g><path d="M-40 30 v12 M-24 30 v12 M-8 30 v12 M8 30 v12 M24 30 v12 M40 30 v12" stroke="{R}" stroke-width="4"/>',
 'house': f'<path d="M-44 -4 L0 -44 L44 -4z" fill="{R}"/><rect x="-34" y="-6" width="68" height="50" fill="#FFF6E4" stroke="{D}" stroke-width="3"/><rect x="-10" y="14" width="20" height="30" fill="{G}"/><rect x="-28" y="4" width="14" height="14" fill="{Y}"/><rect x="14" y="4" width="14" height="14" fill="{Y}"/>',
}
def orn(cx, cy, label, icon, ring, ink):
    return f'''<g transform="translate({cx},{cy})"><line x1="0" y1="-150" x2="0" y2="-108" stroke="{ink}" stroke-width="4"/>
   <rect x="-20" y="-112" width="40" height="22" rx="5" fill="{ink}"/><circle r="95" fill="#FFF6E4"/><circle r="95" fill="none" stroke="{ring}" stroke-width="8"/>
   {ICON[icon]}<text y="140" text-anchor="middle" font-family="I" font-weight="700" font-size="28" fill="{ink}">{label}</text></g>'''
def style_c(c):
    pos = [(190, 190), (500, 215), (810, 190), (190, 520), (500, 545), (810, 520)]
    orns = "".join(orn(x, y, l, i, c['card'], c['ink']) for (x, y), (l, i) in zip(pos, c['icons']))
    return f"""<style>.pc{{background:{c['bg']};color:{c['ink']}}}
.pc .card{{position:absolute;left:70px;right:70px;top:80px;background:{c['card']};color:#FFF6E4;border-radius:28px;padding:60px 60px 54px}}
.pc .card:before{{content:"";position:absolute;right:50px;top:40px;width:36px;height:36px;border-radius:50%;background:{c['bg']}}}
.pc .k{{font-family:H;font-size:60px;color:{c['kick']};line-height:1}}
.pc h1{{font-family:F;font-weight:600;font-size:{c.get('size',112)}px;line-height:.96;letter-spacing:-2px;margin-top:10px}}.pc h1 em{{font-weight:400}}
.pc svg.orns{{position:absolute;left:0;top:{c.get('ornstop',590)}px}}
.pc .foot{{position:absolute;bottom:60px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:30px}}.pc .foot b{{font-weight:700}}</style>
<div class="pin pc"><div class="card"><div class="k">{c['kicker']}</div><h1>{c['h1']}</h1></div>
<svg class="orns" width="1000" height="720" viewBox="0 0 1000 720"><path d="M0 20 q250 60 500 0 t500 0" fill="none" stroke="{c['ink']}" stroke-width="5"/>{orns}</svg>
<div class="foot"><span class="brand"><em>the</em> Cozy Edit</span><span><b>Shop the guide</b> · thecozyedit.github.io</span></div></div>"""

PINS = {
 'S011': (style_a, dict(bg="#2E4636", ink="#F3E9D8", acc="#E9B97A", bar="#1F3126", shade="#24382B", scene=scene_armchair,
          h1="Cozy gifts<br><em>for him</em>", sub="For the dad, husband or boyfriend who'd rather stay in.", note="robes, slippers<br>&amp; slow coffee ↓")),
 'S012': (style_b, dict(bg="#F4D3C9", band="#E3A79A", ink="#5E1F2D", acc="#B4483F", obj=obj_bottle,
          h1="Gifts for someone who is <em>always cold</em>", hand="warm hands &amp; warm feet",
          items=["Heated throw blanket", "Fuzzy slipper socks", "Rechargeable hand warmers", "Hot water bottle", "Heated mattress pad"])),
 'S013': (style_c, dict(bg="#E9B44C", card="#B3322B", ink="#4A1B16", kick="#FFD98A", kicker="for the one who'd rather stay in",
          h1="Secret Santa gifts <em>for homebodies</em>",
          icons=[("Hot cocoa set", "cocoa"), ("Candle tins", "candle"), ("Cabin puzzle", "puzzle"), ("Fuzzy socks", "socks"), ("Tea sampler", "tea"), ("Book light", "book")])),
 'S014': (style_b, dict(bg="#ECE0EE", band="#C9AFCF", ink="#4B2A4F", acc="#9A4F7E", obj=obj_candles,
          h1="Christmas gifts <em>for mom</em>", hand="the little luxuries she won't buy",
          items=["Silk pillowcase", "Plush fleece robe", "Frameo photo frame", "Candle warmer lamp", "Snowflake throw"])),
 'S015': (style_c, dict(bg="#B7C4A5", card="#4E6B45", ink="#2C3B27", kick="#F3E6B0", kicker="for the mom who says “nothing”",
          h1="Gifts for mom who <em>has everything</em>", size=104,
          icons=[("Silk pillowcase", "pillow"), ("Fleece robe", "robe"), ("Photo frame", "frame"), ("Candle warmer", "candle"), ("Herbal tea", "tea"), ("Jewelry box", "box")])),
 'S016': (style_a, dict(bg="#9C4A2F", ink="#F6EBDD", acc="#F2C27B", bar="#7A3824", shade="#86402A", scene=scene_mug,
          h1="Gifts for<br><em>coffee lovers</em>", sub="For the person who can't start the day without a good cup.", note="frothers, kettles<br>&amp; mug warmers ↓", notetop=600)),
 'S017': (style_c, dict(bg="#2E4636", card="#B3322B", ink="#F3E9D8", kick="#FFD98A", kicker="for slow Christmas mornings",
          h1="Cozy Christmas gifts <em>for the family</em>", size=90,
          icons=[("Winter candles", "candle"), ("Holiday mug", "mug"), ("Snowflake throw", "blanket"), ("Hot cocoa set", "cocoa"), ("Village houses", "house"), ("Herbal tea", "tea")])),
 'S018': (style_b, dict(bg="#F3E6D3", band="#D9B99A", ink="#5B1E1A", acc="#A3262A", obj=obj_gift,
          h1="Last-minute Christmas gifts <em>that still feel thoughtful</em>", size=104, handtop=860, hand="no one will know",
          items=["Hot cocoa gift set", "Kindle Paperwhite", "Candle gift set", "Fuzzy slipper socks", "Plush fleece robe"])),
 'S019': (style_a, dict(bg="#C7D3B8", ink="#2C3B27", acc="#8E2F2A", bar="#A9B89A", shade="#B4C2A3", scene=scene_house,
          h1="Housewarming<br><em>gift ideas</em>", size=112, sub="Easy, thoughtful gifts for a new home or a holiday host.", note="candles, diffusers<br>&amp; cozy pillows ↓", notetop=600)),
 'S020': (style_b, dict(bg="#F4E3B5", band="#E3C27A", ink="#5B3A1E", acc="#B5623B", obj=obj_robe,
          h1="Cozy gifts <em>for her</em>", hand="for wives, sisters &amp; best friends",
          items=["Sherpa throw blanket", "Candle warmer lamp", "Plush fleece robe", "Memory foam slippers", "Silk pillowcase"])),
 'S021': (style_c, dict(bg="#F2C1BD", card="#7A1F35", ink="#4A1426", kick="#FFC9D6", kicker="small things she'll actually use",
          h1="Stocking stuffers <em>for women</em>",
          icons=[("Mug warmer", "mug"), ("Lip mask", "lips"), ("Slipper socks", "socks"), ("Candle tins", "candle"), ("Book light", "book"), ("Cocoa bombs", "cocoa")])),
 'S022': (style_a, dict(bg="#3E5873", ink="#F3EDE3", acc="#F2C27B", bar="#2E4359", shade="#344B63", scene=scene_nook,
          h1="Gifts for<br><em>homebodies</em>", sub="For the friend who'd always rather stay in.", note="blankets, books<br>&amp; a good puzzle ↓", notetop=600)),
}

async def main(ids):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for pid in ids:
            fn, c = PINS[pid]
            pg = await b.new_page(viewport={"width": 1000, "height": 1500})
            open(f"/home/claude/pd/{pid}.html", "w").write(f"<html><head><style>{FONTS}</style></head><body>{fn(c)}</body></html>")
            await pg.goto(f"file:///home/claude/pd/{pid}.html"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/pd/out/{pid}.png"); await pg.close()
        await b.close()
if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or list(PINS)))
