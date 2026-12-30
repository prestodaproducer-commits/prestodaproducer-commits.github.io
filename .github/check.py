from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            assert values['id'] not in ids[page]
            ids[page].add(values['id'])
        for key in ('href','src'):
            if key in values:
                links.append((page, values[key]))

ids, links = {}, []
for page in Path('.').glob('*.html'):
    ids[page] = set()
    text = page.read_text(encoding="utf-8")
    Links().feed(text)
    if page.name in ('install.html','session-deck.html','index.html','manual.html'):
        assert 'IMPORTANT — READ BEFORE INSTALLING' in text
for page, href in links:
    url = urlsplit(href)
    if url.scheme or url.netloc:
        continue
    target = Path(url.path.lstrip('/') or '.') if url.path else page
    if target.is_dir():
        target /= 'index.html'
    assert target.is_file(), (page, href)
    if url.fragment:
        assert url.fragment in ids[target], (page, href)
assert Path('Session-Deck-Manual.pdf').read_bytes().startswith(b'%PDF-')
print(len(ids), 'pages checked')
