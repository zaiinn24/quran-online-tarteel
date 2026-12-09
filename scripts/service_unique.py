"""Insert page-specific teaching sections into service pages. Idempotent: the block lives between
<!--DEEP--> and <!--/DEEP--> and is replaced on every run. Placed just before the "Explore More" section
(or before the blog block when a page has none).
Usage: python3 scripts/service_unique.py [slug ...]   (then run scripts/page_layouts.py)"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from service_content_a import C as CA
from service_content_b import C as CB

ROOT = os.path.join(os.path.dirname(__file__), "..")
C = {**CA, **CB}
E = html.escape


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = ""
    for r in rows:
        tds = "".join(
            f'<td data-label="{E(re.sub("<[^>]+>", "", head[i]))}">' + (f"<b>{c}</b>" if i == 0 and "<" not in c else c) + "</td>"
            for i, c in enumerate(r))
        body += f"<tr>{tds}</tr>"
    return f'<div class="table-wrap"><div class="table-scroll"><table class=""><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div></div>'


def block(b, bg):
    out = [f'<section class="sec {bg} deep-sec"><div class="container"><div class="section-head">'
           f'<span class="eyebrow">{b["eyebrow"]}</span><h2>{b["h2"]}</h2><p>{b["intro"]}</p></div>']
    if "table" in b:
        out.append(table(*b["table"]))
    if "cards" in b:
        cls = ("fgrid " + b.get("grid", "")).strip()
        out.append(f'<div class="{cls}">' + "".join(f'<div class="fcard"><h3>{h}</h3><p>{p}</p></div>' for h, p in b["cards"]) + "</div>")
    if b.get("note"):
        out.append(f'<p style="text-align:center;color:var(--muted);margin-top:16px">{b["note"]}</p>')
    out.append("</div></section>")
    return "".join(out)


ANCHORS = ['<section class="sec bg-white" style="padding:70px 0"><div class="container"><div class="section-head" style="margin-bottom:26px"><span class="eyebrow">Explore More</span>',
           "<!--BLOGLATEST-->"]


def run(slug):
    p = os.path.join(ROOT, slug, "index.html")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--DEEP-->.*?<!--/DEEP-->", "", s, flags=re.S)
    # after page_layouts.py the deep sections are spread through the page: remove them wherever they are
    s = re.sub(r'(<div class="divider[^"]*" aria-hidden="true"><span><i></i></span></div>)?<section class="sec [^"]*deep-sec">.*?</section>', "", s, flags=re.S)
    bgs = ["bg-cream", "bg-cream-2"]
    new = "<!--DEEP-->" + "".join(block(b, bgs[i % 2]) for i, b in enumerate(C[slug])) + "<!--/DEEP-->"
    for a in ANCHORS:
        if a in s:
            s = s.replace(a, new + a, 1)
            break
    else:
        raise SystemExit(f"no anchor in {slug}")
    open(p, "w", encoding="utf-8").write(s)
    print("ok", slug, len(C[slug]), "blocks")


if __name__ == "__main__":
    for slug in (sys.argv[1:] or C):
        run(slug)
