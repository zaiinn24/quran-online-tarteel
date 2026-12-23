"""Give a course page its own visual skin without changing any copy.
usage: python3 scripts/course_skin.py <slug> <skin>
- links assets/course/<slug>.css after site.css
- adds class sk-<skin> to <body> and sk-hero to the hero section
- puts the page mascot into the hero, and swaps the generic split illustrations for the page photo / mascot
  (each svg <title> becomes the image alt, so no text is lost)
Images expected: assets/img/course/<slug>-mascot.webp, <slug>-photo-1100.webp, <slug>-photo-640.webp
Safe to re-run."""
import re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, skin = sys.argv[1], sys.argv[2]
p = os.path.join(ROOT, slug, "index.html")
s = open(p, encoding="utf-8").read()
if f'assets/course/{slug}.css' not in s:
    s = re.sub(r'(<link rel="stylesheet" href="\.\./assets/site\.css[^"]*">)', r'\1\n<link rel="stylesheet" href="../assets/course/base.css">\n<link rel="stylesheet" href="../assets/course/' + slug + '.css">', s, count=1)
s = re.sub(r'<body data-nav="([a-z]+)"( class="sk-[a-z]+")?>', lambda m: f'<body data-nav="{m.group(1)}" class="sk-{skin}">', s, count=1)
s = s.replace('<section class="page-hero pattern-dark">', '<section class="page-hero pattern-dark sk-hero">', 1)
img = "../assets/img/course/"
if 'class="sk-mascot"' not in s:
    s = s.replace('<div class="hero-right">', f'<div class="hero-right"><img class="sk-mascot" src="{img}{slug}-mascot.webp" width="640" height="640" alt="" decoding="async" fetchpriority="high">', 1)
if 'class="sk-deco"' not in s:
    s = s.replace('<section class="page-hero pattern-dark sk-hero">', '<section class="page-hero pattern-dark sk-hero"><div class="sk-deco" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>', 1)
n = [0]
def swap(m):
    svg = m.group(1)
    t = re.search(r"<title>(.*?)</title>", svg, re.S)
    alt = t.group(1).strip() if t else ""
    n[0] += 1
    if n[0] == 1:
        return (f'<div class="illus-wrap sk-photo"><img src="{img}{slug}-photo-640.webp" srcset="{img}{slug}-photo-640.webp 640w, {img}{slug}-photo-1100.webp 1100w" '
                f'sizes="(max-width:960px) 92vw, 540px" width="1100" height="1100" loading="lazy" decoding="async" alt="{alt}"></div>')
    return (f'<div class="illus-wrap sk-photo sk-photo-m"><img src="{img}{slug}-mascot.webp" width="640" height="640" loading="lazy" decoding="async" alt="{alt}"></div>')
s = re.sub(r'<div class="illus-wrap">(<svg.*?</svg>)</div>', swap, s, flags=re.S)
open(p, "w", encoding="utf-8").write(s)
print(slug, skin, "splits swapped:", n[0])
