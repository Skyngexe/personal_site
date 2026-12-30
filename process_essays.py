from datetime import date
import os
import re

# --- Titles, in the order they appear in essays.md ---
titles = [
    'Preface',
    'Breakfast Ritual',
    'Gifted polymorphism',
    'Coffee break',
    'Dissolution',
    'Weight or lightness',
    'Relationships',
    'Tampering',
    'Typhoon',
    'Originality, authenticity and self-identity',
    'Fantasy of my own funeral',
    'Fake tattoo',
    'Til then',
    'Chaos and comfort',
    'English Proficiency as a class indicator',
    'Pool in the city',
    'Endurance running is an abusive self-masturbatory act',
    'The optimal distance of one another',
    'The last semester, there goes my training wheels',
    'Form over functionality',
    'The anatomy of pretentious culture',
    'Attention is all we need',
    'Vitiligo',
    'We should be freakier',
    'La Vache',
    'Rain',
    'Maxxing',
    'The Art of Living',
    'Ego death is the death by Guillotine',
    'The view from (almost) fullway down',
    'Glitters of thy eyes',
    'Fortuity is the beauty of life',
    'Beyond the hype and desperation of technological acceleration',
    'Everybody hates their own country',
    'The flavour of mud and pud',
    'Window washer from the Star',
    'You don’t need the carrot',
    'Graduation Ceremony, University, Rituals & Self',
    'On being aware',
    'September & Broken Telescope',
    'Archetype',
]

# --- Clean, consolidated taxonomy (8 categories, no overlaps) ---
CATEGORY_MAP = {
    'Preface': 'Philosophy & Reflection',
    'Breakfast Ritual': 'Rituals & Everyday',
    'Gifted polymorphism': 'Identity & Self',
    'Coffee break': 'Poems',
    'Dissolution': 'Philosophy & Reflection',
    'Weight or lightness': 'Philosophy & Reflection',
    'Relationships': 'Relationships',
    'Tampering': 'Poems',
    'Typhoon': 'Poems',
    'Originality, authenticity and self-identity': 'Identity & Self',
    'Fantasy of my own funeral': 'Philosophy & Reflection',
    'Fake tattoo': 'Identity & Self',
    'Til then': 'Relationships',
    'Chaos and comfort': 'Identity & Self',
    'English Proficiency as a class indicator': 'Culture & Society',
    'Pool in the city': 'Philosophy & Reflection',
    'Endurance running is an abusive self-masturbatory act': 'Rituals & Everyday',
    'The optimal distance of one another': 'Relationships',
    'The last semester, there goes my training wheels': 'Philosophy & Reflection',
    'Form over functionality': 'Culture & Society',
    'The anatomy of pretentious culture': 'Culture & Society',
    'Attention is all we need': 'Tech & Society',
    'Vitiligo': 'Poems',
    'We should be freakier': 'Poems',
    'La Vache': 'Poems',
    'Rain': 'Poems',
    'Maxxing': 'Culture & Society',
    'The Art of Living': 'Philosophy & Reflection',
    'Ego death is the death by Guillotine': 'Short Stories',
    'The view from (almost) fullway down': 'Philosophy & Reflection',
    'Glitters of thy eyes': 'Philosophy & Reflection',
    'Fortuity is the beauty of life': 'Philosophy & Reflection',
    'Beyond the hype and desperation of technological acceleration': 'Tech & Society',
    'Everybody hates their own country': 'Culture & Society',
    'The flavour of mud and pud': 'Poems',
    'Window washer from the Star': 'Poems',
    'You don’t need the carrot': 'Tech & Society',
    'Graduation Ceremony, University, Rituals & Self': 'Rituals & Everyday',
    'On being aware': 'Philosophy & Reflection',
    'September & Broken Telescope': 'Poems',
    'Archetype': 'Identity & Self',
}

# Order categories should appear in the filter bar
CATEGORY_ORDER = [
    'Identity & Self',
    'Philosophy & Reflection',
    'Relationships',
    'Rituals & Everyday',
    'Tech & Society',
    'Culture & Society',
    'Poems',
    'Short Stories',
]

VERBATIM_TITLES = {
    'Window washer from the Star',
    'You don’t need the carrot',
    'Graduation Ceremony, University, Rituals & Self',
    'On being aware',
    'September & Broken Telescope',
    'Archetype',
}

if not os.path.exists('essays.md'):
    print("essays.md not found.")
    exit()

with open('essays.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Split on title lines. Allow trailing whitespace after a title (this previously
# caused 'Vitiligo ' and 'Maxxing ' to be silently dropped).
pattern = '|'.join([re.escape(t) for t in titles])
segments = re.split(f'^({pattern})[ \\t]*$', text, flags=re.MULTILINE)

essays = []
for i in range(1, len(segments), 2):
    title = segments[i].strip()
    content = segments[i + 1] if i + 1 < len(segments) else ''
    essays.append((title, content))

os.makedirs('essays', exist_ok=True)
os.makedirs('categories', exist_ok=True)

ESSAY_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{TITLE}} — Sky</title>
    <link rel="stylesheet" href="../styles.css">
    <script>(function(){var t=localStorage.getItem('theme')||((window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light');document.documentElement.setAttribute('data-theme',t);})();</script>
</head>
<body>
    <div class="progress-bar" id="progressBar"></div>
    <div class="nav-container"><nav>
        <a class="logo" href="../index.html" aria-label="Sky, home">Sky</a>
        <button class="theme-toggle" id="themeToggle" aria-label="Toggle day / dusk mode" title="Toggle day / dusk">
            <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 1.8v2.4M12 19.8v2.4M4.2 4.2l1.7 1.7M18.1 18.1l1.7 1.7M1.8 12h2.4M19.8 12h2.4M4.2 19.8l1.7-1.7M18.1 5.9l1.7-1.7"/></svg>
            <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>
        </button>
    </nav></div>
    <main>
        <article class="essay-body">
            <a href="../writing.html" class="back-link">&larr; All writing</a>
            <span class="meta">{{CATEGORY}}{{DATE}}</span>
            <h1>{{TITLE}}</h1>
            <div class="prose">{{CONTENT}}</div>
        </article>
    </main>
    <footer>
        <p class="copyright">&copy; 2026 Sky. All rights reserved.</p>
    </footer>
    <script>
    (function(){
        var root=document.documentElement, t=document.getElementById('themeToggle');
        t.addEventListener('click',function(){var n=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',n);localStorage.setItem('theme',n);});
        var bar=document.getElementById('progressBar');
        function s(){var h=document.documentElement.scrollHeight-window.innerHeight;bar.style.width=(h>0?(window.scrollY/h)*100:0)+'%';document.querySelector('.nav-container').classList.toggle('scrolled',window.scrollY>10);}
        window.addEventListener('scroll',s,{passive:true});s();
    })();
    </script>
</body>
</html>"""

CATEGORY_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{CAT}} — Sky</title>
    <link rel="stylesheet" href="../styles.css">
    <script>(function(){var t=localStorage.getItem('theme')||((window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light');document.documentElement.setAttribute('data-theme',t);})();</script>
</head>
<body>
    <div class="nav-container"><nav><a class="logo" href="../index.html" aria-label="Sky, home">Sky</a></nav></div>
    <main>
        <section class="category-page">
            <a href="../writing.html" class="back-link">&larr; All writing</a>
            <h1>{{CAT}}</h1>
            {{ITEMS}}
        </section>
    </main>
    <footer>
        <p class="copyright">&copy; 2026 Sky. All rights reserved.</p>
    </footer>
</body>
</html>"""


def get_html(md, preserve_line_breaks=False):
    """Convert plain text into HTML paragraphs.
    A sentence end followed by a capitalized new line is treated as a paragraph
    break; remaining single newlines become <br> (keeps poem line breaks)."""
    if preserve_line_breaks:
        md = md.strip('\r\n')
        paragraphs = re.split(r'\n\n+', md)
        return "".join(
            f"<p>{para.replace(chr(10), '<br>')}</p>\n"
            for para in paragraphs
        )

    md = re.sub(r"([\.\?!][\"']?)\s*\n(?=[A-Z])", r"\1\n\n", md)
    paragraphs = re.split(r'\n\n+', md.strip())
    html = ""
    for para in paragraphs:
        if para.strip():
            para = para.strip().replace('\n', '<br>')
            html += f"<p>{para}</p>\n"
    return html


# Use the earliest supported whole-piece date, at the precision evidenced.
# Keys are exact titles. Values are YYYY, YYYY-MM or YYYY-MM-DD.
WRITTEN = {
    'Preface': '2025-04-18',
    'Breakfast Ritual': '2025-04-25',
    'Gifted polymorphism': '2025-05-03',
    'Weight or lightness': '2025-09-04',
    'Tampering': '2025-09-16',
    'Relationships': '2025-10-03',
    'Coffee break': '2025-10-21',
    'Originality, authenticity and self-identity': '2025-11-04',
    'Til then': '2025-11-15',
    'Fake tattoo': '2025-11-22',
    'English Proficiency as a class indicator': '2025-12-14',
    'Dissolution': '2026-01-14',
    'Endurance running is an abusive self-masturbatory act': '2026-01-17',
    'The optimal distance of one another': '2026-01-22',
    'The last semester, there goes my training wheels': '2026-02-07',
    'Form over functionality': '2026-02-10',
    'The anatomy of pretentious culture': '2026-02-14',
    'Attention is all we need': '2026-02-17',
    'Vitiligo': '2026-02-22',
    'We should be freakier': '2026-02-27',
    'La Vache': '2026-03-01',
    'Rain': '2026-03-05',
    'Maxxing': '2026-03-17',
    'The Art of Living': '2026-03-21',
    'Ego death is the death by Guillotine': '2026-04-02',
    'The view from (almost) fullway down': '2026-04-25',
    'Glitters of thy eyes': '2026-05-10',
    'Fortuity is the beauty of life': '2026-05-28',
    'Graduation Ceremony, University, Rituals & Self': '2026-06-11',
    'On being aware': '2026-08-01',
    'Archetype': '2026-08-11',
    'September & Broken Telescope': '2026-09-19',
    'You don’t need the carrot': '2026-12-28',
}

# First single-piece additions to essays.md, in the author's local time.
# These approximate composition dates until stronger evidence is available.
INDIVIDUAL_UPLOADS = {
    'Beyond the hype and desperation of technological acceleration': '2026-06-28',  # 15f63d0
    'Everybody hates their own country': '2026-07-02',  # 8fc7e43
    'The flavour of mud and pud': '2026-07-05',  # fd8f994
    'Window washer from the Star': '2026-08-23',  # b6c6c50
}

# Author-selected archive group. Individual composition dates are unknown.
ARCHIVE_2025 = {
    'Typhoon',
    'Fantasy of my own funeral',
    'Chaos and comfort',
    'Pool in the city',
}


def written_time(value, prefix=""):
    if not value:
        return ''
    if not re.fullmatch(r'[0-9]{4}(?:-[0-9]{2}){0,2}', value):
        raise ValueError(f'Invalid writing date: {value}')
    parts = list(map(int, value.split('-')))
    year, month, day = (parts + [1, 1])[:3]
    parsed = date(year, month, day)
    label = [value, parsed.strftime('%B %Y'), f"{day} {parsed:%B %Y}"][len(parts)-1]
    return f'<time datetime="{value}">{prefix}{label}</time>'


unknown = (WRITTEN.keys() | ARCHIVE_2025 | INDIVIDUAL_UPLOADS.keys()) - {t for t, _ in essays}
if unknown:
    raise ValueError(f'Unknown writing titles: {unknown}')
times = {t: written_time("2025") for t in ARCHIVE_2025}
times.update({t: written_time(day) for t, day in INDIVIDUAL_UPLOADS.items()})
times.update({t: written_time(day) for t, day in WRITTEN.items()})

# Sort Preface by its first part and expose both dates to the month filter.
times['Preface'] = ' · '.join((
    written_time(WRITTEN['Preface'], 'Part 1 — '),
    written_time('2025-10-25', 'Part 2 — '),
))

index_cards = {}
categories = {}

# Stable sorting retains the original order within the year-only group.
def archive_order(item):
    title = item[0]
    return WRITTEN.get(title) or INDIVIDUAL_UPLOADS.get(title) or (
        '2025' if title in ARCHIVE_2025 else 'Undated'
    )


for title, content in sorted(essays, key=archive_order):
    if not title or not content.strip():
        continue

    slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
    filename = f"{slug}.html"
    category = CATEGORY_MAP.get(title, 'Philosophy & Reflection')
    card_title = title if title in VERBATIM_TITLES else f'{title}.'

    # Essay page
    page = (ESSAY_TEMPLATE
            .replace('{{TITLE}}', title)
            .replace('{{CONTENT}}', get_html(
                content,
                preserve_line_breaks=(title in VERBATIM_TITLES),
            ))
            .replace('{{CATEGORY}}', category)
            .replace('{{DATE}}', ' · ' + times[title] if title in times else ''))
    with open(os.path.join('essays', filename), 'w', encoding='utf-8') as f:
        f.write(page)

    # Summary for the card
    words = content.strip().split()
    wordcount = len(words)
    summary = ' '.join(words[:24]) + ('…' if wordcount > 24 else '')

    day = WRITTEN.get(title) or INDIVIDUAL_UPLOADS.get(title)
    year = day[:4] if day else ('2025' if title in ARCHIVE_2025 else 'Undated')
    index_cards.setdefault(year, []).append(
        '<article class="card" data-category="{cat}" data-words="{wc}">\n'
        '                    <span class="card-cat">{cat}{stamp}</span>\n'
        '                    <h3>{card_title}</h3>\n'
        '                    <p>{summary}</p>\n'
        '                    <a href="essays/{fn}" class="card-link">Continue reading &rarr;</a>\n'
        '                </article>'.format(
            cat=category,
            stamp='<br>' + times[title] if day else '',
            card_title=card_title,
            summary=summary,
            fn=filename,
            wc=wordcount,
        )
    )

    categories.setdefault(category, []).append((title, filename, summary))

# --- Category landing pages ---
for cat, items in categories.items():
    cat_slug = re.sub(r'[^a-zA-Z0-9]+', '-', cat.lower()).strip('-')
    items_html = "\n".join(
        '<article class="card">\n'
        '                <span class="card-cat">{cat}{stamp}</span>\n'
        '                <h3>{display_title}</h3>\n'
        '                <p>{s}</p>\n'
        '                <a href="../essays/{fn}" class="card-link">Continue reading &rarr;</a>\n'
        '            </article>'.format(
            cat=cat,
            stamp=' · ' + times[t] if t in times else '',
            display_title=t if t in VERBATIM_TITLES else f'{t}.',
            s=s,
            fn=fn,
        )
        for t, fn, s in items
    )
    cat_page = CATEGORY_TEMPLATE.replace('{{CAT}}', cat).replace('{{ITEMS}}', items_html)
    with open(os.path.join('categories', f"{cat_slug}.html"), 'w', encoding='utf-8') as f:
        f.write(cat_page)

# --- Filter bar (ordered) ---
category_links = []
for cat in CATEGORY_ORDER:
    if cat not in categories:
        continue
    cat_slug = re.sub(r'[^a-zA-Z0-9]+', '-', cat.lower()).strip('-')
    category_links.append(
        '<a href="categories/{slug}.html" class="category-link" data-category="{cat}" '
        'data-page="categories/{slug}.html">{cat}</a>'.format(cat=cat, slug=cat_slug)
    )
categories_nav = '<div class="categories">' + ''.join(category_links) + '</div>'

# --- Inject into index.html writing grid ---
with open('writing.html', 'r', encoding='utf-8') as f:
    orig_index = f.read()

year_sections = []
for year, cards in index_cards.items():
    year_sections.append(
        f'<section class="writing-year" aria-labelledby="year-{year}">'
        f'<h2 id="year-{year}">{year}</h2>\n                '
        + "\n                ".join(cards) + '</section>'
    )

grid_inner = (
    '\n                ' + categories_nav +
    '\n                ' + "\n                ".join(year_sections) +
    '\n            '
)

new_index = re.sub(
    r'(<section id="writing">.*?<div class="grid">)(.*?)(</div>\s*</section>)',
    lambda m: m.group(1) + grid_inner + m.group(3),
    orig_index,
    count=1,
    flags=re.DOTALL,
)

with open('writing.html', 'w', encoding='utf-8') as f:
    f.write(new_index)

print(f"Done: {sum(map(len, index_cards.values()))} essays, {len(categories)} categories.")
for cat in CATEGORY_ORDER:
    if cat in categories:
        print(f"  {cat}: {len(categories[cat])}")
