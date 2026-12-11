#!/usr/bin/env python3
"""
build_assets.py — génère tous les SVG animés du profil GitHub (SMIL, zéro JS).

  1. Modifie la section CONFIG ci-dessous
  2. Lance :  python3 scripts/build_assets.py
  3. Commit le dossier assets/

Aucune dépendance externe (stdlib uniquement).
"""
import math
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR", os.path.join(HERE, "..", "assets"))
PREVIEW = os.environ.get("PREVIEW") == "1"   # rendu statique (état final) pour aperçu PNG
os.makedirs(OUT, exist_ok=True)

# ════════════════════════════════════════════════════════════════
#  CONFIG — tout ce qui est personnalisable est ici
# ════════════════════════════════════════════════════════════════
HANDLE = "ABDEL_G06"                                   # gros titre glitch du hero
PROMPT_USER = "abdel@void"                             # prompt du terminal
TAGLINE = "build systems // break limits // ship pixels"
BARS = [("LEARNING", 82, "g"), ("CREATING", 94, "c"), ("DEPLOYING", 67, "v")]  # (label, %, couleur g/c/v)

# Projets : (idx, nom_fichier, STATUS, couleur_status, STACK, [lignes description], "AbdelG06/repo")
# Lignes de description : 44 caractères max chacune, 3 lignes max.
PROJECTS = [
    ("01", "jeu_echecs", "ACTIVE", "g", "Qt6 / QML / C++ / Stockfish",
     ["Chess game, dark/gold interface,", "Stockfish engine driven via QProcess."],
     "AbdelG06/JeuEchecs"),
    ("02", "social_dashboard", "ACTIVE", "g", "Python / Pandas / SQLite / Streamlit",
     ["IG, TikTok & YouTube CSV exports go in,", "a live engagement dashboard comes out:", "rates, best posting days."],
     "AbdelG06/social-dashboard"),
    ("03", "log_analyzer", "IN_DEV", "c", "Python",
     ["Turns raw log files into structured,", "searchable signal."],
     "AbdelG06/log-analyzer"),
    ("04", "portfolio_shell", "ACTIVE", "g", "HTML / CSS / JS / Three.js",
     ["Portfolio built as a code-editor shell:", "tabs, boot sequence, 3D constellation."],
     "AbdelG06/portfolio"),
]


def dots(key, val, width=24, lead="  [x] "):
    pad = "." * max(2, width - len(key) - 2)
    return [(lead, "g"), (key, "w"), (" " + pad + " ", "d"), (val, "c")]


def folders(names):
    segs = [("  ", "d")]
    for n in names:
        segs += [(n, "c"), ("/", "v"), ("   ", "d")]
    return segs


def mission(mid, name, state, mark="▶", mc="g", sc="g"):
    return [(f"  [{mark}] ", mc), (mid, "c"), ("  ", "d"), (name.ljust(18), "w"), (":: ", "d"), (state, sc)]


# Terminal "shell" : ("cmd", texte) ou ("out", [(texte, couleur), ...])
SHELL = [
    ("cmd", "cat /etc/skills"),
    ("out", dots("systems_programming", "C / C++ / Qt6 / QML")),
    ("out", dots("data_pipelines", "Python / Pandas / SQLite")),
    ("out", dots("web_interfaces", "TypeScript / Next.js / Three.js")),
    ("out", dots("computer_vision", "Python / OpenCV")),
    ("cmd", "ls ./technologies"),
    ("out", folders(["python", "cpp", "typescript", "qt6-qml"])),
    ("out", folders(["nextjs", "threejs", "supabase", "godot4"])),
    ("cmd", "git status"),
    ("out", [("On branch ", "d"), ("main", "g")]),
    ("out", [("Your branch is ahead of 'origin/ideas' by ", "d"), ("∞", "v"), (" commits.", "d")]),
    ("out", [("Changes not staged for commit:", "d")]),
    ("out", [("    modified:   ", "v"), ("log_analyzer/", "w")]),
    ("out", [("    modified:   ", "v"), ("social_dashboard/", "w")]),
    ("out", [("    new file:   ", "g"), ("next_big_thing/", "w")]),
    ("cmd", "./current_missions.sh"),
    ("out", mission("M01", "log_analyzer", "RUNNING")),
    ("out", mission("M02", "social_dashboard", "RUNNING")),
    ("out", mission("M03", "esisa_creators", "LEADING", sc="c")),
    ("out", mission("M04", "next_big_thing", "CLASSIFIED", mark="◌", mc="d", sc="v")),
]

# ════════════════════════════════════════════════════════════════
#  MOTEUR SVG
# ════════════════════════════════════════════════════════════════
FONT = "'JetBrains Mono','Fira Code','SF Mono',SFMono-Regular,Consolas,Menlo,'Liberation Mono','Courier New',monospace"
G, C, V = "#00FF9C", "#00D9FF", "#B026FF"
BG = "#050505"
COL = {"g": G, "c": C, "v": V, "w": "#d6fff0", "d": "#5f7a73", "r": "#ff4d6d"}


def adv(fs):
    return fs * 0.6          # chasse d'un monospace ≈ 0.6 em (forcée via textLength)


class Doc:
    def __init__(self, w, h):
        self.w, self.h, self.defs, self.body, self.n = w, h, [], [], 0

    def nid(self, p="k"):
        self.n += 1
        return f"{p}{self.n}"

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
               f'width="{self.w}" height="{self.h}" font-family="{FONT}">'
               f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print("  ✓", name, f"{len(svg)//1024 or 1} KB")


def common_defs(d):
    d.defs.append(
        f'<linearGradient id="bd" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{d.w}" y2="0">'
        f'<stop offset="0" stop-color="{G}"/><stop offset=".55" stop-color="{C}"/><stop offset="1" stop-color="{V}"/></linearGradient>'
        f'<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{G}"/><stop offset="1" stop-color="{C}"/></linearGradient>'
        f'<linearGradient id="pl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{C}"/><stop offset="1" stop-color="{C}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="sb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{G}" stop-opacity=".10"/></linearGradient>'
        f'<filter id="glow" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        f'<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.2" fill="#000" opacity=".45"/></pattern>'
        f'<pattern id="gr" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{G}" stroke-opacity=".05"/></pattern>'
    )


def A(s):
    """Renvoie l'élément d'animation, sauf en mode aperçu statique."""
    return "" if PREVIEW else s


def t(x, y, s, color, fs=16, extra=""):
    # Les espaces de bord sont convertis en décalage (rendu identique partout, sans dépendre de xml:space)
    lead = len(s) - len(s.lstrip())
    s2 = s.strip()
    if not s2:
        return ""
    x += lead * adv(fs)
    s = s2
    n = len(s)
    return (f'<text x="{x:.1f}" y="{y}" fill="{color}" font-size="{fs}" textLength="{n * adv(fs):.1f}" '
            f'lengthAdjust="spacing" xml:space="preserve" {extra}>{escape(s)}</text>')


def seg_len(segs):
    return sum(len(s) for s, _ in segs)


def segs_svg(x, y, segs, fs):
    out, cx = [], x
    for s, k in segs:
        if s:
            out.append(t(cx, y, s, COL[k], fs))
            cx += len(s) * adv(fs)
    return "".join(out)


def clip_anim(w, start, n, dt, cyc, cw):
    """Effet 'typing' : la largeur du clip avance caractère par caractère (discret), en boucle."""
    if PREVIEW:
        return ""
    pts = [(0.0, 0.0)]
    if n <= 0:
        pts.append((start, w))
    else:
        for k in range(1, n + 1):
            pts.append((start + k * dt, w if k == n else k * cw + 3))
    kt = ";".join(f"{p[0] / cyc:.5f}" for p in pts)
    vals = ";".join(f"{p[1]:.1f}" for p in pts)
    return (f'<animate attributeName="width" dur="{cyc:.2f}s" repeatCount="indefinite" calcMode="discrete" '
            f'keyTimes="{kt}" values="{vals}"/>')


def typed(d, x, y, segs, start, dt, cyc, fs=16):
    n, a = seg_len(segs), adv(fs)
    w = n * a + 6
    cid = d.nid("k")
    d.defs.append(f'<clipPath id="{cid}"><rect x="{x - 2}" y="{y - fs - 3}" width="{w if PREVIEW else 0}" '
                  f'height="{fs * 1.7:.0f}">{clip_anim(w, start, n if dt > 0 else 0, dt, cyc, a)}</rect></clipPath>')
    return f'<g clip-path="url(#{cid})">{segs_svg(x, y, segs, fs)}</g>'


def appear(content, start, cyc):
    if PREVIEW:
        return f"<g>{content}</g>"
    return (f'<g opacity="0"><animate attributeName="opacity" values="0;1" keyTimes="0;{start / cyc:.5f}" '
            f'dur="{cyc:.2f}s" calcMode="discrete" repeatCount="indefinite"/>{content}</g>')


def cursor(x, y, fs, color=G):
    return (f'<rect x="{x:.1f}" y="{y - fs * 0.85:.1f}" width="{adv(fs):.1f}" height="{fs * 1.05:.1f}" fill="{color}">'
            + A('<animate attributeName="opacity" values="1;0" keyTimes="0;.5" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/>')
            + "</rect>")


def prompt_segs(path="~"):
    return [(PROMPT_USER, "g"), (":", "d"), (path, "c"), ("$ ", "v")]


def prompt_cmd(d, y, cmd, start, dt, cyc, fs=16, x=30, path="~"):
    ps = prompt_segs(path)
    px = x + seg_len(ps) * adv(fs)
    return (typed(d, x, y, ps, start, 0, cyc, fs) +
            typed(d, px, y, [(cmd, "w")], start + 0.3, dt, cyc, fs))


def frame(d, title, tbar=34):
    W, H = d.w, d.h
    common_defs(d)
    d.body.append(f'<rect width="{W}" height="{H}" rx="10" fill="{BG}"/><rect width="{W}" height="{H}" rx="10" fill="url(#gr)"/>')
    d.body.append(f'<path d="M0 10Q0 0 10 0H{W - 10}Q{W} 0 {W} 10V{tbar}H0Z" fill="#09100e"/>'
                  f'<line x1="0" y1="{tbar}" x2="{W}" y2="{tbar}" stroke="{G}" stroke-opacity=".18"/>')
    for i, col in enumerate((V, C, G)):
        d.body.append(f'<circle cx="{20 + 18 * i}" cy="17" r="5" fill="{col}" opacity=".85"/>')
    d.body.append(t(W / 2 - len(title) * adv(12) / 2, 21, title, COL["d"], 12))


def finish(d):
    W, H = d.w, d.h
    d.body.append(f'<rect width="{W}" height="{H}" rx="10" fill="url(#sl)" opacity=".5"/>')
    d.body.append(f'<rect width="{W}" height="70" y="-70" fill="url(#sb)">'
                  + A(f'<animate attributeName="y" values="-70;{H}" dur="6s" repeatCount="indefinite"/>') + '</rect>')
    d.body.append(f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="none" stroke="url(#bd)" stroke-width="1.5" opacity=".9"/>')


def glitch_text(x, y, fs, text, cyc_g=5.0):
    """Titre néon avec décalage chromatique (glitch périodique)."""
    L = len(text) * adv(fs)

    def tx(fill, op=1.0, anim=""):
        return (f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="700" fill="{fill}" opacity="{op}" '
                f'textLength="{L:.1f}" lengthAdjust="spacing">{escape(text)}{anim}</text>')

    def gl(dx):
        return A(f'<animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="{cyc_g}s" '
                 f'repeatCount="indefinite" keyTimes="0;.86;.88;.9;.92" values="0 0;0 0;{dx} 0;{-dx} 1;0 0"/>')
    return (tx(V, .8, gl(-7)) + tx(C, .7, gl(7)) + f'<g filter="url(#glow)">{tx("url(#tg)")}</g>'), L


# ════════════════════════════════════════════════════════════════
#  ASSETS
# ════════════════════════════════════════════════════════════════
def hero():
    W, H, cyc, X = 900, 400, 18.0, 30
    d = Doc(W, H)
    frame(d, f"{PROMPT_USER}: ~ — zsh")

    # radar
    cx, cy, r = 770, 240, 95
    x2, y2 = cx + r * math.cos(math.radians(30)), cy - r * math.sin(math.radians(30))
    rad = [f'<g opacity=".9">']
    for k in (1, .66, .33):
        rad.append(f'<circle cx="{cx}" cy="{cy}" r="{r * k:.0f}" fill="none" stroke="{G}" stroke-opacity=".22"/>')
    rad.append(f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{G}" stroke-opacity=".15"/>'
               f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}" stroke="{G}" stroke-opacity=".15"/>')
    rad.append(f'<g><path d="M{cx} {cy}L{cx + r} {cy}A{r} {r} 0 0 0 {x2:.1f} {y2:.1f}Z" fill="{G}" fill-opacity=".16"/>'
               f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{G}" stroke-width="1.5"/>'
               + A(f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="4s" repeatCount="indefinite"/>')
               + '</g>')
    for i, (bx, by, col) in enumerate(((740, 212, V), (815, 270, C), (782, 300, G))):
        rad.append(f'<circle cx="{bx}" cy="{by}" r="3" fill="{col}">'
                   + A(f'<animate attributeName="opacity" values="1;.1;1" dur="{2.2 + i * .5}s" begin="{i * .4}s" repeatCount="indefinite"/>')
                   + '</circle>')
    rad.append('</g>')
    d.body.append("".join(rad))
    label = "SCAN :: 3 SIGNALS"
    d.body.append(t(cx - len(label) * adv(11) / 2, cy + r + 24, label, COL["d"], 11))

    # whoami + titre glitch
    d.body.append(prompt_cmd(d, 76, "whoami", 0.5, 0.07, cyc))
    title_svg, _ = glitch_text(X, 142, 54, HANDLE)
    d.body.append(appear(title_svg, 1.5, cyc))
    d.body.append(typed(d, X, 178, [("> ", "v"), (TAGLINE, "c")], 2.4, 0.03, cyc))

    # status --live
    d.body.append(prompt_cmd(d, 228, "status --live", 4.3, 0.06, cyc))
    tx0, tw = X + 11 * adv(16) + 4, 300
    for i, (lab, pct, k) in enumerate(BARS):
        y, s = 262 + 30 * i, 5.2 + 0.4 * i
        wfill = (tw - 2) * pct / 100
        kt = f"0;{s / cyc:.4f};{(s + 1.3) / cyc:.4f};1"
        fill = (f'<rect x="{tx0 + 1:.1f}" y="{y - 10}" height="9" rx="1.5" fill="{COL[k]}" width="{wfill:.1f}">'
                + (A(f'<animate attributeName="width" values="0;0;{wfill:.1f};{wfill:.1f}" keyTimes="{kt}" dur="{cyc}s" repeatCount="indefinite"/>')
                   if not PREVIEW else "") + '</rect>')
        row = (t(X, y, lab.ljust(11), COL[k]) +
               f'<rect x="{tx0:.1f}" y="{y - 11}" width="{tw}" height="11" rx="2" fill="none" stroke="{COL["d"]}" stroke-opacity=".7"/>' +
               fill + t(tx0 + tw + 14, y, f"{pct}%", COL[k]))
        d.body.append(appear(row, s, cyc))

    # prompt final + curseur
    ps = prompt_segs()
    fx = X + seg_len(ps) * adv(16)
    d.body.append(appear(segs_svg(X, 372, ps, 16) + cursor(fx, 372, 16), 7.8, cyc))
    finish(d)
    d.save("hero.svg")


def terminal():
    W, fs, lh, X = 900, 15, 23, 30
    y, t0, plan = 76, 0.5, []
    for kind, val in SHELL:
        if kind == "cmd":
            if plan:
                y += 12
            plan.append((kind, val, y, t0))
            t0 += 0.3 + len(val) * 0.045 + 0.5
        else:
            plan.append((kind, val, y, t0))
            t0 += 0.2
        y += lh
    y += 12
    final_y, tfinal = y, t0 + 0.3
    H, cyc = y + 38, tfinal + 7.0
    d = Doc(W, H)
    frame(d, f"{PROMPT_USER}: ~/shell — 80×24")
    ps = prompt_segs()
    for kind, val, yy, ts in plan:
        if kind == "cmd":
            d.body.append(prompt_cmd(d, yy, val, ts, 0.045, cyc, fs, X))
        else:
            d.body.append(typed(d, X, yy, val, ts, 0, cyc, fs))
    fx = X + seg_len(ps) * adv(fs)
    d.body.append(appear(segs_svg(X, final_y, ps, fs) + cursor(fx, final_y, fs), tfinal, cyc))
    finish(d)
    d.save("terminal.svg")


def section(fname, idx, title, tag):
    W, H, cyc, fs = 900, 50, 9.0, 20
    d = Doc(W, H)
    common_defs(d)
    segs = [(f"[{idx}]", "v"), (" // ", "d"), (title, "w")]
    n = seg_len(segs)
    d.body.append(f'<g filter="url(#glow)">{typed(d, 4, 30, segs, 0.3, 0.05, cyc, fs)}</g>')
    lx = 4 + n * adv(fs) + 16
    d.body.append(f'<line x1="{lx:.1f}" y1="24" x2="896" y2="24" stroke="url(#bd)" stroke-width="1.2" opacity=".75"/>')
    d.body.append(f'<rect x="{lx:.1f}" y="22.5" width="46" height="3" fill="url(#pl)">'
                  + A(f'<animate attributeName="x" values="{lx:.1f};{896 - 46}" dur="4s" repeatCount="indefinite"/>') + '</rect>')
    d.body.append(t(896 - len(tag) * adv(11), 42, tag, COL["d"], 11))
    d.save(fname)


def divider():
    W, H = 900, 22
    d = Doc(W, H)
    common_defs(d)
    d.body.append(f'<line x1="40" y1="11" x2="428" y2="11" stroke="url(#bd)" stroke-opacity=".55"/>'
                  f'<line x1="472" y1="11" x2="860" y2="11" stroke="url(#bd)" stroke-opacity=".55"/>')
    d.body.append(f'<g filter="url(#glow)"><polygon points="450,4 457,11 450,18 443,11" fill="{G}">'
                  + A('<animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/>')
                  + '</polygon></g>')
    d.body.append(f'<circle cy="11" r="2" fill="{C}" cx="40">'
                  + A('<animate attributeName="cx" values="40;860;40" dur="9s" repeatCount="indefinite"/>')
                  + '</circle>')
    d.save("divider.svg")


def card(idx, name, status, sc, stack, desc, repo):
    W, H = 440, 216
    d = Doc(W, H)
    common_defs(d)
    d.body.append(f'<rect width="{W}" height="{H}" rx="8" fill="#070c0b"/><rect width="{W}" height="{H}" rx="8" fill="url(#gr)"/>')
    d.body.append(f'<path d="M0 8Q0 0 8 0H{W - 8}Q{W} 0 {W} 8V34H0Z" fill="#09100e"/>'
                  f'<line x1="0" y1="34" x2="{W}" y2="34" stroke="{G}" stroke-opacity=".2"/>')
    d.body.append(f'<rect y="33" width="60" height="2" fill="url(#pl)">'
                  + A(f'<animate attributeName="x" values="-60;{W}" dur="5s" begin="{int(idx) * .7:.1f}s" repeatCount="indefinite"/>') + '</rect>')
    d.body.append(segs_svg(18, 22, [(f"[{idx}] ", "v"), (name, "w"), (".exe", "d")], 14))
    sx = W - 18 - len(status) * adv(12)
    d.body.append(t(sx, 21, status, COL[sc], 12))
    d.body.append(f'<circle cx="{sx - 10:.1f}" cy="17" r="3.5" fill="{COL[sc]}">'
                  + A('<animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/>') + '</circle>')
    fs = 13
    d.body.append(segs_svg(22, 66, [("STATUS ", "d"), (": ", "d"), (status, sc)], fs))
    d.body.append(segs_svg(22, 88, [("STACK  ", "d"), (": ", "d"), (stack, "c")], fs))
    d.body.append(segs_svg(22, 114, [("DESCRIPTION", "d"), (":", "d")], fs))
    for i, line in enumerate(desc[:3]):
        d.body.append(segs_svg(22, 135 + 18 * i, [("> ", "v"), (line, "w")], fs))
    d.body.append(f'<line x1="18" y1="{H - 34}" x2="{W - 18}" y2="{H - 34}" stroke="{G}" stroke-opacity=".12"/>')
    d.body.append(f'<g>{t(22, H - 14, "▶ ", G, fs)}'
                  + A('<animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/>')
                  + f'</g>{t(22 + 2 * adv(fs), H - 14, "./open --repo", C, fs)}')
    d.body.append(t(W - 18 - len(repo) * adv(11), H - 14, repo, COL["d"], 11))
    d.body.append(f'<rect x=".7" y=".7" width="{W - 1.4}" height="{H - 1.4}" rx="8" fill="none" stroke="url(#bd)" stroke-width="1.3" opacity=".85"/>')
    d.save(f"module-{idx}.svg")


def footer():
    W, H, cyc, fs, X = 900, 280, 16.0, 16, 30
    d = Doc(W, H)
    frame(d, f"{PROMPT_USER}: ~/shutdown")
    d.body.append(prompt_cmd(d, 76, "./shutdown --graceful", 0.5, 0.05, cyc, fs, X))
    d.body.append(typed(d, X, 102, [("[ OK ] ", "g"), ("buffers flushed · sessions closed · coffee level: critical", "d")], 2.2, 0, cyc, 14))
    big = "END OF TRANSMISSION"
    ts, L = glitch_text(X, 172, 34, big)
    cur = (f'<rect x="{X + L + 6:.1f}" y="{172 - 30}" width="{adv(34):.1f}" height="4" fill="{G}" transform="translate(0 30)">'
           + A('<animate attributeName="opacity" values="1;0" keyTimes="0;.5" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/>') + '</rect>')
    d.body.append(appear(ts + cur, 3.0, cyc))
    st = [("SYSTEM STATUS: ", "d"), ("ONLINE", "g")]
    dx = X + seg_len(st) * adv(fs) + 14
    dot = (f'<circle cx="{dx:.1f}" cy="{211 - 5}" r="4" fill="{G}">'
           + A('<animate attributeName="r" values="3;5.5;3" dur="1.8s" repeatCount="indefinite"/>') + '</circle>')
    d.body.append(appear(segs_svg(X, 211, st, fs) + dot, 3.8, cyc))
    d.body.append(typed(d, X, 244, [("KEEP BUILDING. KEEP EVOLVING.", "c")], 4.6, 0.05, cyc, fs))
    finish(d)
    d.save("footer.svg")


if __name__ == "__main__":
    print("Building assets →", os.path.abspath(OUT))
    hero()
    terminal()
    divider()
    section("sec-shell.svg", "00", "SHELL_ACCESS", "// ssh abdel@void")
    section("sec-stack.svg", "01", "TECH_STACK", "// stack.json")
    section("sec-telemetry.svg", "02", "TELEMETRY", "// live from api.github.com")
    section("sec-modules.svg", "03", "SYSTEM_MODULES", "// ls ./modules")
    section("sec-uplink.svg", "04", "UPLINK", "// open channels")
    for p in PROJECTS:
        card(*p)
    footer()
    print("Done.")
