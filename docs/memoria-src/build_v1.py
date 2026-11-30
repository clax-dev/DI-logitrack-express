# Genera memoria.html (plantilla Nebrija) leyendo el código y las evidencias reales.
# uso: python -I build.py [paginas.json]   (2ª pasada: con el mapa id->página para el índice)
import base64, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
SCR = HERE.parent
PRJ = Path(r'C:\DAM\Segundo\DI\Actividades_Individuales\logitrack-express')
SHOTS, LH = SCR / 'shots', SCR / 'lh'
PAGES = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else {}

def uri(p):
    p = Path(p); mime = 'image/png' if p.suffix == '.png' else 'image/jpeg'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

def src(rel, start=None, end=None):
    lines = (PRJ / rel).read_text(encoding='utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    if start or end:
        lines = lines[(start or 1) - 1:end]
    return '\n'.join(lines)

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

# ---------- diagramas SVG ----------
ARQ_SVG = '''<svg viewBox="0 0 640 250" class="diag" xmlns="http://www.w3.org/2000/svg" font-family="Calibri, Arial" font-size="12">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>
<rect x="10" y="20" width="170" height="92" rx="8" fill="#e8f0fb" stroke="#2f5d9c"/><text x="95" y="40" text-anchor="middle" font-weight="bold">MODELO (datos)</text>
<text x="95" y="60" text-anchor="middle">PackageService</text><text x="95" y="76" text-anchor="middle" font-size="10.5">signal privado · asReadonly()</text><text x="95" y="92" text-anchor="middle" font-size="10.5">computed pendingCount</text><text x="95" y="106" text-anchor="middle" font-size="10.5">updateStatus() inmutable</text>
<rect x="235" y="20" width="170" height="92" rx="8" fill="#eaf6ec" stroke="#2e7d32"/><text x="320" y="40" text-anchor="middle" font-weight="bold">VIEWMODEL</text>
<text x="320" y="60" text-anchor="middle">HomePage (contenedor)</text><text x="320" y="76" text-anchor="middle" font-size="10.5">signals: searchTerm, priority</text><text x="320" y="92" text-anchor="middle" font-size="10.5">computed visiblePackages</text><text x="320" y="106" text-anchor="middle" font-size="10.5">onStatusChange()</text>
<rect x="460" y="20" width="170" height="92" rx="8" fill="#fff4e0" stroke="#c77700"/><text x="545" y="40" text-anchor="middle" font-weight="bold">VISTA (presentación)</text>
<text x="545" y="60" text-anchor="middle">PackageCardComponent</text><text x="545" y="76" text-anchor="middle" font-size="10.5">input.required&lt;pkg&gt;</text><text x="545" y="92" text-anchor="middle" font-size="10.5">@Output statusChange</text><text x="545" y="106" text-anchor="middle" font-size="10.5">OnPush · sin servicios</text>
<line x1="180" y1="50" x2="233" y2="50" stroke="#333" marker-end="url(#ar)"/><text x="206" y="44" text-anchor="middle" font-size="10">lee</text>
<line x1="405" y1="50" x2="458" y2="50" stroke="#333" marker-end="url(#ar)"/><text x="431" y="44" text-anchor="middle" font-size="10">[pkg]</text>
<line x1="458" y1="90" x2="407" y2="90" stroke="#c77700" marker-end="url(#ar)"/><text x="431" y="128" text-anchor="middle" font-size="10" fill="#c77700">(statusChange)</text>
<line x1="233" y1="90" x2="182" y2="90" stroke="#2e7d32" marker-end="url(#ar)"/><text x="206" y="128" text-anchor="middle" font-size="10" fill="#2e7d32">updateStatus</text>
<rect x="10" y="150" width="620" height="88" rx="8" fill="#f6f6f6" stroke="#999" stroke-dasharray="4 3"/>
<text x="20" y="170" font-weight="bold">Flujo unidireccional del dato</text>
<text x="20" y="190" font-size="11">1. El servicio expone packages() (solo lectura) → 2. visiblePackages = filterPackages(packages, término, prioridad)</text>
<text x="20" y="207" font-size="11">3. @for pinta una tarjeta por paquete → 4. el operario pulsa ✓/✕ → la tarjeta EMITE {id,newStatus} (no muta nada)</text>
<text x="20" y="224" font-size="11">5. HomePage llama a updateStatus → el signal cambia → Angular (zoneless) repinta solo las tarjetas afectadas</text>
</svg>'''

DEPLOY_SVG = '''<svg viewBox="0 0 640 270" class="diag" xmlns="http://www.w3.org/2000/svg" font-family="Calibri, Arial" font-size="12">
<defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>
<rect x="10" y="10" width="120" height="50" rx="8" fill="#eee" stroke="#555"/><text x="70" y="32" text-anchor="middle" font-weight="bold">git push / PR</text><text x="70" y="48" text-anchor="middle" font-size="10.5">feature/* → develop → main</text>
<rect x="170" y="10" width="140" height="50" rx="8" fill="#e8f0fb" stroke="#2f5d9c"/><text x="240" y="30" text-anchor="middle" font-weight="bold">job calidad</text><text x="240" y="47" text-anchor="middle" font-size="10.5">lint · test · build → artefacto www</text>
<rect x="350" y="10" width="130" height="50" rx="8" fill="#eaf6ec" stroke="#2e7d32"/><text x="415" y="30" text-anchor="middle" font-weight="bold">job accesibilidad</text><text x="415" y="47" text-anchor="middle" font-size="10.5">Lighthouse CI a11y = 100</text>
<rect x="350" y="75" width="130" height="50" rx="8" fill="#fff4e0" stroke="#c77700"/><text x="415" y="95" text-anchor="middle" font-weight="bold">job docker-aws</text><text x="415" y="112" text-anchor="middle" font-size="10.5">compose + smoke test</text>
<rect x="510" y="10" width="120" height="50" rx="8" fill="#111" stroke="#111"/><text x="570" y="32" text-anchor="middle" font-weight="bold" fill="#fff">Vercel</text><text x="570" y="48" text-anchor="middle" font-size="10.5" fill="#fff">CDN · producción</text>
<line x1="130" y1="35" x2="168" y2="35" stroke="#333" marker-end="url(#ar2)"/><line x1="310" y1="35" x2="348" y2="35" stroke="#333" marker-end="url(#ar2)"/>
<path d="M310 45 Q330 100 348 100" fill="none" stroke="#333" marker-end="url(#ar2)"/><line x1="480" y1="35" x2="508" y2="35" stroke="#333" marker-end="url(#ar2)"/>
<rect x="10" y="150" width="620" height="110" rx="8" fill="#f6f6f6" stroke="#999" stroke-dasharray="4 3"/><text x="20" y="168" font-weight="bold">docker compose (red logitrack-express_default)</text>
<rect x="30" y="180" width="150" height="65" rx="6" fill="#fff" stroke="#2f5d9c"/><text x="105" y="200" text-anchor="middle" font-weight="bold">web</text><text x="105" y="216" text-anchor="middle" font-size="10.5">nginx:1.29-alpine</text><text x="105" y="232" text-anchor="middle" font-size="10.5">localhost:8080 · healthcheck</text>
<rect x="240" y="180" width="150" height="65" rx="6" fill="#fff" stroke="#c77700"/><text x="315" y="200" text-anchor="middle" font-weight="bold">s3-deploy</text><text x="315" y="216" text-anchor="middle" font-size="10.5">aws-cli 2.27 (one-shot)</text><text x="315" y="232" text-anchor="middle" font-size="10.5">mb · website · sync</text>
<rect x="450" y="180" width="160" height="65" rx="6" fill="#fff" stroke="#2e7d32"/><text x="530" y="200" text-anchor="middle" font-weight="bold">localstack 4.14</text><text x="530" y="216" text-anchor="middle" font-size="10.5">S3 emulado · :4566</text><text x="530" y="232" text-anchor="middle" font-size="10.5">bucket logitrack-express</text>
<line x1="390" y1="212" x2="448" y2="212" stroke="#333" marker-end="url(#ar2)"/><text x="419" y="206" text-anchor="middle" font-size="10">API S3</text>
</svg>'''

# ---------- contenido ----------
P = []
add = P.append

# PORTADA
add(f'''<section class="cover">
<img class="wm" src="{uri(SCR / 'neb' / 'p1_1.png')}">
<div class="cover-label">PORTADA</div>
<div class="cover-title">LOGITRACK EXPRESS</div>
<div class="cover-sub">Construcción de Interfaces Híbridas Reactivas y Accesibles con Ionic &amp; Angular</div>
<div class="cover-sub2">Desarrollo de Interfaces (0488) · Actividad 2 · DI_P1</div>
<div class="abstract"><b>ABSTRACT</b>
<p>Este proyecto desarrolla la interfaz móvil/tablet con la que los operarios de almacén de LogiTrack Express reciben, inspeccionan y clasifican paquetes en la cinta transportadora. Está construida con Ionic 9 y Angular 22 en componentes <i>standalone</i> y sin zone.js, con estado reactivo basado en <i>Signals</i>, TypeScript estricto y una arquitectura desacoplada Modelo-Vista-ViewModel. La auditoría con Lighthouse detectó tres incumplimientos WCAG 2.1 (nombre accesible, contraste y zoom bloqueado); tras corregirlos, la accesibilidad pasó de 84 a 100/100. Además, se auditó de forma crítica un filtro RxJS generado por IA y se sustituyó por una versión con <code>computed()</code> sin suscripciones. La aplicación se distribuye en una imagen Docker (nginx), se publica en un S3 emulado con LocalStack, se valida en un pipeline CI/CD de GitHub Actions y está desplegada en Vercel.</p></div>
<div class="cover-data">
<p>Nombre del alumno o de la alumna: Guillermo Prat Astillero</p>
<p>Curso académico: DAM G1</p>
<p>Tutora/Tutor del proyecto: Francisco Aliseda Pérez</p>
</div></section>''')

add('<section class="page"><h1 class="noindex">ÍNDICE PAGINADO</h1>@@TOC@@</section>')

# 1 JUSTIFICACIÓN
add('<section class="page">' + h(1, 1, 'JUSTIFICACIÓN DEL PROYECTO', 'justificacion') + '''
<p>En un almacén, el operario trabaja de pie, con guantes, con poca luz y con la atención puesta en la cinta, no en la pantalla. Una interfaz lenta o difícil de leer en esas condiciones provoca errores de clasificación y, con ellos, envíos devueltos y paquetes críticos retrasados. Por eso el enunciado exige tres cosas a la vez: <b>respuesta inmediata</b>, <b>arquitectura desacoplada</b> y <b>accesibilidad WCAG 2.1 AA</b>.</p>
<p>Este proyecto responde a esas tres exigencias con decisiones que se pueden comprobar:</p>
<ul>
<li><b>Rapidez percibida:</b> no hay zone.js y el estado vive en <i>Signals</i>, de modo que Angular solo repinta la tarjeta que cambia. Cuando el operario pulsa «inspeccionado», la vista responde en el mismo fotograma.</li>
<li><b>Mantenibilidad:</b> el componente de tarjeta no conoce el servicio, solo recibe datos y emite eventos. Si mañana los paquetes llegan de una API REST, solo cambia <code>PackageService</code>.</li>
<li><b>Ergonomía industrial:</b> tema oscuro fijo para baja luminosidad, contraste de 9,1:1 en el texto secundario, objetivos táctiles de 48 px (pensados para usar con guantes) y foco de teclado visible para lectores de códigos o teclados externos.</li>
<li><b>Entrega profesional:</b> la misma <i>build</i> se verifica en Docker, en un S3 emulado y en un pipeline CI/CD que rechaza cualquier cambio que baje la accesibilidad de 100. Después se publica en Vercel.</li>
</ul>
<p>Desde el punto de vista formativo, el proyecto cubre los cuatro resultados de aprendizaje del módulo que evalúa la rúbrica (RA1 a RA4). Además incluye una competencia transversal cada vez más necesaria: <b>auditar el código que genera una IA</b> antes de integrarlo.</p>
</section>''')

# 2 INTRODUCCIÓN
add('<section class="page">' + h(1, 2, 'INTRODUCCIÓN', 'introduccion') + '''
<p><b>LogiTrack Express</b> es una empresa de logística internacional que necesita una aplicación híbrida (una sola base de código web que funciona en móvil, tablet y navegador) para su zona de recepción. Cada paquete que entra por la cinta tiene un código de seguimiento con formato <code>LTK-XXXX-ES</code>, un centro de destino, un peso, una prioridad (crítica, estándar o baja) y un estado: en tránsito, inspeccionado o rechazado.</p>
<p>La aplicación permite al operario:</p>
<ol><li>ver la lista de paquetes en cinta, con su estado codificado por color y texto;</li>
<li>filtrar por prioridad y buscar por código de seguimiento en tiempo real;</li>
<li>marcar cada paquete como inspeccionado o rechazado con un toque, o deslizando la fila;</li>
<li>conocer en todo momento cuántos paquetes quedan pendientes.</li></ol>
<h3 class="plain">Stack y entorno reales</h3>
<table class="tbl"><tr><th>Pieza</th><th>Versión</th><th>Papel en el sistema</th></tr>
<tr><td>Ionic Framework</td><td>9.0 (@ionic/angular)</td><td>Componentes visuales móviles (ion-list, ion-item-sliding, ion-searchbar…)</td></tr>
<tr><td>Angular</td><td>22.3 · standalone · zoneless</td><td>Framework de componentes, Signals, control de flujo @for/@if</td></tr>
<tr><td>TypeScript</td><td>6.0 · <code>strict: true</code> + <code>strictTemplates</code></td><td>Tipado estricto en código y plantillas</td></tr>
<tr><td>Node.js / npm / Ionic CLI</td><td>24.19 LTS / 11.17 / 7.2.1</td><td>Herramientas de desarrollo y build</td></tr>
<tr><td>Vitest · ESLint (angular-eslint 22.6)</td><td>5.1 · 10.10</td><td>Pruebas unitarias y reglas de calidad y accesibilidad de plantillas</td></tr>
<tr><td>Chrome DevTools · Lighthouse</td><td>Chrome 158 · Lighthouse 13 · LHCI 0.15</td><td>Inspección, emulación móvil y auditoría</td></tr>
<tr><td>Docker · LocalStack</td><td>Docker 29.8 · LocalStack 4.14</td><td>Contenedor nginx y emulador de AWS S3</td></tr>
<tr><td>GitHub Actions · Vercel CLI</td><td>— · 68.0</td><td>Integración continua y despliegue en producción</td></tr></table>
<p class="note"><b>Nota sobre versiones.</b> El enunciado pide Ionic v8 o superior. El proyecto se generó con <code>ionic start</code> en noviembre de 2026, lo que instaló Ionic 9 y Angular 22. La diferencia práctica es que en Ionic 9 los componentes se importan desde <code>@ionic/angular</code>, porque el subpaquete <code>@ionic/angular/standalone</code> ya no existe. Este detalle resultó decisivo en la Tarea 5, como se explica allí.</p>
</section>''')

# 3 OBJETIVOS
add('<section class="page">' + h(1, 3, 'OBJETIVOS', 'objetivos') + h(2, 'A.', 'OBJETIVO GENERAL', 'obj-general') + '''
<p>Diseñar, construir, auditar y desplegar una interfaz híbrida reactiva y accesible (WCAG 2.1 AA) para la recepción de paquetes de LogiTrack Express, siguiendo una arquitectura por componentes desacoplada y estado reactivo con Angular Signals, y entregarla verificada en contenedores, en una nube emulada y en producción.</p>''' + h(2, 'B.', 'OBJETIVOS ESPECÍFICOS', 'obj-especificos') + '''
<table class="tbl"><tr><th>#</th><th>Objetivo específico</th><th>Tarea</th><th>RA / CE</th></tr>
<tr><td>1</td><td>Generar el proyecto con Ionic CLI en arquitectura standalone, modelar <code>WarehousePackage</code> con tipado estricto e implementar un servicio de estado reactivo e inmutable.</td><td>T1</td><td>RA1 · CE 1.c, 1.d</td></tr>
<tr><td>2</td><td>Construir la vista declarativa con ion-header, ion-toolbar, ion-searchbar e ion-item-sliding, control de flujo <code>@for/@if/@empty</code> y estilos dinámicos por estado.</td><td>T2</td><td>RA2 · CE 2.b, 2.c</td></tr>
<tr><td>3</td><td>Encapsular la tarjeta de paquete en un componente reutilizable con <code>input()</code> y <code>@Output()</code> y acciones rápidas.</td><td>T3</td><td>RA3 · CE 3.b, 3.c</td></tr>
<tr><td>4</td><td>Auditar con Lighthouse, identificar incumplimientos WCAG, corregirlos y alcanzar 100/100 en Accesibilidad.</td><td>T4</td><td>RA4 · CE 4.a, 4.b, 4.c</td></tr>
<tr><td>5</td><td>Auditar críticamente un filtro RxJS generado por IA (fugas, tipado, alternativas) y reescribirlo con Signals.</td><td>T5</td><td>Transversal</td></tr>
<tr><td>6</td><td>Empaquetar la app en Docker, publicarla en S3 emulado (LocalStack), automatizar CI/CD y desplegar en Vercel.</td><td>Extra</td><td>Entrega profesional</td></tr></table>
</section>''')

# 4 DESARROLLO
D = ['<section class="page">' + h(1, 4, 'DESARROLLO', 'desarrollo')]
D.append(h(2, '4.1', 'Fundamentación teórica', 'fundamentacion') + '''
<p><b>Arquitectura dirigida por componentes con MVVM.</b> La interfaz se divide en piezas con una sola responsabilidad cada una. El <i>modelo</i> (<code>WarehousePackage</code> y <code>PackageService</code>) guarda la verdad de los datos. El <i>ViewModel</i> (<code>HomePage</code>) transforma esos datos en lo que hay que mostrar: lista filtrada y contador. La <i>vista</i> (plantillas y <code>PackageCardComponent</code>) solo pinta y avisa de lo que hace el usuario. La regla que lo sostiene todo es el <b>flujo unidireccional</b>: los datos bajan por <i>inputs</i> y los eventos suben por <i>outputs</i>, y nadie modifica el estado de otro.</p>''' + ARQ_SVG + '''
<p><b>Signals frente a RxJS.</b> Un <i>signal</i> es un valor que avisa cuando cambia. <code>computed()</code> deriva un valor de otros signals, lo guarda en caché y solo lo recalcula si cambia alguna dependencia. Es reactividad <b>síncrona y sin suscripciones</b>, ideal para estado de interfaz. RxJS sigue siendo la herramienta adecuada para <b>flujos asíncronos en el tiempo</b> (peticiones HTTP, websockets, cancelación con <code>switchMap</code>). Elegir entre ambos es una decisión de arquitectura, y la Tarea 5 la pone a prueba.</p>
<p><b>WCAG 2.1 nivel AA.</b> Es el estándar del W3C para que una interfaz sea perceptible, operable, comprensible y robusta. En este proyecto aplican sobre todo:</p>
<ul>
<li>1.4.3, contraste mínimo de 4,5:1;</li>
<li>1.4.4, permitir el zoom hasta el 200 %;</li>
<li>2.4.7, foco visible;</li>
<li>2.5.5, tamaño del objetivo táctil (criterio AAA aplicado como mejora ergonómica);</li>
<li>4.1.2, nombre, función y valor de los controles;</li>
<li>4.1.3, mensajes de estado.</li>
</ul>
<p>El procedimiento seguido en cada tarea fue: <b>implementar → verificar con herramientas (tsc, Vitest, ESLint, Lighthouse) → capturar la evidencia → integrar en una rama <code>feature/*</code></b>.</p>''')
D.append(h(2, '4.2', 'Materiales y métodos', 'materiales') + '''
<ul>
<li><b>Metodología Git:</b> la rama <code>main</code> es producción y <code>develop</code> integración. Hay una rama <code>feature/*</code> por tarea, con commits convencionales en español (<code>feat:</code>, <code>fix:</code>, <code>refactor:</code>, <code>ci:</code>, <code>docs:</code>). El historial está en el Anexo 8.3.</li>
<li><b>Verificación automática:</b> 16 pruebas unitarias con Vitest (servicio, filtro puro, componente y página), ESLint con reglas de accesibilidad de plantillas, <code>tsc --noEmit</code> en modo estricto y Lighthouse CI con umbral 100 en Accesibilidad.</li>
<li><b>Evidencias:</b>
  <ul>
  <li>Las capturas de terminal reproducen la salida <b>real</b> de cada comando, guardada en ficheros de log durante la ejecución.</li>
  <li>Las capturas de navegador son de Google Chrome 158 con DevTools abierto: modo dispositivo a 412×798 (equivalente a un Pixel 7), panel Elementos o Red y cajón de Consola.</li>
  </ul></li>
<li><b>Auditoría:</b> Lighthouse 13 en modo móvil sobre la <i>build</i> de producción servida en local, antes y después de las correcciones, y de nuevo sobre la URL de Vercel.</li>
<li><b>IA:</b> Gemini (modelo <code>gemini-3.5-flash</code>) con el prompt exacto del Anexo 8.1. Su código se compiló tal cual en una carpeta temporal para detectar los fallos objetivamente con el compilador, no solo por lectura.</li>
</ul></section>''')

# 4.3 Resultados — T1
R = ['<section class="page">' + h(2, '4.3', 'Resultados y análisis', 'resultados')]
R.append(h(3, '4.3.1', 'Tarea 1 · Andamiaje, arquitectura standalone y modelo de datos', 't1') + '''
<p>El proyecto se generó con la plantilla <i>blank</i> standalone. No hay ningún <code>NgModule</code>: cada componente declara sus propias dependencias en <code>imports</code>, y el arranque se hace con <code>bootstrapApplication</code>.</p>''')
R.append(fig(SHOTS / 't1-ionic-start.png', 'Terminal: <code>ionic start logitrack-express blank --type=angular-standalone</code> finalizado con «Your Ionic app is ready!».', '88%'))
R.append('''<p><b>Modelo.</b> Los tipos <i>union</i> literales impiden asignar una prioridad o un estado que no existan, y TypeScript lo detecta al compilar. Todas las propiedades son <code>readonly</code> para forzar actualizaciones inmutables. <code>StatusChange</code> tipa el contrato del evento de la Tarea 3.</p>''')
R.append(code('src/app/models/package.model.ts', src('src/app/models/package.model.ts')))
R.append('''<p><b>Servicio.</b> Combina las dos opciones del enunciado: un array inmutable (<code>Object.freeze</code>) como estado inicial y un <i>signal</i> privado como estado vivo. Hacia fuera solo expone <code>asReadonly()</code>, de modo que ningún componente puede hacer <code>packages.set()</code>. <code>updateStatus</code> crea un array nuevo con un objeto nuevo para el paquete cambiado y reutiliza el resto (cambio por referencia, que es lo que detecta Angular).</p>''')
R.append(code('src/app/services/package.service.ts', src('src/app/services/package.service.ts')))
R.append(code('src/app/services/package.mock.ts (extracto: 2 de los 8 paquetes)', src('src/app/services/package.mock.ts', 1, 25) + '\n  // … 6 paquetes más (LTK-C5P1 … LTK-H1Z5)\n]);', small=True))
R.append(fig(SHOTS / 't1-strict-tests.png', 'Terminal: <code>tsconfig.json</code> con <code>"strict": true</code> y <code>strictTemplates</code>; compilación estricta sin errores (exit 0) y 16 pruebas unitarias en verde.', '88%'))
R.append(fig(SHOTS / 't1-ionic-serve.png', 'Terminal: <code>ionic serve</code> compilando y sirviendo en http://localhost:8100.', '80%'))
R.append(fig(SHOTS / 't1-serve-browser.png', 'Navegador: la aplicación ejecutándose en local (<code>ionic serve</code>) con DevTools y la consola sin avisos ni errores.'))

# T2
R.append(h(3, '4.3.2', 'Tarea 2 · Vista declarativa y enlace de datos', 't2') + '''
<p>La plantilla organiza la cabecera corporativa con dos <code>ion-toolbar</code>: el título y el selector de prioridad en la primera, el buscador en la segunda. Debajo va una banda de resumen y la lista. Los elementos más importantes de la plantilla son:</p>
<ul>
<li><b>Enlace bidireccional</b> <code>[(ngModel)]</code> directamente sobre <i>signals</i> (<code>searchTerm</code>, <code>priorityFilter</code>). Angular 22 lo admite de forma nativa.</li>
<li><b>Control de flujo moderno:</b> <code>@for</code> con <code>track pkg.id</code> (identidad estable, así Angular reutiliza los nodos del DOM), <code>@empty</code> para el estado vacío y <code>@if</code> para la insignia de pendientes.</li>
<li><b>Estilo dinámico por estado:</b> <code>[class]="'status-' + pkg.status.toLowerCase()"</code> colorea el borde de la fila, y la tarjeta enlaza <code>[color]</code> del <code>ion-badge</code> a una tabla de traducción. El estado nunca se comunica <i>solo</i> por color, porque la insignia también lleva texto (WCAG 1.4.1).</li>
<li><b>Interpolación</b> con <code>{{ }}</code> para el contador y el término buscado.</li>
</ul>''')
R.append(code('src/app/home/home.page.html', src('src/app/home/home.page.html'), 'html'))
R.append(code('src/app/home/home.page.ts', src('src/app/home/home.page.ts')))
R.append(code('src/app/home/home.page.scss (estilos condicionales por estado)', src('src/app/home/home.page.scss'), 'scss', small=True))
R.append(fig(SHOTS / 't2-movil-estados.png', 'Emulación móvil (412×798, Pixel 7) con el inspector de elementos: la lista muestra los tres estados con borde e insignia propios (amarillo, en tránsito; verde, inspeccionado; rojo, rechazado). La consola indica «No hay problemas».'))
R.append(fig(SHOTS / 't2-filtro.png', 'Filtro de prioridad en «Crítica»: tres paquetes visibles. El contador se actualiza mediante <code>computed</code>.'))
R.append(fig(SHOTS / 't2-busqueda.png', 'Búsqueda en tiempo real: al escribir «ltk-d8» en minúsculas se encuentra LTK-D8Q4-ES, porque el término se normaliza a mayúsculas. Consola sin avisos.'))
R.append(fig(SHOTS / 't2-empty.png', 'Bloque <code>@empty</code>: estado vacío accesible cuando ningún código coincide con la búsqueda.'))

# T3
R.append(h(3, '4.3.3', 'Tarea 3 · Componente visual reutilizable', 't3') + '''
<p>El componente se generó con Ionic CLI y es un <b>componente de presentación puro</b>. No inyecta <code>PackageService</code>, no muta el paquete y no sabe qué pasará cuando se pulse un botón. Recibe el paquete con <code>input.required&lt;WarehousePackage&gt;()</code> (un input basado en signal, obligatorio y tipado) y comunica la intención con <code>@Output() statusChange</code>, cuyo tipo es <code>StatusChange</code>. Ese tipo es más estricto que el <code>{ id: string, newStatus: string }</code> del enunciado, porque <code>newStatus</code> solo admite los tres estados válidos. Al no depender del servicio, la misma tarjeta podría reutilizarse en un histórico, en un panel de supervisor o en otra aplicación.</p>''')
R.append(fig(SHOTS / 't3-ionic-g.png', 'Terminal: <code>ionic generate component components/package-card</code>.', '80%'))
R.append(code('src/app/components/package-card/package-card.component.ts', src('src/app/components/package-card/package-card.component.ts')))
R.append(code('src/app/components/package-card/package-card.component.html', src('src/app/components/package-card/package-card.component.html'), 'html'))
R.append('''<p><b>Integración en el padre.</b> Dentro del <code>@for</code> de <code>home.page.html</code>: <code>&lt;app-package-card [pkg]="pkg" (statusChange)="onStatusChange($event)"&gt;</code>. El padre traduce el evento en una llamada al servicio:</p>''')
R.append(code('src/app/home/home.page.ts (líneas 90-99) · manejadores del evento hijo y de las opciones deslizables', src('src/app/home/home.page.ts', 90, 99)))
R.append('''<p>Con <code>OnPush</code> y la arquitectura zoneless, la tarjeta solo se vuelve a renderizar cuando su <code>pkg()</code> cambia de referencia, es decir, solo la tarjeta afectada. Además, el botón cuyo estado ya está aplicado se deshabilita (<code>[disabled]</code>) para que no se emitan eventos inútiles, y <code>mark()</code> lo vuelve a comprobar por si acaso.</p>''')
R.append(fig(SHOTS / 't3-antes.png', '<b>Antes</b> de la acción: LTK-A7K2-ES está «En tránsito» y hay <b>5 pendientes</b>.'))
R.append(fig(SHOTS / 't3-despues.png', '<b>Después</b> de pulsar ✓ en LTK-A7K2-ES: la insignia pasa a «Inspeccionado», el borde se vuelve verde, el botón ✓ queda deshabilitado y el contador baja a <b>4 pendientes</b>, sin recargar la página.'))

# T4
R.append(h(3, '4.3.4', 'Tarea 4 · Auditoría y adaptación de accesibilidad (WCAG 2.1 AA)', 't4') + '''
<p>La auditoría se ejecutó con Lighthouse 13 (modo móvil, en español) sobre la <i>build</i> de producción servida en local, para que el resultado coincida con lo que recibe el usuario final.</p>''')
R.append(fig(LH / 'inicial-scores.png', 'Lighthouse <b>inicial</b>: Rendimiento 78 · <b>Accesibilidad 84</b> · Prácticas recomendadas 100 · SEO 82.', '75%'))
R.append(fig(LH / 'inicial-a11y.png', 'Detalle de accesibilidad inicial: tres auditorías fallidas (botones sin nombre accesible, zoom bloqueado y contraste insuficiente).', '80%'))
R.append(fig(LH / 'inicial-color-contrast.png', 'Elementos con contraste insuficiente: el texto secundario y la insignia «Rechazado» de la tarjeta atenuada.', '80%'))
R.append('''<table class="tbl wcag"><tr><th>#</th><th>Problema detectado</th><th>Criterio WCAG infringido</th><th>Solución implementada</th></tr>
<tr><td>1</td><td>Los 16 botones de acción rápida solo muestran un icono: un lector de pantalla los anuncia como «botón», sin decir qué hacen.</td><td><b>4.1.2</b> Nombre, función, valor (A)</td><td><code>[attr.aria-label]="'Marcar ' + código + ' como inspeccionado'"</code>, que es un nombre único por paquete. Los iconos llevan <code>aria-hidden="true"</code>, y las opciones deslizables también tienen su <code>aria-label</code>.</td></tr>
<tr><td>2</td><td>Contraste insuficiente:
  <ul>
  <li>texto secundario #7f7f7f sobre #1b1b1b (4,30:1);</li>
  <li><code>.meta</code> (4,47:1);</li>
  <li>insignia «Rechazado» (3,21:1).</li>
  </ul>
  La causa era un <code>opacity: .75</code> en la fila rechazada.</td><td><b>1.4.3</b> Contraste mínimo (AA), que exige 4,5:1</td><td>Se eliminó la opacidad, que degradaba texto e insignia. El estado rechazado se indica con el borde y la insignia. Se creó el token <code>--lt-text-secondary: #b4b9c2</code> (9,1:1 sobre #1b1b1b) para todo el texto secundario.</td></tr>
<tr><td>3</td><td>La plantilla de Ionic incluye <code>user-scalable=no</code> en el viewport, que bloquea el pellizco para ampliar.</td><td><b>1.4.4</b> Cambio de tamaño del texto (AA)</td><td>Viewport sin restricción de zoom: <code>viewport-fit=cover, width=device-width, initial-scale=1.0</code>.</td></tr>
<tr><td>4</td><td>Foco de teclado poco visible en tema oscuro (lector de códigos o teclado externo). Lighthouse no lo detecta porque es una revisión manual.</td><td><b>2.4.7</b> Foco visible (AA)</td><td>Contorno de 3 px en <code>--lt-focus-ring: #ffd54f</code> en <code>:focus-visible</code> y en <code>.ion-focused</code>.</td></tr>
<tr><td>5</td><td>Ergonomía: botones pequeños para usarlos con guantes.</td><td><b>2.5.5</b> Tamaño del objetivo (AAA, mejora)</td><td><code>min-width/min-height: 48px</code> e iconos de 30 px.</td></tr>
<tr><td>6</td><td>Los cambios del contador no se anunciaban.</td><td><b>4.1.3</b> Mensajes de estado (AA)</td><td>Banda de resumen con <code>role="status" aria-live="polite"</code>.</td></tr></table>''')
R.append(code('src/theme/variables.scss · tokens de contraste y foco visible', src('src/theme/variables.scss'), 'scss', small=True))
R.append(code('src/app/components/package-card/package-card.component.scss · objetivos táctiles', src('src/app/components/package-card/package-card.component.scss'), 'scss', small=True))
R.append(code('src/index.html · idioma, descripción y viewport sin bloqueo de zoom', src('src/index.html'), 'html', small=True))
R.append(fig(LH / 'final-scores.png', 'Lighthouse <b>final</b> tras las correcciones: Rendimiento 91 · <b>Accesibilidad 100</b> · Prácticas recomendadas 100 · SEO 100.', '75%'))
R.append(fig(LH / 'final-a11y.png', 'Accesibilidad 100/100 sin auditorías fallidas.', '70%'))
R.append('''<p><b>Análisis.</b> Dos de los tres fallos venían de la plantilla o de decisiones de estilo «inocentes»: el viewport de Ionic y una opacidad para atenuar los rechazados. La lección es que la accesibilidad no se comprueba solo al final. Por eso se convirtió en una <b>regla del pipeline</b>: Lighthouse CI exige 100 y ESLint aplica <code>templateAccessibility</code>, de modo que una regresión bloquea el PR (apartado 4.3.7). El 100 automático no garantiza la conformidad total, así que el foco y los objetivos táctiles se revisaron a mano.</p>''')

# T5
R.append(h(3, '4.3.5', 'Tarea 5 · IA: auditoría crítica y refactorización reactiva', 't5') + '''
<p><b>Prompt exacto</b> enviado a Gemini (<code>gemini-3.5-flash</code>, 28/11/2026). La respuesta textual completa, sin editar, está en el Anexo 8.1 y en <code>docs/ia/respuesta-gemini.md</code>.</p>''')
R.append(code('docs/ia/prompt.txt', src('docs/ia/prompt.txt'), 'txt'))
R.append(code('Respuesta de la IA · componente propuesto (líneas 23-73 de la respuesta)', src('docs/ia/respuesta-gemini.md', 24, 73), small=True))
R.append('''<p><b>Verificación objetiva.</b> Antes de opinar, copié el código de la IA tal cual en una carpeta temporal y lo compilé con el <code>tsconfig</code> estricto del proyecto:</p>''')
R.append(fig(SHOTS / 't5-tsc-ia.png', 'El código de la IA <b>no compila</b> en el proyecto: el módulo <code>@ionic/angular/standalone</code> no existe en Ionic 9 (TS2307) y el método <code>getPackagesByTracking</code> no existe en el servicio (TS2339).', '88%'))
R.append('''<h4>Análisis crítico</h4>
<table class="tbl"><tr><th>Aspecto que pide el enunciado</th><th>Hallazgo en el código de la IA</th><th>Gravedad</th></tr>
<tr><td><b>Fugas de memoria</b> (takeUntil / takeUntilDestroyed)</td><td>En <i>esta</i> versión no hay fuga, porque el pipe <code>async</code> cancela la suscripción al destruirse la vista. El diseño, sin embargo, es frágil:
<ul>
<li>el <code>Subject</code> nunca se completa;</li>
<li>no hay <code>takeUntilDestroyed()</code>, así que en cuanto alguien cambie <code>async</code> por <code>.subscribe()</code> (algo muy habitual para sincronizar con otro estado) la suscripción sobrevive al componente;</li>
<li>con <code>switchMap</code> hacia HTTP quedarían además peticiones vivas.</li>
</ul>
La IA no menciona el ciclo de vida en ningún momento.</td><td>Media (latente)</td></tr>
<tr><td><b>Tipado estricto</b> de la Tarea 1</td><td>
<ul>
<li>Redefine <code>WarehousePackage</code> con <code>priority: 'low'|'medium'|'high'</code>, <code>id?</code> opcional y <code>status: string</code>, lo que rompe el contrato del modelo.</li>
<li><code>onSearchChange(event: CustomEvent)</code> sin genérico deja <code>detail</code> como <code>any</code>, de modo que <code>event.detail.value</code> no se comprueba y <code>strict</code> no lo detecta porque es un <code>any</code> <i>explícito</i>. El tipo correcto es <code>SearchbarCustomEvent</code>.</li>
<li><code>packages$!</code> usa una aserción de asignación definida para engañar al compilador.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>Compatibilidad</b></td><td>
<ul>
<li>Importa de <code>@ionic/angular/standalone</code> (no existe en Ionic 9) y llama a un método inexistente: no compila (TS2307, TS2339).</li>
<li>Añade <code>standalone: true</code> (redundante desde Angular 19) y <code>CommonModule</code> (innecesario con <code>@for/@if</code>).</li>
<li>Usa <code>track pkg.trackingCode</code> en lugar del <code>id</code> único.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>Corrección funcional</b></td><td>
<ul>
<li><code>of(mockPackages)</code> es una <b>foto fija</b>: si el operario marca un paquete como inspeccionado, la lista filtrada no se entera hasta la siguiente tecla, porque es un estado obsoleto.</li>
<li>El filtro de prioridad de la Tarea 2 desaparece.</li>
<li><code>startWith('')</code> va <i>antes</i> de <code>debounceTime(300)</code>, así que la lista inicial tarda 300 ms en aparecer.</li>
<li>Elimina el <code>aria-label</code> del buscador, lo que supone una regresión de accesibilidad.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>¿Sobreingeniería?</b> (Signals y computed)</td><td><code>switchMap</code> sirve para cancelar operaciones <b>asíncronas</b>. Aquí el filtrado es local y síncrono sobre 8 a 200 elementos, por lo que no hay nada que cancelar. Se puede resolver sin RxJS con <code>computed()</code>, cuya caché por igualdad equivale a <code>distinctUntilChanged</code>.</td><td>Diseño</td></tr></table>
<h4>Código final integrado</h4>
<p>La solución combina tres piezas, cada una con una responsabilidad:</p>
<ol>
<li><b>Debounce en el origen:</b> <code>[debounce]="250"</code> del propio <code>ion-searchbar</code>. Retrasa <code>ionInput</code> igual que <code>debounceTime</code>, pero sin Subject.</li>
<li><b>Derivación con <code>computed()</code>:</b> <code>normalizedTerm</code> solo propaga si el término normalizado cambia, lo que equivale a <code>distinctUntilChanged</code>. <code>visiblePackages</code> depende de tres fuentes (servicio, búsqueda y prioridad), así que también reacciona a <code>updateStatus</code>.</li>
<li><b>Función pura</b> <code>filterPackages</code>, sin Angular y probada con 4 tests unitarios.</li>
</ol>''')
R.append(code('Diff aplicado en la rama feature/filtro-reactivo-ia (commit b32afb8)', (SCR / 'evid' / 't5.diff').read_text(encoding='utf-8').rstrip(), 'diff', small=True))
R.append(code('src/app/shared/package-filter.ts', src('src/app/shared/package-filter.ts')))
R.append('''<p><b>Por qué es superior y seguro en memoria.</b></p>
<ul>
<li><b>No hay ninguna suscripción</b> que pueda quedar abierta. Un <code>computed</code> lo gestiona el grafo de reactividad de Angular y se libera con el componente. La fuga no se «evita con disciplina», sino que <b>no puede existir</b> por construcción.</li>
<li>Es <b>correcto</b>: reacciona a los cambios de estado, no solo al teclado, y conserva el filtro de prioridad.</li>
<li>Tiene <b>tipado completo</b> con el modelo de la Tarea 1: sin <code>any</code> y sin <code>!</code>.</li>
<li>Es <b>más simple</b>: menos código y testeable sin TestBed.</li>
</ul>
<p>Si en el futuro la búsqueda fuese contra una API, la versión correcta sí usaría RxJS: <code>toObservable(term).pipe(debounceTime(300), distinctUntilChanged(), switchMap(t =&gt; http.get(...)))</code> convertido con <code>toSignal()</code>, que se desuscribe automáticamente con <code>DestroyRef</code>, o con <code>takeUntilDestroyed()</code> si hiciera falta <code>.subscribe()</code>. Es decir: <b>RxJS para el tiempo y la asincronía, Signals para el estado</b>.</p>''')

# Calidad
R.append(h(3, '4.3.6', 'Calidad del código: lint, tests y build', 'calidad'))
R.append(fig(SHOTS / 'lint-build.png', 'ESLint sin incidencias («All files pass linting») y build de producción en <code>www/</code>.', '88%'))

# Docker + LocalStack + CI/CD
R.append(h(3, '4.3.7', 'Despliegue local con Docker + AWS emulado (LocalStack) y CI/CD', 'docker') + '''
<p><b>Objetivo:</b> que la misma <i>build</i> se pueda ejecutar y verificar en cualquier máquina con un solo comando, simulando el despliegue típico de una SPA en AWS (S3 static website) sin cuenta ni coste, y que ese proceso se repita automáticamente en cada PR.</p>''' + DEPLOY_SVG + '''
<ul>
<li><b>Dockerfile multi-etapa:</b>
  <ul>
  <li><code>build</code> (node:24-alpine) compila;</li>
  <li><code>web</code> copia solo <code>www/</code> a nginx, con una imagen final de 94 MB sin Node ni <code>node_modules</code>;</li>
  <li><code>s3-deploy</code> reutiliza la misma <i>build</i> en una imagen con aws-cli.</li>
  </ul>
  Un solo <code>npm ci</code> alimenta los dos destinos.</li>
<li><b>nginx:</b>
  <ul>
  <li>fallback SPA con <code>try_files … /index.html</code>, para que <code>/home</code> no dé 404 al recargar;</li>
  <li>caché de un año para los recursos con hash y <code>no-cache</code> para <code>index.html</code>;</li>
  <li>gzip y cabeceras de seguridad.</li>
  </ul></li>
<li><b>LocalStack 4.14:</b> la etiqueta <code>latest</code> exige un token de licencia desde 2026 (comprobado: termina con «License activation failed»), por eso se fija la última versión <i>community</i>. Esto hace además el entorno reproducible.</li>
<li><b>Orden de arranque:</b> <code>s3-deploy</code> espera a <code>localstack</code> con <code>depends_on: condition: service_healthy</code>. Las credenciales son ficticias (<code>test/test</code>), solo válidas para el emulador.</li>
</ul>''')
R.append(code('Dockerfile', src('Dockerfile'), 'docker', small=True))
R.append(code('docker-compose.yml', src('docker-compose.yml'), 'yaml', small=True))
R.append(code('scripts/deploy-s3.sh', src('scripts/deploy-s3.sh'), 'sh', small=True))
R.append(fig(SHOTS / 'docker-compose.png', '<code>docker compose up --build -d</code>: imágenes construidas, LocalStack <i>healthy</i>, despliegue en S3 con 19 objetos y salida 0; <code>web</code> y <code>localstack</code> en estado <i>healthy</i>.', '90%'))
R.append(fig(SHOTS / 'docker-smoke.png', 'Smoke tests: nginx responde 200, el sitio S3 devuelve el título de la app y <code>awslocal s3 ls</code> lista los ficheros del bucket.', '90%'))
R.append(fig(SHOTS / 'docker-nginx.png', 'La app servida por el contenedor nginx en http://localhost:8080/home (panel Red: documento y bundles con 200).'))
R.append(fig(SHOTS / 'docker-s3.png', 'La misma app servida desde el bucket S3 emulado por LocalStack (endpoint <i>s3-website</i>).'))
R.append('''<p><b>Pipeline CI/CD (GitHub Actions).</b> Se ejecuta en cada <i>push</i> o PR a <code>main</code> y <code>develop</code>, con tres trabajos:</p>
<ol>
<li><b>calidad:</b> lint, tests y build, y publica <code>www</code> como artefacto.</li>
<li><b>accesibilidad:</b> Lighthouse CI sobre ese artefacto; <b>falla si Accesibilidad &lt; 100</b>.</li>
<li><b>docker-aws:</b> levanta el compose, espera al despliegue en S3, comprueba el código de salida y hace los smoke tests.</li>
</ol>
<p><code>concurrency</code> cancela las ejecuciones obsoletas de la misma rama. El despliegue a producción lo hace Vercel (apartado 4.3.8).</p>''')
R.append(code('.github/workflows/ci-cd.yml', src('.github/workflows/ci-cd.yml'), 'yaml', small=True))
R.append(code('lighthouserc.json', src('lighthouserc.json'), 'yaml', small=True))
R.append(fig(SHOTS / 'lhci.png', 'Lighthouse CI ejecutado en local con la misma configuración que el pipeline: todas las aserciones se cumplen.', '88%'))
R.append('''<p class="note"><b>Estado del pipeline en GitHub.</b> El workflow está versionado en el repositorio local y sus tres trabajos se han reproducido en local con los mismos comandos y resultados (figuras anteriores). Su primera ejecución en GitHub Actions se producirá al publicar el repositorio <code>clax-dev/DI-logitrack-express</code> y abrir los PR de <code>feature/*</code> hacia <code>develop</code>.</p>''')

# Vercel
R.append(h(3, '4.3.8', 'Despliegue en producción (Vercel)', 'vercel') + '''
<p>Vercel sirve la carpeta <code>www</code> desde su CDN. <code>vercel.json</code> fija el build (<code>npm ci</code> + <code>ng build</code>), la carpeta de salida, una reescritura SPA (toda ruta sin extensión devuelve <code>index.html</code>) y las mismas cabeceras de seguridad que nginx. Así producción y Docker se comportan igual.</p>''')
R.append(code('vercel.json', src('vercel.json'), 'yaml', small=True))
R.append(fig(SHOTS / 'vercel-deploy.png', 'Despliegue en producción con Vercel CLI (equipo guillermo-dam), con el alias <b>https://di-logitrack-express.vercel.app</b>.', '88%'))
R.append(fig(SHOTS / 'vercel-prod.png', 'Producción en https://di-logitrack-express.vercel.app/home. Se sirven los mismos bundles con hash (<code>main-44JGEN6Q.js</code>) que en Docker y S3, lo que demuestra que la build es reproducible. Consola sin problemas.'))
R.append(fig(LH / 'vercel-scores.png', 'Lighthouse sobre producción: Rendimiento 93 · <b>Accesibilidad 100</b> · Prácticas recomendadas 100 · SEO 100.', '75%'))
R.append('</section>')

# 5 CONCLUSIONES
C = '<section class="page">' + h(1, 5, 'CONCLUSIONES', 'conclusiones') + '''
<ul>
<li><b>Arquitectura (RA1):</b> modelo, ViewModel y vista están separados y conectados por contratos tipados (<code>WarehousePackage</code>, <code>StatusChange</code>). La prueba de diseño es preguntarse: <i>si los datos pasaran a venir de una API, ¿cuántas clases cambiarían?</i> Solo una, <code>PackageService</code>.</li>
<li><b>Vista declarativa (RA2):</b> se usan <code>@for/@if/@empty</code>, binding bidireccional sobre signals y estilos dinámicos por estado. La consola queda sin avisos y el build sin <i>warnings</i>.</li>
<li><b>Componente (RA3):</b> la tarjeta es reutilizable y no depende de ningún servicio. Recibe datos con <code>input.required</code> y emite intenciones tipadas que el padre traduce a cambios de estado.</li>
<li><b>Accesibilidad (RA4):</b> se corrigieron tres incumplimientos detectados por Lighthouse y tres mejoras manuales, y la puntuación pasó de 84 a 100. La lección principal es que <b>la accesibilidad se rompe con detalles pequeños</b> (una opacidad, una meta de la plantilla), así que debe vigilarse de forma automática en el pipeline.</li>
<li><b>Uso crítico de IA:</b> el código de la IA era convincente al leerlo, pero no compilaba, rompía el modelo, usaba un estado obsoleto y dejaba latente una fuga. Compilarlo antes de opinar convirtió una sospecha en una evidencia. La refactorización con <code>computed()</code> elimina toda la categoría de errores de suscripción.</li>
<li><b>Entrega:</b> la misma build se verifica en Docker, en un S3 emulado, en el pipeline y en producción, con idénticos bundles y 100 en accesibilidad en todos los entornos.</li>
</ul></section>'''

F = '<section class="page">' + h(1, 6, 'LÍNEAS DE INVESTIGACIÓN FUTURAS', 'futuras') + '''
<ul>
<li><b>Backend real:</b> sustituir el mock por una API REST en Spring Boot y PostgreSQL. Gracias a la arquitectura, solo cambia <code>PackageService</code>, que pasaría a usar <code>httpResource()</code> o <code>toSignal</code> sobre <code>HttpClient</code>.</li>
<li><b>Lectura de códigos:</b> integrar el escáner de códigos de barras con Capacitor (ML Kit) para rellenar el buscador sin teclear.</li>
<li><b>Modo sin conexión:</b> cola local de cambios de estado (IndexedDB) y sincronización al recuperar la red, algo importante en naves con mala cobertura.</li>
<li><b>Pruebas de accesibilidad end-to-end:</b> Playwright con axe-core y pruebas con lectores de pantalla reales (TalkBack y VoiceOver).</li>
<li><b>Infraestructura como código:</b> describir el bucket S3 con Terraform u OpenTofu y aplicarlo primero contra LocalStack y después contra AWS real.</li>
</ul></section>'''

B = '<section class="page">' + h(1, 7, 'BIBLIOGRAFÍA', 'bibliografia') + '''
<ul class="biblio">
<li>Angular. (2026). <i>Signals</i> y <i>Built-in control flow</i>. https://angular.dev/guide/signals · https://angular.dev/guide/templates/control-flow</li>
<li>Angular. (2026). <i>Zoneless</i> y <i>RxJS interop (toSignal, takeUntilDestroyed)</i>. https://angular.dev/guide/zoneless · https://angular.dev/ecosystem/rxjs-interop</li>
<li>Ionic. (2026). <i>Ionic Framework Docs: ion-searchbar, ion-item-sliding, ion-select</i>. https://ionicframework.com/docs/api</li>
<li>W3C. (2018). <i>Web Content Accessibility Guidelines (WCAG) 2.1</i>. https://www.w3.org/TR/WCAG21/</li>
<li>W3C WAI. <i>Understanding WCAG 2.1</i>: 1.4.3, 1.4.4, 2.4.7, 2.5.5, 4.1.2, 4.1.3. https://www.w3.org/WAI/WCAG21/Understanding/</li>
<li>Google. (2026). <i>Lighthouse accessibility audits</i> y <i>Lighthouse CI</i>. https://developer.chrome.com/docs/lighthouse · https://github.com/GoogleChrome/lighthouse-ci</li>
<li>RxJS. <i>Operators: debounceTime, distinctUntilChanged, switchMap</i>. https://rxjs.dev/api</li>
<li>Docker. <i>Multi-stage builds</i> y <i>Compose file reference</i>. https://docs.docker.com/</li>
<li>LocalStack. <i>S3 static website hosting</i>. https://docs.localstack.cloud/</li>
<li>GitHub. <i>GitHub Actions documentation</i>. https://docs.github.com/actions</li>
<li>Vercel. <i>Project configuration (vercel.json)</i>. https://vercel.com/docs/project-configuration</li>
<li>Fowler, M. <i>Presentation Model</i>. https://martinfowler.com/eaaDev/PresentationModel.html</li>
</ul></section>'''

A = ['<section class="page">' + h(1, 8, 'ANEXOS', 'anexos')]
A.append(h(2, '8.1', 'Respuesta textual completa de la IA (Gemini)', 'anexo-ia'))
A.append(code('docs/ia/respuesta-gemini.md (sin editar)', src('docs/ia/respuesta-gemini.md'), 'txt', small=True))
A.append(h(2, '8.2', 'Código de apoyo', 'anexo-codigo'))
A.append(code('src/app/shared/package-ui.ts', src('src/app/shared/package-ui.ts'), small=True))
A.append(code('src/app/shared/package-filter.spec.ts', src('src/app/shared/package-filter.spec.ts'), small=True))
A.append(code('src/app/components/package-card/package-card.component.spec.ts', src('src/app/components/package-card/package-card.component.spec.ts'), small=True))
A.append(code('nginx.conf', src('nginx.conf'), 'conf', small=True))
A.append(h(2, '8.3', 'Historial Git', 'anexo-git'))
A.append(fig(SHOTS / 'git-log.png', 'Ramas <code>feature/*</code> por tarea sobre <code>develop</code>, con commits convencionales en español.', '88%'))
A.append(h(2, '8.4', 'Repositorio y URLs', 'anexo-urls') + '''
<table class="tbl"><tr><th>Recurso</th><th>Ubicación</th></tr>
<tr><td>Producción (Vercel)</td><td>https://di-logitrack-express.vercel.app</td></tr>
<tr><td>Docker (local)</td><td><code>docker compose up --build</code> → http://localhost:8080</td></tr>
<tr><td>S3 emulado (LocalStack)</td><td>http://logitrack-express.s3-website.localhost.localstack.cloud:4566/</td></tr>
<tr><td>Repositorio</td><td>github.com/clax-dev/DI-logitrack-express</td></tr>
<tr><td>Pipeline</td><td><code>.github/workflows/ci-cd.yml</code></td></tr></table>''')
A.append('</section>')

O = '<section class="page">' + h(1, 9, 'OTROS PUNTOS', 'otros') + '''
<p><b>Aportaciones personales.</b> Además de lo que pide el enunciado:</p>
<ul>
<li>un filtro puro testeable;</li>
<li>pruebas unitarias en todas las capas;</li>
<li>un contador de pendientes reactivo y anunciado a lectores de pantalla;</li>
<li>acciones deslizables accesibles;</li>
<li>un tema oscuro pensado para la nave;</li>
<li>la cadena completa de despliegue: Docker, S3 emulado, CI/CD con umbral de accesibilidad y Vercel.</li>
</ul>
<p><b>Retos profesionales.</b> El reto principal fue trabajar con versiones más nuevas que las de la documentación del curso (Ionic 9 y Angular 22 frente a Ionic 8 y Angular 20). Obligó a contrastar cada fragmento con la documentación oficial, y es justo lo que la IA no hizo. También fue un reto diagnosticar por qué LocalStack <code>latest</code> dejó de arrancar sin licencia.</p>
<p><b>Retos personales.</b> Pasar de «la app funciona» a «puedo demostrar que funciona». Para ello cada afirmación de esta memoria tiene detrás un comando, un log o una auditoría reproducible.</p>
</section>'''

BODY = ''.join(P) + ''.join(D) + ''.join(R) + C + F + B + ''.join(A) + O
BODY = BODY.replace('@@TOC@@', toc_html())
BODY = re.sub(r'(<table class="tbl[^"]*">)(<tr><th>.*?</tr>)', r'\1<thead>\2</thead>', BODY)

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

out = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>DI_P1_PratAstilleroGuillermo · LogiTrack Express</title><style>{CSS}</style></head><body>{BODY}</body></html>'
(HERE / 'memoria.html').write_text(out, encoding='utf-8')
(HERE / 'toc.json').write_text(json.dumps([a for *_, a in TOC]), encoding='utf-8')
print('html ok', len(out) // 1024, 'KB ·', FIG[0], 'figuras ·', len(TOC), 'entradas de índice')
