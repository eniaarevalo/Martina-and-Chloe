"""Personajes 2D en SVG: cabeza, cuerpo, brazos y piernas articulados, ojos que parpadean.
Todos comparten el mismo esqueleto (viewBox 240x440, pies en y=430) para que las
animaciones (respirar, andar, saludar...) funcionen igual en todos."""

PIVOT = {
    "armL": "71 188", "armR": "169 188", "legL": "107 296", "legR": "133 296",
    "head": "120 160", "upper": "120 300", "eyes": "120 106", "rig": "120 430",
}

PAL = {
    "juan":    dict(skin="#f1c7a0", hair="#3b2a20", shirt="#5d6474", sleeve="#5d6474", pants="#2b2f3a"),
    "emilio":  dict(skin="#e8b48a", hair="#17171b", shirt="#2f62c0", sleeve="#2f62c0", pants="#1e2f5c"),
    "paco":    dict(skin="#e8b48a", hair="#17171b", shirt="#d94b4b", sleeve="#d94b4b", pants="#1e2f5c"),
    "vicenta": dict(skin="#f0c9a8", hair="#c9c9d2", shirt="#8a56b8", sleeve="#8a56b8", pants="#d9b9a0"),
    "mauri":   dict(skin="#f2c49e", hair="#6b4426", shirt="#16a596", sleeve="#16a596", pants="#e6dfcf"),
    "vecina1": dict(skin="#e9bb93", hair="#6b3b2a", shirt="#3fae6a", sleeve="#3fae6a", pants="#e2b796"),
    "vecina2": dict(skin="#f1cfae", hair="#e0b44e", shirt="#f0883e", sleeve="#f0883e", pants="#e8c3a0"),
    "fernando": dict(skin="#efc29b", hair="#4a2f1f", shirt="#8e2a3c", sleeve="#8e2a3c", pants="#2f3542"),
    "bea":     dict(skin="#f3cdab", hair="#2b1d16", shirt="#e0a100", sleeve="#e0a100", pants="#33415c"),
    "recio":   dict(skin="#efc09a", hair="#5b4636", shirt="#3b82c4", sleeve="#3b82c4", pants="#334155"),
    "ini":     dict(skin="#f3cfb0", hair="#7a5236", shirt="#c8102e", sleeve="#c8102e", pants="#1e3a8a"),
    "esp":     dict(skin="#e9bb93", hair="#2b1d16", shirt="#c8102e", sleeve="#c8102e", pants="#1e3a8a"),
    "jar":     dict(skin="#e8b48a", hair="#1b1b1b", shirt="#2563eb", sleeve="#2563eb", pants="#1e3a8a"),
    "g1":      dict(skin="#c98e64", hair="#1b1b1b", shirt="#2563eb", sleeve="#2563eb", pants="#334155"),
    "g2":      dict(skin="#f2c9a5", hair="#b45309", shirt="#db2777", sleeve="#db2777", pants="#1f2937"),
    "g3":      dict(skin="#8d5a3b", hair="#111111", shirt="#16a34a", sleeve="#16a34a", pants="#3f3f46"),
    "judith":  dict(skin="#f1c7a6", hair="#1c1210", shirt="#475569", sleeve="#475569", pants="#111827"),
    "fermin":  dict(skin="#e8b48a", hair="#17171b", shirt="#92400e", sleeve="#92400e", pants="#1e293b"),
    "araceli": dict(skin="#f5d0b5", hair="#fcd34d", shirt="#ec4899", sleeve="#ec4899", pants="#1f2937"),
    "lucia":   dict(skin="#f2c9a5", hair="#3b2416", shirt="#0891b2", sleeve="#0891b2", pants="#1f2937"),
    "isabel":  dict(skin="#efc29b", hair="#a16207", shirt="#65a30d", sleeve="#65a30d", pants="#78350f"),
    "estela2": dict(skin="#f2c9a5", hair="#7f1d1d", shirt="#ca8a04", sleeve="#ca8a04", pants="#111827"),
    "estela":  dict(skin="#f2c9a5", hair="#7f1d1d", shirt="#ca8a04", sleeve="#ca8a04", pants="#111827"),
    "vicente": dict(skin="#efc29b", hair="#e5e7eb", shirt="#c8102e", sleeve="#c8102e", pants="#1e293b"),
    "goya":    dict(skin="#f1c7a6", hair="#9ca3af", shirt="#7c3aed", sleeve="#7c3aed", pants="#334155"),
    "javier":  dict(skin="#efc29b", hair="#1c1917", shirt="#0ea5e9", sleeve="#0ea5e9", pants="#1f2937"),
    "atm":     dict(skin="#e8b48a", hair="#1c1917", shirt="#c8102e", sleeve="#c8102e", pants="#1e3a8a"),
    "atm2":    dict(skin="#c98e64", hair="#111111", shirt="#c8102e", sleeve="#c8102e", pants="#1e3a8a"),
    "maite":   dict(skin="#f1c7a6", hair="#6b3b1f", shirt="#be185d", sleeve="#be185d", pants="#1f2937"),
    "amador":  dict(skin="#eab78f", hair="#1c1917", shirt="#ea580c", sleeve="#ea580c", pants="#334155"),
    "sergio":  dict(skin="#efc29b", hair="#3f2a1d", shirt="#111827", sleeve="#111827", pants="#1e293b"),
    "berta":   dict(skin="#f1c7a6", hair="#5b3a24", shirt="#0f766e", sleeve="#0f766e", pants="#1f2937"),
    "paloma":  dict(skin="#eab78f", hair="#1c1210", shirt="#c2410c", sleeve="#c2410c", pants="#3f3f46"),
    "fina":    dict(skin="#f0cdb0", hair="#f1f5f9", shirt="#64748b", sleeve="#64748b", pants="#334155"),
    "pastor":  dict(skin="#f1c7a0", hair="#8b8f99", shirt="#1e3a8a", sleeve="#1e3a8a", pants="#1e293b"),
    "belen":   dict(skin="#f2c9a5", hair="#5b3a1f", shirt="#db2777", sleeve="#db2777", pants="#1f2937"),
}
# estilo de pelo de cada personaje nuevo (reutiliza los dibujos que ya existen)
HAIR_STYLE = {"estela2": "vecina2", "judith": "vecina2", "fermin": "emilio", "araceli": "mauri", "lucia": "vecina2", "isabel": "vecina2", "estela": "vecina2", "vicente": "recio", "goya": "vecina2", "javier": "juan", "atm": "emilio", "atm2": "juan", "maite": "vecina2", "amador": "emilio", "sergio": "mauri", "berta": "mauri", "paloma": "vecina2", "pastor": "juan", "belen": "vecina2", "ini": "recio", "esp": "juan", "jar": "emilio", "fernando": "juan", "bea": "mauri", "g1": "emilio", "g2": "vecina2", "g3": "juan"}


def _hair(kind, c):
    kind = HAIR_STYLE.get(kind, kind)
    if kind == "recio":  # calvo, solo pelo a los lados
        return (f'<path d="M62 96 Q60 120 70 128 L74 100 Z" fill="{c}"/><path d="M178 96 Q180 120 170 128 L166 100 Z" fill="{c}"/>')
    if kind == "juan":
        return (f'<path d="M64 102 Q62 46 120 44 Q178 46 176 102 Q170 74 150 68 Q120 60 92 70 Q70 78 64 102 Z" fill="{c}"/>'
                f'<rect x="60" y="92" width="10" height="26" rx="5" fill="{c}"/><rect x="170" y="92" width="10" height="26" rx="5" fill="{c}"/>')
    if kind in ("emilio", "paco"):
        return (f'<path d="M62 100 L70 58 L86 70 L96 44 L112 62 L124 38 L136 60 L152 44 L160 68 L176 58 L178 100 '
                f'Q160 76 120 74 Q80 76 62 100 Z" fill="{c}"/>')
    if kind == "vicenta":
        return (f'<circle cx="120" cy="40" r="24" fill="{c}"/>'
                f'<path d="M62 108 Q58 50 120 50 Q182 50 178 108 Q172 80 150 74 Q120 68 90 74 Q68 80 62 108 Z" fill="{c}"/>')
    if kind == "mauri":
        return (f'<path d="M64 98 Q60 40 128 34 Q176 34 180 70 Q182 96 176 100 Q168 70 140 66 Q100 62 80 76 Q68 86 64 98 Z" fill="{c}"/>')
    if kind == "fina":  # rizos blancos de señora mayor
        return "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' for x, y in
                       [(68, 92), (78, 66), (98, 50), (120, 44), (142, 50), (162, 66), (172, 92)])
    if kind == "vecina1":
        curls = "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}"/>' for x, y in
                        [(70, 90), (82, 62), (106, 48), (134, 48), (158, 62), (170, 90)])
        rolls = "".join(f'<rect x="{x}" y="{y}" width="22" height="13" rx="6" fill="#f39bc1"/>' for x, y in
                        [(96, 40), (124, 40), (150, 56)])
        return curls + rolls
    if kind == "vecina2":
        return (f'<path d="M58 132 Q50 46 120 44 Q190 46 182 132 L166 132 Q170 88 150 76 Q120 66 90 76 Q70 88 74 132 Z" fill="{c}"/>')
    return ""


def _torso_details(kind):
    if kind == "judith":  # bata blanca de consulta
        return ('<path d="M74 170 L104 170 L110 310 L70 310 Z M166 170 L136 170 L130 310 L170 310 Z" fill="#f8fafc"/>')
    if kind == "fermin":
        return '<path d="M98 170 L120 192 L142 170" stroke="#fde68a" stroke-width="6" fill="none"/>'
    if kind == "araceli":
        return '<circle cx="120" cy="190" r="10" fill="#fde047"/>'
    if kind == "isabel":  # collar de flores hippie
        return "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in
                       [(88, 178, "#f472b6"), (104, 190, "#facc15"), (120, 194, "#f472b6"), (136, 190, "#facc15"), (152, 178, "#f472b6")])
    if kind == "lucia":
        return '<path d="M96 170 L120 194 L144 170" stroke="#cffafe" stroke-width="6" fill="none"/>'
    if kind in ("estela", "estela2"):  # vestido de lentejuelas y boa de plumas
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fef08a"/>' for x, y in [(92, 220), (120, 240), (148, 220), (100, 270), (140, 270), (120, 296)])
        boa = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#f472b6"/>' for x, y in [(80, 176), (98, 186), (118, 190), (138, 188), (158, 180), (76, 200), (164, 204)])
        return dots + boa
    if kind == "vicente":  # chándal de entrenador
        return ('<path d="M120 172 L120 306" stroke="#ffffff" stroke-width="7"/>'
                '<path d="M70 210 L170 210" stroke="#ffffff" stroke-width="5" opacity="0.8"/>')
    if kind in ("atm", "atm2"):  # rayas rojas y blancas
        return ('<rect x="86" y="168" width="18" height="140" fill="#ffffff"/><rect x="120" y="168" width="18" height="140" fill="#ffffff"/>'
                '<rect x="152" y="176" width="14" height="128" fill="#ffffff"/>')
    if kind == "sergio":  # chupa de cuero y camiseta blanca
        return ('<path d="M100 168 L120 214 L140 168 Z" fill="#f8fafc"/>'
                '<path d="M86 170 L104 200 L100 300 M154 170 L136 200 L140 300" stroke="#374151" stroke-width="6" fill="none"/>')
    if kind == "amador":  # chándal con cremallera
        return ('<path d="M120 172 L120 306" stroke="#fdba74" stroke-width="6"/>'
                '<path d="M74 236 L166 236" stroke="#fdba74" stroke-width="6"/>')
    if kind == "pastor":  # traje azul y corbata amarilla
        return ('<path d="M100 170 L120 214 L140 170 Z" fill="#ffffff"/>'
                '<path d="M114 176 L126 176 L130 238 L120 250 L110 238 Z" fill="#facc15"/>')
    if kind == "berta":  # collar de perlas
        return "".join(f'<circle cx="{120 + 26 * __import__("math").cos(a / 10 * 3.1416)}" cy="{176 + 22 * __import__("math").sin(a / 10 * 3.1416)}" r="5" fill="#fdf4ff"/>' for a in range(1, 10))
    if kind == "paloma":
        return ('<path d="M96 170 L120 196 L144 170" stroke="#fed7aa" stroke-width="6" fill="none"/>'
                '<circle cx="120" cy="226" r="5" fill="#fed7aa"/><circle cx="120" cy="256" r="5" fill="#fed7aa"/>')
    if kind == "fina":  # rebeca
        return ('<path d="M120 170 L120 310" stroke="#475569" stroke-width="6"/>'
                '<circle cx="110" cy="210" r="5" fill="#e2e8f0"/><circle cx="110" cy="246" r="5" fill="#e2e8f0"/>')
    if kind == "juan":
        return ('<path d="M100 170 L120 214 L140 170 Z" fill="#ffffff"/>'
                '<path d="M114 176 L126 176 L130 238 L120 250 L110 238 Z" fill="#c0392b"/>')
    if kind in ("emilio", "paco"):
        btn_op = "1" if kind == "emilio" else "0"
        tag_op = "0" if kind == "emilio" else "1"
        return (f'<g class="buttons" opacity="{btn_op}"><circle cx="120" cy="200" r="6" fill="#f4c542"/>'
                '<circle cx="120" cy="232" r="6" fill="#f4c542"/><circle cx="120" cy="264" r="6" fill="#f4c542"/>'
                '<path d="M98 172 L120 190 L142 172" stroke="#f4c542" stroke-width="5" fill="none"/></g>'
                f'<g class="nametag" opacity="{tag_op}"><rect x="128" y="196" width="34" height="20" rx="4" fill="#ffd43b"/></g>')
    if kind == "vicenta":
        return ('<path d="M96 170 L120 196 L144 170" stroke="#f3e9ff" stroke-width="6" fill="none"/>'
                '<path d="M70 262 L170 262 L182 318 L58 318 Z" fill="#4b3a5a"/>')
    if kind == "mauri":
        return ('<path d="M98 170 L112 192 L120 176 L128 192 L142 170 Z" fill="#ffffff"/>')
    if kind == "recio":  # delantal de mayorista
        return ('<path d="M84 196 L156 196 L162 312 L78 312 Z" fill="#f8fafc"/>'
                '<path d="M92 196 L84 170 M148 196 L156 170" stroke="#f8fafc" stroke-width="7"/>'
                '<rect x="104" y="232" width="32" height="22" rx="4" fill="#bae6fd"/>')
    if kind in ("ini", "esp"):  # camiseta de la selección con dorsal
        return ('<path d="M98 170 L120 186 L142 170" stroke="#facc15" stroke-width="6" fill="none"/>'
                '<text x="120" y="262" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="#facc15">'
                + ("6" if kind == "ini" else "") + '</text>')
    if kind == "jar":  # rayas blanquiazules y brazalete de capitán
        return ('<rect x="92" y="170" width="16" height="140" fill="#fff"/><rect x="132" y="170" width="16" height="140" fill="#fff"/>'
                '<rect x="156" y="214" width="26" height="18" fill="#facc15"/>')
    if kind == "fernando":
        return ('<path d="M92 168 L120 190 L148 168 L148 182 L120 204 L92 182 Z" fill="#ffffff"/>'
                '<path d="M74 240 L166 240" stroke="#6e1f2e" stroke-width="8"/><path d="M74 272 L166 272" stroke="#6e1f2e" stroke-width="8"/>')
    if kind == "bea":
        return ('<path d="M100 168 L120 300 L140 168" stroke="#ffffff" stroke-width="14" fill="none"/>'
                '<rect x="86" y="214" width="20" height="14" rx="3" fill="#7c4a00"/>')
    if kind in ("g1", "g2", "g3"):
        return '<rect x="70" y="250" width="100" height="14" fill="#000" opacity="0.15"/>'
    if kind in ("vecina1", "vecina2"):
        return ('<path d="M68 250 L172 250 L186 320 L54 320 Z" fill="currentColor" opacity="0.9"/>'
                '<rect x="94" y="196" width="52" height="54" rx="10" fill="#ffffff" opacity="0.85"/>')
    return ""


def _head_extra(kind):
    out = ""
    if kind == "estela2":  # gafas de sol de diva, sobre los ojos
        out += ('<rect x="82" y="92" width="36" height="28" rx="10" fill="#0b0b10"/>'
                '<rect x="122" y="92" width="36" height="28" rx="10" fill="#0b0b10"/>'
                '<path d="M118 100 L122 100" stroke="#0b0b10" stroke-width="5"/>'
                '<path d="M82 100 L66 96 M158 100 L174 96" stroke="#0b0b10" stroke-width="5" stroke-linecap="round"/>'
                '<path d="M88 98 L100 98" stroke="#ffffff" stroke-width="3" opacity="0.5"/>')
    if kind == "isabel":  # corona de flores
        out += "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' for x, y, c in
                       [(74, 66, "#f472b6"), (96, 52, "#facc15"), (120, 46, "#f472b6"), (144, 52, "#facc15"), (166, 66, "#f472b6")])
    if kind in ("juan", "pastor", "fina", "judith"):
        out += ('<g fill="none" stroke="#222" stroke-width="4"><circle cx="100" cy="106" r="15"/>'
                '<circle cx="140" cy="106" r="15"/><path d="M115 106 L125 106"/></g>')
    if kind in ("emilio", "paco"):
        sc = "1" if kind == "emilio" else "0"
        out += (f'<g class="cap" data-s="{sc}"><path d="M60 70 Q64 26 120 24 Q176 26 180 70 Z" fill="#1d3f86"/>'
                '<rect x="56" y="64" width="128" height="14" rx="7" fill="#132c61"/>'
                '<path d="M120 70 L186 70 Q196 78 184 84 L120 80 Z" fill="#132c61"/>'
                '<circle cx="120" cy="46" r="8" fill="#f4c542"/></g>')
    if kind == "recio":  # bigote
        out += '<path d="M96 124 Q108 116 120 122 Q132 116 144 124 Q140 132 120 128 Q100 132 96 124 Z" fill="#3f2e22"/>'
    if kind == "vicenta":
        out += '<circle cx="64" cy="124" r="6" fill="#ffffff"/><circle cx="176" cy="124" r="6" fill="#ffffff"/>'
    return out


def _prop(kind):
    if kind == "fina":  # bastón
        return ('<g class="cane"><rect x="164" y="290" width="10" height="140" rx="5" fill="#7c4a2d"/>'
                '<path d="M169 292 Q169 262 190 266" stroke="#7c4a2d" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    if kind in ("emilio", "paco"):
        sc = "1" if kind == "emilio" else "0"
        return (f'<g class="broom" data-s="{sc}"><rect x="165" y="170" width="9" height="236" rx="4" fill="#b07a3c"/>'
                '<path d="M150 400 L190 400 L200 446 L140 446 Z" fill="#e2b84b"/>'
                '<path d="M150 412 L190 412" stroke="#b58d2c" stroke-width="4"/></g>')
    return ""


def character(cid, kind, cx, floor, sc=1.0, extra_cls="", z=5):
    p = PAL[kind]
    w, h = 240 * sc, 440 * sc
    left, top = cx - 120 * sc, floor - 430 * sc
    mouth = '<path class="mouth" d="M104 132 Q120 146 136 132" stroke="#6a2e1e" stroke-width="5" fill="none" stroke-linecap="round"/>'
    brows = ('<path class="brows" d="M88 88 Q100 82 112 88 M128 88 Q140 82 152 88" stroke="#2a1d16" '
             'stroke-width="5" fill="none" stroke-linecap="round"/>')
    color_attr = f' color="{p["shirt"]}"'
    return f'''<svg id="{cid}" class="chr {extra_cls}" data-layout-ignore viewBox="0 0 240 440" width="{w:.0f}" height="{h:.0f}"
  style="position:absolute;left:{left:.0f}px;top:{top:.0f}px;overflow:visible;z-index:{z}"{color_attr}>
  <ellipse class="shadow" cx="120" cy="432" rx="70" ry="12" fill="#000" opacity="0.35"/>
  <g class="rig">
    <g class="legL"><rect x="94" y="292" width="26" height="130" rx="13" fill="{p['pants']}"/><ellipse cx="102" cy="426" rx="22" ry="11" fill="#1b1b1f"/></g>
    <g class="legR"><rect x="120" y="292" width="26" height="130" rx="13" fill="{p['pants']}"/><ellipse cx="138" cy="426" rx="22" ry="11" fill="#1b1b1f"/></g>
    <g class="upper">
      <rect class="shirt" x="70" y="166" width="100" height="144" rx="38" fill="{p['shirt']}"/>
      {_torso_details(kind)}
      <g class="head">
        <rect x="108" y="146" width="24" height="30" fill="{p['skin']}"/>
        <circle cx="120" cy="104" r="56" fill="{p['skin']}"/>
        <circle cx="64" cy="108" r="10" fill="{p['skin']}"/><circle cx="176" cy="108" r="10" fill="{p['skin']}"/>
        {_hair(kind, p['hair'])}
        <g class="eyes"><ellipse cx="100" cy="106" rx="7" ry="9" fill="#16161a"/><ellipse cx="140" cy="106" rx="7" ry="9" fill="#16161a"/>
          <circle cx="102" cy="103" r="2.4" fill="#fff"/><circle cx="142" cy="103" r="2.4" fill="#fff"/></g>
        {brows}
        <circle cx="86" cy="128" r="9" fill="#ff8a8a" opacity="0.35"/><circle cx="154" cy="128" r="9" fill="#ff8a8a" opacity="0.35"/>
        {mouth}
        {_head_extra(kind)}
      </g>
      <g class="armL"><rect class="sleeve" x="58" y="180" width="26" height="120" rx="13" fill="{p['sleeve']}"/><circle cx="71" cy="304" r="15" fill="{p['skin']}"/></g>
      <g class="armR">{_prop(kind)}<rect class="sleeve" x="156" y="180" width="26" height="120" rx="13" fill="{p['sleeve']}"/><circle cx="169" cy="304" r="15" fill="{p['skin']}"/></g>
    </g>
  </g>
</svg>'''
