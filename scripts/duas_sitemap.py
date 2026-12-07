#!/usr/bin/env python3
"""Make sure every Duas & Azkar page is in sitemap.xml and the dua count in llms.txt is current. Idempotent.
Run after build_duas.py (then sitemap_dates.py after committing)."""
import os, re, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from duas_data import PAGES, ORDER
from duas_more import apply as _more
_more(PAGES, ORDER)
from duas_new import apply as _new
_new(PAGES, ORDER)
SITE = "https://quranonlinetarteel.net/"
today = datetime.date.today().isoformat()

p = os.path.join(ROOT, "sitemap.xml"); s = open(p).read()
add = ""
for slug in ORDER:
    u = f"{SITE}duas-azkar/{slug}/"
    if f"<loc>{u}</loc>" not in s:
        add += f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>0.7</priority></url>\n"
if add:
    last = list(re.finditer(r"  <url><loc>https://quranonlinetarteel\.net/duas-azkar/[^<]*</loc>.*?</url>\n", s))[-1]
    s = s[:last.end()] + add + s[last.end():]
    open(p, "w").write(s)
print("sitemap: added", add.count("<url>"), "dua pages")

n = sum(len(PAGES[o]["items"]) for o in ORDER)
q = os.path.join(ROOT, "llms.txt"); t = open(q).read()
t = re.sub(r"Duas & Azkar library: \d+ authentic duas", f"Duas & Azkar library: {n} authentic duas in {len(ORDER)} topics", t)
t = re.sub(r"in \d+ topics in \d+ topics", f"in {len(ORDER)} topics", t)
open(q, "w").write(t)
print("llms.txt:", n, "duas,", len(ORDER), "topics")
