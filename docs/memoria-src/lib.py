# Utilidades de la plantilla (resaltado, figuras, índice) y CSS Nebrija.
import base64, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
PRJ = HERE.parent.parent
SHOTS, LH, EVID, NEB = HERE / 'shots', HERE / 'lh', HERE / 'evid', HERE / 'neb'
OUT = HERE / 'out'
PAGES = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else {}

def uri(p):
    p = Path(p); mime = 'image/png' if p.suffix == '.png' else 'image/jpeg'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

def src(rel, start=None, end=None):
    text = (PRJ / rel).read_text(encoding='utf-8').replace(chr(13) + chr(10), chr(10)).rstrip(chr(10))
    lines = text.split(chr(10))
    if start or end:
        lines = lines[(start or 1) - 1:end]
    return chr(10).join(lines)

# ---------- resaltado de sintaxis mínimo ----------
KW = r'\b(import|from|export|const|let|readonly|private|public|class|interface|type|return|if|new|function|true|false|null|undefined|extends|implements|constructor|this|of|track|as|async|await|for|in|services|image|build|environment|FROM|RUN|COPY|WORKDIR|ENTRYPOINT|HEALTHCHECK|EXPOSE|CMD|ARG|ENV|set|echo|then|fi)\b'
TOKEN = re.compile(r'(?P<c>//[^\n]*|/\*[\s\S]*?\*/|<!--[\s\S]*?-->|(?<![\w$])#[^\n{]*)|(?P<s>\'[^\'\n]*\'|"[^"\n]*"|`[^`]*`)|(?P<a>@(?:for|if|empty|else|Component|Injectable|Output|Input)\b)|(?P<k>' + KW + ')')
def hl(code, lang=''):
    out, pos = [], 0
    for m in TOKEN.finditer(code):
        if lang in ('html',) and m.group('c') and m.group('c').startswith('#'):
            continue
        if lang not in ('yaml', 'sh', 'docker', 'conf') and m.group('c') and m.group('c').startswith('#'):
            continue
        out.append(html.escape(code[pos:m.start()]))
        cls = next(k for k in 'csak' if m.group(k))
        out.append(f'<span class="t{cls}">{html.escape(m.group(0))}</span>')
        pos = m.end()
    out.append(html.escape(code[pos:]))
    return ''.join(out)

def diff_hl(code):
    rows = []
    for l in code.split('\n'):
        c = 'dadd' if l.startswith('+') and not l.startswith('+++') else 'ddel' if l.startswith('-') and not l.startswith('---') else 'dhunk' if l.startswith('@@') else 'dmeta' if l.startswith(('diff', 'index', '---', '+++')) else ''
        rows.append(f'<span class="{c}">{html.escape(l) or " "}</span>')
    return '\n'.join(rows)

def code(title, text, lang='ts', small=False):
    body = diff_hl(text) if lang == 'diff' else html.escape(text) if lang == 'txt' else hl(text, lang)
    return f'<figure class="code{" small" if small else ""}"><figcaption>{html.escape(title)}</figcaption><pre>{body}</pre></figure>'

FIG = [0]
def fig(path, caption, width='100%'):
    FIG[0] += 1
    return f'<figure class="shot" style="width:{width}"><img src="{uri(path)}"><figcaption><b>Figura {FIG[0]}.</b> {caption}</figcaption></figure>'

# ---------- índice ----------
TOC = []
def h(level, num, text, anchor):
    TOC.append((level, num, text, anchor))
    tag = {1: 'h1', 2: 'h2', 3: 'h3'}[level]
    label = f'{num}. {text}' if level == 1 else f'{num} {text}'
    return f'<{tag} id="{anchor}">{html.escape(label)}</{tag}>'

def toc_html():
    rows = []
    for level, num, text, anchor in TOC:
        pg = PAGES.get(anchor, '')
        label = f'{num}. {text}' if level == 1 else f'{num} {text}'
        rows.append(f'<div class="toc l{level}"><a href="#{anchor}">{html.escape(label)}</a><span class="dots"></span><span class="pg">{pg}</span></div>')
    return '\n'.join(rows)

CSS = '''
@page { size: A4; margin: 105pt 62pt 62pt 72pt; }
* { box-sizing: border-box; }
body { font-family: Calibri, Carlito, Arial, sans-serif; font-size: 11pt; line-height: 1.42; color: #111; margin: 0; text-align: justify; }
section.page { break-before: page; }
section.cover { position: relative; height: 675pt; break-after: page; text-align: left; }
.wm { position: absolute; left: 42.8pt; top: 61pt; width: 380.2pt; height: 562.35pt; z-index: -1; }
.cover-label { font-weight: bold; font-size: 14pt; }
.cover-title { margin-top: 200pt; text-align: center; font-weight: bold; font-size: 22pt; letter-spacing: .5pt; border-bottom: 1px solid #888; padding-bottom: 6pt; }
.cover-sub { text-align: center; font-size: 13pt; margin-top: 6pt; }
.cover-sub2 { text-align: center; font-size: 10.5pt; color: #444; margin-top: 4pt; }
.abstract { margin-top: 26pt; font-size: 10.5pt; background: rgba(255,255,255,.72); padding: 2pt 0; }
.abstract p { margin: 4pt 0 0; }
.cover-data { position: absolute; bottom: 0; right: 0; text-align: right; font-weight: bold; }
.cover-data p { margin: 0 0 8pt; }
h1 { font-size: 14pt; font-weight: bold; margin: 0 0 12pt; text-transform: uppercase; }
h2 { font-size: 12.5pt; margin: 16pt 0 6pt; break-after: avoid; }
h3 { font-size: 12pt; margin: 18pt 0 6pt; color: #1f3f6e; border-bottom: 1px solid #c9d3e3; padding-bottom: 2pt; break-after: avoid; }
h3.plain { border: 0; color: #111; font-size: 11.5pt; }
h4 { font-size: 11pt; margin: 12pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; }
ul, ol { margin: 0 0 8pt; padding-left: 18pt; } li { margin-bottom: 3pt; }
li > ul, li > ol, td ul, td ol { margin: 2pt 0 0; padding-left: 14pt; } td li { margin-bottom: 1pt; }
code { font-family: 'Cascadia Mono', Consolas, monospace; font-size: 9pt; background: #f1f3f6; padding: 0 2pt; border-radius: 2pt; }
.note { background: #fff8e1; border-left: 3pt solid #f0b400; padding: 6pt 9pt; font-size: 10pt; }
figure { margin: 8pt auto 12pt; }
figure.shot { break-inside: avoid; text-align: center; }
figure.shot img { width: 100%; border: 1px solid #bbb; }
figure.shot figcaption { font-size: 9pt; color: #333; margin-top: 3pt; text-align: center; }
figure.code { width: 100%; }
figure.code figcaption { font: bold 8.5pt 'Cascadia Mono', Consolas, monospace; background: #2b3a55; color: #fff; padding: 3pt 7pt; border-radius: 3pt 3pt 0 0; break-after: avoid; }
figure.code pre { margin: 0; background: #f6f8fa; border: 1px solid #d5dbe3; border-top: 0; padding: 6pt 8pt; font: 8.1pt/1.38 'Cascadia Mono', Consolas, monospace; white-space: pre-wrap; word-break: break-word; text-align: left; }
figure.code.small pre { font-size: 7.4pt; }
.tc { color: #6a737d; font-style: italic; } .ts { color: #0a6b2c; } .tk { color: #8a1fa0; } .ta { color: #c24e00; font-weight: bold; }
.dadd { background: #e6ffed; color: #116329; display: inline-block; width: 100%; } .ddel { background: #ffebe9; color: #a40e26; display: inline-block; width: 100%; }
.dhunk { color: #0550ae; } .dmeta { color: #6a737d; font-weight: bold; }
table.tbl { width: 100%; border-collapse: collapse; margin: 6pt 0 12pt; font-size: 9.6pt; text-align: left; }
table.tbl th { background: #2b3a55; color: #fff; padding: 4pt 6pt; }
table.tbl td { border: 1px solid #c9d0da; padding: 4pt 6pt; vertical-align: top; }
table.tbl tr { break-inside: avoid; }
table.tbl tr:nth-child(even) td { background: #f5f7fa; }
.diag { width: 100%; margin: 6pt 0 10pt; }
.toc { display: flex; align-items: baseline; margin: 0 0 5pt; font-size: 11pt; }
.toc a { color: #111; text-decoration: none; }
.toc .dots { flex: 1; border-bottom: 1px dotted #777; margin: 0 4pt; }
.toc.l1 { font-weight: bold; margin-top: 7pt; } .toc.l2 { padding-left: 16pt; } .toc.l3 { padding-left: 32pt; font-size: 10.3pt; }
.biblio li { margin-bottom: 6pt; text-align: left; }
'''

