#!/usr/bin/env python3
"""Add ?v=<content hash> to site.css / site.js / fees.js links on every page so browsers never use a stale copy."""
import hashlib, glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = {n: hashlib.md5(open(os.path.join(ROOT, "assets", n), "rb").read()).hexdigest()[:8] for n in ("site.css", "site.js", "fees.js", "reviews.js", "blog.css", "contact.css", "about.css", "teachers.css", "fees-page.css", "duas-page.css", "blog-page.css", "home.css")}
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    s = o = open(f).read()
    for n, v in h.items():
        s = re.sub(r'(assets/' + re.escape(n) + r')(\?v=[0-9a-f]+)?"', r'\1?v=' + v + '"', s)
    if s != o:
        open(f, "w").write(s)
# PDFs: version the download links so browsers never keep an old copy
for pdf in glob.glob(os.path.join(ROOT, "downloads", "*.pdf")):
    v = hashlib.md5(open(pdf, "rb").read()).hexdigest()[:8]
    name = os.path.basename(pdf)
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = o = open(f).read()
        t = re.sub(r'(downloads/' + re.escape(name) + r')(\?v=[0-9a-f]+)?"', r'\1?v=' + v + '"', t)
        if t != o:
            open(f, "w").write(t)
    h[name] = v
print(h)
