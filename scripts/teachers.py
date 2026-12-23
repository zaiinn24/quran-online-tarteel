#!/usr/bin/env python3
"""Meet Our Teachers: the five real teachers, with facts confirmed by the owner (names, years of teaching,
languages). No qualifications are listed until the owner confirms them. Portraits are illustrated,
faceless avatars drawn here as SVG.
Writes assets/img/teachers/*.svg, adds a profile section + Person schema to /female-quran-teachers/
and a compact 'Teachers' Register' to /about-us/. Idempotent (marker comments)."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://quranonlinetarteel.net/"
LANGS = ["English", "Urdu", "Arabic"]

# name, slug, years, palette (background, pattern, hijab, hijab fold, abaya, skin, pin)
T = [
    ("Kausar Faiz", "kausar-faiz", 20, ("#1d1812", "#c79b45", "#c79b45", "#e2c47e", "#3b2a0c", "#e6c4a2", "star")),
    ("Rehana Bashir", "rehana-bashir", 15, ("#f1e4c6", "#b8913f", "#14324a", "#2c5272", "#0f2536", "#d7ab86", "crescent")),
    ("Maria Ali", "maria-ali", 10, ("#efdcd6", "#b0646f", "#7a2e3b", "#a24b59", "#4a1c24", "#efcdae", "flower")),
    ("Amna Tahir", "amna-tahir", 5, ("#dfe8dc", "#6f9a83", "#2f5d50", "#4c8473", "#1f3d35", "#c99a77", "dot")),
    ("Rimsha Tahir", "rimsha-tahir", 5, ("#ece3f1", "#9a86b8", "#5b4a7a", "#7d6aa0", "#3a2f50", "#e3ba98", "star")),
]


def pin(kind, c):
    x, y = 136, 150
    if kind == "star":
        return f'<path d="M{x} {y-9}l2.6 6.4 6.4 2.6-6.4 2.6-2.6 6.4-2.6-6.4-6.4-2.6 6.4-2.6z" fill="{c}"/>'
    if kind == "crescent":
        return f'<path d="M{x+4} {y-8}a9 9 0 1 0 0 16 7 7 0 1 1 0-16z" fill="{c}"/>'
    if kind == "flower":
        return "".join(f'<circle cx="{x+5*dx}" cy="{y+5*dy}" r="4" fill="{c}"/>' for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))) + f'<circle cx="{x}" cy="{y}" r="3" fill="#fffaf0"/>'
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/><circle cx="{x}" cy="{y}" r="2.4" fill="#fffaf0"/>'


def svg(p):
    bg, pat, hij, fold, aba, skin, kind = p
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 240" role="img" aria-hidden="true">'
        f'<defs><pattern id="g" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M17 3l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="none" stroke="{pat}" stroke-width="1.2" opacity=".35"/></pattern></defs>'
        f'<rect width="200" height="240" fill="{bg}"/><rect width="200" height="240" fill="url(#g)"/>'
        f'<path d="M14 240c6-52 40-74 86-74s80 22 86 74z" fill="{aba}"/>'
        f'<path d="M100 38c-38 0-54 34-54 72 0 34 8 62 24 76 9 8 19 12 30 12s21-4 30-12c16-14 24-42 24-76 0-38-16-72-54-72z" fill="{hij}"/>'
        f'<ellipse cx="100" cy="108" rx="29" ry="36" fill="{skin}"/>'
        f'<path d="M71 104c4-24 16-36 29-36s25 12 29 36c-6-14-16-22-29-22s-23 8-29 22z" fill="{hij}"/>'
        f'<path d="M66 150c14 16 54 16 68 0M74 172c12 10 40 10 52 0" fill="none" stroke="{fold}" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
        f'<path d="M72 214l28-10 28 10v14l-28-8-28 8z" fill="#fffaf0"/><path d="M100 204v16" stroke="#c79b45" stroke-width="2"/>'
        f'<path d="M78 230l22-12 22 12" fill="none" stroke="#8a6326" stroke-width="3" stroke-linecap="round"/>'
        + pin(kind, "#e2c47e" if bg != "#1d1812" else "#fffaf0") + "</svg>"
    )


def write_svgs():
    d = os.path.join(ROOT, "assets", "img", "teachers")
    os.makedirs(d, exist_ok=True)
    for name, slug, yrs, p in T:
        open(os.path.join(d, slug + ".svg"), "w").write(svg(p))


def put(s, start, end, block, anchor_after):
    if start in s:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: block, s, count=1, flags=re.S)
    i = s.index(anchor_after) + len(anchor_after)
    return s[:i] + block + s[i:]


def alt(name):
    return f"Illustrated portrait of {name}, female Quran teacher at Quran Online Tarteel"


def female_page():
    f = os.path.join(ROOT, "female-quran-teachers", "index.html")
    s = open(f, encoding="utf-8").read()
    cards = "".join(
        f'<article class="tch-card"><div class="tch-arch"><img src="../assets/img/teachers/{slug}.svg" width="200" height="240" loading="lazy" decoding="async" alt="{alt(name)}"></div>'
        f'<h3>{name}</h3><p class="tch-yrs"><b>{yrs}</b> years teaching the Quran</p>'
        f'<p class="tch-lang">{"".join(f"<span>{l}</span>" for l in LANGS)}</p></article>'
        for name, slug, yrs, p in T)
    block = (
        '<!--TEACHERS--><section class="sec bg-cream-2 tch-sec" id="our-teachers"><div class="container">'
        '<div class="section-head"><span class="eyebrow">Our Teachers</span><h2>Meet Our Female Quran Teachers</h2>'
        '<p>These five women teach every class at Quran Online Tarteel. Each of them explains lessons in English, Urdu and Arabic, '
        'and between them they bring 55 years of Quran teaching, from 20 years for our most experienced teacher to 5 for our newest.</p></div>'
        f'<div class="tch-grid">{cards}</div>'
        '<p class="tch-note">Portraits are illustrations, not photos. Your child meets the teacher in the free trial classes, '
        'and parents are welcome to sit in on any lesson. <a href="../free-trial/" class="in-link">Book 2 free classes</a></p>'
        '</div></section><!--/TEACHERS-->'
    )
    i = s.index("How We Choose Our Female Quran Teachers")
    anchor_end = s.index("</section>", i) + len("</section>")
    anchor = s[:anchor_end][-200:]
    s = put(s, "<!--TEACHERS-->", "<!--/TEACHERS-->", block, anchor)
    # stylesheet
    if "assets/teachers.css" not in s:
        s = s.replace('<link rel="stylesheet" href="../assets/site.css', '<link rel="stylesheet" href="../assets/teachers.css">\n<link rel="stylesheet" href="../assets/site.css', 1)
        # keep site.css first: move ours after it
        s = re.sub(r'(<link rel="stylesheet" href="\.\./assets/teachers\.css">)\n(<link rel="stylesheet" href="\.\./assets/site\.css[^>]*>)', r'\2\n\1', s)
    # Person schema
    people = {
        "@context": "https://schema.org", "@type": "ItemList", "@id": SITE + "female-quran-teachers/#teachers",
        "name": "Female Quran teachers at Quran Online Tarteel",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "item": {
                "@type": "Person", "name": name, "gender": "Female", "jobTitle": "Quran teacher",
                "description": f"Female Quran teacher at Quran Online Tarteel with {yrs} years of teaching. Explains lessons in English, Urdu and Arabic.",
                "knowsLanguage": LANGS, "worksFor": {"@id": SITE + "#org"},
                "url": SITE + "female-quran-teachers/#our-teachers"}}
            for i, (name, slug, yrs, p) in enumerate(T)],
    }
    js = '<script type="application/ld+json" data-teachers>' + json.dumps(people, ensure_ascii=False) + "</script>"
    if "data-teachers>" in s:
        s = re.sub(r'<script type="application/ld\+json" data-teachers>.*?</script>', lambda m: js, s, count=1, flags=re.S)
    else:
        s = s.replace("</head>", js + "\n</head>", 1)
    open(f, "w", encoding="utf-8").write(s)


def about_page():
    f = os.path.join(ROOT, "about-us", "index.html")
    s = open(f, encoding="utf-8").read()
    rows = "".join(
        f'<li><span class="ab-cameo"><img src="../assets/img/teachers/{slug}.svg" width="100" height="120" loading="lazy" decoding="async" alt="{alt(name)}"></span>'
        f'<div><h3>{name}</h3><p>Explains in English, Urdu and Arabic</p></div><span class="ab-yrs"><b>{yrs}</b> years</span></li>'
        for name, slug, yrs, p in T)
    block = (
        '<!--TEACHERS--><section class="ab-teach" id="our-teachers"><div class="container"><div class="ab-ledger">'
        '<div class="ab-teach-head"><span class="ab-hand">The Teachers\' Register</span><h2>The Women Who Teach Your Children</h2>'
        '<p>Five teachers, all women, each with at least five years of teaching the Quran. Before any of them taught a single child, we listened to her recitation and watched her teach.</p></div>'
        f'<ol class="ab-reg">{rows}</ol>'
        '<p class="ab-teach-foot">Portraits are illustrations, not photos. <a href="../female-quran-teachers/#our-teachers" class="in-link">How we choose our teachers</a></p>'
        '</div></div></section><!--/TEACHERS-->'
    )
    s = put(s, "<!--TEACHERS-->", "<!--/TEACHERS-->", block, "</ol>\n</div></section>")
    open(f, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    write_svgs()
    female_page()
    about_page()
    print("teachers: svgs, female-quran-teachers, about-us")
