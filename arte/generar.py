"""Dibuja la cabecera y las tarjetas del perfil. Solo usa Python, sin instalar nada.

    python3 arte/generar.py               pide los datos a GitHub (necesita GH_TOKEN)
    python3 arte/generar.py datos.json    usa una respuesta ya guardada

Letras: Inter, Figtree y Geist Mono (licencia SIL Open Font), convertidas a trazos en letras.json.
"""
import json, math, os, random, sys, urllib.request
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).parent
USUARIO = os.environ.get("PERFIL_USUARIO", "Sebastianlr11")
LETRAS = json.loads((AQUI / "letras.json").read_text("utf-8"))
CONSULTA = """query($u:String!){user(login:$u){
contributionsCollection{contributionCalendar{totalContributions weeks{firstDay contributionDays{weekday contributionCount}}}}
repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{languages(first:20){edges{size node{name}}}}}}}"""
TEMAS = {
    "noche": dict(fondo="#11151c", panel="#1a202a", alto="#232b37", linea="#313b49", tinta="#f1f4f7", suave="#9ba8b6", ac="#5c8dff",
                  ac2="#2b4a8f", ok="#46c08a", ojo="#f0b445", rampa=["#1d2532", "#233f74", "#2f5cb3", "#5c8dff", "#c4d6ff"]),
    "dia": dict(fondo="#f6f8fa", panel="#ffffff", alto="#eaeef3", linea="#cfd7e0", tinta="#10171f", suave="#55626f", ac="#1f5eff",
                ac2="#b5c9ff", ok="#14855a", ojo="#b86f00", rampa=["#e1e7ee", "#b9ccff", "#7ea2ff", "#1f5eff", "#0b2f99"]),
}
QUIETO = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def miles(v):
    return f"{v:,}".replace(",", ".")


def ancho(s, tam, f="texto", aire=0):
    return sum(LETRAS[f][c][0] + aire for c in s) * tam / 1000


def txt(s, x, y, tam, color, f="texto", ancla="i", aire=0, extra=""):
    """Texto como trazos: se ve igual en cualquier equipo."""
    x -= ancho(s, tam, f, aire) * {"i": 0, "m": .5, "f": 1}[ancla]
    px, out = 0, []
    for c in s:
        av, d = LETRAS[f][c]
        if d:
            out.append(f'<path transform="translate({px})" d="{d}"/>')
        px += av + aire
    return f'<g fill="{color}" transform="translate({n(x)} {n(y)}) scale({tam / 1000:g})" {extra}>{"".join(out)}</g>'


def lienzo(w, h, t, css, dentro, nombre, alto=None):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {alto or h}" role="img" aria-label="{nombre}"><style>{css}{QUIETO}</style>'
            f'<clipPath id="m"><rect width="{w}" height="{h}" rx="18"/></clipPath><g clip-path="url(#m)"><rect width="{w}" height="{h}" fill="{t["fondo"]}"/>{dentro}</g>'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{t["linea"]}" stroke-width="2"/></svg>')


ROL = "Desarrollador de software"
ENFOQUE = "Web, inteligencia artificial y datos"
QUIEN = f"Sebastián López. {ROL}. {ENFOQUE}."


# ---------- Cabecera ----------
GRANDE = {"S": ["01111110", "11111111", "11000011", "11000000", "11111110", "01111111", "00000011", "11000011", "11111111", "01111110"],
          "L": ["11000000"] * 8 + ["11111111", "11111111"]}


def iniciales(x0, y0, t):
    """Las letras SL formadas con nombres de tecnologias."""
    letra = "typescript.python.react.supabase.claude.n8n.sql."
    o = "<defs>" + "".join(f'<path id="c{ord(c)}" d="{LETRAS["mono"][c][1]}"/>' for c in sorted(set(letra))) + "</defs>"
    j = 0
    for c in range(17):
        if c == 8:
            continue
        mapa, k, fondo, glifos = ("S", c, "", "") if c < 8 else ("L", c - 9, "", "")
        for f in range(10):
            if GRANDE[mapa][f][k] == "0":
                continue
            fondo += f"M{x0 + c * 21} {y0 + f * 32}h21.4v32.4h-21.4z"
            for a in range(2):
                for b in range(2):
                    glifos += (f'<use href="#c{ord(letra[j % len(letra)])}" fill="{t["tinta"] if (j * 7) % 11 < 3 else t["ac"]}" '
                               f'transform="translate({n(x0 + 1 + c * 21 + a * 10.5)} {y0 + 16 + f * 32 + b * 16})scale(.0165)"/>')
                    j += 1
        o += f'<g class="q" style="animation-delay:{c * .09:.2f}s"><path d="{fondo}" fill="{t["ac"]}" fill-opacity=".2"/>{glifos}</g>'
    return o


def terminal(total, leng, t, movil=False):
    # en el celular va en vertical y con la letra mas grande
    W, H, x, y, col, tam, paso = (640, 960, 40, 500, 134, 20, 38) if movil else (1280, 516, 478, 112, 148, 21, 36)
    fin = W - 40 if movil else 1218
    css = (".r{animation:r .35s ease-out both}@keyframes r{from{opacity:0;transform:translateX(-8px)}}.cu{animation:cu 1.1s steps(1) infinite}@keyframes cu{50%{opacity:0}}"
           ".q{animation:q 6s ease-in-out infinite}@keyframes q{0%,70%,to{opacity:1}82%{opacity:.6}}"
           f".b{{transform-origin:{x}px 0;animation:b 1.1s cubic-bezier(.2,.7,.2,1) 2.2s both}}@keyframes b{{from{{transform:scaleX(0)}}}}")
    o = (f'<rect width="{W}" height="52" fill="{t["panel"]}"/><path d="M0 52H{W}" stroke="{t["linea"]}" stroke-width="2"/>'
         + "".join(f'<circle cx="{34 + i * 24}" cy="26" r="7" fill="{t["linea"]}"/>' for i in range(3))
         + txt("sebastian@bogota: ~", W / 2, 32, 18, t["suave"], "mono", "m") + iniciales(141 if movil else 61, 96 if movil else 106, t))
    filas = [("nombre", "Sebastián López"), ("rol", ROL), ("enfoque", ENFOQUE), ("web", "React, TypeScript, Supabase"), ("ia", "Claude, n8n, WhatsApp Business"),
             ("datos", "Python, Flask, Streamlit"), ("actividad", f"{miles(total)} contribuciones en " + ("un año" if movil else "el último año"))]
    o += txt("$", x, y, tam + 1, t["ok"], "mono") + txt("perfil --resumen", x + 26, y, tam + 1, t["tinta"], "mono")
    for i, (a, b) in enumerate(filas):
        yy = y + 46 + i * paso
        o += f'<g class="r" style="animation-delay:{.4 + i * .22:.2f}s">' + txt(a, x, yy, tam, t["ac"], "mono") + txt(b, x + col, yy, tam, t["tinta"], "mono", aire=-10) + "</g>"
    yb = y + 46 + len(filas) * paso
    bx, px, py, barras, pies = x, x, yb + 41, "", ""
    suma = sum(v for _, v in leng[:4])
    for i, ((nom, p), c) in enumerate(zip(leng[:4], (t["ac"], t["ok"], t["ojo"], t["suave"]))):
        w, pie = (fin - x) * p / suma, f"{nom} {p:.0f}%"
        if movil and i == 2:
            px, py = x, py + 32
        barras += f'<rect x="{n(bx)}" y="{yb}" width="{n(w - 3)}" height="12" rx="3" fill="{c}"/>'
        pies += f'<circle cx="{n(px + 6)}" cy="{py - 6}" r="6" fill="{c}"/>' + txt(pie, px + 20, py, 20 if movil else 18, t["suave"], "mono")
        px += 280 if movil else 46 + ancho(pie, 18, "mono")
        bx += w
    cx, cy = (x, H - 28) if movil else (62, 482)
    o += f'<g class="b">{barras}</g>{pies}' + txt("$", cx, cy, 22, t["ok"], "mono") + f'<rect class="cu" x="{cx + 26}" y="{cy - 18}" width="12" height="23" fill="{t["tinta"]}"/>'
    return lienzo(W, H, t, css, o, QUIEN + f" {miles(total)} contribuciones en el último año.")


# ---------- Tarjetas ----------
def caja(x, y, w, h, t, r=12, color="panel"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t[color]}" stroke="{t["linea"]}" stroke-width="2"/>'


def visto(x, y, color, r=13):
    k = r / 13
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/><path d="m{n(x - 6 * k)} {y} {n(4.5 * k)} {n(5 * k)} {n(8 * k)}-{n(10 * k)}" fill="none" stroke="#fff" stroke-width="{n(3.2 * k)}" stroke-linecap="round" stroke-linejoin="round"/>'


def e_tienda(t):
    prod = ""
    formas = ['<circle r="24" fill="none" stroke-width="7"/><path d="m-9-30 9-10 9 10-9 9z" stroke-width="0" fill="currentColor"/>',
              '<path d="M-28-34Q0 26 28-34" fill="none" stroke-width="4"/><path d="M0 0c-13 16-13 28 0 33 13-5 13-17 0-33z" fill="currentColor" stroke="none"/>',
              '<circle cx="-17" r="13" fill="none" stroke-width="6"/><circle cx="17" r="13" fill="none" stroke-width="6"/>']
    for i, f in enumerate(formas):
        x = 74 + i * 142
        prod += f'<rect x="{x}" y="92" width="126" height="118" rx="8" fill="{t["alto"]}"/><g transform="translate({x + 63} 152)" stroke="{t["ojo"]}" color="{t["ojo"]}">{f}</g><rect x="{x}" y="224" width="92" height="9" rx="4" fill="{t["linea"]}"/><rect x="{x}" y="242" width="58" height="9" rx="4" fill="{t["ac"]}"/>'
    pasos = "".join(f'<g class="p" style="animation-delay:{i * 1.4 - 3:.1f}s">{visto(564, 118 + i * 46, t["ok"])}</g>' + txt(s, 588, 124 + i * 46, 21, t["tinta"]) for i, s in enumerate(("Pago aprobado", "Pedido creado", "Correo enviado")))
    return (caja(48, 40, 458, 236, t) + f'<path d="M48 74H506" stroke="{t["linea"]}" stroke-width="2"/>' + "".join(f'<circle cx="{70 + i * 17}" cy="57" r="4.5" fill="{t["linea"]}"/>' for i in range(3)) + prod
            + caja(530, 40, 242, 236, t) + txt("Nuevo pedido", 552, 78, 22, t["suave"]) + pasos,
            ".p{animation:p 8s ease-out infinite both}@keyframes p{0%{opacity:.15}7%,94%{opacity:1}to{opacity:.15}}")


def e_chat(t):
    onda = "".join(f'<rect x="{122 + i * 10}" y="{n(77 - a / 2)}" width="4.6" height="{a}" rx="2.3" fill="{t["suave"]}"/>' for i, a in enumerate([8, 16, 26, 14, 30, 20, 10, 24, 32, 18, 12, 26, 20, 9]))
    css = "".join(f"@keyframes a{k}{{0%,{a}%{{opacity:0;transform:translateY(10px)}}{a + 4}%,95%{{opacity:1;transform:none}}to{{opacity:0}}}}.g{k}{{animation:a{k} 11s ease-out -7s infinite both}}" for k, a in ((1, 2), (2, 18), (3, 38), (4, 54)))
    return (f'<g class="g1">{caja(66, 48, 212, 58, t, 14)}<path d="m90 66 18 11-18 11z" fill="{t["ac"]}"/>{onda}</g>'
            f'<g class="g2"><rect x="250" y="118" width="350" height="58" rx="14" fill="{t["ac"]}"/>' + txt("Sí, lo tenemos en talla 7.", 274, 155, 25, "#fff") + "</g>"
            f'<g class="g3">{caja(66, 188, 230, 58, t, 14)}' + txt("¿Cómo te pago?", 90, 225, 25, t["tinta"]) + "</g>"
            f'<g class="g4"><rect x="350" y="222" width="250" height="58" rx="14" fill="{t["ac"]}"/>' + txt("Aquí está el enlace", 374, 259, 25, "#fff") + "</g>"
            + caja(632, 48, 140, 232, t) + "".join(txt(s, 702, 88 + i * 50, 19, t["suave"], "mono", "m", -30) + (f'<path d="M702 {100 + i * 50}v18" stroke="{t["ac"]}" stroke-width="2.5"/>' if i < 3 else "") for i, s in enumerate(("mensaje", "contexto", "Claude", "acción"))), css)


def e_nomina(t):
    o = caja(48, 40, 724, 236, t) + f'<path d="M48 88H772" stroke="{t["linea"]}" stroke-width="2"/>' + txt("Operaria", 76, 72, 20, t["suave"]) + txt("Producción", 270, 72, 20, t["suave"]) + txt("Liquidado", 744, 72, 20, t["suave"], ancla="f")
    for i, (w1, w) in enumerate(((120, 330), (96, 240), (134, 370), (106, 285))):
        y = 116 + i * 40
        o += (f'<circle cx="88" cy="{y}" r="11" fill="{t["alto"]}"/><rect x="110" y="{y - 5}" width="{w1}" height="10" rx="5" fill="{t["linea"]}"/><rect x="270" y="{y - 7}" width="384" height="14" rx="4" fill="{t["alto"]}"/>'
              f'<rect class="b" style="animation-delay:{i * .35 - 3:.2f}s" x="270" y="{y - 7}" width="{w}" height="14" rx="4" fill="{t["ac"]}"/><g class="k" style="animation-delay:{i * .35 - 3:.2f}s">{visto(730, y, t["ok"], 12)}</g>')
    return o, (".b{transform-origin:270px 0;animation:b 9s cubic-bezier(.3,.6,.2,1) infinite both}@keyframes b{0%{transform:scaleX(0)}38%,95%{transform:none;opacity:1}to{opacity:0}}"
               ".k{animation:k 9s ease-out infinite both}@keyframes k{0%,38%{opacity:0}43%,95%{opacity:1}to{opacity:0}}")


def e_reloj(t):
    L = 2 * math.pi * 78
    lista = "".join(f'<g class="p" style="animation-delay:{i * 1.5 - 4:.1f}s">{visto(356, 72 + i * 35, t["ok"], 12)}</g><rect x="382" y="{67 + i * 35}" width="{(170, 128, 182, 112, 150, 98)[i]}" height="10" rx="5" fill="{t["linea"]}"/>' for i in range(6))
    niveles = "".join(f'<rect x="628" y="{74 + i * 62}" width="116" height="46" rx="8" fill="{t["alto"]}"/>' + txt(s, 686, 104 + i * 62, 20, t["suave"], ancla="m") for i, s in enumerate(("Alto", "Intermedio", "Bajo")))
    return (caja(48, 40, 252, 236, t) + f'<circle cx="174" cy="158" r="78" fill="none" stroke="{t["alto"]}" stroke-width="14"/><circle class="t" cx="174" cy="158" r="78" fill="none" stroke="{t["ac"]}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{n(L)}" transform="rotate(-90 174 158)"/>'
            + txt("5:00", 174, 174, 46, t["tinta"], "fuerte", "m", -20) + caja(324, 40, 256, 236, t) + lista + caja(604, 40, 168, 236, t) + niveles
            + f'<rect x="628" y="136" width="116" height="46" rx="8" fill="{t["ac"]}"/>' + txt("Intermedio", 686, 166, 20, "#fff", ancla="m"),
            f".t{{animation:t 12s linear -3s infinite}}@keyframes t{{to{{stroke-dashoffset:{n(L)}}}}}.p{{animation:p 12s ease-out infinite both}}@keyframes p{{0%{{opacity:.15}}5%,95%{{opacity:1}}to{{opacity:.15}}}}")


def e_matriz(t):
    r, o, cx, cy = random.Random(21), caja(48, 40, 724, 236, t), 9.0, 2.0
    for f in range(5):
        for c in range(14):
            q = math.hypot((c - cx) * .62, (f - cy) * .95)
            v = 4 if abs(c - cx) <= 1 and abs(f - cy) <= 1 else max(0, min(3, int(3.8 - q + r.uniform(-1.1, .9))))
            o += f'<rect x="{67 + c * 49.2:.1f}" y="{56 + f * 41}" width="45" height="37" rx="4" fill="{t["rampa"][v]}"/>'
    q = lambda c, f: f"translate({(c - 8) * 49.2:.1f}px,{(f - 1) * 41}px)"
    pasos = [(0, 0), (4, 2), (11, 0), (6, 1), (8, 1)]
    k = "".join(f"{a}%,{a + 9}%{{transform:{q(*p)}}}" for a, p in zip((0, 16, 32, 48), pasos)) + f"64%,to{{transform:{q(*pasos[-1])}}}"
    return (o + f'<rect class="m" x="456.6" y="93" width="152" height="127" rx="8" fill="none" stroke="{t["ojo"]}" stroke-width="6"/><g class="k">{visto(608, 94, t["ok"], 18)}</g>',
            f".m{{animation:m 9s ease-in-out -5s infinite}}@keyframes m{{{k}}}.k{{transform-origin:608px 94px;animation:k 9s ease-out -5s infinite}}@keyframes k{{0%,66%{{transform:scale(0)}}71%,97%{{transform:none}}to{{transform:scale(0)}}}}")


def curva(p):
    d = f"M{n(p[0][0])} {n(p[0][1])}"
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        d += "C" + " ".join(n(v) for v in (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, c[0], c[1]))
    return d


def e_fusion(t):
    r, series = random.Random(5), []
    for _ in range(3):
        v, p = 0, []
        for _ in range(27):
            v += r.gauss(.35, 2.3)
            p.append(v)
        series.append(p)
    junta = [sum(s[i] for s in series) / 3 for i in range(27)]
    todo = [v for s in series for v in s]
    a, b = min(todo), max(todo)
    pt = lambda s: [(72 + i * 26, 256 - (v - a) / (b - a) * 196) for i, v in enumerate(s)]
    o = caja(48, 40, 724, 236, t) + "".join(f'<path d="M66 {y}H754" stroke="{t["alto"]}" stroke-width="2"/>' for y in (84, 132, 180, 228))
    for k, s in enumerate(series):
        o += f'<path class="l" style="animation-delay:{k * .5 - 6}s" d="{curva(pt(s))}" pathLength="100" stroke-dasharray="100" fill="none" stroke="{(t["suave"], t["ojo"], t["ok"])[k]}" stroke-width="3"/>'
    fin = pt(junta)
    return (o + f'<path class="j" d="{curva(fin)}" pathLength="100" stroke-dasharray="100" fill="none" stroke="{t["ac"]}" stroke-width="7" stroke-linejoin="round"/><circle class="c" cx="{n(fin[-1][0])}" cy="{n(fin[-1][1])}" r="9" fill="{t["ac"]}"/>',
            ".l{animation:l 10s ease-in-out infinite both}@keyframes l{0%{stroke-dashoffset:100}35%,96%{stroke-dashoffset:0;opacity:1}to{stroke-dashoffset:0;opacity:0}}"
            ".j{animation:j 10s ease-in-out -6s infinite both}@keyframes j{0%,38%{stroke-dashoffset:100;opacity:1}72%,96%{stroke-dashoffset:0;opacity:1}to{stroke-dashoffset:0;opacity:0}}"
            ".c{animation:c 10s linear -6s infinite both}@keyframes c{0%,71%{opacity:0}73%,96%{opacity:1}to{opacity:0}}")


TARJETAS = [
    ("aurem", "Aurem GS", "E-commerce", e_tienda, "Catálogo, pagos con Mercado Pago, correos", "y panel de administración en tiempo real."),
    ("valentina", "Valentina", "Agente de IA", e_chat, "Atiende WhatsApp con texto, fotos y voz.", "Arma pedidos y pasa a una persona si hace falta."),
    ("quirurgicos", "Quirúrgicos Pro", "Sistema de nómina", e_nomina, "Nómina por producción para confección:", "registro diario, liquidación y reportes en PDF."),
    ("bioseguridad", "Bioseguridad", "App de escritorio", e_reloj, "Protocolo de desinfección para 25 equipos", "biomédicos, con temporizador y auditoría."),
    ("wfm", "WFM Analyzer", "Análisis de datos", e_matriz, "Detecta la zona estable de cada matriz", "Walk Forward y ordena las estrategias."),
    ("fuser", "Portfolio Fuser", "Visualización", e_fusion, "Une varios reportes de MetaTrader 5", "en un solo tablero, desde el navegador."),
]


def tarjeta(v, t):
    _, titulo, tipo, escena, l1, l2 = v
    dib, css = escena(t)
    return lienzo(820, 484, t, css, dib + txt(titulo, 48, 346, 42, t["tinta"], "fuerte", aire=-24) + txt(tipo, 772, 342, 23, t["ac"], ancla="f")
                  + txt(l1, 48, 396, 28, t["suave"]) + txt(l2, 48, 434, 28, t["suave"]), f"{titulo}: {l1} {l2}", 500)


def datos():
    if len(sys.argv) > 1:
        r = json.loads(Path(sys.argv[1]).read_text("utf-8"))
    else:
        pet = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": CONSULTA, "variables": {"u": USUARIO}}).encode(),
                                     {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(pet, timeout=30))
    # Si GitHub no responde bien, esto falla y se conservan los dibujos anteriores
    u = r["data"]["user"]
    c = Counter()
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            if e["node"]["name"] not in ("HTML", "CSS"):  # solo lenguajes de programacion
                c[e["node"]["name"]] += e["size"]
    s = sum(c.values()) or 1
    return u["contributionsCollection"]["contributionCalendar"], [(k, 100 * v / s) for k, v in c.most_common()]


if __name__ == "__main__":
    cal, leng = datos()
    for modo, t in TEMAS.items():
        total = cal["totalContributions"]
        dibujos = {"terminal": terminal(total, leng, t), "terminal-movil": terminal(total, leng, t, movil=True)}
        dibujos.update({v[0]: tarjeta(v, t) for v in TARJETAS})
        for nombre, svg in dibujos.items():
            (AQUI / f"{nombre}-{modo}.svg").write_text(svg, "utf-8")
            print(f"{nombre}-{modo}".ljust(22), len(svg) // 1024, "KB")
