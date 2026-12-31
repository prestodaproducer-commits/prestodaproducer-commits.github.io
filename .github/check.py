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

# Static Pages is generated from the independently verified release receipt.
# Check the actual download control and the published digests on every change.
import json, re
release = json.loads(Path('release.json').read_text(encoding='utf-8'))
tag = release['tag']
assert tag == 'v' + release['version'] and re.fullmatch(r'v\d+\.\d+\.\d+(?:-beta\.\d+)?', tag)
assert re.fullmatch('[0-9a-f]{40}', release['revision'])
assert release['distribution'] == 'suspended'
assert all(release[k] is None for k in ('release','download','checksums','notes'))
for path in [*(p for p in Path('.').glob('*.html') if p.name != 'manual.html'),Path('README.md'),Path('MANUAL.md'),Path('ReleaseNotes.md')]:
    body = path.read_text(encoding='utf-8')
    assert 'Session Deck — Temporary Beta Download Suspension' in body, path
    assert '/releases/download/' not in body, path
    if path.suffix == '.html':
        assert 'suspension' in ids[path], path
for name in ['install.html','manual.html','MANUAL.md','ReleaseNotes.md']:
    page = Path(name).read_text(encoding='utf-8')
    assert release['version'] in page, name
    for key in ['sha256','installerSha256']:
        assert release[key] in page, (name,key)
for field in ['sha256','installerSha256']:
    assert re.fullmatch('[A-F0-9]{64}',release[field])
print('Release metadata consistent', tag)

# Keep promotional coverage and both community routes on release pages.
group = "https://www.facebook.com/groups/1400693771946377"
discussions = "https://github.com/prestodaproducer-commits/session-deck/discussions"
for name in ("index.html","session-deck.html","support.html","manual.html","modding.html","install.html","changelog.html"):
    page = Path(name).read_text(encoding="utf-8")
    for url in (group, discussions):
        assert 'href="' + url + '"' in page, (name, url)
    assert "https://prestodaproducer-commits.github.io/assets/branding/session-deck-share.jpg" in page
for name in ("README.md","DEVELOPMENT.md","ReleaseNotes.md","MANUAL.md"):
    doc = Path(name).read_text(encoding="utf-8")
    assert group in doc and discussions in doc, name
tour = Path("session-deck.html").read_text(encoding="utf-8")
for feature in ("DAW Mode","Standalone","VST2","VST3","CLAP","FM-1","Install Center","Sample Lab","Desktop Mode"):
    assert feature in tour, feature
assert Path("assets/branding/session-deck-studio.jpg").is_file() and Path("assets/branding/session-deck-share.jpg").is_file()
