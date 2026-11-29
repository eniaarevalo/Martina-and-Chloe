"""Escenas del vídeo «¿Qué votaría cada vecino de La que se avecina?» (OPINIÓN DE HUMOR). Un solo mundo: camino en zigzag
de 5 filas (la urna en Montepinar -> Recio y Berta -> Maite -> Pastor -> Javi -> Judith -> Fermín -> Araceli -> Estela -> encuesta)."""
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


# ================================================================= MUNDO (5 filas)
PTS = PTS + [(L_X, ROAD[4]), (R_X, ROAD[4])]
SEG = [math.dist(PTS[i], PTS[i + 1]) for i in range(len(PTS) - 1)]
TOTAL = sum(SEG)


def world():
    for r in range(5):
        for c in (0, 1):
            add(f'<div class="room" data-layout-ignore style="{css_box(COLX[c] + 10, ROWS[r] + 120, CW - 20, CH - 150, 0)}"></div>')
    d = "M " + " L ".join(f"{x} {y}" for x, y in PTS)
    add(f'''<svg id="roadsvg" data-layout-ignore style="{css_box(0, 0, 2200, 6600, 1)}overflow:visible" viewBox="0 0 2200 6600">
      <defs><linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="6500">
        <stop offset="0" stop-color="#0ea5e9"/><stop offset="0.5" stop-color="#a855f7"/><stop offset="1" stop-color="#facc15"/></linearGradient></defs>
      <path d="{d}" stroke="#262a35" stroke-width="54" fill="none" stroke-linejoin="round"/>
      <path d="{d}" stroke="rgba(255,255,255,0.18)" stroke-width="5" fill="none" stroke-dasharray="26 22" stroke-linejoin="round"/>
      <path id="road" d="{d}" stroke="url(#rb)" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>''')
    js(f'tl.set("#road", {{strokeDasharray:{TOTAL:.1f}, strokeDashoffset:{TOTAL:.1f}}}, 0);')
    for r, x in [(0, 1630), (1, 1630), (1, 570), (2, 570), (2, 1630), (3, 1630), (3, 570), (4, 570)]:
        add(f'<div class="mile" data-layout-ignore style="{css_box(x - 260, ROAD[r] + 34, 520, 70, 2)}">OPINIÓN DE HUMOR</div>')


# ================================================================= GANCHO
def scene_hook():
    fx, fy, fw, fh = F(0, 0)
    fl = floor(0)
    building("bB", fx + 60, fy + 330, 420, 680, "MONTEPINAR", "#e2e8f0", "#38bdf8", "#0f766e", "#fff", z=3)
    urn("u0", fx + 560, fl - 380, z=5, w=340, h=360)
    add(f'<div id="vq" class="vq" style="{css_box(fx + 580, fy + 300, 300, 200, 9)}opacity:0">¿?</div>')
    for k in range(5):
        add(f'<div id="pb{k}x" class="ballot mini" style="{css_box(fx + 520 + (k % 3) * 120, fy + 170 + (k // 3) * 90, 120, 76, 8)}opacity:0"></div>')
    add(f'<div id="hum" class="stampbox" style="{css_box(fx + 130, fy + 520, 700, 150, 11)}opacity:0;font-size:76px">OPINIÓN DE HUMOR</div>')
    cam(0, F(0, 0), whoosh=False)
    js('tl.fromTo("#u0", {opacity:1, y:-800}, {opacity:1, y:0, duration:0.4, ease:"power3.in"}, 0);')
    js('tl.to("#u0", {keyframes:[{scaleY:0.88, scaleX:1.06, duration:0.08},{scaleY:1, scaleX:1, duration:0.12}], transformOrigin:"50% 100%"}, 0.4);')
    sfx(0.0, "whoosh", 0.4)
    sfx(0.4, "golpe-climax", 0.5)
    shake(0.4, 20)
    js('tl.fromTo("#bB", {opacity:0, x:-200}, {opacity:1, x:0, duration:0.45, ease:"power3.out"}, 0.1);')
    for k in range(5):
        js(f'tl.fromTo("#pb{k}x", {{opacity:1, y:-500, rotation:{(-1) ** k * 30}}}, {{opacity:1, y:{fl - 380 - (fy + 170 + (k // 3) * 90)}, rotation:0, duration:0.5, ease:"power2.in"}}, {0.55 + k * 0.12:.2f});')
        js(f'tl.to("#pb{k}x", {{opacity:0, duration:0.1}}, {1.05 + k * 0.12:.2f});')
    sfx(0.9, "papel", 0.3)
    t_mon, t_opi, t_eh = P("montepinar"), P("opinion"), P("eh")
    pop("#vq", t_mon - 0.3, sound="pop2")
    js(f'tl.to("#vq", {{opacity:0, duration:0.2}}, {t_opi - 0.2:.3f});')
    stamp("#hum", t_opi - 0.1, rot=-5)
    js(f'tl.to("#hum", {{rotation:-1, duration:0.1, yoyo:true, repeat:3}}, {t_eh:.3f});')


# ================================================================= RECIO Y BERTA
def scene_recio_berta():
    t_a, t_v = P("antonio"), P("vox")
    travel(t_a - 0.35, F(0, 1), 0, 1630, dur=0.6)
    fx, fy, fl = vote_frame(0, 1, "rc", "recio", "RECIO", "VOX", t_a, t_v, ux=620, cx=230, sc=1.15, fs=64)
    ico("hg", fx + 380, fy + 330, 120, "hourglass", "#facc15", z=8)
    add(f'<div id="fal" class="pill" style="{css_box(fx + 330, fy + 470, None, None, 9)}background:#fff;color:{INK};font-size:42px;opacity:0">«POR ÉL… FALANGE»</div>')
    t_aun, t_fal = P("aunque"), P("falange")
    js(f'tl.fromTo("#hg", {{opacity:0, scale:0.4}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(2.5)"}}, {t_aun:.3f}); tl.to("#hg", {{rotation:180, duration:0.5, repeat:1, repeatDelay:0.1}}, {t_aun + 0.3:.3f});')
    pop("#fal", t_fal - 0.1, sound="pop2")
    js(f'tilt("rc", {t_fal:.3f});')
    drop_ballot("rc", E("falange") + 0.1, fl, fy)
    # Berta en el mismo encuadre
    t_b, t_pp, t_tra, t_pac = P("berta"), P("pp"), P("tranquilidad"), P("pacto")
    js(f'tl.to("#rc-n, #fal, #hg", {{opacity:0, duration:0.25}}, {t_b - 0.3:.3f});')
    add(f'<div id="be-n" class="vname" style="{css_box(fx + 40, fy + 40, None, None, 8)}opacity:0">RECIO + BERTA</div>')
    add(character("be", "berta", fx + 440, fl, 1.1, z=6))
    ballot("be-b", fx + 590, fy + 220, "PP", fs=72)
    ico("hsk", fx + 250, fy + 360, 150, "handshake", "#facc15", z=9)
    add(f'<div id="pac" class="pill" style="{css_box(fx + 220, fy + 530, None, None, 9)}background:#22c55e;color:#fff;font-size:52px;opacity:0">PACTO</div>')
    js(f'tl.fromTo("#be-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35}}, {t_b - 0.1:.3f});')
    js(f'tl.fromTo("#be", {{opacity:0, x:120}}, {{opacity:1, x:0, duration:0.4, ease:"back.out(2)"}}, {t_b:.3f});')
    life("be", 0, G.DUR, 2)
    js(f'tl.fromTo("#be-b", {{opacity:0, scale:0.3, rotation:-15}}, {{opacity:1, scale:1, rotation:-3, duration:0.35, ease:"back.out(2.4)"}}, {t_pp - 0.15:.3f});')
    sfx(t_pp - 0.1, "pop", 0.35)
    js(f'tl.to(Q("rc","head"), {{rotation:8, svgOrigin:PIV.head, duration:0.3}}, {t_tra:.3f}); tl.to(Q("be","head"), {{rotation:-8, svgOrigin:PIV.head, duration:0.3}}, {t_tra:.3f});')
    js(f'tl.to(Q("rc","armR"), {{rotation:-40, svgOrigin:PIV.armR, duration:0.3, ease:"back.out(2)"}}, {t_pac - 0.2:.3f}); tl.to(Q("be","armL"), {{rotation:40, svgOrigin:PIV.armL, duration:0.3, ease:"back.out(2)"}}, {t_pac - 0.2:.3f});')
    js(f'tl.fromTo("#hsk", {{opacity:0, scale:0.3}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(3)"}}, {t_pac - 0.1:.3f});')
    pop("#pac", t_pac + 0.1, sound="check")
    js(f'tl.to("#be-b", {{y:{fl - 300 - (fy + 220)}, x:30, scale:0.45, rotation:0, duration:0.45, ease:"power2.in"}}, {E("seguro") + 0.1:.3f}); tl.to("#be-b", {{opacity:0, duration:0.15}}, {E("seguro") + 0.55:.3f});')
    sfx(E("seguro") + 0.55, "papel", 0.35)


def scene_maite():
    t_m, t_pp = P("maite"), P("pp", 2)
    travel(t_m - 0.35, F(1, 1), 1, 1630, dur=0.6)
    fx, fy, fl = vote_frame(1, 1, "mt", "maite", "MAITE", "PP", t_m, t_pp, ux=660, cx=420, sc=1.15, fs=72)
    add(character("be2", "berta", fx + 180, fl, 1.1, z=5))
    add(f'<div id="cola" class="pill" style="{css_box(fx + 60, fy + 470, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">¡YO ESTABA ANTES!</div>')
    t_dis, t_ber, t_lle, t_urn = P("discutiria"), P("berta", 2), P("llego"), P("urna")
    js(f'tl.fromTo("#be2", {{opacity:0, x:-120}}, {{opacity:1, x:0, duration:0.35}}, {t_ber - 0.2:.3f});')
    life("be2", 0, G.DUR, 3)
    js(f'tl.to("#be2", {{x:40, duration:0.12, yoyo:true, repeat:5}}, {t_lle - 0.2:.3f}); tl.to("#mt", {{x:-40, duration:0.12, yoyo:true, repeat:5}}, {t_lle - 0.2:.3f});')
    pop("#cola", t_dis, sound="pop2")
    sfx(t_lle, "golpe", 0.3)
    drop_ballot("mt", t_urn - 0.1, fl, fy)


def scene_pastor():
    t_e, t_ps = P("enrique"), P("psoe")
    travel(t_e - 0.35, F(1, 0), 1, 570, dur=0.6)
    fx, fy, fl = vote_frame(1, 0, "ps", "pastor", "PASTOR", "PSOE", t_e, t_ps, fs=72)
    add(f'<div id="alc" class="pill" style="{css_box(fx + 50, fy + 200, None, None, 9)}background:#1e3a8a;color:#fff;font-size:44px;opacity:0">EXALCALDE</div>')
    for k in range(6):
        add(f'<div id="rg{k}" class="regl" data-layout-ignore style="{css_box(fx + 330, fl - 120 - k * 34, 200, 30, 7)}opacity:0"></div>')
    add(f'<div id="rgl" class="pill" style="{css_box(fx + 400, fl - 360, None, None, 9)}background:#fff;color:{INK};font-size:38px;opacity:0">REGLAMENTO ELECTORAL</div>')
    t_alc, t_lee, t_reg, t_ent = P("alcalde"), P("leeria"), P("reglamento"), P("entero")
    pop("#alc", t_alc - 0.1, sound="check")
    for k in range(6):
        js(f'tl.fromTo("#rg{k}", {{opacity:0, y:-80}}, {{opacity:1, y:0, duration:0.18, ease:"back.out(2)"}}, {t_lee + k * 0.1:.3f});')
    sfx(t_lee, "papel", 0.3)
    pop("#rgl", t_reg - 0.1, sound=None)
    js(f'tl.to(Q("ps","head"), {{rotation:-10, svgOrigin:PIV.head, duration:0.3}}, {t_ent:.3f});')
    drop_ballot("ps", E("entero") + 0.05, fl, fy)


def scene_javi():
    t_j, t_ps = P("javi"), P("psoe", 2)
    travel(t_j - 0.35, F(2, 0), 2, 570, dur=0.6)
    fx, fy, fl = vote_frame(2, 0, "ja", "javier", "JAVI", "PSOE", t_j, t_ps, fs=72)
    ico("clk9", fx + 380, fy + 330, 140, "clock-9", "#38bdf8", z=8)
    add(f'<div id="pri" class="pill" style="{css_box(fx + 260, fy + 500, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">EL PRIMERO EN LA COLA</div>')
    t_pri, t_nue, t_pun = P("primero"), P("nueve"), P("punto")
    pop("#pri", t_pri - 0.1, sound="pop2")
    js(f'tl.fromTo("#clk9", {{opacity:0, scale:0.4}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(3)"}}, {t_nue - 0.2:.3f});')
    sfx(t_nue, "tic-rodillo", 0.3)
    js(f'tl.to(Q("ja","head"), {{rotation:-6, svgOrigin:PIV.head, duration:0.2, yoyo:true, repeat:1}}, {t_pun:.3f});')
    drop_ballot("ja", E("punto") + 0.05, fl, fy)


def scene_judith():
    t_j, t_ps = P("judith"), P("psoe", 3)
    travel(t_j - 0.35, F(2, 1), 2, 1630, dur=0.6)
    fx, fy, fl = vote_frame(2, 1, "ju", "judith", "JUDITH", "PSOE", t_j, t_ps, fs=72)
    ico("sfa", fx + 330, fl - 220, 200, "sofa", "#a78bfa", z=4)
    ico("ntb", fx + 80, fy + 330, 120, "notebook-pen", "#e2e8f0", z=8)
    add(f'<div id="ana" class="pill" style="{css_box(fx + 40, fy + 480, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">CANDIDATO ANALIZADO ✓</div>')
    t_ana, t_cand, t_con = P("analizaria"), P("candidato"), P("consulta")
    js(f'tl.fromTo("#sfa", {{opacity:0}}, {{opacity:1, duration:0.3}}, {t_ana - 0.3:.3f});')
    pop("#ntb", t_ana, sound="pop2")
    js(f'tl.to("#ntb", {{rotation:-10, duration:0.12, yoyo:true, repeat:5}}, {t_ana + 0.3:.3f});')
    pop("#ana", t_con - 0.1, sound="check")
    drop_ballot("ju", E("consulta") + 0.05, fl, fy)


def scene_fermin():
    t_f, t_ps = P("fermin"), P("psoe", 4)
    travel(t_f - 0.35, F(3, 1), 3, 1630, dur=0.6)
    fx, fy, fl = vote_frame(3, 1, "fe", "fermin", "FERMÍN", "PSOE", t_f, t_ps, fs=72)
    ico("bcd", fx + 380, fy + 340, 140, "sandwich", "#f59e0b", z=8, fill="#fde68a")
    add(f'<div id="mit" class="pill" style="{css_box(fx + 280, fy + 500, None, None, 9)}background:#fff;color:{INK};font-size:44px;opacity:0">MITIN + BOCADILLO</div>')
    t_mit, t_reg, t_boc, t_mej = P("mitin"), P("regalan"), P("bocadillo"), P("mejor")
    pop("#mit", t_mit - 0.1, sound="pop2")
    js(f'tl.fromTo("#bcd", {{opacity:0, y:-160}}, {{opacity:1, y:0, duration:0.4, ease:"bounce.out"}}, {t_boc - 0.2:.3f});')
    js(f'jump("fe", {t_mej:.3f}, 40);')
    sfx(t_mej, "check", 0.3)
    drop_ballot("fe", E("mejor") + 0.05, fl, fy)


def scene_araceli():
    t_a, t_pod = P("araceli"), P("podemos")
    travel(t_a - 0.35, F(3, 0), 3, 570, dur=0.6)
    fx, fy, fl = vote_frame(3, 0, "ar", "araceli", "ARACELI", "PODEMOS<br>O SUMAR", t_a, t_pod, fs=44)
    for k, (w, y) in enumerate([("MODERNA", 330), ("LIBRE", 420)]):
        add(f'<div id="aw{k}" class="pill" style="{css_box(fx + 50, fy + y, None, None, 9)}background:#ec4899;color:#fff;font-size:46px;opacity:0">{w}</div>')
    t_mod, t_lib, t_dud = P("moderna"), P("libre"), P("dudarlo")
    pop("#aw0", t_mod - 0.1, sound="pop2")
    pop("#aw1", t_lib - 0.1, sound="pop2")
    js(f'wave("ar", {t_dud - 0.3:.3f}, {t_dud + 0.8:.3f}); tl.to(Q("ar","armR"), {{rotation:0, svgOrigin:PIV.armR, duration:0.3}}, {t_dud + 0.9:.3f});')
    drop_ballot("ar", E("dudarlo") + 0.05, fl, fy)


def scene_estela():
    t_e, t_nin = P("estela"), P("ninguno")
    travel(t_e - 0.45, F(4, 0), 4, 570, dur=0.6)
    fx, fy, fw, fh = F(4, 0)
    fl = floor(4)
    add(f'<div id="es-n" class="vname" style="{css_box(fx + 40, fy + 40, None, None, 8)}opacity:0">ESTELA</div>')
    urn("es-u", fx + 640, fl - 270)
    add(character("es", "estela2", fx + 280, fl, 1.2, z=6))
    ico("lck", fx + 700, fl - 410, 130, "lock", "#facc15", z=8)
    add(f'<div id="nng" class="stampbox" style="{css_box(fx + 240, fy + 300, 480, 150, 11)}opacity:0;font-size:90px">NINGUNO</div>')
    add(f'<div id="alt" class="pill" style="{css_box(fx + 200, fy + 200, None, None, 9)}background:#ca8a04;color:#fff;font-size:44px;opacity:0">NINGUNO A SU ALTURA</div>')
    js(f'tl.fromTo("#es-n", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:0.35}}, {t_e - 0.1:.3f});')
    js(f'tl.fromTo("#es", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(2)"}}, {t_e:.3f}); tl.fromTo("#es-u", {{opacity:0}}, {{opacity:1, duration:0.3}}, {t_e + 0.1:.3f});')
    life("es", 0, G.DUR, 6)
    stamp("#nng", t_nin - 0.1, rot=-8)
    js(f'tl.fromTo("#lck", {{opacity:0, y:-160}}, {{opacity:1, y:0, duration:0.4, ease:"bounce.out"}}, {t_nin + 0.3:.3f});')
    sfx(t_nin + 0.6, "click", 0.4)
    t_alt = P("altura")
    js(f'tl.to("#nng", {{opacity:0, duration:0.25}}, {t_alt - 0.6:.3f});')
    pop("#alt", t_alt - 0.4, sound="pop2")
    js(f'tl.to(Q("es","head"), {{rotation:-14, svgOrigin:PIV.head, duration:0.3}}, {t_alt:.3f});')


# ================================================================= ENCUESTA
OPTS = [("DE ACUERDO", "#22c55e"), ("NI DE BROMA", "#ef4444"), ("DEPENDE DEL VECINO", "#a855f7")]


def scene_final():
    fx, fy, fw, fh = F(4, 1)
    rows = "".join(f'<div class="poll" style="top:{150 + k * 100}px"><span>{n}</span><i id="pv{k}" style="background:{c}"></i></div>'
                   for k, (n, c) in enumerate(OPTS))
    add(f'''<div id="pollc" class="card" style="{css_box(fx + 40, fy + 220, 880, 500, 6)}background:#fff;opacity:0">
      <div class="polh">{icon("message-circle", 54, INK, 2.6)} ¿ESTÁS DE ACUERDO?</div>{rows}</div>''')
    cta = "Mi favorito votaría…"
    add(f'''<div id="cbx" class="card" style="{css_box(fx + 40, fy + 760, 880, 170, 6)}background:#fff;opacity:0">
      <div id="ctt" class="ctt">{chars(cta, "kc")}</div><div id="pub" class="pubb">Publicar</div></div>''')
    add(f'<div id="cur" data-layout-ignore style="{css_box(fx + 800, fy + 880, 90, 90, 12)}opacity:0">{icon("mouse-pointer-2", 90, "#fff", 2.4).replace("<svg", "<svg fill=\"#0f1115\"")}</div>')
    t_est, t_acu, t_fav, t_leo, t_com = P("estas"), P("acuerdo"), P("favorito"), P("leo"), P("comentarios")
    travel(t_est - 0.2, F(4, 1), 4, 1630, dur=0.5)
    slide_in("#pollc", t_est + 0.2, dy=-60)
    js('tl.set("[id^=pv]", {scaleX:0, transformOrigin:"0% 50%"}, 0);')
    for k, w in enumerate([0.7, 0.45, 0.85]):
        js(f'tl.to("#pv{k}", {{scaleX:{w}, duration:0.35, ease:"back.out(1.6)"}}, {t_acu + k * 0.12:.3f});')
    sfx(t_acu, "pop2", 0.25)
    slide_in("#cbx", t_fav - 0.4, dy=60, sound=None)
    type_on("#ctt .kc", len(cta), t_fav - 0.2, t_com + 0.3)
    js(f'tl.fromTo("#cur", {{opacity:0, x:160, y:160}}, {{opacity:1, x:0, y:0, duration:0.4}}, {t_leo:.3f});')
    js(f'tl.to("#cur", {{scale:0.85, duration:0.08, yoyo:true, repeat:1}}, {t_com + 0.4:.3f}); tl.to("#pub", {{scale:0.9, backgroundColor:"#166534", duration:0.1, yoyo:true, repeat:1}}, {t_com + 0.4:.3f});')
    sfx(t_com + 0.4, "click", 0.5)
    cam(E("comentarios") + 0.1, (0, 100, 2200, 6500), dur=0.6, box=dict(x=60, y=390, w=960, h=1100))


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
.dtable {{ border-radius:20px 20px 0 0; background:#78350f; border-top:16px solid #a16207; }}
.regl {{ border-radius:6px; background:#f8fafc; border:3px solid #cbd5e1; }}
.sung {{ }}
.sung i {{ position:absolute; top:0; width:62px; height:40px; border-radius:12px 12px 20px 20px; background:#111827; }}
.sung i:first-child {{ left:0; }} .sung i:last-child {{ right:0; }}
.sung:after {{ content:""; position:absolute; left:60px; right:60px; top:12px; height:6px; background:#111827; }}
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
    scene_recio_berta()
    scene_maite()
    scene_pastor()
    scene_javi()
    scene_judith()
    scene_fermin()
    scene_araceli()
    scene_estela()
    scene_final()
