#!/usr/bin/env python3
"""Add 'Our Teachers' (/female-quran-teachers/) to the header menu (after About Us) and to the footer
Academy column on every page. Idempotent."""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    if "node_modules" in f:
        continue
    s = o = open(f, encoding="utf-8").read()
    if 'data-nav="teachers"' not in s:
        s = re.sub(r'(<li><a href="([^"]*)about-us/" data-nav="about">About Us</a></li>)',
                   lambda m: m.group(1) + f'<li><a href="{m.group(2)}female-quran-teachers/" data-nav="teachers">Our Teachers</a></li>', s, count=1)
    if '">Our Teachers</a></li>' not in s.split("<footer", 1)[-1]:
        s = re.sub(r'(<footer.*?<li><a href="([^"]*)about-us/">About Us</a></li>)',
                   lambda m: m.group(1) + f'<li><a href="{m.group(2)}female-quran-teachers/">Our Teachers</a></li>', s, count=1, flags=re.S)
    if s != o:
        open(f, "w", encoding="utf-8").write(s); n += 1
print("pages updated:", n)
