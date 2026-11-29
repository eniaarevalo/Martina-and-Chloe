"""Escenas del vídeo «¿Qué votaría cada vecino de Aquí no hay quien viva?» (OPINIÓN DE HUMOR). Un solo mundo: camino en zigzag
(la urna en Desengaño 21 -> Concha -> Paloma -> Lucía -> Mauri e Isabel -> Vicenta -> Marisa -> encuesta)."""
import math
import gen as G
from gen import (P, E, js, sfx, add, card, css_box, icon, chars, type_on, roller, roll_set, roll_to, cam, shake, pop,
                 slide_in, stamp, floaty, life, GOOD, GOOD_BG, BAD, ACC, INK, FONT)
from rig import character

COLX = [40, 1100]
CW, CH = 1060, 1300
ROWS = [0, 1300, 2600, 3900, 5200]
ROAD = [r + 1272 for r in ROWS]          # el camino va por el suelo de cada fila
PURPLE = "#7c3aed"


def F(row, col):
    """Encuadre de cada parada: 960x1080, con el camino justo abajo."""
    return (COLX[col] + 50, ROWS[row] + 205, 960, 1080)


def floor(row):
    return ROWS[row] + 1262


def ROW(row):
    return (COLX[0], ROWS[row] + 150, 2120, 1150)


# ---------------------------------------------------------------- el camino (línea de tiempo)
L_X, R_X = 70, 2130
PTS = [(L_X, ROAD[0]), (R_X, ROAD[0]), (R_X, ROAD[1]), (L_X, ROAD[1]), (L_X, ROAD[2]), (R_X, ROAD[2]),
       (R_X, ROAD[3]), (L_X, ROAD[3])]
SEG = [math.dist(PTS[i], PTS[i + 1]) for i in range(len(PTS) - 1)]
TOTAL = sum(SEG)


def s_at(row, x):
    """Distancia recorrida por el camino hasta el punto x de la fila `row`."""
    s = 0
    for i in range(len(PTS) - 1):
        (x0, y0), (x1, y1) = PTS[i], PTS[i + 1]
        if y0 == y1 == ROAD[row]:
            return s + abs(x - x0)
        s += SEG[i]
    return s


def road_to(t, row, x, dur):
    js(f'tl.to("#road", {{strokeDashoffset:{TOTAL - s_at(row, x):.1f}, duration:{dur:.2f}, ease:"power2.inOut"}}, {t:.3f});')


def travel(t, rect, row, x, dur=0.8):
    """Viaje de cámara + el camino se dibuja hasta la nueva parada."""
    cam(t, rect, dur=dur)
    road_to(t, row, x, dur)


def header(hid, x, y, num, title, color=ACC, year=None, txt=INK):
    yp = (f'<div id="{hid}-yr" class="ypill">{year}</div>' if year else "")
    add(f'''<div id="{hid}" style="{css_box(x, y, 960, 150, 6)}">
      <div id="{hid}-badge" class="badge" style="background:{color};color:{txt}">{num}</div>
      <div id="{hid}-title" class="htitle">{title}</div>{yp}</div>''')


def header_in(hid, t_num, t_title, year=False):
    pop(f"#{hid}-badge", t_num, sound="pop")
    js(f'tl.fromTo("#{hid}-title", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:0.4, ease:"power3.out"}}, {t_title:.3f});')
    if year:
        pop(f"#{hid}-yr", t_title + 0.15, sound=None)


def flip(sel, t, hide, show, sound="whoosh-corto", bg=None):
    js(f'tl.to("{sel}", {{scaleY:0, duration:0.14, ease:"power2.in"}}, {t:.3f});')
    for h in hide:
        js(f'tl.set("{h}", {{opacity:0}}, {t + 0.14:.3f});')
    for s in show:
        js(f'tl.set("{s}", {{opacity:1}}, {t + 0.14:.3f});')
    if bg:
        js(f'tl.set("{sel}", {{backgroundColor:"{bg}"}}, {t + 0.14:.3f});')
    js(f'tl.to("{sel}", {{scaleY:1, duration:0.26, ease:"back.out(2.2)"}}, {t + 0.14:.3f});')
    if sound:
        sfx(t, sound, 0.2)


def avatar(cid, kind, size=170):
    return (f'<div class="avatar" style="width:{size}px;height:{size}px">'
            f'{character(cid, kind, size / 2, 470 * size / 220, size / 220, z=1)}</div>')


def hold_hands(left, right, t, dur=None):
    js(f'tl.to(Q("{left}","armR"), {{rotation:-42, svgOrigin:PIV.armR, duration:0.35, ease:"back.out(2)"}}, {t:.3f});')
    js(f'tl.to(Q("{right}","armL"), {{rotation:42, svgOrigin:PIV.armL, duration:0.35, ease:"back.out(2)"}}, {t:.3f});')
    if dur:
        js(f'tl.to(Q("{left}","armR"), {{rotation:0, svgOrigin:PIV.armR, duration:0.3}}, {t + dur:.3f});')
        js(f'tl.to(Q("{right}","armL"), {{rotation:0, svgOrigin:PIV.armL, duration:0.3}}, {t + dur:.3f});')


def hearts(prefix, x, y, n, t, spread=500, rise=520, z=9):
    cols = ["#ef4444", "#f97316", "#facc15", "#22c55e", "#3b82f6", "#a855f7"]
    for i in range(n):
        hx = x + (i - (n - 1) / 2) * spread / max(1, n - 1)
        add(f'<div id="{prefix}{i}" class="heart" data-layout-ignore style="{css_box(hx - 45, y, 90, 90, z)}">'
            f'{icon("heart", 90, cols[i % 6], 2.2).replace("<svg", f"<svg fill=\"{cols[i % 6]}\"")}</div>')
        tt = t + i * 0.09
        js(f'tl.fromTo("#{prefix}{i}", {{opacity:0, y:0, scale:0.4}}, {{opacity:1, y:{-rise * 0.5:.0f}, scale:1, duration:0.5, ease:"back.out(2)"}}, {tt:.3f});')
        js(f'tl.to("#{prefix}{i}", {{y:{-rise}, x:{(i % 3 - 1) * 40}, opacity:0, duration:1.2, ease:"power1.in"}}, {tt + 0.55:.3f});')
    sfx(t, "pop2", 0.25)


# ================================================================= PIEZAS
def bubble(bid, x, y, w, who, text, col, side="l", z=8, fs=40):
    """Bocadillo de diálogo con el nombre de quien habla. Devuelve el nº de letras (para escribirlo)."""
    add(f'''<div id="{bid}" class="sb {side}" style="{css_box(x, y, w, None, z)}border-color:{col};opacity:0">
      <div class="who" style="background:{col}">{who}</div><div class="sbt" style="font-size:{fs}px">{chars(text, "kc")}</div></div>''')
    return len(text.replace(" ", ""))


def talk(cid, t0, t1):
    n = max(1, 2 * int((t1 - t0) / 0.24) - 1)
    js(f'tl.fromTo(Q("{cid}","mouth"), {{scaleY:1}}, {{scaleY:2.4, svgOrigin:"120 134", duration:0.12, yoyo:true, repeat:{n}, immediateRender:false}}, {t0:.3f});')


def say(bid, n, cid, t0, t1, from_x=0):
    js(f'tl.fromTo("#{bid}", {{opacity:0, scale:0.5, x:{from_x}}}, {{opacity:1, scale:1, x:0, duration:0.3, ease:"back.out(2)"}}, {t0 - 0.3:.3f});')
    sfx(t0 - 0.3, "pop", 0.25)
    js(f'typeOn("#{bid} .kc", {t0:.3f}, {t1:.3f});')
    talk(cid, t0, t1)


def tag_imaginado(r, x):
    add(f'<div id="ti{r}{x}" class="mile" data-layout-ignore style="{css_box(x - 260, ROAD[r] + 34, 520, 70, 2)}">CRUCE IMAGINADO</div>')


def building(bid, x, y, w, h, name, wall, win, sign_bg, sign_col, z=3):
    wins = "".join(f'<i class="win" style="left:{40 + c * ((w - 80) // 3)}px;top:{120 + r * 110}px;background:{win}"></i>'
                   for r in range(4) for c in range(3))
    add(f'''<div id="{bid}" class="bld" style="{css_box(x, y, w, h, z)}background:{wall}">
      <div class="bsign" style="background:{sign_bg};color:{sign_col}">{name}</div>{wins}<div class="bdoor"></div></div>''')


# ================================================================= MUNDO
def world():
    for r in range(4):
        for c in (0, 1):
            if (r, c) == (3, 0):
                continue
            add(f'<div class="room" data-layout-ignore style="{css_box(COLX[c] + 10, ROWS[r] + 120, CW - 20, CH - 150, 0)}"></div>')
    d = "M " + " L ".join(f"{x} {y}" for x, y in PTS)
    add(f'''<svg id="roadsvg" data-layout-ignore style="{css_box(0, 0, 2200, 5300, 1)}overflow:visible" viewBox="0 0 2200 5300">
      <defs><linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="5200">
        <stop offset="0" stop-color="#f97316"/><stop offset="0.5" stop-color="#db2777"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs>
      <path d="{d}" stroke="#262a35" stroke-width="54" fill="none" stroke-linejoin="round"/>
      <path d="{d}" stroke="rgba(255,255,255,0.18)" stroke-width="5" fill="none" stroke-dasharray="26 22" stroke-linejoin="round"/>
      <path id="road" d="{d}" stroke="url(#rb)" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>''')
    js(f'tl.set("#road", {{strokeDasharray:{TOTAL:.1f}, strokeDashoffset:{TOTAL:.1f}}}, 0);')
    for r, x in [(0, 1630), (1, 1630), (1, 570), (2, 570)]:
        tag_imaginado(r, x)


# ================================================================= MUNDO
def world():
    for r in range(4):
        for c in (0, 1):
            if (r, c) == (3, 0):
                continue
            add(f'<div class="room" data-layout-ignore style="{css_box(COLX[c] + 10, ROWS[r] + 120, CW - 20, CH - 150, 0)}"></div>')
    d = "M " + " L ".join(f"{x} {y}" for x, y in PTS)
    add(f'''<svg id="roadsvg" data-layout-ignore style="{css_box(0, 0, 2200, 5300, 1)}overflow:visible" viewBox="0 0 2200 5300">
      <defs><linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="5200">
        <stop offset="0" stop-color="#facc15"/><stop offset="0.5" stop-color="#22c55e"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient></defs>
      <path d="{d}" stroke="#262a35" stroke-width="54" fill="none" stroke-linejoin="round"/>
      <path d="{d}" stroke="rgba(255,255,255,0.18)" stroke-width="5" fill="none" stroke-dasharray="26 22" stroke-linejoin="round"/>
      <path id="road" d="{d}" stroke="url(#rb)" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>''')
    js(f'tl.set("#road", {{strokeDasharray:{TOTAL:.1f}, strokeDashoffset:{TOTAL:.1f}}}, 0);')


def chip(cid, x, y, ic, label, bg, col, z=8, fs=46):
    add(f'<div id="{cid}" class="pill" style="{css_box(x, y, None, None, z)}background:{bg};color:{col};font-size:{fs}px;opacity:0">'
        f'{icon(ic, fs, col, 2.6)} {label}</div>')


def coins(cid, x, base, n, z=6, w=150):
    """Montón de monedas (n monedas) apoyado en y=base."""
    html = "".join(f'<i class="coin" style="bottom:{k * 26}px"></i>' for k in range(n))
    add(f'<div id="{cid}" class="coins" data-layout-ignore style="{css_box(x, base - 26 * n - 40, w, 26 * n + 40, z)}">{html}</div>')


def pram(pid, x, y, z=6, sc=1.0):
    """Carrito de bebé con el bebé dentro (ojos grandes)."""
    add(f'''<div id="{pid}" class="pram" data-layout-ignore style="{css_box(x, y, 420 * sc, 380 * sc, z)}transform-origin:50% 100%">
      <svg viewBox="0 0 420 380" width="{420 * sc:.0f}" height="{380 * sc:.0f}" style="overflow:visible">
        <path d="M60 150 Q60 70 150 60 L150 170 Z" fill="#7c3aed"/>
        <rect x="50" y="160" width="300" height="120" rx="50" fill="#a78bfa"/>
        <circle cx="210" cy="150" r="56" fill="#f6d2b4"/>
        <circle cx="190" cy="146" r="13" fill="#fff"/><circle cx="232" cy="146" r="13" fill="#fff"/>
        <circle cx="192" cy="148" r="7" fill="#16161a"/><circle cx="234" cy="148" r="7" fill="#16161a"/>
        <path d="M198 174 Q210 182 222 174" stroke="#6a2e1e" stroke-width="5" fill="none" stroke-linecap="round"/>
        <path d="M350 180 L390 120" stroke="#475569" stroke-width="12" stroke-linecap="round"/>
        <circle cx="110" cy="320" r="40" fill="#1f2937" stroke="#94a3b8" stroke-width="10"/>
        <circle cx="290" cy="320" r="40" fill="#1f2937" stroke="#94a3b8" stroke-width="10"/>
      </svg></div>''')


# ================================================================= MUNDO
def world():
    for r in range(4):
        for c in (0, 1):
            add(f'<div class="room" data-layout-ignore style="{css_box(COLX[c] + 10, ROWS[r] + 120, CW - 20, CH - 150, 0)}"></div>')
    d = "M " + " L ".join(f"{x} {y}" for x, y in PTS)
    add(f'''<svg id="roadsvg" data-layout-ignore style="{css_box(0, 0, 2200, 5300, 1)}overflow:visible" viewBox="0 0 2200 5300">
      <defs><linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="5200">
        <stop offset="0" stop-color="#ef4444"/><stop offset="0.5" stop-color="#f8fafc"/><stop offset="1" stop-color="#1d4ed8"/></linearGradient></defs>
      <path d="{d}" stroke="#262a35" stroke-width="54" fill="none" stroke-linejoin="round"/>
      <path d="{d}" stroke="rgba(255,255,255,0.18)" stroke-width="5" fill="none" stroke-dasharray="26 22" stroke-linejoin="round"/>
      <path id="road" d="{d}" stroke="url(#rb)" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>''')
    js(f'tl.set("#road", {{strokeDasharray:{TOTAL:.1f}, strokeDashoffset:{TOTAL:.1f}}}, 0);')
    for r, x in [(1, 1630), (1, 570), (2, 570), (2, 1630), (3, 1630)]:
        tag_imaginado(r, x)


def sofa(sid, x, y, w=420, z=4, col="#7c2d12"):
    """Sofá en dos piezas: respaldo detrás del personaje (sid) y asiento + brazos delante (sid + 'f')."""
    add(f'''<div id="{sid}" class="sofa2" data-layout-ignore style="{css_box(x, y, w, 230, 3)}opacity:0">
      <i class="sb2" style="background:{col}"></i></div>''')
    add(f'''<div id="{sid}f" class="sofa2" data-layout-ignore style="{css_box(x, y, w, 230, 7)}opacity:0">
      <i class="ss" style="background:{col}"></i>
      <i class="sa l" style="background:{col}"></i><i class="sa r" style="background:{col}"></i></div>''')


def pitch(pid, x, y, w, h, z=1):
    add(f'''<div id="{pid}" class="pitch" data-layout-ignore style="{css_box(x, y, w, h, z)}">
      <i class="pl1"></i><i class="pl2"></i></div>''')


def stripes_pill(pid, x, y, text, z=9, fs=54):
    add(f'<div id="{pid}" class="spill" style="{css_box(x, y, None, None, z)}font-size:{fs}px;opacity:0"><span>{text}</span></div>')


def ico(iid, x, y, size, name, col, z=9, fill=None, sw=2.4):
    svg = icon(name, size, col, sw)
    if fill:
        svg = svg.replace("<svg", f'<svg fill="{fill}"')
    add(f'<div id="{iid}" data-layout-ignore style="{css_box(x, y, size, size, z)}opacity:0">{svg}</div>')


def title_card(tid, x, y, w, top, title, col, z=8, fs=60):
    add(f'''<div id="{tid}" class="tcard" style="{css_box(x, y, w, None, z)}border-color:{col};opacity:0">
      <div class="tct" style="color:{col}">{top}</div><div class="tcn" style="font-size:{fs}px">{title}</div></div>''')


# ================================================================= MUNDO
def world():
    for r in range(4):
        for c in (0, 1):
            add(f'<div class="room" data-layout-ignore style="{css_box(COLX[c] + 10, ROWS[r] + 120, CW - 20, CH - 150, 0)}"></div>')
    d = "M " + " L ".join(f"{x} {y}" for x, y in PTS)
    add(f'''<svg id="roadsvg" data-layout-ignore style="{css_box(0, 0, 2200, 5300, 1)}overflow:visible" viewBox="0 0 2200 5300">
      <defs><linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="5200">
        <stop offset="0" stop-color="#facc15"/><stop offset="0.5" stop-color="#a855f7"/><stop offset="1" stop-color="#22c55e"/></linearGradient></defs>
      <path d="{d}" stroke="#262a35" stroke-width="54" fill="none" stroke-linejoin="round"/>
      <path d="{d}" stroke="rgba(255,255,255,0.18)" stroke-width="5" fill="none" stroke-dasharray="26 22" stroke-linejoin="round"/>
      <path id="road" d="{d}" stroke="url(#rb)" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>''')
    js(f'tl.set("#road", {{strokeDasharray:{TOTAL:.1f}, strokeDashoffset:{TOTAL:.1f}}}, 0);')
    for r, x in [(0, 1630), (1, 1630), (1, 570), (2, 570), (2, 1630), (3, 1630)]:
        add(f'<div class="mile" data-layout-ignore style="{css_box(x - 260, ROAD[r] + 34, 520, 70, 2)}">OPINIÓN DE HUMOR</div>')


def urn(uid, x, y, z=4, w=240, h=260):
    add(f'<div id="{uid}" class="urn" data-layout-ignore style="{css_box(x, y, w, h, z)}opacity:0"><i class="slot"></i><b>URNA</b></div>')


def ballot(bid, x, y, party, z=9, fs=56):
    add(f'<div id="{bid}" class="ballot" style="{css_box(x, y, 300, 190, z)}opacity:0"><i>PAPELETA</i><b style="font-size:{fs}px">{party}</b></div>')


def vote_frame(row, col, cid, kind, name, party, t_name, t_party, ux=640, cx=260, sc=1.2, fs=56):
    """Encuadre de un votante: nombre, papeleta con el partido y la urna. Devuelve (fx, fy, fl)."""
    fx, fy, fw, fh = F(row, col)
    fl = floor(row)
    add(f'<div id="{cid}-n" class="vname" style="{css_box(fx + 40, fy + 40, None, None, 8)}opacity:0">{name}</div>')
    urn(f"{cid}-u", fx + ux, fl - 270)
    add(character(cid, kind, fx + cx, fl, sc, z=6))
    ballot(f"{cid}-b", fx + ux - 30, fy + 220, party, fs=fs)
    js(f'tl.fromTo("#{cid}-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35, ease:"power3.out"}}, {t_name - 0.1:.3f});')
    js(f'tl.fromTo("#{cid}", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(2)"}}, {t_name:.3f});')
    js(f'tl.fromTo("#{cid}-u", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.35}}, {t_name + 0.1:.3f});')
    life(cid, 0, G.DUR, sum(map(ord, cid)) % 9 + 1)
    # la papeleta aparece con el partido y luego cae dentro de la urna
    js(f'tl.fromTo("#{cid}-b", {{opacity:0, scale:0.3, rotation:-15}}, {{opacity:1, scale:1, rotation:-3, duration:0.35, ease:"back.out(2.4)"}}, {t_party - 0.15:.3f});')
    sfx(t_party - 0.1, "pop", 0.35)
    return fx, fy, fl


def drop_ballot(cid, t, fl, fy):
    js(f'tl.to("#{cid}-b", {{y:{fl - 300 - (fy + 220)}, scale:0.45, rotation:0, duration:0.45, ease:"power2.in"}}, {t:.3f}); tl.to("#{cid}-b", {{opacity:0, duration:0.15}}, {t + 0.45:.3f});')
    js(f'tl.to("#{cid}-u", {{y:8, duration:0.08, yoyo:true, repeat:1}}, {t + 0.45:.3f});')
    sfx(t + 0.45, "papel", 0.35)


# ================================================================= GANCHO
def scene_hook():
    fx, fy, fw, fh = F(0, 0)
    fl = floor(0)
    building("bA", fx + 60, fy + 330, 420, 680, "DESENGAÑO 21", "#8a4b2f", "#fcd34d", "#fef3c7", "#7c2d12", z=3)
    urn("u0", fx + 560, fl - 380, z=5, w=340, h=360)
    add(f'<div id="vq" class="vq" style="{css_box(fx + 580, fy + 300, 300, 200, 9)}opacity:0">¿?</div>')
    for k in range(5):
        add(f'<div id="pb{k}x" class="ballot mini" style="{css_box(fx + 520 + (k % 3) * 120, fy + 170 + (k // 3) * 90, 120, 76, 8)}opacity:0"></div>')
    add(f'<div id="hum" class="stampbox" style="{css_box(fx + 130, fy + 520, 700, 150, 11)}opacity:0;font-size:76px">OPINIÓN DE HUMOR</div>')
    cam(0, F(0, 0), whoosh=False)
    # primer segundo: la urna cae en el portal y llueven papeletas
    js('tl.fromTo("#u0", {opacity:1, y:-800}, {opacity:1, y:0, duration:0.4, ease:"power3.in"}, 0);')
    js('tl.to("#u0", {keyframes:[{scaleY:0.88, scaleX:1.06, duration:0.08},{scaleY:1, scaleX:1, duration:0.12}], transformOrigin:"50% 100%"}, 0.4);')
    sfx(0.0, "whoosh", 0.4)
    sfx(0.4, "golpe-climax", 0.5)
    shake(0.4, 20)
    js('tl.fromTo("#bA", {opacity:0, x:-200}, {opacity:1, x:0, duration:0.45, ease:"power3.out"}, 0.1);')
    for k in range(5):
        js(f'tl.fromTo("#pb{k}x", {{opacity:1, y:-500, rotation:{(-1) ** k * 30}}}, {{opacity:1, y:{fl - 380 - (fy + 170 + (k // 3) * 90)}, rotation:0, duration:0.5, ease:"power2.in"}}, {0.55 + k * 0.12:.2f});')
        js(f'tl.to("#pb{k}x", {{opacity:0, duration:0.1}}, {1.05 + k * 0.12:.2f});')
    sfx(0.9, "papel", 0.3)
    t_viv, t_opi, t_eh = P("viva"), P("opinion"), P("eh")
    pop("#vq", t_viv - 0.6, sound="pop2")
    js(f'tl.to("#vq", {{opacity:0, duration:0.2}}, {t_opi - 0.2:.3f});')
    stamp("#hum", t_opi - 0.1, rot=-5)
    js(f'tl.to("#hum", {{rotation:-1, duration:0.1, yoyo:true, repeat:3}}, {t_eh:.3f});')


# ================================================================= LOS VOTANTES
def scene_concha():
    t_c, t_v = P("concha"), P("vox")
    travel(t_c - 0.35, F(0, 1), 0, 1630, dur=0.6)
    fx, fy, fl = vote_frame(0, 1, "co", "vecina2", "CONCHA", "VOX", t_c, t_v)
    ico("gvl", fx + 120, fy + 300, 140, "gavel", "#a16207", z=8)
    t_ord, t_tra, t_man = P("orden"), P("tradicion"), P("mano")
    add(f'<div id="ot" class="pill" style="{css_box(fx + 60, fy + 470, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">ORDEN · TRADICIÓN</div>')
    pop("#ot", t_ord - 0.1, sound="pop2")
    js(f'tl.fromTo("#gvl", {{opacity:0, rotation:-60}}, {{opacity:1, rotation:0, duration:0.3, ease:"back.out(3)"}}, {t_man - 0.2:.3f}); tl.to("#gvl", {{rotation:-35, duration:0.1, yoyo:true, repeat:3}}, {t_man + 0.15:.3f});')
    sfx(t_man + 0.15, "madera", 0.4)
    js(f'point("co", "R", {t_man:.3f}, {t_man + 0.9:.3f}, -60);')
    drop_ballot("co", E("vecinos") - 0.3, fl, fy)


def scene_paloma():
    t_p, t_pp = P("paloma"), P("pp")
    travel(t_p - 0.35, F(1, 1), 1, 1630, dur=0.6)
    fx, fy, fl = vote_frame(1, 1, "pa", "paloma", "PALOMA", "PP", t_p, t_pp, fs=72)
    add(f'<div id="frm" class="pframe" style="{css_box(fx + 60, fy + 320, 260, 300, 8)}opacity:0">'
        f'<div class="pfin">{character("jn", "juan", 130, 330, 0.6, z=1)}</div></div>')
    for k, (x, y) in enumerate([(70, 300), (300, 290)]):
        ico(f"ph{k}", fx + x, fy + y, 70, "heart", "#ef4444", z=9, fill="#fca5a5")
    t_fam, t_jua, t_mas = P("familia"), P("juan"), P("mas")
    js(f'tl.fromTo("#frm", {{opacity:0, rotation:-10, scale:0.5}}, {{opacity:1, rotation:-4, scale:1, duration:0.4, ease:"back.out(2)"}}, {t_fam - 0.1:.3f});')
    sfx(t_fam, "pop2", 0.3)
    for k in range(2):
        js(f'tl.fromTo("#ph{k}", {{opacity:0, scale:0.3}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(3)"}}, {t_jua + k * 0.12:.3f}); tl.to("#ph{k}", {{scale:1.25, duration:0.15, yoyo:true, repeat:3}}, {t_jua + 0.35:.3f});')
    js(f'jump("pa", {t_jua:.3f}, 30);')
    drop_ballot("pa", t_mas - 0.1, fl, fy)


def scene_lucia():
    t_l, t_ps = P("lucia"), P("psoe")
    travel(t_l - 0.35, F(1, 0), 1, 570, dur=0.6)
    fx, fy, fl = vote_frame(1, 0, "lu", "lucia", "LUCÍA", "PSOE", t_l, t_ps, fs=72)
    ico("scl", fx + 90, fy + 300, 170, "scale", "#e2e8f0", z=8)
    add(f'<div id="tm" class="pill" style="{css_box(fx + 50, fy + 500, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">TÉRMINO MEDIO</div>')
    t_sen, t_mod, t_ter, t_med = P("sensata"), P("moderada"), P("termino"), P("medio")
    js(f'tl.fromTo("#scl", {{opacity:0, y:-60}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(2)"}}, {t_sen:.3f});')
    js(f'tl.to("#scl", {{rotation:12, duration:0.25, yoyo:true, repeat:1}}, {t_mod:.3f}); tl.to("#scl", {{rotation:-12, duration:0.25, yoyo:true, repeat:1}}, {t_mod + 0.5:.3f});')
    pop("#tm", t_ter - 0.1, sound="check")
    js(f'tilt("lu", {t_sen:.3f});')
    drop_ballot("lu", t_med + 0.1, fl, fy)


def scene_mauri_isabel():
    fx, fy, fw, fh = F(2, 0)
    fl = floor(2)
    t_m, t_fa = P("mauri"), P("frente")
    travel(t_m - 0.35, F(2, 0), 2, 570, dur=0.6)
    add(f'<div id="mi-n" class="vname" style="{css_box(fx + 40, fy + 40, None, None, 8)}opacity:0">MAURI</div>')
    add(f'<div id="is-n" class="vname" style="{css_box(fx + 400, fy + 40, None, None, 8)}opacity:0">+ ISABEL</div>')
    urn("mi-u", fx + 380, fl - 270)
    add(character("mi", "mauri", fx + 180, fl, 1.15, z=6))
    add(character("isa", "isabel", fx + 790, fl, 1.15, z=6))
    ballot("mi-b", fx + 330, fy + 220, "FRENTE<br>AMPLIO", fs=46)
    ico("meg", fx + 230, fy + 520, 130, "megaphone", "#facc15", z=8)
    ico("ppr", fx + 40, fy + 380, 120, "party-popper", "#f472b6", z=8)
    add(f'<div id="pnc" class="pancarta" style="{css_box(fx + 30, fy + 200, 280, 130, 8)}opacity:0">¡A VOTAR!</div>')
    for k in range(10):
        add(f'<i id="cf{k}" class="confe" data-layout-ignore style="{css_box(fx + 80 + k * 80, fy + 200, 22, 22, 10)}background:{["#f472b6", "#facc15", "#38bdf8", "#4ade80"][k % 4]};opacity:0"></i>')
    for k, (x, y) in enumerate([(700, 360), (840, 420)]):
        ico(f"fw{k}", fx + x, fy + y, 90, "flower", "#f472b6", z=8, fill="#fbcfe8")
    js(f'tl.fromTo("#mi-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35}}, {t_m - 0.1:.3f});')
    js(f'tl.fromTo("#mi", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(2)"}}, {t_m:.3f}); tl.fromTo("#mi-u", {{opacity:0}}, {{opacity:1, duration:0.3}}, {t_m + 0.1:.3f});')
    life("mi", 0, G.DUR, 3)
    js(f'tl.fromTo("#mi-b", {{opacity:0, scale:0.3, rotation:-15}}, {{opacity:1, scale:1, rotation:-3, duration:0.35, ease:"back.out(2.4)"}}, {t_fa - 0.15:.3f});')
    sfx(t_fa - 0.1, "pop", 0.35)
    t_pan, t_con, t_meg = P("pancarta"), P("confeti"), P("megafono")
    pop("#pnc", t_pan - 0.1, sound="pop2")
    js(f'tl.to("#pnc", {{rotation:6, duration:0.15, yoyo:true, repeat:5}}, {t_pan + 0.3:.3f});')
    pop("#ppr", t_con - 0.1, sound=None)
    for k in range(10):
        js(f'tl.fromTo("#cf{k}", {{opacity:1, y:0, rotation:0}}, {{y:{300 + (k % 3) * 120}, rotation:{180 + k * 40}, opacity:0, duration:1.2, ease:"power1.in", immediateRender:false}}, {t_con + k * 0.04:.3f});')
    sfx(t_con, "pop2", 0.35)
    js(f'tl.fromTo("#meg", {{opacity:0, scale:0.4}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(3)"}}, {t_meg - 0.1:.3f}); tl.to("#meg", {{scale:1.15, duration:0.1, yoyo:true, repeat:5}}, {t_meg + 0.25:.3f});')
    js(f'jump("mi", {t_meg:.3f}, 40);')
    # Isabel, la Hierbas: también Frente Amplio
    t_i, t_tam, t_man = P("isabel"), P("tambien"), P("manera")
    js(f'tl.to("#pnc, #ppr, #meg", {{opacity:0.25, duration:0.3}}, {t_i - 0.3:.3f});')
    js(f'tl.fromTo("#is-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35}}, {t_i - 0.1:.3f});')
    js(f'tl.fromTo("#isa", {{opacity:0, x:120}}, {{opacity:1, x:0, duration:0.4, ease:"back.out(2)"}}, {t_i:.3f});')
    life("isa", 0, G.DUR, 4)
    for k in range(2):
        js(f'tl.fromTo("#fw{k}", {{opacity:0, scale:0.3, rotation:-60}}, {{opacity:1, scale:1, rotation:0, duration:0.35, ease:"back.out(3)"}}, {t_tam + k * 0.15:.3f}); tl.to("#fw{k}", {{rotation:20, duration:0.3, yoyo:true, repeat:3}}, {t_man:.3f});')
    sfx(t_tam, "pop2", 0.3)
    js(f'tl.to("#mi-b", {{y:{fl - 300 - (fy + 220)}, scale:0.45, rotation:0, duration:0.45, ease:"power2.in"}}, {t_man - 0.3:.3f}); tl.to("#mi-b", {{opacity:0, duration:0.15}}, {t_man + 0.15:.3f});')
    sfx(t_man + 0.15, "papel", 0.35)


def scene_vicenta():
    t_v, t_pa = P("vicenta"), P("pacma")
    travel(t_v - 0.35, F(2, 1), 2, 1630, dur=0.6)
    fx, fy, fl = vote_frame(2, 1, "vi", "vicenta", "VICENTA", "PACMA", t_v, t_pa, fs=64)
    ico("bug", fx + 300, fy + 420, 80, "bug", "#94a3b8", z=9)
    ico("hrt", fx + 160, fy + 320, 90, "heart", "#ef4444", z=9, fill="#fca5a5")
    t_inc, t_dan, t_mos = P("incapaz"), P("dano"), P("mosca")
    js(f'tl.fromTo("#bug", {{opacity:0, x:-120, y:60}}, {{opacity:1, x:0, y:0, duration:0.5}}, {t_inc - 0.2:.3f});')
    js(f'tl.to("#bug", {{keyframes:[{{x:-80, y:-40}}, {{x:-140, y:40}}, {{x:-40, y:-80}}, {{x:-100, y:0}}], duration:2.0, ease:"sine.inOut"}}, {t_inc + 0.4:.3f});')
    js(f'tilt("vi", {t_dan:.3f});')
    pop("#hrt", t_mos - 0.1, sound="pop2")
    drop_ballot("vi", E("mosca") + 0.1, fl, fy)


def scene_marisa():
    t_m = P("marisa")
    travel(t_m - 0.4, F(3, 1), 3, 1630, dur=0.6)
    fx, fy, fw, fh = F(3, 1)
    fl = floor(3)
    add(f'<div id="ma-n" class="vname" style="{css_box(fx + 40, fy + 40, None, None, 8)}opacity:0">MARISA</div>')
    urn("ma-u", fx + 620, fl - 270)
    add(character("ma", "vecina1", fx + 280, fl, 1.2, z=6))
    add(f'<div id="cig" data-layout-ignore style="{css_box(fx + 380, fl - 330, 110, 110, 8)}opacity:0">{icon("cigarette", 110, "#e2e8f0", 2.4)}</div>')
    for k in range(3):
        add(f'<i id="smk{k}" class="smoke" data-layout-ignore style="{css_box(fx + 430 + k * 20, fl - 380, 70, 70, 8)}opacity:0"></i>')
    ico("lck", fx + 680, fl - 410, 130, "lock", "#facc15", z=8)
    add(f'<div id="nov" class="stampbox" style="{css_box(fx + 240, fy + 300, 480, 150, 11)}opacity:0;font-size:90px">NO VOTA</div>')
    add(f'<div id="nin" class="pill" style="{css_box(fx + 220, fy + 200, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">PARTIDOS «PRO-FUMAR»: 0</div>')
    js(f'tl.fromTo("#ma-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35}}, {t_m - 0.1:.3f});')
    js(f'tl.fromTo("#ma", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(2)"}}, {t_m:.3f}); tl.fromTo("#ma-u", {{opacity:0}}, {{opacity:1, duration:0.3}}, {t_m + 0.1:.3f});')
    life("ma", 0, G.DUR, 5)
    t_fum, t_qui, t_nin, t_nov = P("fumar"), P("quisiera"), P("ninguno"), P("vota", 2)
    js(f'tl.fromTo("#cig", {{opacity:0, scale:0.4}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(2.5)"}}, {t_fum - 0.2:.3f});')
    for k in range(3):
        js(f'tl.fromTo("#smk{k}", {{opacity:0.8, y:0, scale:0.5}}, {{opacity:0, y:-160, scale:1.6, duration:1.4, repeat:1}}, {t_fum + k * 0.3:.3f});')
    sfx(t_fum, "whoosh-corto", 0.2)
    pop("#nin", t_nin - 0.3, sound="pop2")
    js(f'tl.fromTo("#lck", {{opacity:0, y:-160}}, {{opacity:1, y:0, duration:0.4, ease:"bounce.out"}}, {t_nin:.3f});')
    sfx(t_nin + 0.3, "click", 0.4)
    stamp("#nov", t_nov - 0.6, rot=-8)
    js(f'tl.to(Q("ma","head"), {{rotation:-14, svgOrigin:PIV.head, duration:0.3}}, {t_nov:.3f});')


# ================================================================= ENCUESTA
OPTS = [("DE ACUERDO", "#22c55e"), ("NI DE BROMA", "#ef4444"), ("DEPENDE DEL VECINO", "#a855f7")]


def scene_final():
    fx, fy, fw, fh = F(3, 0)
    rows = "".join(f'<div class="poll" style="top:{150 + k * 100}px"><span>{n}</span><i id="pv{k}" style="background:{c}"></i></div>'
                   for k, (n, c) in enumerate(OPTS))
    add(f'''<div id="pollc" class="card" style="{css_box(fx + 40, fy + 220, 880, 500, 6)}background:#fff;opacity:0">
      <div class="polh">{icon("message-circle", 54, INK, 2.6)} ¿ESTÁS DE ACUERDO?</div>{rows}</div>''')
    cta = "Mi favorito votaría…"
    add(f'''<div id="cbx" class="card" style="{css_box(fx + 40, fy + 760, 880, 170, 6)}background:#fff;opacity:0">
      <div id="ctt" class="ctt">{chars(cta, "kc")}</div><div id="pub" class="pubb">Publicar</div></div>''')
    add(f'<div id="cur" data-layout-ignore style="{css_box(fx + 800, fy + 880, 90, 90, 12)}opacity:0">{icon("mouse-pointer-2", 90, "#fff", 2.4).replace("<svg", "<svg fill=\"#0f1115\"")}</div>')
    t_est, t_acu, t_fav, t_leo, t_com = P("estas"), P("acuerdo"), P("favorito"), P("leo"), P("comentarios")
    travel(t_est + 0.1, F(3, 0), 3, 570, dur=0.5)
    slide_in("#pollc", t_est + 0.4, dy=-60)
    js('tl.set("[id^=pv]", {scaleX:0, transformOrigin:"0% 50%"}, 0);')
    for k, w in enumerate([0.7, 0.45, 0.85]):
        js(f'tl.to("#pv{k}", {{scaleX:{w}, duration:0.35, ease:"back.out(1.6)"}}, {t_acu + k * 0.12:.3f});')
    sfx(t_acu, "pop2", 0.25)
    slide_in("#cbx", t_fav - 0.4, dy=60, sound=None)
    type_on("#ctt .kc", len(cta), t_fav - 0.2, t_com + 0.3)
    js(f'tl.fromTo("#cur", {{opacity:0, x:160, y:160}}, {{opacity:1, x:0, y:0, duration:0.4}}, {t_leo:.3f});')
    js(f'tl.to("#cur", {{scale:0.85, duration:0.08, yoyo:true, repeat:1}}, {t_com + 0.4:.3f}); tl.to("#pub", {{scale:0.9, backgroundColor:"#166534", duration:0.1, yoyo:true, repeat:1}}, {t_com + 0.4:.3f});')
    sfx(t_com + 0.4, "click", 0.5)
    cam(E("comentarios") + 0.1, (0, 100, 2200, 5200), dur=0.6, box=dict(x=60, y=390, w=960, h=1100))


CSS = """
.room {{ background:rgba(255,255,255,0.025); border:4px solid rgba(255,255,255,0.07); border-radius:40px; }}
.mile {{ border-radius:999px; background:#0f172a; border:6px solid #fff; color:#fff; font:900 40px {FONT}; text-align:center; line-height:58px; white-space:nowrap; }}
.stampbox {{ font:900 100px {FONT}; color:{BAD}; border:12px solid {BAD}; border-radius:26px; background:rgba(255,255,255,0.94);
  display:flex; align-items:center; justify-content:center; letter-spacing:-2px; white-space:nowrap; }}
.bld {{ border-radius:18px 18px 0 0; border:8px solid rgba(0,0,0,0.25); overflow:hidden; }}
.bsign {{ position:absolute; left:20px; right:20px; top:24px; height:70px; border-radius:14px; font:900 38px {FONT}; text-align:center; line-height:70px; white-space:nowrap; letter-spacing:-1px; }}
.win {{ position:absolute; width:70px; height:80px; border-radius:8px; opacity:0.9; }}
.bdoor {{ position:absolute; left:50%; bottom:0; width:110px; height:130px; margin-left:-55px; background:#0b0c10; border-radius:55px 55px 0 0; }}
.urn {{ border-radius:20px; background:rgba(186,230,253,0.22); border:8px solid #bae6fd; }}
.urn .slot {{ position:absolute; left:50%; top:-8px; width:110px; height:16px; margin-left:-55px; background:#0b1220; border-radius:8px; }}
.urn b {{ position:absolute; left:0; right:0; bottom:20px; text-align:center; font:900 40px {FONT}; color:#e0f2fe; }}
.ballot {{ border-radius:10px; background:#fff; border:4px solid #cbd5e1; box-shadow:0 14px 30px rgba(0,0,0,0.45); display:flex; flex-direction:column; align-items:center; justify-content:center; }}
.ballot i {{ font:800 22px {FONT}; color:#64748b; font-style:normal; letter-spacing:4px; }}
.ballot b {{ font-weight:900; color:{INK}; line-height:1.02; text-align:center; }}
.ballot.mini {{ box-shadow:none; }}
.vq {{ font:900 170px {FONT}; color:{ACC}; text-align:center; line-height:200px; text-shadow:0 10px 0 #b45309; }}
.vname {{ font:900 96px {FONT}; color:#fff; letter-spacing:-2px; white-space:nowrap; }}
.pframe {{ border-radius:12px; background:#fde68a; border:14px solid #a16207; overflow:hidden; }}
.pfin {{ position:absolute; left:0; top:0; width:260px; height:300px; }}
.pancarta {{ border-radius:10px; background:#fff; border:6px solid #a855f7; font:900 50px {FONT}; color:#7e22ce; text-align:center; line-height:118px; }}
.confe {{ border-radius:4px; }}
.smoke {{ border-radius:50%; background:radial-gradient(circle,rgba(226,232,240,0.7),rgba(226,232,240,0) 70%); }}
.polh svg {{ flex:none; }}
.polh {{ position:absolute; left:40px; right:40px; top:40px; display:flex; align-items:center; gap:18px; font:900 50px {FONT}; color:{INK}; white-space:nowrap; }}
.poll {{ position:absolute; left:40px; right:40px; height:76px; display:flex; align-items:center; gap:20px; }}
.poll span {{ width:470px; flex:none; font:900 42px {FONT}; color:{INK}; white-space:nowrap; }}
.poll i {{ flex:1; height:44px; border-radius:22px; }}
.ctt {{ position:absolute; left:40px; top:52px; font:800 52px {FONT}; color:{INK}; white-space:nowrap; }}
.pubb {{ position:absolute; right:30px; top:40px; padding:12px 40px; border-radius:999px; background:{GOOD_BG}; color:#fff; font:900 56px {FONT}; }}
"""


def build():
    world()
    scene_hook()
    scene_concha()
    scene_paloma()
    scene_lucia()
    scene_mauri_isabel()
    scene_vicenta()
    scene_marisa()
    scene_final()
