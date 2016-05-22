"""Add the Russian text of the Constitution (konstitutsiya/ru/), as in force since the referendum of 22 May 2016.

Article 2 makes Russian the language of interethnic communication; the National Legislation Centre under the
President (ncz.tj) publishes the Russian text of the Constitution "with the amendments of 26 September 1999,
22 June 2003 and 22 May 2016":
  http://ncz.tj/content/конституция-республики-таджикистан
Files mirror the Tajik text in konstitutsiya/: preamble.md, bob-NN.md (chapter headings), art-NNN.md (one per
article, "Статья N" then its parts, one per line) and muqarraroti-intiqoli.md (Переходные положения).

Run from the repository root (stdlib only):
  python -X utf8 tools/constitution/append.py [saved.html]   fetch (or read a saved copy of the page), write
                                                             konstitutsiya/ru/, check, print the counts
The site sometimes answers 503 (its https redirect); a saved copy of the page gives the same files.
"""
import html
import os
import re
import sys
import urllib.parse
import urllib.request

URL = 'http://ncz.tj/content/' + urllib.parse.quote('конституция-республики-таджикистан')
OUT = 'konstitutsiya/ru'
ORD = ['первая', 'вторая', 'третья', 'четвертая', 'пятая', 'шестая', 'седьмая', 'восьмая', 'девятая', 'десятая']


def lines(saved=None):
    if saved:
        b = open(saved, encoding='utf8').read()
    else:
        b = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
        b = b.decode('utf8')
    i = b.find('field-name-body')
    body = b[i:b.find('</article>', i)]
    t = html.unescape(re.sub(r'(?i)<br\s*/?>|</p>|</div>|</h\d>', '\n', body))
    t = re.sub(r'<[^>]+>', '', t).replace('​', '').replace('\xa0', ' ')
    ls = [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n')]
    ls = [l for l in ls if l and not l.startswith('field-name-body')]
    return ls[:ls.index('English')] if 'English' in ls else ls


def build(ls):
    files, cur = {}, None
    start = next(i for i, l in enumerate(ls) if l.startswith('МЫ, НАРОД'))
    files['preamble.md'] = []
    cur = 'preamble.md'
    for l in ls[start:]:
        m = re.fullmatch(r'Глава (\S+)', l)
        a = re.fullmatch(r'Статья (\d+)', l)
        if m and m.group(1) in ORD:
            cur = f'bob-{ORD.index(m.group(1)) + 1:02d}.md'
            files[cur] = [l]
        elif a:
            cur = f'art-{int(a.group(1)):03d}.md'
            files[cur] = [l]
        elif l == 'ПЕРЕХОДНЫЕ ПОЛОЖЕНИЯ':
            cur = 'muqarraroti-intiqoli.md'
            files[cur] = [l]
        else:
            files[cur].append(l)
    return {k: '\n'.join(v) + '\n' for k, v in files.items()}, ls[start:]


def main():
    ls = lines(sys.argv[1] if len(sys.argv) > 1 else None)
    files, src = build(ls)
    os.makedirs(OUT, exist_ok=True)
    for k, v in files.items():
        with open(os.path.join(OUT, k), 'w', encoding='utf8', newline='\n') as fh:
            fh.write(v)
    arts = sorted(k for k in files if k.startswith('art-'))
    joined = '\n'.join(src)
    ok = sum(open(os.path.join(OUT, k), encoding='utf8').read().strip() in joined for k in files)
    print(len(arts), 'articles,', len(files), 'files,', f'{ok}/{len(files)} match the source')
    assert [int(a[4:7]) for a in arts] == list(range(1, len(arts) + 1))


if __name__ == '__main__':
    main()
