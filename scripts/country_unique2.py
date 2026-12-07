#!/usr/bin/env python3
"""Rewrite the most templated sections of the 6 remaining country pages with text from country_content2.py.
Sections are found by h2 keywords; only the keys present for a country are replaced. Idempotent."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from country_content2 import C
from country_unique import sections, h2_of, card, do_how, do_compare, do_why


def div_end(s, start):
    """Index just after the </div> that closes the <div> starting at start."""
    depth, i = 0, start
    for m in re.finditer(r"<div\b|</div>", s[start:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return start + m.end()
    raise ValueError("unbalanced")


def swap_grid(sec, marker, cards):
    a = sec.index(marker)
    b = div_end(sec, a)
    return sec[:a] + marker + "".join(card(h, p) for h, p in cards) + "</div>" + sec[b:]


def do_kids(sec, d):
    return swap_grid(sec, '<div class="fgrid two" style="margin-top:40px">', d["kids"])


def do_women(sec, d):
    sec = re.sub(r'(<h2>[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + f"<p>{d['women']}</p>", sec, count=1, flags=re.S)
    return swap_grid(sec, '<div class="fgrid two" style="margin-top:0">', d["women_cards"])


def run(slug):
    f = os.path.join(ROOT, f"online-quran-classes-{slug}", "index.html")
    s = open(f, encoding="utf-8").read()
    mm = re.search(r"(<main[^>]*>)(.*)(</main>)", s, re.S)
    main, d, done = mm.group(2), C[slug], []
    for (a, b) in reversed(sections(main)):
        sec = main[a:b]; h = h2_of(sec); new = None
        if "how" in d and h.startswith("How Do Online Quran Classes Work"): new = do_how(sec, d)
        elif "kids" in d and " for Kids in" in h: new = do_kids(sec, d)
        elif "women" in d and re.search(r" for (Women|Ladies|Adults) in|Classes for Adults in", h): new = do_women(sec, d)
        elif "compare" in d and " vs " in h: new = do_compare(sec, d)
        elif "why" in d and h.startswith("Why ") and 'class="checks"' in sec: new = do_why(sec, d)
        if new:
            main = main[:a] + new + main[b:]; done.append(h[:40])
    s = s[:mm.start(2)] + main + s[mm.end(2):]
    open(f, "w", encoding="utf-8").write(s)
    print(slug, done)


if __name__ == "__main__":
    for slug in (sys.argv[1:] or C):
        run(slug)
