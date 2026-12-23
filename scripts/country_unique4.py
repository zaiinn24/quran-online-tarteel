#!/usr/bin/env python3
"""Fourth uniqueness pass (Australia, Canada, USA): exact paragraph swaps from country_content4.py
(each old text must occur exactly once), FAQ answers by position, FAQPage JSON-LD rebuilt from the
visible answers, and a check that no link is lost. Idempotent: already-swapped text is skipped."""
import html, json, os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from country_content4 import R, F


def plain(x):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()


def run(slug):
    f = os.path.join(ROOT, f"online-quran-classes-{slug}", "index.html")
    s = open(f, encoding="utf-8").read()
    before = Counter(re.findall(r'<a [^>]*href="([^"]+)"', s))
    done = 0
    for old, new in R[slug]:
        if new in s:
            continue
        assert s.count(old) == 1, (slug, s.count(old), old[:70])
        s = s.replace(old, new); done += 1
    i = s.index("Frequently Asked Questions</h2>")
    a = s.rfind("<section", 0, i); b = s.index("</section>", i)
    sec = s[a:b]
    ans = iter(F[slug]); vis = []
    def fa(m):
        new = next(ans)
        if new is None:
            vis.append(m.group(2)); return m.group(0)
        assert sorted(re.findall(r'href="([^"]+)"', m.group(2))) == sorted(re.findall(r'href="([^"]+)"', new)), slug
        vis.append(new); return m.group(1) + new + m.group(3)
    sec, n = re.subn(r'(<div class="ans">)(.*?)(</div>)', fa, sec, flags=re.S)
    assert n == len(F[slug]), (slug, n)
    s = s[:a] + sec + s[b:]
    m = re.search(r'(<script type="application/ld\+json">)(\{[^<]*"FAQPage".*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    for q, v in zip(data["mainEntity"], vis):
        q["acceptedAnswer"]["text"] = plain(v)
    s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]
    assert Counter(re.findall(r'<a [^>]*href="([^"]+)"', s)) == before, slug
    assert "\u2014" not in s
    open(f, "w", encoding="utf-8").write(s)
    print(slug, "paragraphs swapped:", done)


if __name__ == "__main__":
    for slug in (sys.argv[1:] or list(R)):
        run(slug)
