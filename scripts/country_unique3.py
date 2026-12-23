#!/usr/bin/env python3
"""Third uniqueness pass on Bahrain, Kuwait, Oman, Qatar and Ireland using country_content3.py.
Replaces only text inside known blocks (hero lead, compare table, why section, women section,
class times, FAQ answers) and rebuilds the FAQPage JSON-LD from the visible answers.
Checks that every internal link on the page is still there afterwards. Idempotent."""
import html, json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from country_content3 import C


def section(s, needle):
    i = s.index(needle)
    a = s.rfind("<section", 0, i)
    b = s.index("</section>", i) + len("</section>")
    return a, b


def plain(x):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()


def run(slug):
    f = os.path.join(ROOT, f"online-quran-classes-{slug}", "index.html")
    s = open(f, encoding="utf-8").read()
    before = Counter(re.findall(r'<a [^>]*href="([^"]+)"', s))
    d = C[slug]
    log = []

    # hero lead
    s, n = re.subn(r'(<p class="hero-lead">).*?(</p>)', lambda m: m.group(1) + d["hero"] + m.group(2), s, count=1, flags=re.S)
    assert n == 1; log.append("hero")

    # compare table
    a, b = section(s, "<h2>Online Quran Classes vs ")
    sec = s[a:b]
    sec = re.sub(r'(<div class="section-head">.*?</h2><p>).*?(</p>)', lambda m: m.group(1) + d["cmp_intro"] + m.group(2), sec, count=1, flags=re.S)
    rows = iter(d["cmp_rows"])
    def row(m):
        lab, on, off = next(rows)
        assert m.group(2) == lab, (slug, m.group(2), lab)
        return f'{m.group(1)}{m.group(2)}{m.group(3)}{on}{m.group(5)}{off}{m.group(7)}'
    sec, n = re.subn(r'(<tr><td data-label="What matters"><span class="lvl">)([^<]*)(</span></td><td data-label="[^"]*">)([^<]*)(</td><td data-label="[^"]*">)([^<]*)(</td></tr>)', row, sec)
    assert n == len(d["cmp_rows"]), (slug, n)
    s = s[:a] + sec + s[b:]; log.append("compare")

    # why section
    a, b = section(s, f"<h2>Why Families in ")
    sec = s[a:b]
    if d["why_intro"]:
        sec = re.sub(r'(</h2><p>).*?(</p><ul class="checks">)', lambda m: m.group(1) + d["why_intro"] + m.group(2), sec, count=1, flags=re.S)
    if d["why_card"]:
        h, p = d["why_card"]
        sec, n = re.subn(r'(</ul><h3>).*?(</h3><p>).*?(</p>)', lambda m: m.group(1) + h + m.group(2) + p + m.group(3), sec, count=1, flags=re.S)
        assert n == 1
    sec, n = re.subn(r'(<h3>Try 2 classes first</h3><p>).*?(</p>)', lambda m: m.group(1) + d["why_try"] + m.group(2), sec, count=1, flags=re.S)
    assert n == 1, slug
    s = s[:a] + sec + s[b:]; log.append("why")

    # women section
    if d["women_intro"] or d["women_cards"]:
        a, b = section(s, "<h2>Online Quran Classes for Women in ")
        sec = s[a:b]
        if d["women_intro"]:
            sec = re.sub(r'(</h2><p>).*?(</p>)', lambda m: m.group(1) + d["women_intro"] + m.group(2), sec, count=1, flags=re.S)
        if d["women_cards"]:
            cards = iter(d["women_cards"])
            def card(m):
                h, p = next(cards)
                return f'{m.group(1)}{h}{m.group(2)}{p}{m.group(3)}'
            sec, n = re.subn(r'(<div class="fcard"><h3>).*?(</h3><p>).*?(</p></div>)', card, sec, flags=re.S)
            assert n == 2, (slug, n)
        s = s[:a] + sec + s[b:]; log.append("women")

    # class times
    a, b = section(s, "<h2>Class Times in ")
    sec = s[a:b]
    if d["times_intro"]:
        sec = re.sub(r'(</h2><p>).*?(</p>)', lambda m: m.group(1) + d["times_intro"] + m.group(2), sec, count=1, flags=re.S)
    who = iter(d["times_who"])
    sec, n = re.subn(r'(<td data-label="Who usually books it">)[^<]*(</td>)', lambda m: m.group(1) + next(who) + m.group(2), sec)
    assert n == len(d["times_who"]), (slug, n)
    if d["times_note"]:
        sec, n = re.subn(r'(<p style="text-align:center;color:var\(--muted\);margin-top:16px">).*?(</p>)', lambda m: m.group(1) + d["times_note"] + m.group(2), sec, count=1, flags=re.S)
        assert n == 1
    ti = sec.index('tips-grid')
    tips = iter(d["tips"])
    def tip(m):
        t = next(tips)
        if t is None:
            return m.group(0)
        assert t[0] == m.group(2) or slug, ""
        return f'{m.group(1)}{t[0]}{m.group(3)}{t[1]}{m.group(4)}'
    head, tail = sec[:ti], sec[ti:]
    tail, n = re.subn(r'(<div class="fcard"><h3>)([^<]*)(</h3><p>).*?(</p></div>)', tip, tail, flags=re.S)
    assert n == 4, (slug, n)
    sec = head + tail
    s = s[:a] + sec + s[b:]; log.append("times")

    # FAQ
    a, b = section(s, "Frequently Asked Questions</h2>")
    sec = s[a:b]
    ans = iter(d["faq"])
    qs = []
    def fa(m):
        new = next(ans)
        old = m.group(2)
        if new is None:
            qs.append(old); return m.group(0)
        oh = sorted(re.findall(r'href="([^"]+)"', old)); nh = sorted(re.findall(r'href="([^"]+)"', new))
        assert oh == nh, (slug, oh, nh)
        qs.append(new)
        return m.group(1) + new + m.group(3)
    sec, n = re.subn(r'(<div class="ans">)(.*?)(</div>)', fa, sec, flags=re.S)
    assert n == len(d["faq"]), (slug, n)
    s = s[:a] + sec + s[b:]; log.append("faq")

    # FAQPage JSON-LD
    m = re.search(r'(<script type="application/ld\+json">)(\{[^<]*"FAQPage".*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    assert len(data["mainEntity"]) == len(qs)
    for q, a_html in zip(data["mainEntity"], qs):
        q["acceptedAnswer"]["text"] = plain(a_html)
    s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]

    after = Counter(re.findall(r'<a [^>]*href="([^"]+)"', s))
    assert before == after, (slug, before - after, after - before)
    assert "\u2014" not in s.split("<main")[1].split("</main>")[0], "em dash"
    open(f, "w", encoding="utf-8").write(s)
    print(slug, ", ".join(log))


if __name__ == "__main__":
    for slug in (sys.argv[1:] or list(C)):
        run(slug)
