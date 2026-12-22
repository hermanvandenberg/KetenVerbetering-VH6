"""Maakt bison-overdracht/bison-dashboard-offline.html: het hele dashboard in één bestand.

JSZip en d3 worden in het bestand gezet, de webfonts vallen weg (de browser gebruikt dan een standaardlettertype).
Het lezen van plaatjes (Tesseract) werkt niet offline; die melding staat al in het dashboard.
Gebruik: python3 tools/maak-offline.py  (opnieuw draaien na elke wijziging in index.html)
"""
from pathlib import Path

MAP = Path(__file__).resolve().parent.parent / 'bison-overdracht'
html = (MAP / 'index.html').read_text(encoding='utf-8')

def inline(naam):
    code = (MAP / 'lib' / naam).read_text(encoding='utf-8').replace('</script', '<\\/script')
    return f'<script>/* {naam}, licentie: zie https://github.com/hermanvandenberg/KetenVerbetering-VH6/tree/main/bison-overdracht/lib */\n{code}\n</script>'

for naam in ['jszip.min.js', 'd3.min.js']:
    tag = f'<script src="lib/{naam}"></script>'
    assert html.count(tag) == 1, tag
    html = html.replace(tag, inline(naam))

regels = [r for r in html.split('\n') if 'fonts.googleapis.com' not in r and 'fonts.gstatic.com' not in r]
html = '\n'.join(regels)
assert 'src="lib/' not in html
html = html.replace('<html lang="nl">', '<html lang="nl">\n<!-- Offline versie, gemaakt met tools/maak-offline.py uit index.html. Niet met de hand aanpassen. -->', 1)
(MAP / 'bison-dashboard-offline.html').write_text(html, encoding='utf-8')
print('Klaar:', MAP / 'bison-dashboard-offline.html', len(html.encode()) // 1024, 'KB')
