#!/usr/bin/env python3
"""Give each course page its own arrangement and visual layout, without changing any words, forms or links.

What it does on each page in CONFIG:
  1. Re-orders the content sections between the reviews block and the call-to-action, so each page tells
     its own story (hero, intro, fees and reviews stay where they are).
  2. Turns chosen tables into topic-specific components (journey path, timeline, cycle, plan cards, tiles,
     Arabic word cards, side-by-side comparison, "choose your start" cards). Every cell's content is kept;
     column headings become small labels.
  3. Adds a style modifier to chosen card grids (bento, numbered, quote, books ...).
  4. Re-balances section backgrounds and divider diamonds after the re-order.
It also injects scripts/layouts.css into assets/site.css between /*LAYOUTS*/ markers.
Idempotent: safe to run again (run it after service_unique.py, which rebuilds the deep sections as tables).
Usage: python3 scripts/page_layouts.py [slug ...]"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CONFIG = {
    "online-quran-classes-for-kids": dict(
        order=["What Do Kids Learn", "Which Quran Class Suits", "What Happens in a 30-Minute", "How We Keep", "How to Help Your Child", "How to Start", "Free Noorani Qaida PDF"],
        tables={"Which Quran Class Suits": "path", "What Happens in a 30-Minute": "timeline"},
        grids={"What Do Kids Learn": "lay-bento", "How to Help Your Child": "lay-num"}),
    "online-hifz-program": dict(
        order=["Who Is Ready", "Sabaq, Sabqi and Manzil", "A Sample Daily Hifz", "Online Hifz Course Plans"],
        tables={"Sabaq, Sabqi and Manzil": "cycle", "A Sample Daily Hifz": "timeline", "Online Hifz Course Plans": "plans"},
        grids={}),
    "online-quran-classes-for-women": dict(
        order=["Quran Study Plans for Every Season", "What Can Women Learn", "Which Online Quran Class Is Right", "Quran Classes for Adults That Fit", "What You Can Study on Days"],
        tables={"Which Online Quran Class Is Right": "choose"},
        grids={"Quran Study Plans for Every Season": "lay-stagger", "What Can Women Learn": "lay-num", "What You Can Study on Days": "lay-soft"}),
    "noorani-qaida-online": dict(
        order=["What You Learn in Noorani Qaida", "Noorani Qaida Letters Children Mix Up", "6 Mistakes Beginners Make", "How Our Noorani Qaida", "Free Noorani Qaida PDF"],
        tables={"What You Learn in Noorani Qaida": "path_ar", "Noorani Qaida Letters Children Mix Up": "tiles_ar0"},
        grids={"6 Mistakes Beginners Make": "lay-alert"}),
    "learn-quran-online-for-beginners": dict(
        order=["Where Should You Start", "How Beginners Progress", "What Our Online Quran Reading", "Indo-Pak or Madani"],
        tables={"Where Should You Start": "choose", "Indo-Pak or Madani": "vs"},
        grids={"What Our Online Quran Reading": "lay-bento"}),
    "online-tajweed-classes": dict(
        order=["Al-Fatiha Tajweed Checklist", "Tajweed Rules You Learn", "Lahn Jali and Lahn Khafi", "How Our Online Tajweed"],
        tables={"Al-Fatiha Tajweed Checklist": "words", "Tajweed Rules You Learn": "tiles_ar1"},
        grids={"Lahn Jali and Lahn Khafi": "lay-duo"}),
    "quran-translation-tafseer-classes": dict(
        order=["Best Surahs to Start Tafseer", "What You Learn in Our Online Tafseer", "Well-Known Tafseer Books", "Who Should Join"],
        tables={"Best Surahs to Start Tafseer": "tiles_ref"},
        grids={"What You Learn in Our Online Tafseer": "lay-num", "Well-Known Tafseer Books": "lay-books"}),
    "online-islamic-studies": dict(
        order=["What Students Learn", "Islamic Studies Topics by Age", "Key Dates in the Life", "What Children Learn at Each Age", "How to Join"],
        tables={"Islamic Studies Topics by Age": "path", "Key Dates in the Life": "timeline", "What Children Learn at Each Age": "choose"},
        grids={"What Students Learn": "lay-bento"}),
    "juz-amma-memorization-online": dict(
        order=["A Suggested Order for Juz Amma", "Juz Amma Surah List", "What You Learn in Our Juz Amma", "How Our Online Juz Amma"],
        tables={"A Suggested Order for Juz Amma": "path", "Juz Amma Surah List": "surahs"},
        grids={"What You Learn in Our Juz Amma": "lay-num"}),
    "online-salah-classes": dict(
        order=["What to Recite in Each Position", "5 Common Salah Mistakes", "What You Learn in Salah Classes", "What You Learn in Our Namaz", "How Our Online Namaz"],
        tables={"What to Recite in Each Position": "timeline", "What You Learn in Salah Classes": "path"},
        grids={"5 Common Salah Mistakes": "lay-alert", "What You Learn in Our Namaz": "lay-bento"}),
    "online-duas-course": dict(
        order=["Daily Duas from Morning to Night", "Duas Taught in the Course", "Duas You Learn", "How Our Online Duas"],
        tables={"Daily Duas from Morning to Night": "timeline", "Duas Taught in the Course": "choose"},
        grids={"Duas You Learn": "lay-num"}),
    "40-hadith-for-kids": dict(
        order=["Hadith Children Learn First", "Examples from the 40 Hadith", "What Kids Learn in Our Hadith", "How Our Online Hadith"],
        tables={"Hadith Children Learn First": "tiles_num", "Examples from the 40 Hadith": "tiles"},
        grids={"What Kids Learn in Our Hadith": "lay-bento"}),
    "quran-classes-for-new-muslims": dict(
        order=["Your First 30 Days After Shahada", "Questions Many New Muslim", "What You Learn in Our New Muslim", "A Gentle Plan for the First Months", "How Our New Muslim"],
        tables={"Your First 30 Days After Shahada": "path", "A Gentle Plan for the First Months": "timeline"},
        grids={"Questions Many New Muslim": "lay-quote", "What You Learn in Our New Muslim": "lay-num"}),
}

DIV = '<div class="divider on-{bg}" aria-hidden="true"><span><i></i></span></div>'


def strip_text(h):
    return re.sub(r"<[^>]+>", "", h).replace("&nbsp;", " ").strip()


def unwrap(c):
    c = c.strip()
    for pat in (r'^<span class="lvl">(.*)</span>$', r"^<b>(.*)</b>$"):
        m = re.match(pat, c, re.S)
        if m and "<" not in re.sub(r'<span class="kbd-ar"[^>]*>.*?</span>|<a [^>]*>.*?</a>|<br>', "", m.group(1)):
            c = m.group(1)
    return c


def parse_table(t):
    head = [h.strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
    body = re.search(r"<tbody>(.*)</tbody>", t, re.S).group(1)
    rows = [[unwrap(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)] for r in re.findall(r"<tr>(.*?)</tr>", body, re.S)]
    return head, rows


def lf(k, v):
    if not strip_text(v):
        return ""
    lab = f'<span class="lk">{k}</span>' if strip_text(k) else ""
    return f'<div class="lf">{lab}{v}</div>'


def build(kind, head, rows):
    H = head
    if kind in ("path", "path_ar"):
        items = []
        for i, r in enumerate(rows, 1):
            inner = f'<span class="lk">{H[0]}</span><div class="lay-ttl">{r[0]}</div>'
            for j in range(1, len(r)):
                if kind == "path_ar" and j == len(r) - 1:
                    inner += f'<span class="lk">{H[j]}</span><div class="lp-ar" lang="ar" dir="rtl">{r[j]}</div>'
                else:
                    inner += lf(H[j], r[j])
            items.append(f'<li class="lp-item"><div class="lp-node"><b>{i}</b></div><div class="lp-card">{inner}</div></li>')
        return '<ol class="lay-path">' + "".join(items) + "</ol>"
    if kind == "timeline":
        items = []
        for r in rows:
            inner = f'<span class="lk">{H[1]}</span><div class="lay-main">{r[1]}</div>' + "".join(lf(H[j], r[j]) for j in range(2, len(r)))
            items.append(f'<li class="tl-item"><div class="tl-badge"><span class="lk" style="color:#cdb98a">{H[0]}</span>{r[0]}</div><div class="tl-card">{inner}</div></li>')
        return '<ol class="lay-tl">' + "".join(items) + "</ol>"
    if kind == "choose":
        cards = []
        for r in rows:
            rest = "".join(lf(H[j], r[j]) for j in range(2, len(r)))
            cards.append(f'<div class="ch-card"><div class="ch-if"><span class="lk">{H[0]}</span><div class="lay-main">{r[0]}</div></div>'
                         f'<div class="ch-then"><span class="lk">{H[1]}</span>{r[1]}{rest}</div></div>')
        return '<div class="lay-choose">' + "".join(cards) + "</div>"
    if kind == "cycle":
        cards = []
        for r in rows:
            cards.append(f'<div class="cy-card"><div class="cy-ring"><span class="lk" style="color:#cdb98a;margin:0;font-size:9px">{H[0]}</span>{r[0]}</div>'
                         + "".join(lf(H[j], r[j]) for j in range(1, len(r))) + "</div>")
        loop = ('<svg class="cy-loop" viewBox="0 0 640 46" aria-hidden="true" fill="none" stroke="#c79b45" stroke-width="2" stroke-dasharray="6 6">'
                '<path d="M600 4 C600 40 40 40 40 4"/><path d="M34 12 L40 3 L47 11" stroke-dasharray="0"/></svg>')
        return '<div class="lay-cycle">' + "".join(cards) + "</div>" + loop
    if kind == "plans":
        cards = []
        for r in rows:
            cards.append(f'<div class="pl-card"><div class="pl-head"><span class="lk" style="color:#cdb98a">{H[0]}</span>{r[0]}<div class="pl-bar"><i></i></div></div>'
                         '<div class="pl-body">' + "".join(lf(H[j], r[j]) for j in range(1, len(r))) + "</div></div>")
        return '<div class="lay-plans">' + "".join(cards) + "</div>"
    if kind in ("tiles", "tiles_num", "tiles_ref"):
        cards = []
        for r in rows:
            if kind == "tiles_num":
                top = f'<span class="ti-badge"><span class="lk">{H[0]}</span> {r[0]}</span><span class="lk">{H[1]}</span><div class="lay-ttl">{r[1]}</div>'
                rest = range(2, len(r))
            elif kind == "tiles_ref":
                top = f'<span class="ti-badge"><span class="lk">{H[1]}</span> {r[1]}</span><span class="lk">{H[0]}</span><div class="lay-ttl">{r[0]}</div>'
                rest = range(2, len(r))
            else:
                top = f'<span class="lk">{H[0]}</span><div class="lay-ttl">{r[0]}</div>'
                rest = range(1, len(r))
            cards.append(f'<div class="ti-card">{top}' + "".join(lf(H[j], r[j]) for j in rest) + "</div>")
        cls = "lay-tiles big-num" if kind == "tiles_num" else "lay-tiles"
        return f'<div class="{cls}">' + "".join(cards) + "</div>"
    if kind in ("tiles_ar0", "tiles_ar1"):
        a = 0 if kind == "tiles_ar0" else 1
        cards = []
        for r in rows:
            ar = r[a]
            ar_html = ar if "kbd-ar" in ar else f'<span lang="ar" dir="rtl">{ar}</span>'
            top = f'<div class="ti-ar"><span class="lk" style="color:#cdb98a">{H[a]}</span>{ar_html}</div>'
            if a == 1:
                top += f'<span class="lk">{H[0]}</span><div class="lay-ttl">{r[0]}</div>'
            rest = [j for j in range(len(r)) if j not in (0, a)]
            cards.append(f'<div class="ti-card">{top}' + "".join(lf(H[j], r[j]) for j in rest) + "</div>")
        return '<div class="lay-tiles">' + "".join(cards) + "</div>"
    if kind == "surahs":
        cards = []
        for r in rows:
            cards.append(f'<div class="ti-card"><div class="ti-num"><b>{r[0]}</b></div><span class="lk">{H[0]}</span>'
                         f'<div class="ti-name"><span class="lk">{H[1]}</span>{r[1]}</div>' + lf(H[2], r[2]) + lf(H[3], r[3]) + "</div>")
        return '<div class="lay-tiles sm">' + "".join(cards) + "</div>"
    if kind == "words":
        cards = []
        for r in rows:
            cards.append(f'<div class="wd-card"><div class="wd-ar"><span class="lk" style="color:#cdb98a">{H[0]}</span>{r[0]}'
                         f'<div class="wd-ref"><span class="lk">{H[1]}</span>{r[1]}</div></div>'
                         f'<div class="wd-txt"><span class="lk">{H[2]}</span>{r[2]}</div></div>')
        return '<div class="lay-words">' + "".join(cards) + "</div>"
    if kind == "vs":
        out = f'<div class="lay-vs"><div class="vs-head"><div>{H[1]}</div><div>{H[2]}</div></div>'
        for r in rows:
            out += (f'<div class="vs-row"><div class="vs-label"><span class="lk">{r[0]}</span></div>'
                    f'<div class="vs-a"><span class="lk vs-mk">{H[1]}</span>{r[1]}</div><div class="vs-b"><span class="lk vs-mk">{H[2]}</span>{r[2]}</div></div>')
        return out + "</div>"
    raise ValueError(kind)


def h2_of(sec):
    m = re.search(r"<h2[^>]*>(.*?)</h2>", sec, re.S)
    return strip_text(m.group(1)) if m else ""


def transform_section(sec, cfg):
    h = h2_of(sec)
    for pre, kind in cfg["tables"].items():
        if h.startswith(pre) and '<div class="table-wrap">' in sec:
            m = re.search(r'<div class="table-wrap"><div class="table-scroll">(<table.*?</table>)</div></div>', sec, re.S)
            head, rows = parse_table(m.group(1))
            sec = sec[:m.start()] + build(kind, head, rows) + sec[m.end():]
    for pre, mod in cfg["grids"].items():
        if h.startswith(pre):
            sec = re.sub(r'<div class="(fgrid(?: (?:two|four))?) *(?: lay-[a-z]+)?"', lambda m: f'<div class="{m.group(1)} {mod}"', sec, count=1)
    return sec


def run(slug):
    cfg = CONFIG[slug]
    f = os.path.join(ROOT, slug, "index.html")
    s = open(f, encoding="utf-8").read()
    a = s.index("<!--/REVIEWS-->") + len("<!--/REVIEWS-->")
    b = s.index('<section class="cta-sec')
    region = s[a:b]
    blog = re.search(r"<!--BLOGLATEST-->.*?<!--/BLOGLATEST-->", region, re.S)
    blog_html = blog.group(0) if blog else ""
    region = region.replace(blog_html, "") if blog else region
    region = re.sub(r"<!--/?DEEP-->", "", region)
    region = re.sub(r'<div class="divider[^"]*" aria-hidden="true"><span><i></i></span></div>', "", region)
    SEC = r"(?:<!--SVCTABLE-->)?<section\b.*?</section>(?:<!--/SVCTABLE-->)?"
    secs = re.findall(SEC, region, re.S)
    leftover = re.sub(SEC, "", region, flags=re.S).strip()
    if leftover:
        raise SystemExit(f"{slug}: unexpected content between sections: {leftover[:120]}")
    explore = [x for x in secs if h2_of(x).startswith("More Online Quran Classes")]
    body = [x for x in secs if x not in explore]
    rank = lambda x: next((i for i, p in enumerate(cfg["order"]) if h2_of(x).startswith(p)), len(cfg["order"]))
    body = sorted(body, key=rank)
    missing = [p for p in cfg["order"] if not any(h2_of(x).startswith(p) for x in body)]
    if missing:
        raise SystemExit(f"{slug}: sections not found: {missing}")
    body = [transform_section(x, cfg) for x in body]
    cycle = ["bg-white", "bg-cream-2", "bg-cream"]
    out = []
    for i, x in enumerate(body):
        bg = cycle[i % 3]
        if i == len(body) - 1 and bg == "bg-white":
            bg = "bg-cream"
        x = re.sub(r'^((?:<!--SVCTABLE-->)?)<section class="sec bg-(?:cream-2|cream|white)', lambda m: f'{m.group(1)}<section class="sec {bg}', x)
        if i % 2 == 0:
            out.append(DIV.format(bg=bg.replace("bg-", "").replace("cream-2", "cream2")) if bg != "bg-cream" else '<div class="divider" aria-hidden="true"><span><i></i></span></div>')
        out.append(x)
    new_region = "".join(out) + "".join(explore) + blog_html
    s = s[:a] + new_region + s[b:]
    open(f, "w", encoding="utf-8").write(s)
    print("ok", slug, len(body), "sections")


def inject_css():
    css_f = os.path.join(ROOT, "assets", "site.css")
    css = open(css_f, encoding="utf-8").read()
    add = open(os.path.join(ROOT, "scripts", "layouts.css"), encoding="utf-8").read()
    css = re.sub(r"\n?/\*LAYOUTS\*/.*?/\*/LAYOUTS\*/\n?", "", css, flags=re.S)
    open(css_f, "w", encoding="utf-8").write(css.rstrip("\n") + "\n/*LAYOUTS*/\n" + add + "/*/LAYOUTS*/\n")


if __name__ == "__main__":
    inject_css()
    for slug in (sys.argv[1:] or CONFIG):
        run(slug)
