"""Header + footer v2 (Dec 2026): floating header with a mascot course menu, and a matching footer.

Run from the repo root:  python3 scripts/chrome_v2.py
Safe to run again: pages that already have the new markup are left alone.
Every link, label and id in the old header/footer is kept; only markup for the design is added.
The blog, duas and country builders copy the header and footer from existing pages, so they pick this up.
"""
import glob
import re
import sys

COURSES = [
    ("online-quran-classes-for-kids", "Quran Classes for Kids"),
    ("online-quran-classes-for-women", "Quran Classes for Women"),
    ("noorani-qaida-online", "Noorani Qaida"),
    ("learn-quran-online-for-beginners", "Quran Reading (Nazra)"),
    ("online-tajweed-classes", "Tajweed Classes"),
    ("online-hifz-program", "Hifz Program"),
    ("quran-translation-tafseer-classes", "Translation and Tafseer"),
    ("online-islamic-studies", "Islamic Studies"),
    ("juz-amma-memorization-online", "Juz Amma Memorisation"),
    ("online-salah-classes", "Salah (Namaz) Classes"),
    ("online-duas-course", "Daily Duas Course"),
    ("40-hadith-for-kids", "40 Hadith for Kids"),
    ("quran-classes-for-new-muslims", "Classes for New Muslims"),
]


def thumb(p, slug, w=64):
    return (f'<img class="qot-mm" src="{p}assets/img/course/{slug}-mascot-120.webp" alt="" '
            f'width="{w}" height="{w}" loading="lazy" decoding="async">')


def do_header(t, p):
    if "qot-mega" in t:
        return t, False
    # the first dropdown is the course list: make it the mascot menu
    m = re.search(r'(<li>)(\s*<a href="[^"]*#courses" data-courses>)', t)
    if not m:
        raise SystemExit("course menu not found")
    t = t[:m.start(1)] + '<li class="qot-has-mega">' + t[m.end(1):]
    t = t.replace('<div class="qot-dropdown">', '<div class="qot-dropdown qot-mega">', 1)
    i = t.index('qot-dropdown qot-mega')
    j = t.index('</div>', i)
    block = t[i:j]
    n = 0
    for slug, name in COURSES:
        old = f'<a href="{p}{slug}/">{name}</a>'
        if old not in block:
            raise SystemExit(f"menu link missing: {name}")
        block = block.replace(old, f'<a href="{p}{slug}/">{thumb(p, slug)}<span>{name}</span></a>', 1)
        n += 1
    t = t[:i] + block + t[j:]
    # countries item gets a class for its own layout
    t = re.sub(r'<li>(\s*<a href="[^"]*online-quran-classes-usa/" data-courses>)', r'<li class="qot-has-countries">\1', t, count=1)
    return t, True


FOOT_COLS = re.compile(r'<footer class="qot-foot">\s*<div class="qot-container qot-foot-grid">(.*?)</div>\s*<div class="qot-container qot-foot-bottom">(.*?)</div>\s*</footer>', re.S)


def do_footer(t, p):
    if "qot-foot-card" in t:
        return t, False
    m = FOOT_COLS.search(t)
    if not m:
        raise SystemExit("footer not found")
    grid, bottom = m.group(1), m.group(2)
    parade = "".join(
        f'<a href="{p}{slug}/" aria-label="{name}" title="{name}">{thumb(p, slug, 60)}</a>' for slug, name in COURSES)
    new = (
        '<footer class="qot-foot">\n'
        '  <div class="qot-foot-tiles" aria-hidden="true"></div>\n'
        '  <div class="qot-container">\n'
        '  <div class="qot-foot-card">\n'
        f'    <nav class="qot-foot-parade" aria-label="Our courses">{parade}</nav>\n'
        f'    <div class="qot-foot-grid">{grid}</div>\n'
        f'    <div class="qot-foot-bottom">{bottom}</div>\n'
        '  </div>\n'
        '  </div>\n'
        '  <div class="qot-foot-callig" aria-hidden="true">ترتيل</div>\n'
        '</footer>'
    )
    return t[:m.start()] + new + t[m.end():], True


def main(files):
    changed = 0
    for f in files:
        t = open(f, encoding="utf-8").read()
        if '<header class="qot-header">' not in t:
            continue
        bm = re.search(r'<a href="([^"]*)" class="qot-brand"', t)
        p = bm.group(1)
        if p == "./":
            p = ""  # the homepage links its pages without ./
        t, a = do_header(t, p)
        t, b = do_footer(t, p)
        if a or b:
            open(f, "w", encoding="utf-8").write(t)
            changed += 1
    print("pages updated:", changed)


if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("**/index.html", recursive=True)) + ["404.html"]
    main(files)
