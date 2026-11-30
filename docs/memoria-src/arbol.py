# Componentes "modo árbol" de la memoria: cada concepto se desarrolla de lo general
# (qué problema resuelve) a lo concreto (cómo se aplica en LogiTrack y qué se descartó).
import html as _html

from lib import h

RAMAS = ('¿Qué problema resuelve?', '¿Cómo funciona por dentro?', '¿Cómo se aplica en LogiTrack?',
         'Evidencia', 'Decisión y alternativa descartada', 'Eficiencia, pros y contras')
ICON = ('①', '②', '③', '④', '⑤', '⑥')


def _li(label, body='', children=(), cls=''):
    kids = f'<ul class="t">{"".join(children)}</ul>' if children else ''
    lab = f'<span class="et">{label}</span>' if label else ''
    return f'<li class="{cls}"><div class="nodo">{lab}{(" " if label and body else "")}{body}</div>{kids}</li>'


def rama(label, body='', *children):
    """Nodo genérico del árbol (puede anidar más ramas)."""
    return _li(label, body, children)


def arbol(raiz, *ramas_html, cls=''):
    return f'<div class="arbol {cls}"><div class="raiz">{raiz}</div><ul class="t">{"".join(ramas_html)}</ul></div>'


def balance(eficiencia, pros, contras):
    """Rama ⑥: por qué la opción elegida es más eficiente + tabla de pros y contras."""
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return (f'<p><b>Por qué es más eficiente:</b> {eficiencia}</p>'
            f'<table class="pc"><tr><th>✅ Pros</th><th>❌ Contras</th></tr>'
            f'<tr><td><ul>{li(pros)}</ul></td><td><ul>{li(contras)}</ul></td></tr></table>')


def concepto(num, titulo, anchor, idea, problema, funciona, aplica, evidencia, decision, piezas=(), balance_html=''):
    """Bloque de teoría: título numerado + idea clave + árbol con las 5 ramas fijas."""
    nodos = [
        _li(f'{ICON[0]} {RAMAS[0]}', problema, cls='r1'),
        _li(f'{ICON[1]} {RAMAS[1]}', funciona, piezas, cls='r2'),
        _li(f'{ICON[2]} {RAMAS[2]}', aplica, cls='r3'),
        _li(f'{ICON[3]} {RAMAS[3]}', evidencia, cls='r4'),
        _li(f'{ICON[4]} {RAMAS[4]}', decision, cls='r5'),
    ]
    if balance_html:
        nodos.append(_li(f'{ICON[5]} {RAMAS[5]}', balance_html, cls='r6'))
    return (h(3, num, titulo, anchor)
            + f'<p class="idea"><b>💬 Idea clave.</b> {idea}</p>'
            + arbol(_html.escape(titulo), *nodos))


def pieza(nombre, body, *children):
    """Subrama dentro de '¿Cómo funciona por dentro?'."""
    return _li(f'<code class="pz">{nombre}</code>', body, children)


ARBOL_CSS = '''
.idea { background: #eef4fb; border-left: 3pt solid #2f5d9c; padding: 5pt 9pt; font-size: 10.3pt; margin: 4pt 0 8pt; }
.arbol { margin: 4pt 0 14pt; font-size: 10.2pt; text-align: left; }
.arbol .raiz { display: inline-block; background: #2b3a55; color: #fff; padding: 3pt 10pt; border-radius: 4pt; font-weight: bold; font-size: 10.5pt; }
.arbol ul.t { list-style: none; margin: 0; padding-left: 12pt; }
.arbol ul.t > li { position: relative; margin: 0; padding: 0 0 0 14pt; border-left: 1.3pt solid #9fb3cf; }
.arbol ul.t > li:last-child { border-left-color: transparent; }
.arbol ul.t > li::before { content: ''; position: absolute; left: -1.3pt; top: 0; width: 11pt; height: 9.5pt;
  border-left: 1.3pt solid #9fb3cf; border-bottom: 1.3pt solid #9fb3cf; border-bottom-left-radius: 4pt; }
.arbol .nodo { padding: 2.5pt 0 6pt; }
.arbol .nodo p { margin: 3pt 0 4pt; }
.arbol .nodo ul:not(.t), .arbol .nodo ol { margin: 2pt 0 5pt; padding-left: 18pt; }
.arbol .nodo ul:not(.t) > li, .arbol .nodo ol > li { margin-bottom: 2pt; }
.arbol .et { font-weight: bold; color: #1f3f6e; }
.arbol li.r1 > .nodo > .et { color: #8a1f1f; } .arbol li.r2 > .nodo > .et { color: #1f3f6e; }
.arbol li.r3 > .nodo > .et { color: #2e6b2e; } .arbol li.r4 > .nodo > .et { color: #7a5200; }
.arbol li.r5 > .nodo > .et { color: #5b2a86; } .arbol li.r6 > .nodo > .et { color: #0b6b6b; }
.arbol table.pc { width: 100%; border-collapse: collapse; margin: 3pt 0 4pt; font-size: 9.4pt; break-inside: avoid; }
.arbol table.pc th { padding: 3pt 6pt; text-align: left; }
.arbol table.pc th:first-child { background: #e3f3e6; color: #1e5e2a; } .arbol table.pc th:last-child { background: #fbe6e6; color: #8a1f1f; }
.arbol table.pc td { width: 50%; border: 1px solid #d5dbe3; padding: 3pt 6pt; vertical-align: top; }
.arbol table.pc ul { margin: 0; padding-left: 13pt; } .arbol table.pc li { margin-bottom: 2pt; }
.arbol code.pz { font-weight: bold; background: #e3eaf5; color: #1f3f6e; }
.arbol figure.code { margin: 4pt 0 6pt; }
.arbol table.tbl { margin: 4pt 0 6pt; font-size: 9pt; }
.arbol.mapa { font-size: 10pt; break-inside: avoid; }
.arbol.mapa .nodo { padding: 1.5pt 0 3pt; }
.arbol.mapa .et { color: #111; }
.arbol.mapa > ul > li > .nodo > .et { color: #1f3f6e; }
'''
