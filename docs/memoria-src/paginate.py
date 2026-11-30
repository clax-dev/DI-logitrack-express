# Localiza en qué página cae cada encabezado (por su texto) y escribe paginas.json.
import json, sys, pymupdf
from pathlib import Path
here = Path(__file__).parent
pdf = pymupdf.open(sys.argv[1])
html = (here / 'out' / 'memoria.html').read_text(encoding='utf-8')
import re, html as h
heads = re.findall(r'<h[123] id="([^"]+)">([^<]+)</h[123]>', html)
pages = {}
# saltar portada e índice (que puede ocupar varias páginas): empezar tras la página
# del índice que contiene la última entrada
last = h.unescape(heads[-1][1])[:40]
start = next(i for i in range(1, len(pdf)) if last in pdf[i].get_text().replace(chr(10), ' ')) + 1
for anchor, text in heads:
    needle = h.unescape(text)[:40]
    for i in range(start, len(pdf)):
        if needle in pdf[i].get_text().replace('\n', ' '):
            pages[anchor] = i + 1; start = i; break
    else:
        print('NO ENCONTRADO', anchor, needle)
(here / 'out' / 'paginas.json').write_text(json.dumps(pages), encoding='utf-8')
print(len(pdf), 'páginas ·', pages)
