#!/usr/bin/env python3
"""Remove four course pages from every page of the site (owner's request, 25 Dec 2026):
Juz Amma Memorisation, Salah (Namaz) Classes, Daily Duas Course, 40 Hadith for Kids.
- removes header mega-menu items, footer mascot parade items, footer list links, chips, homepage
  course cards and form <option>s that point to them
- rewrites the in-text sentences that named them so they point to the page that now covers the topic
  (Islamic Studies for salah, duas and hadith; Hifz Program for Juz Amma)
- keeps each page's FAQPage JSON-LD in step with its visible answers
Blogs and dua pages are rebuilt from their sources by build_blog.py / build_duas.py. Idempotent."""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GONE = ["juz-amma-memorization-online", "online-salah-classes", "online-duas-course", "40-hadith-for-kids"]
S = "(?:" + "|".join(GONE) + ")"
OPTS = r"(?:40 Hadith for Kids|Daily Duas Course|Juz Amma Memorisation|Salah \(Prayer\) Lessons)"
STRUCT = [
    re.compile(r'\n?[ \t]*<a href="[^"]*' + S + r'/"><img class="qot-mm"[^>]*><span>[^<]*</span></a>'),
    re.compile(r'<a href="[^"]*' + S + r'/" aria-label="[^"]*" title="[^"]*"><img class="qot-mm"[^>]*></a>'),
    re.compile(r'\n?[ \t]*<li><a href="[^"]*' + S + r'/">[^<]*</a></li>'),
    re.compile(r'<a class="chip" href="[^"]*' + S + r'/">[^<]*</a>'),
    re.compile(r'\n?[ \t]*<option(?: selected)?>' + OPTS + r'</option>'),
    re.compile(r'\n?[ \t]*<a class="course" href="' + S + r'/">.*?</a>', re.S),
]

IS = '<a href="../online-islamic-studies/" class="in-link">'
HZ = '<a href="../online-hifz-program/" class="in-link">'
SENT = {
    "faq/index.html": [
        ('<a href="../online-islamic-studies/" class="in-link">Islamic studies</a>, <a href="../online-salah-classes/" class="in-link">salah</a>, <a href="../online-duas-course/" class="in-link">daily duas</a>, <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorisation</a>, <a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a> and <a href="../quran-classes-for-new-muslims/" class="in-link">classes for new Muslims</a>.',
         '<a href="../online-islamic-studies/" class="in-link">Islamic studies</a> (including salah, daily duas and hadith) and <a href="../quran-classes-for-new-muslims/" class="in-link">classes for new Muslims</a>.'),
        (' and our <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorisation</a> classes for a tested order.',
         f', or memorise them with a teacher in our {HZ}Hifz program</a>.'),
        ('See our <a href="../online-salah-classes/" class="in-link">online salah classes</a>, <a href="../online-duas-course/" class="in-link">daily duas course</a>, <a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a> and <a href="../blogs/islamic-stories-for-kids/"',
         f'Our {IS}Islamic studies classes</a> cover salah, daily duas and hadith, and you can read our <a href="../blogs/islamic-stories-for-kids/"'),
    ],
    "learn-quran-online-for-beginners/index.html": [
        ('<a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorisation</a> or the <a href="../online-hifz-program/" class="in-link">Hifz program</a>',
         'The short surahs of Juz Amma in our <a href="../online-hifz-program/" class="in-link">Hifz program</a>'),
    ],
    "online-hifz-program/index.html": [
        ('Many children begin with <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorization online</a>, the short surahs of Amma Para, before moving on.',
         'Many children begin with Juz Amma, the short surahs of Amma Para, before moving on to the rest of the Quran.'),
        ('or begin with <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorisation</a>.',
         'or begin by memorising the short surahs of Juz Amma.'),
    ],
    "online-islamic-studies/index.html": [
        ('Want to focus on one topic? Choose our <a href="../online-salah-classes/" class="in-link">online salah classes</a>, the <a href="../online-duas-course/" class="in-link">masnoon duas course</a> or <a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a>.',
         'Want to focus on one topic, such as salah, masnoon duas or 40 Hadith? Tell the teacher in your free trial and she will plan the lessons around it.'),
        ('<a href="../online-duas-course/" class="in-link">Daily duas course</a>', '<a href="../noorani-qaida-online/" class="in-link">Noorani Qaida</a>'),
        ('<a href="../online-salah-classes/" class="in-link">Online salah classes</a>', '<a href="../online-quran-classes-for-kids/" class="in-link">Quran classes for kids</a>'),
        ('<a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a></div>', '<a href="../quran-translation-tafseer-classes/" class="in-link">Translation and Tafseer</a></div>'),
        ('Children can also join <a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a> or the <a href="../online-duas-course/" class="in-link">daily duas course</a>.',
         'Lessons can also focus on 40 Hadith or daily duas if you prefer.'),
        ('For a focused course, see our <a href="../online-salah-classes/" class="in-link">online salah classes</a>, and read <a href="../blogs/how-to-pray-salah-step-by-step/"',
         'You can also read our guides on <a href="../blogs/how-to-pray-salah-step-by-step/"'),
    ],
    "online-quran-classes-for-kids/index.html": [
        ('children can memorize the short surahs with <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorization</a>, learn <a href="../online-salah-classes/" class="in-link">how to pray salah</a> and the <a href="../online-duas-course/" class="in-link">daily masnoon duas</a>.',
         f'children can memorize the short surahs of Juz Amma in our {HZ}Hifz program</a>, and learn how to pray salah and the daily masnoon duas in {IS}Islamic studies</a>.'),
        ('and many add <a href="../juz-amma-memorization-online/" class="in-link">Juz Amma memorisation</a> early.',
         'and many start memorising the short surahs of Juz Amma early.'),
        ('children can learn <a href="../online-salah-classes/" class="in-link">salah</a>, <a href="../online-duas-course/" class="in-link">daily duas</a>, <a href="../40-hadith-for-kids/" class="in-link">40 Hadith for kids</a> and stories of the Prophets.',
         f'children can learn salah, daily duas, hadith and stories of the Prophets in our {IS}Islamic studies</a> lessons.'),
    ],
    "quran-classes-for-new-muslims/index.html": [
        ('with our <a href="../online-salah-classes/" class="in-link">online salah classes</a>.', f'as part of our {IS}Islamic studies</a> lessons.'),
    ],
    "resources/how-many-rakats/index.html": [
        ('Join our <a href="../../online-salah-classes/" class="in-link">online salah classes</a> with a female teacher.',
         'Join our <a href="../../online-islamic-studies/" class="in-link">Islamic studies classes</a>, where a female teacher teaches salah step by step.'),
    ],
}


def plain(x):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()


def sync_faq_schema(s):
    m = re.search(r'(<script type="application/ld\+json">)(\{[^<]*"FAQPage".*?)(</script>)', s, re.S)
    if not m:
        return s
    data = json.loads(m.group(2))
    vis = {}
    for q, a in re.findall(r'<summary[^>]*>\s*(?:<h3[^>]*>)?(.*?)(?:</h3>)?\s*(?:<span[^>]*>.*?</span>)?\s*</summary>\s*<div class="ans">(.*?)</div>', s, re.S):
        vis[plain(q)] = plain(a)
    changed = False
    for item in data.get("mainEntity", []):
        v = vis.get(plain(item.get("name", "")))
        if v and item["acceptedAnswer"]["text"] != v:
            item["acceptedAnswer"]["text"] = v; changed = True
    if not changed:
        return s
    return s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]


def main():
    n_files = n_struct = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, ROOT)
        if rel.split(os.sep)[0] in GONE or "node_modules" in rel:
            continue
        s = o = open(f, encoding="utf-8").read()
        for rx in STRUCT:
            s, k = rx.subn("", s); n_struct += k
        for old, new in SENT.get(rel.replace(os.sep, "/"), []):
            if new in s and old not in s:
                continue
            assert s.count(old) >= 1, (rel, old[:80])
            s = s.replace(old, new)
        if rel.replace(os.sep, "/") in SENT:
            s = sync_faq_schema(s)
        if s != o:
            open(f, "w", encoding="utf-8").write(s); n_files += 1
    print("files changed:", n_files, "| elements removed:", n_struct)


if __name__ == "__main__":
    main()
