#!/usr/bin/env python3
"""Replace the shared, templated text on 9 country pages with country-specific content
from country_content.py. Keeps the page design and structure; only section text changes.
Idempotent: sections are located by their h2 headings each run."""
import os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from country_content import C

E = html.escape


def sections(main):
    return [(m.start(), m.end()) for m in re.finditer(r"<section\b.*?</section>", main, re.S)]


def h2_of(sec):
    m = re.search(r"<h2[^>]*>(.*?)</h2>", sec, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)) if m else ""


def card(h, p):
    return f'<div class="fcard"><h3>{h}</h3><p>{p}</p></div>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = ""
    for r in rows:
        body += "<tr>" + "".join(
            (f'<td data-label="{E(head[i])}"><span class="lvl">{c}</span></td>' if i == 0 else f'<td data-label="{E(head[i])}">{c}</td>')
            for i, c in enumerate(r)) + "</tr>"
    return f'<div class="table-wrap"><div class="table-scroll"><table class=""><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div></div>'


def do_how(sec, d):
    # replace everything in the prose block after the h2
    m = re.search(r'(<h2>[^<]*</h2>)(.*?)(</div><div class="split-media">)', sec, re.S)
    out = ""
    for h, p in d["how"]:
        out += f"<p>{p}</p>" if h == "p" else f"<h3>{h}</h3><p>{p}</p>"
    return sec[:m.start(2)] + out + sec[m.end(2):]


def do_kids(sec, d):
    m = re.search(r'<div class="fgrid two" style="margin-top:40px">.*?</div></div>(?=<p style)', sec, re.S)
    new = '<div class="fgrid two" style="margin-top:40px">' + "".join(card(h, p) for h, p in d["kids"]) + "</div>"
    return sec[:m.start()] + new + sec[m.end():]


def do_women(sec, d):
    sec = re.sub(r'(<h2>[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + f"<p>{d['women']}</p>", sec, count=1, flags=re.S)
    m = re.search(r'<div class="fgrid two" style="margin-top:0">.*</div></div>(?=</div></section>)', sec, re.S)
    new = '<div class="fgrid two" style="margin-top:0">' + "".join(card(h, p) for h, p in d["women_cards"]) + "</div>"
    return sec[:m.start()] + new + sec[m.end():]


def do_times(sec, d):
    sec = re.sub(r'(<h2>[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + f"<p>{d['tz_intro']}</p>", sec, count=1, flags=re.S)
    a = sec.index('<div class="table-wrap">')
    b = sec.rindex("</div></section>")
    name = d["_name"]
    tips = '<div class="fgrid four tips-grid" style="margin-top:32px">' + "".join(card(h, p) for h, p in d["tips"]) + "</div>"
    new = (table([f"Time in {name}", "Time in Pakistan", "Who usually books it"], d["times"])
           + f'<p style="text-align:center;color:var(--muted);margin-top:16px">{d["tz_note"]}</p>'
           + f'<h3 style="text-align:center;margin-top:40px">Good to Know in {name}</h3>' + tips)
    return sec[:a] + new + sec[b:]


def do_compare(sec, d):
    sec = re.sub(r'(<h2>[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + f"<p>{d['compare_intro']}</p>", sec, count=1, flags=re.S)
    head = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<th>(.*?)</th>", sec)]
    a = sec.index('<div class="table-wrap">')
    b = sec.index("</table></div></div>") + len("</table></div></div>")
    return sec[:a] + table(head, d["compare"]) + sec[b:]


def do_why(sec, d):
    intro, pairs = d["why"]
    sec = re.sub(r'(<h2>[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + f"<p>{intro}</p>", sec, count=1, flags=re.S)
    m = re.search(r'(</ul>)(.*?)(</div><div class="split-media">)', sec, re.S)
    out = "".join(f"<h3>{h}</h3><p>{p}</p>" for h, p in pairs)
    return sec[:m.start(2)] + out + sec[m.end(2):]


NAMES = {"uae": "the UAE", "saudi-arabia": "Saudi Arabia", "qatar": "Qatar", "kuwait": "Kuwait", "oman": "Oman",
         "bahrain": "Bahrain", "south-africa": "South Africa", "ireland": "Ireland", "new-zealand": "New Zealand"}


def run(slug):
    f = os.path.join(ROOT, f"online-quran-classes-{slug}", "index.html")
    s = open(f, encoding="utf-8").read()
    mm = re.search(r"(<main[^>]*>)(.*)(</main>)", s, re.S)
    main = mm.group(2)
    d = dict(C[slug]); d["_name"] = NAMES[slug]
    done = []
    for (a, b) in reversed(sections(main)):
        sec = main[a:b]; h = h2_of(sec)
        if h.startswith("How Do Online Quran Classes Work"): new = do_how(sec, d)
        elif h.startswith("Online Quran Classes for Kids in"): new = do_kids(sec, d)
        elif h.startswith("Online Quran Classes for Women in"): new = do_women(sec, d)
        elif h.startswith("Class Times in"): new = do_times(sec, d)
        elif h.startswith("Online Quran Classes vs"): new = do_compare(sec, d)
        elif h.startswith("Why Families in"): new = do_why(sec, d)
        else: continue
        main = main[:a] + new + main[b:]; done.append(h[:30])
    s = s[:mm.start(2)] + main + s[mm.end(2):]
    open(f, "w", encoding="utf-8").write(s)
    return len(done)


if __name__ == "__main__":
    for slug in C:
        print(slug, run(slug), "sections rewritten")
