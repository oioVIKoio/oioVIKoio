"""Genera todos los SVG del perfil de GitHub de Víctor (diseño + estadísticas).

Uso:  GITHUB_TOKEN=... python3 .github/scripts/perfil.py [usuario]
Sin token solo genera las piezas de diseño (no las estadísticas).
"""
import json, os, sys, urllib.request
from datetime import date, timedelta
from xml.sax.saxutils import escape as esc

USER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "oioVIKoio")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets")
os.makedirs(OUT, exist_ok=True)

# ---------- paleta y estilo ----------
BG, CARD, LINE = "#0a0f14", "#0d141b", "#1b2732"
TXT, MUTED = "#e6edf3", "#7d8b99"
TEAL, SKY, AMBER, CORAL, LIME, VIOLET = "#2dd4bf", "#38bdf8", "#fbbf24", "#fb7185", "#a3e635", "#a78bfa"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"

BASE_CSS = f"""
 .in {{ opacity: 0; animation: in .7s ease-out forwards; }}
 .blink {{ animation: blink 1s steps(1) infinite; }}
 .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
 .grow {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: grow 1.3s cubic-bezier(.2,.7,.2,1) forwards; }}
 .sweep {{ animation: sweep 6s ease-in-out infinite; }}
 @keyframes in {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
 @keyframes blink {{ 50% {{ opacity: 0; }} }}
 @keyframes pulse {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
 @keyframes grow {{ to {{ transform: scaleX(1); }} }}
 @keyframes sweep {{ from {{ transform: translateX(-400px); }} to {{ transform: translateX(1400px); }} }}
 @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .in {{ opacity: 1; }} .grow {{ transform: none; }} }}
"""

GRAD = f"""<linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{SKY}"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{TEAL}" stop-opacity="0"/><stop offset=".5" stop-color="{TEAL}" stop-opacity=".12"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></linearGradient>"""


PREVIEW = os.environ.get("PREVIEW") == "1"
FINAL = " * { animation: none !important; } .in { opacity: 1 !important; } .grow { transform: none !important; } .reveal { clip-path: none !important; }"


def svg(w, h, body, label, css=""):
    if PREVIEW:
        css += FINAL
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f"<title>{esc(label)}</title><defs>{GRAD}</defs><style>{BASE_CSS}{css}</style>{body}</svg>")


def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("ok", name)


def tw(text, size, mono=False, bold=False):
    """Ancho aproximado de un texto."""
    k = 0.61 if mono else (0.6 if bold else 0.54)
    return len(text) * size * k


def card(x, y, w, h, color=LINE, op=1, rx=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{CARD}" stroke="{color}" stroke-opacity="{op}" stroke-width="1.2"/>'


def label(x, y, text, color):
    return (f'<circle class="pulse" cx="{x+4}" cy="{y-4}" r="4" fill="{color}"/>'
            f'<text x="{x+16}" y="{y}" font-family="{MONO}" font-size="12" font-weight="600" letter-spacing="3" fill="{color}">{esc(text.upper())}</text>')


def chip(x, y, text, color, delay):
    w = tw(text, 13, bold=True) + 28
    return (f'<g class="in" style="animation-delay:{delay:.2f}s"><rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{color}" fill-opacity=".08" stroke="{color}" stroke-opacity=".55"/>'
            f'<text x="{x + w/2:.0f}" y="{y+20}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="{TXT}">{esc(text)}</text></g>'), w


# ---------- 1. banner ----------
def banner():
    W, H = 1200, 340
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W, 40)) + \
           "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H, 40))
    tags = ["Java", "Spring Boot", "Python", "Django", "Kotlin", "PostgreSQL"]
    tx, chips = 70, ""
    for i, t in enumerate(tags):
        c, w = chip(tx, 250, t, [TEAL, SKY, AMBER, LIME, VIOLET, CORAL][i], 1.2 + i * .12)
        chips += c; tx += w + 10
    # diagrama cliente -> API -> BD con paquetes viajando
    nodes = f"""
    <g font-family="{MONO}" font-size="13" fill="{TXT}" text-anchor="middle">
      <rect x="800" y="70" width="120" height="56" rx="12" fill="{CARD}" stroke="{SKY}"/><text x="860" y="103">App móvil</text>
      <rect x="800" y="214" width="120" height="56" rx="12" fill="{CARD}" stroke="{VIOLET}"/><text x="860" y="247">Web</text>
      <rect x="975" y="142" width="100" height="56" rx="12" fill="{CARD}" stroke="{TEAL}" stroke-width="1.6"/><text x="1025" y="167" fill="{TEAL}" font-weight="700">API</text><text x="1025" y="185" font-size="10" fill="{MUTED}">REST · JWT</text>
      <g transform="translate(1110,138)"><path d="M0 10 v44 a32 10 0 0 0 64 0 v-44" fill="{CARD}" stroke="{AMBER}"/><ellipse cx="32" cy="10" rx="32" ry="10" fill="{CARD}" stroke="{AMBER}"/><text x="32" y="44" font-size="12">BD</text></g>
    </g>
    <g fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 6">
      <path id="p1" d="M920 98 C950 98 950 160 975 160"/><path id="p2" d="M920 242 C950 242 950 180 975 180"/><path id="p3" d="M1075 170 L1110 170"/>
    </g>
    <circle r="4" fill="{SKY}"><animateMotion dur="2.2s" repeatCount="indefinite"><mpath href="#p1"/></animateMotion></circle>
    <circle r="4" fill="{VIOLET}"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite"><mpath href="#p2"/></animateMotion></circle>
    <circle r="4" fill="{AMBER}"><animateMotion dur="1.4s" begin="-0.4s" repeatCount="indefinite"><mpath href="#p3"/></animateMotion></circle>"""
    css = f""".type {{ overflow: hidden; }}
 .caret {{ animation: blink 1s steps(1) infinite; }}
 .reveal {{ clip-path: inset(0 100% 0 0); animation: reveal 1.6s steps(28) .5s forwards; }}
 @keyframes reveal {{ to {{ clip-path: inset(0 0 0 0); }} }}
 @media (prefers-reduced-motion: reduce) {{ .reveal {{ clip-path: none; }} }}"""
    body = f"""
    <rect width="{W}" height="{H}" rx="18" fill="{BG}"/>
    <g stroke="{TEAL}" stroke-opacity=".06">{grid}</g>
    <rect class="sweep" x="0" y="0" width="300" height="{H}" fill="url(#beam)"/>
    <rect x="0" y="{H-3}" width="{W}" height="3" fill="url(#acc)"/>
    <text class="in" x="70" y="92" font-family="{MONO}" font-size="15" fill="{TEAL}">~/oioVIKoio $ cat perfil</text>
    <text class="in" style="animation-delay:.2s" x="68" y="160" font-family="{SANS}" font-size="58" font-weight="800" fill="{TXT}">Víctor Santamaría</text>
    <g class="reveal"><text x="70" y="208" font-family="{MONO}" font-size="22" font-weight="600" fill="url(#acc)">Desarrollador backend junior</text></g>
    <rect class="caret" x="{70 + tw('Desarrollador backend junior', 22, mono=True) + 6:.0f}" y="190" width="11" height="22" fill="{TEAL}"/>
    {chips}
    <g class="in" style="animation-delay:.6s">{nodes}</g>
    <text x="1130" y="318" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">Lima, Perú</text>
    <circle class="pulse" cx="1145" cy="314" r="4" fill="{LIME}"/>"""
    save("banner.svg", svg(W, H, body, "Víctor Santamaría, desarrollador backend junior. Java, Spring Boot, Python, Django, Kotlin y PostgreSQL. Lima, Perú.", css))


# ---------- 0. portada (imagen de Victor) ----------
def portada():
    import base64
    src = os.path.join(OUT, "portada.jpeg")
    if not os.path.exists(src):
        print("falta assets/portada.jpeg"); return
    b64 = base64.b64encode(open(src, "rb").read()).decode()
    W, H = 1200, 520  # recorta arriba y abajo (la imagen es 736x414)
    body = f"""<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
    <g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="#000"/>
    <image href="data:image/jpeg;base64,{b64}" x="0" y="-77" width="{W}" height="675" style="image-rendering:pixelated"/>
    <rect class="sweep" x="0" y="0" width="300" height="{H}" fill="url(#beam)"/></g>
    <rect x="0" y="{H-3}" width="{W}" height="3" fill="url(#acc)"/>"""
    save("portada.svg", svg(W, H, body, "Portada: dos manos en pixel art a punto de tocarse alrededor de una ventana PROJECT.EXE"))


# ---------- 2. terminal ----------
def terminal():
    W = 1000
    lines = [
        ("cmd", "whoami"),
        ("out", [("Víctor Santamaría", LIME), ("  # Lima, Perú", MUTED)]),
        ("cmd", "cat estudios.md"),
        ("out", [("Diseño y Desarrollo de Software", AMBER), (" @ Tecsup", TXT), ("  # 4.º ciclo terminado", MUTED)]),
        ("cmd", 'grep -i "me gusta" sobre-mi.txt'),
        ("out", [("backend · bases de datos · APIs REST · automatizar todo en Linux", SKY)]),
        ("cmd", "ls logros/"),
        ("out", [("scrum-master-gastromind/  kativa-en-uso/  claycounter-iot/  lead-tecsup/", VIOLET)]),
    ]
    y, body, d = 92, "", 0.3
    for kind, val in lines:
        if kind == "cmd":
            y += 12
            body += f'<text class="in" style="animation-delay:{d:.1f}s" x="34" y="{y}" font-family="{MONO}" font-size="17"><tspan fill="{TEAL}">❯ </tspan><tspan fill="{TXT}">{esc(val)}</tspan></text>'
        else:
            spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in val)
            body += f'<text class="in" style="animation-delay:{d:.1f}s" x="34" y="{y}" font-family="{MONO}" font-size="16">{spans}</text>'
        y += 30; d += 0.45
    y += 12
    body += f'<text class="in" style="animation-delay:{d:.1f}s" x="34" y="{y}" font-family="{MONO}" font-size="17" fill="{TEAL}">❯ <tspan class="blink" fill="{TXT}">█</tspan></text>'
    H = y + 30
    head = f"""<rect width="{W}" height="{H}" rx="14" fill="{BG}" stroke="{LINE}"/>
    <path d="M0 14 a14 14 0 0 1 14 -14 h{W-28} a14 14 0 0 1 14 14 v32 h-{W} z" fill="{CARD}"/>
    <line x1="0" y1="46" x2="{W}" y2="46" stroke="url(#acc)" stroke-opacity=".6"/>
    <circle cx="26" cy="23" r="6" fill="{CORAL}"/><circle cx="46" cy="23" r="6" fill="{AMBER}"/><circle cx="66" cy="23" r="6" fill="{LIME}"/>
    <text x="{W/2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">vik@cachyos — zsh</text>"""
    save("terminal.svg", svg(W, H, head + body, "Terminal: Víctor Santamaría, Lima, Perú. Estudia Diseño y Desarrollo de Software en Tecsup, 4.º ciclo terminado. Le gusta el backend, las bases de datos, las APIs REST y automatizar en Linux. Logros: Scrum Master en GastroMind, KATIVA en uso, CLAYCOUNTER IoT y LEAD Tecsup."))


# ---------- 3. stack ----------
STACK = [
    ("Backend", TEAL, ["Java", "Spring Boot", "Python", "Django", "PHP", "Laravel", "API REST"]),
    ("Móvil", SKY, ["Kotlin", "Jetpack Compose", "MVVM", "Room"]),
    ("Bases de datos", AMBER, ["PostgreSQL", "MySQL", "MariaDB", "Oracle"]),
    ("Frontend", VIOLET, ["HTML", "CSS", "JavaScript", "TypeScript", "Bootstrap", "Tailwind CSS"]),
    ("DevOps y calidad", LIME, ["Docker", "AWS", "GitHub Actions", "JUnit", "JMeter", "SonarQube"]),
    ("Entorno", CORAL, ["Linux · CachyOS", "Neovim", "Git", "IntelliJ IDEA", "VS Code", "Postman"]),
]


def stack():
    W, colw, gap = 1200, 588, 24
    body, yy, d = "", [0, 0], 0.1
    for i, (name, color, items) in enumerate(STACK):
        col = i % 2
        x0, y0 = col * (colw + gap), yy[col]
        # calcular filas de chips
        cx, cy, chips = x0 + 22, y0 + 50, ""
        for it in items:
            w = tw(it, 13, bold=True) + 28
            if cx + w > x0 + colw - 20:
                cx, cy = x0 + 22, cy + 40
            c, _ = chip(cx, cy, it, color, d); chips += c; d += 0.05
            cx += w + 9
        h = cy - y0 + 50
        body += card(x0 + 1, y0 + 1, colw - 2, h, color, .35) + label(x0 + 22, y0 + 32, name, color) + chips
        yy[col] += h + 16
    H = max(yy) - 14
    save("stack.svg", svg(W, H, body, "Stack: " + ". ".join(f"{n}: {', '.join(i)}" for n, _, i in STACK)))


# ---------- 4. proyectos ----------
PROYECTOS = [
    ("proyecto-gastromind.svg", "GastroMind", "INTEGRADOR · SUSTENTADO", TEAL,
     ["Plataforma B2B para restaurantes: costos,", "mermas e inventario por receta.", "Fui Scrum Master y dev backend."],
     ["Spring Boot", "Django", "Kotlin", "PostgreSQL"]),
    ("proyecto-claycounter.svg", "CLAYCOUNTER", "IOT · INNOVACIÓN", AMBER,
     ["Control de aforo con ESP32-CAM: cuenta", "entradas y salidas con OpenCV y lo muestra", "en vivo en una app Android."],
     ["ESP32", "OpenCV", "WebSocket", "Kotlin"]),
    ("proyecto-kativa.svg", "KATIVA", "EN USO · CÓDIGO PRIVADO", LIME,
     ["App Android de inventario, ventas y envíos", "para un negocio textil. La usa a diario", "una clienta real."],
     ["Kotlin", "Compose", "Room", "JUnit"]),
    ("proyecto-mas.svg", "Más proyectos", "LABS Y CURSOS", VIOLET,
     ["Laboratorios y exámenes de Spring Boot,", "Django, Android y Oracle, hechos durante", "la carrera. Míralos en mis repositorios →"],
     ["Spring Boot", "Django", "Android"]),
]


def proyecto(fname, title, pill, color, desc, tags):
    W, H = 600, 280
    pw = tw(pill, 11, mono=True) + len(pill) * 1.5 + 40
    body = f"""<defs><radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{color}" stop-opacity=".22"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
    {card(1, 1, W-2, H-2, color, .45, 18)}
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#glow)"/>
    <rect class="grow" x="24" y="1" width="{W-48}" height="2" fill="{color}"/>
    <rect x="28" y="30" width="{pw:.0f}" height="24" rx="12" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".6"/>
    <circle class="pulse" cx="42" cy="42" r="4" fill="{color}"/>
    <text x="52" y="46" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.5" fill="{color}">{esc(pill)}</text>
    <text class="in" x="28" y="104" font-family="{SANS}" font-size="34" font-weight="800" fill="{TXT}">{esc(title)}</text>"""
    for i, l in enumerate(desc):
        body += f'<text class="in" style="animation-delay:{.2 + i*.12:.2f}s" x="28" y="{140 + i*24}" font-family="{SANS}" font-size="16" fill="{MUTED}">{esc(l)}</text>'
    x = 28
    for i, t in enumerate(tags):
        c, w = chip(x, 222, t, color, .6 + i * .1); body += c; x += w + 8
    save(fname, svg(W, H, body, f"{title} ({pill.lower()}): {' '.join(desc)} Stack: {', '.join(tags)}."))


# ---------- 5. contacto ----------
def contacto():
    W, H = 1200, 190
    dots = "".join(f'<circle class="pulse" style="animation-delay:{i*.3:.1f}s" cx="{x}" cy="{y}" r="4" fill="{TEAL}"/>'
                   for i, (x, y) in enumerate([(960, 60), (1010, 110), (1070, 70), (1120, 130), (1040, 150)]))
    body = f"""{card(1, 1, W-2, H-2, TEAL, .45, 18)}
    <rect class="sweep" x="0" y="0" width="300" height="{H}" fill="url(#beam)"/>
    <polyline points="960,60 1010,110 1070,70 1120,130 1040,150 1010,110" fill="none" stroke="{TEAL}" stroke-opacity=".35" stroke-dasharray="4 5"/>{dots}
    {label(50, 58, "Abierto a prácticas y proyectos", LIME)}
    <text class="in" x="48" y="118" font-family="{SANS}" font-size="42" font-weight="800" fill="{TXT}">¿Armamos algo <tspan fill="{TEAL}">juntos?</tspan></text>
    <text class="in" style="animation-delay:.3s" x="50" y="154" font-family="{SANS}" font-size="16" fill="{MUTED}">Prácticas preprofesionales, proyectos de equipo o una idea que quieras sacar adelante: escríbeme.</text>"""
    save("contacto.svg", svg(W, H, body, "¿Armamos algo juntos? Abierto a prácticas preprofesionales y proyectos."))


def boton(fname, texto, sub, color, icon):
    W, H = 300, 64
    body = f"""{card(1, 1, W-2, H-2, color, .6, 14)}
    <circle cx="34" cy="32" r="17" fill="{color}" fill-opacity=".15" stroke="{color}" stroke-opacity=".6"/>
    <text x="34" y="38" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="800" fill="{color}">{icon}</text>
    <text x="62" y="28" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{color}">{esc(sub)}</text>
    <text x="62" y="47" font-family="{SANS}" font-size="15" font-weight="600" fill="{TXT}">{esc(texto)}</text>"""
    save(fname, svg(W, H, body, f"{sub}: {texto}"))


# ---------- 6. estadísticas y actividad (API de GitHub) ----------
def api(url, data=None):
    req = urllib.request.Request(url, data=data, headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json", "User-Agent": "perfil-svg"})
    return json.load(urllib.request.urlopen(req))


LANG_COL = [TEAL, SKY, AMBER, VIOLET, LIME, CORAL]


def estadisticas():
    q = """query($l:String!){user(login:$l){followers{totalCount}
      repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){totalCount nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
      contributionsCollection{totalCommitContributions totalPullRequestContributions restrictedContributionsCount
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"""
    u = api("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"l": USER}}).encode())["data"]["user"]
    cc = u["contributionsCollection"]; cal = cc["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    by = {d["date"]: d["contributionCount"] for d in days}
    d0 = date.today(); racha = 0
    if by.get(d0.isoformat(), 0) == 0: d0 -= timedelta(days=1)
    while by.get(d0.isoformat(), 0) > 0: racha += 1; d0 -= timedelta(days=1)
    mejor = cur = 0
    for x in days:
        cur = cur + 1 if x["contributionCount"] else 0; mejor = max(mejor, cur)
    langs = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    tot = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]

    # tarjeta de números + lenguajes
    W, H = 1200, 250
    nums = [("Contribuciones", cal["totalContributions"], "en el último año", TEAL),
            ("Commits", cc["totalCommitContributions"], "este año", SKY),
            ("Mejor racha", mejor, f"{'día seguido' if mejor == 1 else 'días seguidos'} · actual: {racha}", AMBER),
            ("Repos públicos", u["repositories"]["totalCount"], f"{u['followers']['totalCount']} seguidores", VIOLET)]
    body = ""
    for i, (lab, n, sub, c) in enumerate(nums):
        x, y = (i % 2) * 290, (i // 2) * 127
        body += card(x + 1, y + 1, 276, 115, c, .35) + label(x + 20, y + 32, lab, c)
        body += f'<text class="in" style="animation-delay:{i*.12:.2f}s" x="{x+20}" y="{y+82}" font-family="{SANS}" font-size="40" font-weight="800" fill="{TXT}">{n}</text>'
        body += f'<text x="{x+22}" y="{y+102}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(sub)}</text>'
    lx = 580
    body += card(lx + 1, 1, W - lx - 2, H - 10, TEAL, .35) + label(lx + 22, 33, "Lenguajes (repos públicos)", TEAL)
    for i, (name, size) in enumerate(top):
        y = 62 + i * 29; pct = size / tot * 100; c = LANG_COL[i % 6]; bw = (W - lx - 260) * size / top[0][1]
        body += f'<text x="{lx+22}" y="{y+14}" font-family="{SANS}" font-size="14" font-weight="600" fill="{TXT}">{esc(name)}</text>'
        body += f'<rect x="{lx+150}" y="{y+3}" width="{W-lx-260}" height="12" rx="6" fill="{LINE}"/>'
        body += f'<rect class="grow" style="animation-delay:{.2+i*.1:.1f}s" x="{lx+150}" y="{y+3}" width="{bw:.0f}" height="12" rx="6" fill="{c}"/>'
        body += f'<text x="{W-30}" y="{y+14}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{MUTED}">{pct:.1f}%</text>'
    save("estadisticas.svg", svg(W, H, body, f"Estadísticas: {cal['totalContributions']} contribuciones en el último año, {cc['totalCommitContributions']} commits, racha de {racha} {'día' if racha == 1 else 'días'}. Lenguajes: " + ", ".join(f"{n} {s/tot*100:.0f}%" for n, s in top)))

    # mapa de contribuciones
    weeks = cal["weeks"]; cs, g = 17, 4
    W2 = 1200; H2 = 60 + 7 * (cs + g) + 50
    mx = max(by.values()) or 1
    shades = [LINE, "#134e4a", "#0f766e", "#14b8a6", "#5eead4"]
    body = card(1, 1, W2 - 2, H2 - 2, TEAL, .35) + label(24, 34, "Contribuciones del último año", TEAL)
    body += f'<text x="{W2-24}" y="34" text-anchor="end" font-family="{SANS}" font-size="13" fill="{MUTED}">{cal["totalContributions"]} en total</text>'
    ox = (W2 - len(weeks) * (cs + g)) / 2; mes_prev = None
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    for wi, w in enumerate(weeks):
        m = int(w["contributionDays"][0]["date"][5:7])
        if m != mes_prev and wi < len(weeks) - 2:
            body += f'<text x="{ox + wi*(cs+g):.0f}" y="62" font-family="{SANS}" font-size="11" fill="{MUTED}">{meses[m-1]}</text>'; mes_prev = m
        for dd in w["contributionDays"]:
            n = dd["contributionCount"]; lvl = 0 if n == 0 else min(4, 1 + int(3 * n / mx))
            body += f'<rect class="in" style="animation-delay:{wi*.012:.2f}s" x="{ox + wi*(cs+g):.0f}" y="{72 + dd["weekday"]*(cs+g)}" width="{cs}" height="{cs}" rx="4" fill="{shades[lvl]}"/>'
    ly = H2 - 26
    body += f'<text x="{W2-190}" y="{ly+12}" font-family="{SANS}" font-size="11" fill="{MUTED}">menos</text>'
    for i, s in enumerate(shades):
        body += f'<rect x="{W2-150+i*18}" y="{ly}" width="14" height="14" rx="3" fill="{s}"/>'
    body += f'<text x="{W2-56}" y="{ly+12}" font-family="{SANS}" font-size="11" fill="{MUTED}">más</text>'
    save("actividad.svg", svg(W2, H2, body, f"Mapa de contribuciones del último año: {cal['totalContributions']} en total."))


if __name__ == "__main__":
    portada(); banner(); terminal(); stack(); contacto()
    for p in PROYECTOS: proyecto(*p)
    boton("contacto-linkedin.svg", "Víctor Santamaría", "LINKEDIN", SKY, "in")
    boton("contacto-github.svg", "oioVIKoio", "GITHUB", TEAL, "⌥")
    if TOKEN:
        estadisticas()
    else:
        print("sin GITHUB_TOKEN: no se generan estadísticas")
