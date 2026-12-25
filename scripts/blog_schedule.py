#!/usr/bin/env python3
"""Blog publishing rhythm: exactly 2 posts a week, on Tuesday and Friday (owner's rule, 25 Dec 2026).
- every post not yet published (date after today) keeps its order and moves onto the next Tuesday/Friday slots
- every link that carries data-pub for a planned post, on every page and in the generator scripts, gets the new date
- the date: line of each post's .md source follows the plan
- sitemap.xml lastmod for those posts follows the new date (the middleware still hides them until then)
Run, then rebuild:  python3 scripts/build_blog.py; python3 scripts/blog_latest.py; python3 scripts/build_duas.py;
python3 scripts/pdf_blocks.py; python3 scripts/stamp_assets.py; python3 scripts/blog_schedule.py   (idempotent)"""
import datetime as dt, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(ROOT, "scripts", "blog_posts", "_plan.json")
DAYS = (1, 4)  # Tuesday, Friday


def slots(after):
    d = after + dt.timedelta(days=1)
    while True:
        if d.weekday() in DAYS:
            yield d
        d += dt.timedelta(days=1)


def main():
    today = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today()
    plan = json.load(open(PLAN, encoding="utf-8"))
    order = sorted(plan.items(), key=lambda kv: (kv[1], kv[0]))
    future = [k for k, v in order if dt.date.fromisoformat(v) > today]
    gen = slots(today)
    for k in future:
        plan[k] = next(gen).isoformat()
    json.dump(dict(sorted(plan.items(), key=lambda kv: kv[1])), open(PLAN, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{len(future)} upcoming posts on Tue/Fri, last one {plan[future[-1]] if future else '-'}")

    for md in glob.glob(os.path.join(ROOT, "scripts", "blog_posts", "*.md")):
        s = open(md, encoding="utf-8").read()
        sl = re.search(r"(?m)^slug: *(\S+)", s)
        if sl and sl.group(1) in plan:
            n = re.sub(r"(?m)^date: *\S+", "date: " + plan[sl.group(1)], s, count=1)
            if n != s:
                open(md, "w", encoding="utf-8").write(n)

    rx = re.compile(r'<a\b[^>]*>')
    def fix_tag(m):
        tag = m.group(0)
        if "data-pub=" not in tag:
            return tag
        h = re.search(r'href="(?:\.\./|\./|/)*(?:blogs/)?([a-z0-9-]+)/(?:#[^"]*)?"', tag)
        if not h or h.group(1) not in plan:
            return tag
        return re.sub(r'data-pub="[0-9-]+"', f'data-pub="{plan[h.group(1)]}"', tag)
    changed = 0
    files = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True) + glob.glob(os.path.join(ROOT, "scripts", "*.py"))
    for f in files:
        if "node_modules" in f or f.endswith("blog_schedule.py"):
            continue
        s = open(f, encoding="utf-8").read()
        n = rx.sub(fix_tag, s)
        if n != s:
            open(f, "w", encoding="utf-8").write(n); changed += 1
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    for k in future:
        s = re.sub(r'(<loc>https://quranonlinetarteel\.net/blogs/' + re.escape(k) + r'/</loc>\s*<lastmod>)[^<]+', r'\g<1>' + plan[k], s)
    open(sm, "w", encoding="utf-8").write(s)
    print("files with link dates updated:", changed)


if __name__ == "__main__":
    main()
