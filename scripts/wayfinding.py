"""Wayfinding (Dec 2026): help each visitor reach what they came for.

Adds, without removing any existing text or link:
  * every page: a phone action bar (Book 2 free classes / Fees / WhatsApp) inside the footer
  * homepage + country pages: a "What are you looking for?" picker under the top section
  * homepage: a "From ... a month" price line (converted by fees.js) and the live review score
  * course + country pages: the live review score next to the price
  * course pages: a jump bar (Fees, How it works, Reviews, FAQ, Book 2 free classes)
Run from the repo root:  python3 scripts/wayfinding.py   (safe to run again)
The review score is filled by assets/reviews.js from real reviews only; it stays hidden otherwise.
"""
import glob
import re

COURSES = ['online-quran-classes-for-kids', 'online-quran-classes-for-women', 'noorani-qaida-online',
           'learn-quran-online-for-beginners', 'online-tajweed-classes', 'online-hifz-program',
           'quran-translation-tafseer-classes', 'online-islamic-studies', 'juz-amma-memorization-online',
           'online-salah-classes', 'online-duas-course', '40-hadith-for-kids', 'quran-classes-for-new-muslims']
PICKS = [
    ('online-quran-classes-for-kids', 'For my child', 'Ages 4 to 17'),
    ('online-quran-classes-for-women', 'For myself', 'Women and teenage girls'),
    ('noorani-qaida-online', 'Starting from zero', 'Noorani Qaida'),
    ('online-tajweed-classes', 'Better recitation', 'Tajweed classes'),
    ('online-hifz-program', 'Memorise the Quran', 'Hifz program'),
    ('quran-classes-for-new-muslims', 'New to Islam', 'Classes for new Muslims'),
]
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>'
BADGE = ('<a class="rv-badge" href="#reviews" data-rv-badge hidden><span class="rb-stars" aria-hidden="true"></span>'
         '<span class="rb-txt"></span></a>')


def prefix_of(t):
    p = re.search(r'<a href="([^"]*)" class="qot-brand"', t).group(1)
    return "" if p == "./" else p


def mbar(p):
    return ('<div class="qot-mbar" role="navigation" aria-label="Quick actions">'
            f'<a class="qot-mbar-book" href="{p}free-trial/" data-book="phone-bar">Book 2 Free Classes</a>'
            f'<a class="qot-mbar-fees" href="{p}fees/">Fees</a>'
            f'<a class="qot-mbar-wa" href="https://wa.me/923345259952" data-wa data-wa-loc="phone-bar" aria-label="Chat on WhatsApp">{WA_SVG}</a>'
            '</div>')


def picker(p, courses_href):
    cards = "".join(
        f'<a href="{p}{slug}/"><span class="fc-go" aria-hidden="true">&rarr;</span>'
        f'<img src="{p}assets/img/course/{slug}-mascot-120.webp" alt="" width="64" height="64" loading="lazy" decoding="async">'
        f'<span><b>{label}</b><small>{small}</small></span></a>'
        for slug, label, small in PICKS)
    return ('<!--WAYFIND--><section class="find-class" id="find" aria-label="Find your class"><div class="container">'
            '<p class="fc-q">What are you looking for?</p>'
            f'<div class="fc-grid">{cards}</div>'
            f'<p class="fc-more"><a href="{courses_href}">See all 13 courses</a><a href="{p}fees/">Fees in your currency</a>'
            f'<a href="{p}free-trial/" data-book="picker">Book 2 free classes</a></p>'
            '</div></section><!--/WAYFIND-->')


def end_of_hero(t):
    m = re.search(r'<section class="(?:page-hero|hero)\b', t)
    return t.index('</section>', m.end()) + len('</section>')


def add_id(t, marker_re, new_id):
    """give the first section matching marker_re an id (when it has none)"""
    m = re.search(marker_re, t)
    if not m:
        return t, False
    tag = m.group(0)
    if ' id="' in tag:
        return t, False
    return t[:m.start()] + tag.replace('<section ', f'<section id="{new_id}" ', 1) + t[m.end():], True


def section_with(t, needle):
    """opening <section ...> tag of the section that contains needle"""
    i = t.find(needle)
    if i < 0:
        return None
    s = t.rfind('<section ', 0, i)
    return s, t.index('>', s) + 1


def do_course(t, slug):
    if 'class="jump-bar"' in t:
        return t
    t, _ = add_id(t, r'<section [^>]*data-reviews[^>]*>', 'reviews')
    sw = section_with(t, '<ol class="steps">')
    if sw and ' id="' not in t[sw[0]:sw[1]]:
        t = t[:sw[0]] + t[sw[0]:sw[1]].replace('<section ', '<section id="how" ', 1) + t[sw[1]:]
    has = lambda i: f'id="{i}"' in t
    links = []
    links.append('<a href="#fees">Fees</a>' if has('fees') else '<a href="../fees/">Fees</a>')
    if has('how'):
        links.append('<a href="#how">How it works</a>')
    if has('reviews'):
        links.append('<a href="#reviews">Reviews</a>')
    if has('faq'):
        links.append('<a href="#faq">FAQ</a>')
    links.append('<a class="jb-find" href="../#find">Not sure? Find your class</a>')
    if has('enrol'):
        links.append('<a class="jb-cta" href="#enrol">Book 2 free classes</a>')
    bar = ('<!--JUMPBAR--><nav class="jump-bar" aria-label="On this page"><div class="container">'
           '<span class="jb-label">On this page</span>' + "".join(links) + '</div></nav><!--/JUMPBAR-->')
    e = end_of_hero(t)
    t = t[:e] + bar + t[e:]
    if '<!--/FEEHERO-->' in t and 'data-rv-badge' not in t:
        t = t.replace('<!--/FEEHERO-->', '<!--/FEEHERO-->' + BADGE, 1)
    elif 'data-rv-badge' not in t:
        # no price line in this hero: put the score under the hero points
        m = re.search(r'(<ul class="hero-points">.*?</ul>)', t, re.S)
        if m:
            t = t[:m.end()] + BADGE + t[m.end():]
    return t


def do_country(t, p):
    if 'id="find"' in t:
        return t
    t, _ = add_id(t, r'<section [^>]*data-reviews[^>]*>', 'reviews')
    e = end_of_hero(t)
    t = t[:e] + picker(p, f'{p}#courses') + t[e:]
    if '<!--/FEEHERO-->' in t and 'data-rv-badge' not in t:
        t = t.replace('<!--/FEEHERO-->', '<!--/FEEHERO-->' + BADGE, 1)
    return t


def do_home(t):
    if 'id="find"' in t:
        return t
    t, _ = add_id(t, r'<section [^>]*data-reviews[^>]*>', 'reviews')
    kids = open('online-quran-classes-for-kids/index.html', encoding='utf-8').read()
    # a hidden, empty copy of the fee settings so fees.js shows the visitor's saved currency
    m = re.search(r'<div class="cur-switch" (data-fee-rates="[^"]*") (data-default="[^"]*")', kids)
    sw = f'<div class="cur-switch" hidden {m.group(1)} {m.group(2)}></div>'
    price = ('<!--FEEHERO--><p class="hero-price"><span class="hp-from">From</span> <span class="fee" data-pkr="5000" data-r="10">$40</span>'
             '<span class="hp-per"> a month</span><span class="hp-dot">&middot;</span><span class="hp-trial">2 free classes first</span></p>'
             f'{sw}<!--/FEEHERO-->' + BADGE)
    m = re.search(r'<ul class="hero-points">.*?</ul>', t, re.S)
    t = t[:m.end()] + price + t[m.end():]
    e = end_of_hero(t)
    t = t[:e] + picker('', '#courses') + t[e:]
    if 'assets/fees.js' not in t:
        t = t.replace('<script src="assets/reviews.js', '<script src="assets/fees.js" defer></script>\n<script src="assets/reviews.js', 1)
    return t


def main():
    files = sorted(glob.glob('**/index.html', recursive=True)) + ['404.html']
    n = 0
    for f in files:
        t = open(f, encoding='utf-8').read()
        if '<footer class="qot-foot">' not in t:
            continue
        o = t
        p = prefix_of(t)
        if 'qot-mbar' not in t:
            k = t.index('</footer>')
            t = t[:k] + mbar(p) + '\n' + t[k:]
        top = f.split('/')[0]
        if f == 'index.html':
            t = do_home(t)
        elif top in COURSES and f == f'{top}/index.html':
            t = do_course(t, top)
        elif top.startswith('online-quran-classes-') and top not in COURSES and f == f'{top}/index.html':
            t = do_country(t, p)
        if t != o:
            open(f, 'w', encoding='utf-8').write(t)
            n += 1
    print('pages updated:', n)


if __name__ == '__main__':
    main()
