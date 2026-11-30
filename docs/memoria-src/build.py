# Genera la memoria técnica (plantilla Nebrija) en out/memoria.html.
# uso: python -I build.py [out/paginas.json]   (2.ª pasada: mapa id→página para el índice)
import json, re

import teoria
from arbol import ARBOL_CSS
from lib import CSS, EVID, FIG, LH, NEB, OUT, PRJ, SHOTS, TOC, code, fig, h, src, toc_html, uri

PRJ_SUPA = PRJ.parent.parent / 'supabase'   # repo DI-supabase (C:\DAM\Segundo\DI\supabase)
PENDIENTES = []


def fig2(path, caption, width='100%'):
    """Figura que puede no existir todavía (evidencias que se generan después)."""
    if path.exists():
        return fig(path, caption, width)
    PENDIENTES.append(path.name)
    return f'<p class="note"><b>[FALTA CAPTURA {path.name}]</b> {caption}</p>'


# ---------- diagramas ----------
ARQ_SVG = '''<svg viewBox="0 0 640 330" class="diag" xmlns="http://www.w3.org/2000/svg" font-family="Calibri, Arial" font-size="12">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>
<rect x="10" y="10" width="190" height="96" rx="8" fill="#e8f0fb" stroke="#2f5d9c"/><text x="105" y="30" text-anchor="middle" font-weight="bold">ESTADO (store)</text>
<text x="105" y="50" text-anchor="middle">PackageService</text><text x="105" y="66" text-anchor="middle" font-size="10.5">signals: packages · loading · error</text><text x="105" y="82" text-anchor="middle" font-size="10.5">computed pendingCount</text><text x="105" y="98" text-anchor="middle" font-size="10.5">updateStatus() optimista</text>
<rect x="225" y="10" width="190" height="96" rx="8" fill="#eaf6ec" stroke="#2e7d32"/><text x="320" y="30" text-anchor="middle" font-weight="bold">VIEWMODEL</text>
<text x="320" y="50" text-anchor="middle">HomePage (contenedor)</text><text x="320" y="66" text-anchor="middle" font-size="10.5">signals: searchTerm, priorityFilter</text><text x="320" y="82" text-anchor="middle" font-size="10.5">computed visiblePackages</text><text x="320" y="98" text-anchor="middle" font-size="10.5">onStatusChange() · retry()</text>
<rect x="440" y="10" width="190" height="96" rx="8" fill="#fff4e0" stroke="#c77700"/><text x="535" y="30" text-anchor="middle" font-weight="bold">VISTA (presentación)</text>
<text x="535" y="50" text-anchor="middle">PackageCardComponent</text><text x="535" y="66" text-anchor="middle" font-size="10.5">input.required&lt;pkg&gt;</text><text x="535" y="82" text-anchor="middle" font-size="10.5">@Output statusChange</text><text x="535" y="98" text-anchor="middle" font-size="10.5">OnPush · sin servicios</text>
<line x1="200" y1="40" x2="223" y2="40" stroke="#333" marker-end="url(#ar)"/>
<line x1="415" y1="40" x2="438" y2="40" stroke="#333" marker-end="url(#ar)"/><text x="427" y="34" text-anchor="middle" font-size="9.5">[pkg]</text>
<line x1="438" y1="88" x2="417" y2="88" stroke="#c77700" marker-end="url(#ar)"/>
<line x1="223" y1="88" x2="202" y2="88" stroke="#2e7d32" marker-end="url(#ar)"/>
<rect x="10" y="140" width="400" height="80" rx="8" fill="#f3ecfa" stroke="#6a3fa0"/><text x="210" y="158" text-anchor="middle" font-weight="bold">ACCESO A DATOS · PackageRepository (contrato)</text>
<rect x="22" y="168" width="120" height="44" rx="5" fill="#fff" stroke="#6a3fa0"/><text x="82" y="186" text-anchor="middle" font-size="10.5" font-weight="bold">Resilient…</text><text x="82" y="201" text-anchor="middle" font-size="9.5">timeout · plan B</text>
<rect x="150" y="168" width="120" height="44" rx="5" fill="#fff" stroke="#6a3fa0"/><text x="210" y="186" text-anchor="middle" font-size="10.5" font-weight="bold">Supabase…</text><text x="210" y="201" text-anchor="middle" font-size="9.5">supabase-js · mapeo</text>
<rect x="278" y="168" width="124" height="44" rx="5" fill="#fff" stroke="#6a3fa0"/><text x="340" y="186" text-anchor="middle" font-size="10.5" font-weight="bold">InMemory…</text><text x="340" y="201" text-anchor="middle" font-size="9.5">tests · modo demo</text>
<line x1="105" y1="106" x2="105" y2="138" stroke="#333" marker-end="url(#ar)"/><text x="112" y="126" font-size="9.5">inject(PackageRepository)</text>
<rect x="440" y="140" width="190" height="80" rx="8" fill="#1c1c1c" stroke="#1c1c1c"/><text x="535" y="162" text-anchor="middle" font-weight="bold" fill="#3ecf8e">SUPABASE</text>
<text x="535" y="180" text-anchor="middle" font-size="10.5" fill="#fff">PostgREST (API REST)</text><text x="535" y="196" text-anchor="middle" font-size="10.5" fill="#fff">PostgreSQL 17 · RLS</text><text x="535" y="212" text-anchor="middle" font-size="10.5" fill="#fff">warehouse_packages</text>
<line x1="270" y1="176" x2="438" y2="176" stroke="#333" marker-end="url(#ar)"/><text x="355" y="134" text-anchor="middle" font-size="9.5"> </text>
<text x="380" y="232" text-anchor="middle" font-size="9.5">HTTPS · JSON · clave publishable</text>
<rect x="10" y="244" width="620" height="80" rx="8" fill="#f6f6f6" stroke="#999" stroke-dasharray="4 3"/>
<text x="20" y="262" font-weight="bold">Flujo unidireccional del dato</text>
<text x="20" y="280" font-size="11">1. PackageService pide findAll() al contrato → Supabase devuelve filas → toPackage() → _packages.set()</text>
<text x="20" y="297" font-size="11">2. visiblePackages = filterPackages(packages, término, prioridad) → @for pinta una tarjeta por paquete</text>
<text x="20" y="314" font-size="11">3. ✓/✕ → la tarjeta EMITE {id,newStatus} → HomePage → updateStatus (UI al instante, PATCH a Supabase, rollback si falla)</text>
</svg>'''

DEPLOY_SVG = '''<svg viewBox="0 0 640 270" class="diag" xmlns="http://www.w3.org/2000/svg" font-family="Calibri, Arial" font-size="12">
<defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>
<rect x="10" y="10" width="120" height="50" rx="8" fill="#eee" stroke="#555"/><text x="70" y="32" text-anchor="middle" font-weight="bold">git push / PR</text><text x="70" y="48" text-anchor="middle" font-size="10.5">feature/* → main</text>
<rect x="170" y="10" width="140" height="50" rx="8" fill="#e8f0fb" stroke="#2f5d9c"/><text x="240" y="30" text-anchor="middle" font-weight="bold">job calidad</text><text x="240" y="47" text-anchor="middle" font-size="10.5">lint · test · build → artefacto www</text>
<rect x="350" y="10" width="130" height="50" rx="8" fill="#eaf6ec" stroke="#2e7d32"/><text x="415" y="30" text-anchor="middle" font-weight="bold">job accesibilidad</text><text x="415" y="47" text-anchor="middle" font-size="10.5">Lighthouse CI a11y = 100</text>
<rect x="350" y="75" width="130" height="50" rx="8" fill="#fff4e0" stroke="#c77700"/><text x="415" y="95" text-anchor="middle" font-weight="bold">job docker-aws</text><text x="415" y="112" text-anchor="middle" font-size="10.5">compose + smoke test</text>
<rect x="510" y="10" width="120" height="50" rx="8" fill="#111" stroke="#111"/><text x="570" y="32" text-anchor="middle" font-weight="bold" fill="#fff">Vercel</text><text x="570" y="48" text-anchor="middle" font-size="10.5" fill="#fff">preview · producción</text>
<line x1="130" y1="35" x2="168" y2="35" stroke="#333" marker-end="url(#ar2)"/><line x1="310" y1="35" x2="348" y2="35" stroke="#333" marker-end="url(#ar2)"/>
<path d="M310 45 Q330 100 348 100" fill="none" stroke="#333" marker-end="url(#ar2)"/><line x1="480" y1="35" x2="508" y2="35" stroke="#333" marker-end="url(#ar2)"/>
<rect x="10" y="150" width="620" height="110" rx="8" fill="#f6f6f6" stroke="#999" stroke-dasharray="4 3"/><text x="20" y="168" font-weight="bold">docker compose (red logitrack-express_default)</text>
<rect x="30" y="180" width="150" height="65" rx="6" fill="#fff" stroke="#2f5d9c"/><text x="105" y="200" text-anchor="middle" font-weight="bold">web</text><text x="105" y="216" text-anchor="middle" font-size="10.5">nginx:1.29-alpine</text><text x="105" y="232" text-anchor="middle" font-size="10.5">localhost:8080 · healthcheck</text>
<rect x="240" y="180" width="150" height="65" rx="6" fill="#fff" stroke="#c77700"/><text x="315" y="200" text-anchor="middle" font-weight="bold">s3-deploy</text><text x="315" y="216" text-anchor="middle" font-size="10.5">aws-cli 2.27 (one-shot)</text><text x="315" y="232" text-anchor="middle" font-size="10.5">mb · website · sync</text>
<rect x="450" y="180" width="160" height="65" rx="6" fill="#fff" stroke="#2e7d32"/><text x="530" y="200" text-anchor="middle" font-weight="bold">localstack 4.14</text><text x="530" y="216" text-anchor="middle" font-size="10.5">S3 emulado · :4566</text><text x="530" y="232" text-anchor="middle" font-size="10.5">bucket logitrack-express</text>
<line x1="390" y1="212" x2="448" y2="212" stroke="#333" marker-end="url(#ar2)"/><text x="419" y="206" text-anchor="middle" font-size="10">API S3</text>
</svg>'''

SEQ_SVG = '''<svg viewBox="0 0 640 250" class="diag" xmlns="http://www.w3.org/2000/svg" font-family="Calibri, Arial" font-size="11">
<defs><marker id="ar3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>
<g font-weight="bold" text-anchor="middle"><text x="60" y="16">Operario</text><text x="200" y="16">HomePage</text><text x="340" y="16">PackageService</text><text x="480" y="16">Repository</text><text x="595" y="16">Supabase</text></g>
<g stroke="#bbb" stroke-dasharray="3 3"><line x1="60" y1="22" x2="60" y2="245"/><line x1="200" y1="22" x2="200" y2="245"/><line x1="340" y1="22" x2="340" y2="245"/><line x1="480" y1="22" x2="480" y2="245"/><line x1="595" y1="22" x2="595" y2="245"/></g>
<line x1="60" y1="40" x2="198" y2="40" stroke="#333" marker-end="url(#ar3)"/><text x="130" y="35" text-anchor="middle">pulsa ✓ (statusChange)</text>
<line x1="200" y1="60" x2="338" y2="60" stroke="#333" marker-end="url(#ar3)"/><text x="270" y="55" text-anchor="middle">updateStatus(id, INSPECTED)</text>
<rect x="300" y="68" width="80" height="20" fill="#eaf6ec" stroke="#2e7d32"/><text x="340" y="82" text-anchor="middle">signal.update</text>
<line x1="338" y1="98" x2="62" y2="98" stroke="#2e7d32" stroke-dasharray="5 3" marker-end="url(#ar3)"/><text x="200" y="93" text-anchor="middle" fill="#2e7d32">① la tarjeta ya se ve «Inspeccionado» (0 ms de espera)</text>
<line x1="340" y1="120" x2="478" y2="120" stroke="#333" marker-end="url(#ar3)"/><text x="410" y="115" text-anchor="middle">updateStatus()</text>
<line x1="480" y1="140" x2="593" y2="140" stroke="#333" marker-end="url(#ar3)"/><text x="537" y="135" text-anchor="middle">PATCH status</text>
<line x1="595" y1="165" x2="482" y2="165" stroke="#333" stroke-dasharray="5 3" marker-end="url(#ar3)"/><text x="537" y="160" text-anchor="middle">200 [{id}]</text>
<line x1="480" y1="185" x2="342" y2="185" stroke="#333" stroke-dasharray="5 3" marker-end="url(#ar3)"/><text x="410" y="180" text-anchor="middle">ok → return true</text>
<rect x="10" y="200" width="620" height="44" rx="6" fill="#fff0f0" stroke="#c0392b"/>
<text x="20" y="217" fill="#a93226" font-weight="bold">Si falla (error, RLS o timeout de 8 s):</text>
<text x="20" y="234" fill="#a93226">② rollback SOLO de ese paquete → error() → la vista muestra el mensaje con role="alert" y el estado vuelve a «En tránsito».</text>
</svg>'''

# ---------- contenido ----------
P = []
add = P.append

add(f'''<section class="cover">
<img class="wm" src="{uri(NEB / 'p1_1.png')}">
<div class="cover-label">PORTADA</div>
<div class="cover-title">LOGITRACK EXPRESS</div>
<div class="cover-sub">Construcción de Interfaces Híbridas Reactivas y Accesibles con Ionic &amp; Angular</div>
<div class="cover-sub2">Desarrollo de Interfaces (0488) · Actividad 2 · DI_P1 · Memoria técnica</div>
<div class="abstract"><b>ABSTRACT</b>
<p>Este proyecto desarrolla la interfaz móvil/tablet con la que los operarios de almacén de LogiTrack Express reciben, inspeccionan y clasifican paquetes en la cinta transportadora. Está construida con Ionic 9 y Angular 22: componentes <i>standalone</i>, sin zone.js, con estado reactivo basado en <i>Signals</i> y TypeScript estricto, en una arquitectura MVVM con una capa de acceso a datos (patrón Repository).</p>
<p>Los paquetes se guardan en <b>Supabase</b> (PostgreSQL con API REST). La seguridad se resuelve en la propia base de datos, con RLS y permisos por columna. La app incluye actualización optimista con <i>rollback</i>, <i>timeout</i> y un modo de demostración que se activa si la base de datos no responde.</p>
<p>La auditoría con Lighthouse llevó la accesibilidad WCAG 2.1 AA de 84 a 100/100. Además, se auditó de forma crítica un filtro RxJS generado por IA y se sustituyó por una versión sin suscripciones. La aplicación se distribuye con Docker (nginx), se publica en un S3 emulado con LocalStack, se valida con GitHub Actions y se despliega en Vercel.</p></div>
<div class="cover-data">
<p>Nombre del alumno o de la alumna: Guillermo Prat Astillero</p>
<p>Curso académico: DAM G1 · 2026/2027</p>
<p>Tutora/Tutor del proyecto: Francisco Aliseda Pérez</p>
</div></section>''')

add('<section class="page"><h1 class="noindex">ÍNDICE PAGINADO</h1>@@TOC@@</section>')

# 1 JUSTIFICACIÓN
add('<section class="page">' + h(1, 1, 'JUSTIFICACIÓN DEL PROYECTO', 'justificacion') + '''
<p>En un almacén, el operario trabaja de pie, con guantes y con poca luz, y con la atención puesta en la cinta, no en la pantalla. Una interfaz lenta, difícil de leer o que pierde los cambios provoca errores de clasificación: envíos devueltos y paquetes críticos retrasados. El enunciado exige tres cosas a la vez: <b>respuesta inmediata</b>, <b>arquitectura desacoplada</b> y <b>accesibilidad WCAG 2.1 AA</b>. Este proyecto añade una cuarta que el entorno real necesita: <b>datos persistentes y compartidos</b> entre todas las tablets.</p>
<p>Cada exigencia tiene detrás decisiones que se pueden comprobar:</p>
<ul>
<li><b>Respuesta inmediata:</b> el estado vive en <i>Signals</i> sin zone.js, así que solo se repinta la tarjeta que cambia. Los cambios de estado son <b>optimistas</b>: la pantalla responde al instante y la base de datos se actualiza en segundo plano.</li>
<li><b>Mantenibilidad:</b> la tarjeta no conoce el servicio y el servicio no conoce Supabase. Pasar del array del enunciado a una base de datos real solo exigió añadir ficheros en la capa de datos y cambiar una línea del arranque.</li>
<li><b>Fiabilidad:</b> si la base de datos no responde, la app entra en modo de demostración con un aviso visible. Un <i>workflow</i> programado evita que el proyecto de Supabase se pause por inactividad.</li>
<li><b>Ergonomía industrial:</b> tema oscuro para baja luminosidad, contraste de 9,1:1, objetivos táctiles de 48 px y foco visible.</li>
<li><b>Entrega profesional:</b> la misma <i>build</i> se verifica en Docker, en un S3 emulado y en un pipeline que rechaza cualquier cambio que baje la accesibilidad de 100. Cada <i>merge</i> se publica en Vercel.</li>
</ul>
<p>Desde el punto de vista formativo, el proyecto cubre los cuatro resultados de aprendizaje que evalúa la rúbrica (RA1 a RA4) y la competencia transversal de <b>auditar código generado por IA</b>. La memoria está escrita en «modo árbol»: cada concepto se desarrolla desde el problema que resuelve hasta su aplicación concreta, para que cada decisión se pueda defender.</p>
</section>''')

# 2 INTRODUCCIÓN
add('<section class="page">' + h(1, 2, 'INTRODUCCIÓN', 'introduccion') + '''
<p><b>LogiTrack Express</b> es una empresa de logística internacional que necesita una aplicación híbrida para su zona de recepción: una sola base de código web que funciona en móvil, tablet y navegador. Cada paquete que entra por la cinta tiene:</p>
<ul>
<li>un código de seguimiento con formato <code>LTK-XXXX-ES</code>;</li>
<li>un centro de destino;</li>
<li>un peso;</li>
<li>una prioridad: crítica, estándar o baja;</li>
<li>un estado: en tránsito, inspeccionado o rechazado.</li>
</ul>
<p>La aplicación permite al operario:</p>
<ol><li>ver los paquetes en cinta, con su estado codificado por color y texto;</li>
<li>filtrar por prioridad y buscar por código en tiempo real;</li>
<li>marcar cada paquete como inspeccionado o rechazado con un toque o deslizando la fila. El cambio <b>se guarda en la base de datos</b> y lo ven todas las tablets;</li>
<li>saber en todo momento cuántos paquetes quedan pendientes.</li></ol>
<h3 class="plain">Stack y entorno reales</h3>
<table class="tbl"><tr><th>Pieza</th><th>Versión</th><th>Papel en el sistema</th></tr>
<tr><td>Ionic Framework</td><td>9.0 (@ionic/angular)</td><td>Componentes visuales móviles (ion-list, ion-item-sliding, ion-searchbar…)</td></tr>
<tr><td>Angular</td><td>22.3 · standalone · zoneless</td><td>Framework de componentes, Signals, control de flujo @for/@if</td></tr>
<tr><td>TypeScript</td><td>6.0 · <code>strict: true</code> + <code>strictTemplates</code></td><td>Tipado estricto en código y plantillas</td></tr>
<tr><td>Supabase</td><td>PostgreSQL 17 · supabase-js 2.119 · CLI 2.121</td><td>Base de datos, API REST automática (PostgREST), RLS y migraciones</td></tr>
<tr><td>Node.js / npm / Ionic CLI</td><td>24.19 LTS / 11.17 / 7.2.1</td><td>Herramientas de desarrollo y build</td></tr>
<tr><td>Vitest · ESLint (angular-eslint 22.6)</td><td>5.1 · 10.10</td><td>21 pruebas unitarias y reglas de calidad y accesibilidad</td></tr>
<tr><td>Chrome DevTools · Lighthouse</td><td>Chrome 158 · Lighthouse 13 · LHCI 0.15</td><td>Inspección, emulación móvil y auditoría</td></tr>
<tr><td>Docker · LocalStack</td><td>Docker 29.8 · LocalStack 4.14</td><td>Contenedor nginx y emulador de AWS S3</td></tr>
<tr><td>GitHub Actions · Vercel</td><td>— · CLI 68 (integración Git)</td><td>CI/CD, keep-alive de Supabase y producción</td></tr></table>
<p class="note"><b>Nota sobre versiones.</b> El enunciado pide Ionic v8 o superior. <code>ionic start</code> instaló en noviembre de 2026 Ionic 9 y Angular 22. La diferencia práctica es que en Ionic 9 los componentes se importan desde <code>@ionic/angular</code>, porque <code>@ionic/angular/standalone</code> ya no existe. Este detalle fue decisivo en la Tarea 5.</p>
<p class="note"><b>Nota sobre la fuente de datos.</b> La Tarea 1 pide un servicio con datos simulados. Ese array inmutable se conserva (<code>InMemoryPackageRepository</code>) y lo usan los tests y el modo de demostración. Sobre él se añadió una implementación real con Supabase, detrás del mismo contrato (apartados 4.1.8 y 4.3.6).</p>
</section>''')

# 3 OBJETIVOS
add('<section class="page">' + h(1, 3, 'OBJETIVOS', 'objetivos') + h(2, 'A.', 'OBJETIVO GENERAL', 'obj-general') + '''
<p>Diseñar, construir, auditar y desplegar una interfaz híbrida, reactiva y accesible (WCAG 2.1 AA) para la recepción de paquetes de LogiTrack Express, con:</p>
<ul>
<li>una arquitectura por componentes desacoplada;</li>
<li>estado reactivo con Signals;</li>
<li>persistencia real en Supabase.</li>
</ul>
<p>La aplicación se entrega verificada en contenedores, en una nube emulada y en producción.</p>''' + h(2, 'B.', 'OBJETIVOS ESPECÍFICOS', 'obj-especificos') + '''
<table class="tbl"><tr><th>#</th><th>Objetivo específico</th><th>Tarea</th><th>RA / CE</th></tr>
<tr><td>1</td><td>Generar el proyecto standalone, modelar <code>WarehousePackage</code> con tipado estricto e implementar un servicio de estado reactivo e inmutable.</td><td>T1</td><td>RA1 · CE 1.c, 1.d</td></tr>
<tr><td>2</td><td>Construir la vista declarativa con ion-header, ion-toolbar, ion-searchbar e ion-item-sliding, el control de flujo <code>@for/@if/@empty</code> y estilos dinámicos por estado.</td><td>T2</td><td>RA2 · CE 2.b, 2.c</td></tr>
<tr><td>3</td><td>Encapsular la tarjeta en un componente reutilizable con <code>input()</code> y <code>@Output()</code>.</td><td>T3</td><td>RA3 · CE 3.b, 3.c</td></tr>
<tr><td>4</td><td>Auditar con Lighthouse, corregir los incumplimientos WCAG y alcanzar 100/100.</td><td>T4</td><td>RA4 · CE 4.a, 4.b, 4.c</td></tr>
<tr><td>5</td><td>Auditar críticamente un filtro RxJS generado por IA y reescribirlo con Signals.</td><td>T5</td><td>Transversal</td></tr>
<tr><td>6</td><td>Persistir los paquetes en Supabase con el patrón Repository, seguridad RLS por fila y columna, y tolerancia a fallos.</td><td>Ampliación</td><td>RA1 · CE 1.c, 1.d</td></tr>
<tr><td>7</td><td>Empaquetar en Docker, publicar en S3 emulado, automatizar CI/CD y desplegar en Vercel.</td><td>Entrega</td><td>Entrega profesional</td></tr></table>
</section>''')

# 4 DESARROLLO · 4.1 teoría
D = ['<section class="page">' + h(1, 4, 'DESARROLLO', 'desarrollo') + teoria.html() + '</section>']

D.append('<section class="page">' + h(2, '4.2', 'Materiales y métodos', 'materiales') + '''
<ul>
<li><b>Metodología Git:</b> <code>main</code> es producción. Hay una rama <code>feature/*</code> por tarea, que se integra en <code>main</code> mediante un Pull Request revisado. Los commits son convencionales y en español (<code>feat:</code>, <code>fix:</code>, <code>refactor:</code>, <code>ci:</code>, <code>docs:</code>). El esquema de la base de datos se versiona aparte, en el repositorio <code>DI-supabase</code>. Historial en el Anexo 8.3.</li>
<li><b>Verificación automática:</b>
  <ul>
  <li>21 pruebas unitarias con Vitest: servicio, repositorio resiliente, filtro puro, componente y página;</li>
  <li>ESLint con reglas de accesibilidad de plantillas;</li>
  <li>compilación estricta;</li>
  <li>Lighthouse CI con umbral 100.</li>
  </ul>
  Los tests no dependen de la red, porque usan <code>InMemoryPackageRepository</code>.</li>
<li><b>Base de datos:</b> la migración SQL se aplica con <code>supabase db push</code>. La seguridad se comprueba con peticiones HTTP hechas a mano con la clave pública, que es justo lo que podría hacer un atacante.</li>
<li><b>Evidencias:</b>
  <ul>
  <li>las capturas de terminal reproducen la salida <b>real</b> de cada comando, guardada en ficheros de log;</li>
  <li>las capturas de navegador son de Chrome con DevTools en emulación móvil Pixel 7.</li>
  </ul></li>
<li><b>Auditoría:</b> Lighthouse 13 en modo móvil, antes y después de las correcciones, sobre la base de datos en línea y en modo de demostración, y sobre la URL de producción.</li>
<li><b>IA:</b> Gemini (<code>gemini-3.5-flash</code>) con el prompt exacto del apartado 4.3.5. Su código se compiló tal cual para detectar los fallos con el compilador, no solo leyéndolo.</li>
</ul></section>''')

# 4.3 Resultados
R = ['<section class="page">' + h(2, '4.3', 'Resultados y análisis', 'resultados')]
R.append(h(3, '4.3.1', 'Tarea 1 · Andamiaje, arquitectura standalone y modelo de datos', 't1') + '''
<p>El proyecto se generó con la plantilla <i>blank</i> standalone. No hay ningún <code>NgModule</code>: cada componente declara sus dependencias y el arranque es <code>bootstrapApplication</code> (concepto 4.1.2). El diagrama muestra la arquitectura final por capas (concepto 4.1.3):</p>''' + ARQ_SVG)
R.append(fig(SHOTS / 't1-ionic-start.png', 'Terminal: <code>ionic start logitrack-express blank --type=angular-standalone</code> finalizado con «Your Ionic app is ready!».', '88%'))
R.append('''<p><b>Modelo.</b> Los tipos unión literales impiden asignar una prioridad o un estado inexistentes. Todas las propiedades son <code>readonly</code> para obligar a hacer actualizaciones inmutables. <code>StatusChange</code> tipa el contrato del evento de la Tarea 3 (concepto 4.1.7).</p>''')
R.append(code('src/app/models/package.model.ts', src('src/app/models/package.model.ts')))
R.append('''<p><b>Servicio de estado.</b> Cumple la Tarea 1 con <i>Signals</i> reactivas:</p>
<ul>
<li>el estado vive en signals privados y se expone con <code>asReadonly()</code>;</li>
<li>cada cambio crea un array nuevo.</li>
</ul>
<p>En la versión final, los datos ya no se cargan directamente de un array: el servicio los pide al contrato <code>PackageRepository</code>. El array simulado que pedía el enunciado se conserva como una de sus implementaciones:</p>''')
R.append(code('src/app/services/package.mock.ts (extracto: 2 de los 8 paquetes)', src('src/app/services/package.mock.ts', 1, 25) + '\n  // … 6 paquetes más (LTK-C5P1 … LTK-H1Z5)\n]);', small=True))
R.append(code('src/app/services/in-memory-package.repository.ts', src('src/app/services/in-memory-package.repository.ts'), small=True))
R.append(code('src/app/services/package.service.ts', src('src/app/services/package.service.ts')))
R.append(fig(SHOTS / 't1-strict-tests.png', 'Terminal en el cierre de la Tarea 1: <code>tsconfig.json</code> con <code>"strict": true</code> y <code>strictTemplates</code>, compilación estricta sin errores y las pruebas existentes en ese momento en verde. El estado final del proyecto, con 21 pruebas, está en el apartado 4.3.7.', '88%'))
R.append(fig(SHOTS / 't1-ionic-serve.png', 'Terminal: <code>ionic serve</code> compilando y sirviendo en http://localhost:8100.', '80%'))
R.append(fig(SHOTS / 't1-serve-browser.png', 'Navegador: la aplicación ejecutándose en local con DevTools abierto y la consola sin avisos ni errores.'))

R.append(h(3, '4.3.2', 'Tarea 2 · Vista declarativa y enlace de datos', 't2') + '''
<p>La cabecera tiene dos <code>ion-toolbar</code>: la primera con el título y el selector de prioridad, la segunda con el buscador. Debajo van una banda de resumen anunciada a los lectores de pantalla, los estados de la carga (spinner, error o modo de demostración) y la lista. Aplicación de los conceptos 4.1.4 y 4.1.5:</p>
<ul>
<li><b>Enlace bidireccional</b> <code>[(ngModel)]</code> directamente sobre signals (<code>searchTerm</code>, <code>priorityFilter</code>).</li>
<li><b>Control de flujo:</b> <code>@for … track pkg.id</code>, <code>@empty</code> para la lista vacía y <code>@if/@else</code> para cargando, error y modo de demostración.</li>
<li><b>Estilo dinámico:</b> <code>[class]</code> colorea el borde según el estado y <code>[color]</code> la insignia, que además lleva texto (WCAG 1.4.1).</li>
<li><b>Interpolación</b> para el contador y el término buscado.</li>
</ul>''')
R.append(code('src/app/home/home.page.html', src('src/app/home/home.page.html'), 'html'))
R.append(code('src/app/home/home.page.ts', src('src/app/home/home.page.ts')))
R.append(code('src/app/home/home.page.scss (estilos condicionales por estado)', src('src/app/home/home.page.scss'), 'scss', small=True))
R.append(fig(SHOTS / 't2-movil-estados.png', 'Emulación móvil (Pixel 7) con el inspector de elementos: los tres estados tienen su propio borde e insignia (amarillo, en tránsito; verde, inspeccionado; rojo, rechazado). Consola: «No hay problemas».'))
R.append(fig(SHOTS / 't2-filtro.png', 'Filtro de prioridad en «Crítica»: tres paquetes visibles. El contador se deriva con <code>computed</code>.'))
R.append(fig(SHOTS / 't2-busqueda.png', 'Búsqueda en tiempo real: al escribir «ltk-d8» se encuentra LTK-D8Q4-ES, porque el término se normaliza a mayúsculas.'))
R.append(fig(SHOTS / 't2-empty.png', 'Bloque <code>@empty</code>: estado vacío accesible cuando ningún código coincide.'))

R.append(h(3, '4.3.3', 'Tarea 3 · Componente visual reutilizable', 't3') + '''
<p>El componente se generó con Ionic CLI y es un <b>componente de presentación puro</b> (concepto 4.1.6):</p>
<ul>
<li>no inyecta servicios;</li>
<li>no modifica el paquete;</li>
<li>no sabe qué pasará al pulsar un botón.</li>
</ul>
<p>Recibe el paquete con <code>input.required&lt;WarehousePackage&gt;()</code> y comunica la intención con <code>@Output() statusChange</code>, de tipo <code>StatusChange</code>.</p>''')
R.append(fig(SHOTS / 't3-ionic-g.png', 'Terminal: <code>ionic generate component components/package-card</code>.', '80%'))
R.append(code('src/app/components/package-card/package-card.component.ts', src('src/app/components/package-card/package-card.component.ts')))
R.append(code('src/app/components/package-card/package-card.component.html', src('src/app/components/package-card/package-card.component.html'), 'html'))
R.append('''<p><b>Integración en el padre.</b> Dentro del <code>@for</code>: <code>&lt;app-package-card [pkg]="pkg" (statusChange)="onStatusChange($event)"&gt;</code>. El padre delega en el servicio, que aplica el cambio al instante y lo guarda en Supabase:</p>''' + SEQ_SVG + '''
<p>Con <code>OnPush</code> y la arquitectura zoneless, solo se repinta la tarjeta afectada. El botón del estado que ya está aplicado se deshabilita, y <code>mark()</code> lo vuelve a comprobar para no emitir eventos inútiles.</p>''')
R.append(fig(SHOTS / 't3-antes.png', '<b>Antes</b> de la acción: LTK-A7K2-ES está «En tránsito» y hay <b>5 pendientes</b>.'))
R.append(fig(SHOTS / 't3-despues.png', '<b>Después</b> de pulsar ✓ en LTK-A7K2-ES: la insignia pasa a «Inspeccionado», el borde se vuelve verde, el botón ✓ se deshabilita y el contador baja a <b>4 pendientes</b>, sin recargar la página.'))

R.append(h(3, '4.3.4', 'Tarea 4 · Auditoría y adaptación de accesibilidad (WCAG 2.1 AA)', 't4') + '''
<p>Lighthouse 13 (modo móvil) sobre la <i>build</i> de producción servida en local (concepto 4.1.11).</p>''')
R.append(fig(LH / 'inicial-scores.png', 'Lighthouse <b>inicial</b>: Rendimiento 78 · <b>Accesibilidad 84</b> · Prácticas recomendadas 100 · SEO 82.', '75%'))
R.append(fig(LH / 'inicial-a11y.png', 'Detalle inicial: tres auditorías fallidas (botones sin nombre accesible, zoom bloqueado y contraste insuficiente).', '80%'))
R.append(fig(LH / 'inicial-color-contrast.png', 'Elementos con contraste insuficiente: texto secundario e insignia «Rechazado» de la tarjeta atenuada.', '80%'))
R.append('''<table class="tbl wcag"><tr><th>#</th><th>Problema detectado</th><th>Criterio WCAG</th><th>Solución implementada</th></tr>
<tr><td>1</td><td>Los botones de acción rápida solo tienen un icono. El lector de pantalla anuncia «botón» sin decir qué hace.</td><td><b>4.1.2</b> Nombre, función, valor (A)</td><td><code>[attr.aria-label]="'Marcar ' + código + ' como inspeccionado'"</code> y los iconos con <code>aria-hidden="true"</code>.</td></tr>
<tr><td>2</td><td>Contraste insuficiente: texto secundario (4,30:1), <code>.meta</code> (4,47:1) e insignia «Rechazado» (3,21:1). La causa era <code>opacity: .75</code>.</td><td><b>1.4.3</b> Contraste mínimo (AA), 4,5:1</td><td>Se eliminó la opacidad. Se creó el token <code>--lt-text-secondary: #b4b9c2</code> (9,1:1).</td></tr>
<tr><td>3</td><td>El viewport de la plantilla incluye <code>user-scalable=no</code>.</td><td><b>1.4.4</b> Cambio de tamaño del texto (AA)</td><td>Viewport sin restricción de zoom.</td></tr>
<tr><td>4</td><td>Foco de teclado poco visible en tema oscuro (revisión manual).</td><td><b>2.4.7</b> Foco visible (AA)</td><td>Contorno de 3 px <code>#ffd54f</code> en <code>:focus-visible</code> y <code>.ion-focused</code>.</td></tr>
<tr><td>5</td><td>Botones pequeños para usarlos con guantes.</td><td><b>2.5.5</b> Tamaño del objetivo (AAA, mejora)</td><td><code>min-width/min-height: 48px</code>.</td></tr>
<tr><td>6</td><td>Los cambios del contador y de la carga no se anunciaban.</td><td><b>4.1.3</b> Mensajes de estado (AA)</td><td><code>role="status"</code> y <code>aria-live="polite"</code> en el resumen, la carga y el modo de demostración, y <code>role="alert"</code> en los errores.</td></tr></table>''')
R.append(code('src/theme/variables.scss · tokens de contraste y foco visible', src('src/theme/variables.scss'), 'scss', small=True))
R.append(code('src/index.html · idioma, descripción y viewport sin bloqueo de zoom', src('src/index.html'), 'html', small=True))
R.append(fig(LH / 'final-scores.png', 'Lighthouse <b>final</b>: Rendimiento 91 · <b>Accesibilidad 100</b> · Prácticas recomendadas 100 · SEO 100.', '75%'))
R.append(fig(LH / 'final-a11y.png', 'Accesibilidad 100/100 sin auditorías fallidas.', '70%'))
R.append('''<p><b>Análisis.</b> Dos de los tres fallos venían de decisiones «inocentes»: el viewport de la plantilla y una opacidad. La accesibilidad se rompe con detalles pequeños, así que se convirtió en una <b>regla del pipeline</b> (concepto 4.1.14). Al añadir Supabase aparecieron estados nuevos (cargando, error, demo), y se volvieron a auditar con el mismo resultado: 100.</p>''')

R.append(h(3, '4.3.5', 'Tarea 5 · IA: auditoría crítica y refactorización reactiva', 't5') + '''
<p><b>Prompt exacto</b> enviado a Gemini (<code>gemini-3.5-flash</code>, 28/11/2026). La respuesta textual completa, sin editar, está en el Anexo 8.1.</p>''')
R.append(code('docs/ia/prompt.txt', src('docs/ia/prompt.txt'), 'txt'))
R.append(code('Respuesta de la IA · componente propuesto (líneas 23-73 de la respuesta)', src('docs/ia/respuesta-gemini.md', 24, 73), small=True))
R.append('<p><b>Verificación objetiva.</b> Antes de opinar, el código de la IA se compiló tal cual con el <code>tsconfig</code> estricto del proyecto:</p>')
R.append(fig(SHOTS / 't5-tsc-ia.png', 'El código de la IA <b>no compila</b>: <code>@ionic/angular/standalone</code> no existe en Ionic 9 (TS2307) y <code>getPackagesByTracking</code> no existe en el servicio (TS2339).', '88%'))
R.append('''<h4>Análisis crítico (concepto 4.1.12)</h4>
<table class="tbl"><tr><th>Aspecto que pide el enunciado</th><th>Hallazgo en el código de la IA</th><th>Gravedad</th></tr>
<tr><td><b>Fugas de memoria</b></td><td>En esta versión el pipe <code>async</code> cancela la suscripción, pero el diseño es frágil:
<ul>
<li>el <code>Subject</code> nunca se completa;</li>
<li>no hay <code>takeUntilDestroyed()</code>, así que al cambiar a <code>.subscribe()</code> la suscripción sobreviviría al componente;</li>
<li>con HTTP, además, quedarían peticiones vivas.</li>
</ul></td><td>Media (latente)</td></tr>
<tr><td><b>Tipado estricto</b></td><td>
<ul>
<li>Redefine <code>WarehousePackage</code> con otros valores de prioridad, <code>id?</code> opcional y <code>status: string</code>.</li>
<li><code>CustomEvent</code> sin genérico deja <code>detail</code> como <code>any</code>.</li>
<li>Usa <code>packages$!</code> para engañar al compilador.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>Compatibilidad</b></td><td>
<ul>
<li>Importa un módulo inexistente y llama a un método inexistente: no compila.</li>
<li>Usa <code>standalone: true</code>, que es redundante, y <code>CommonModule</code>, que es innecesario.</li>
<li>Usa <code>track</code> por <code>trackingCode</code>.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>Corrección funcional</b></td><td>
<ul>
<li><code>of(mockPackages)</code> es una foto fija: no se entera de los cambios de estado.</li>
<li>Pierde el filtro de prioridad.</li>
<li><code>startWith</code> va antes de <code>debounceTime</code>, así que hay 300 ms en blanco.</li>
<li>Elimina el <code>aria-label</code> del buscador.</li>
</ul></td><td>Alta</td></tr>
<tr><td><b>Concurrencia</b> (condiciones de carrera)</td><td>Si el filtro lanzara una petición por tecla, las respuestas podrían llegar <b>desordenadas</b>. Por ejemplo, la de «LTK-A» tarda 600 ms y la de «LTK-A7» tarda 100 ms: la antigua llega después y <b>pisa</b> a la nueva, y el operario ve resultados que no corresponden a lo escrito.<ul><li><code>switchMap</code> lo evita <b>cancelando</b> la petición anterior; con <code>mergeMap</code> o <code>concatMap</code> el fallo existiría o se acumularía cola.</li><li>La IA <b>acierta en el operador</b>, pero lo aplica sobre <code>of(mockPackages)</code>, que es síncrono: no hay nada que cancelar y el operador solo añade complejidad.</li><li>Con <code>computed()</code> la carrera <b>no puede darse</b>: el cálculo es síncrono y siempre usa el último valor del término.</li></ul></td><td>Diseño (correcto, pero innecesario aquí)</td></tr>
<tr><td><b>¿Sobreingeniería?</b></td><td><code>switchMap</code> cancela operaciones asíncronas, y aquí el filtrado es local y síncrono. Se resuelve con <code>computed()</code>.</td><td>Diseño</td></tr></table>
<h4>Código final integrado</h4>
<ol><li><b>Debounce en el origen:</b> <code>[debounce]="250"</code> del <code>ion-searchbar</code>.</li>
<li><b>Derivación con <code>computed()</code>:</b> <code>normalizedTerm</code> (equivale a <code>distinctUntilChanged</code>) y <code>visiblePackages</code>, que depende del servicio, de la búsqueda y de la prioridad.</li>
<li><b>Función pura</b> <code>filterPackages</code>, probada sin Angular.</li></ol>''')
R.append(code('Diff aplicado en la rama feature/filtro-reactivo-ia (commit b32afb8)', (EVID / 't5.diff').read_text(encoding='utf-8').rstrip(), 'diff', small=True))
R.append(code('src/app/shared/package-filter.ts', src('src/app/shared/package-filter.ts')))
R.append('''<p><b>Por qué es superior y seguro en memoria:</b></p>
<ul>
<li>no hay ninguna suscripción que pueda quedar abierta, porque el grafo de signals se libera con el componente;</li>
<li>reacciona a los cambios de estado, incluidos los que llegan de Supabase, y conserva el filtro de prioridad;</li>
<li>no usa <code>any</code> ni <code>!</code>;</li>
<li>es menos código y se puede probar sin TestBed.</li>
</ul>
<p>La prueba de que el diseño es correcto llegó después: al conectar Supabase, la búsqueda <b>no hubo que tocarla</b>. <code>visiblePackages</code> ya dependía de <code>packages()</code>, así que reaccionó sola cuando los datos empezaron a llegar por red.</p>''')

# 4.3.6 SUPABASE
R.append(h(3, '4.3.6', 'Persistencia real con Supabase', 'supabase') + '''
<p>Sustituir el array por una base de datos real es la prueba de cierre de la arquitectura (conceptos 4.1.8 a 4.1.10): <i>si cambia la fuente de datos, ¿cuántas clases hay que tocar?</i></p>
<table class="tbl"><tr><th>Fichero</th><th>Cambio</th><th>Por qué</th></tr>
<tr><td><code>package.repository.ts</code></td><td>Nuevo</td><td>Contrato (el DAO).</td></tr>
<tr><td><code>supabase-package.repository.ts</code></td><td>Nuevo</td><td>Implementación real y mapeo de columnas.</td></tr>
<tr><td><code>in-memory-package.repository.ts</code></td><td>Nuevo (reutiliza el mock)</td><td>Tests y modo de demostración.</td></tr>
<tr><td><code>resilient-package.repository.ts</code></td><td>Nuevo</td><td>Timeout y plan B (Decorator).</td></tr>
<tr><td><code>package.service.ts</code></td><td>Modificado</td><td>Carga asíncrona, estados de carga y error, y actualización optimista.</td></tr>
<tr><td><code>main.ts</code></td><td>1 proveedor</td><td>Elige la implementación.</td></tr>
<tr><td><code>home.page.*</code></td><td>Estados de carga, error y demo</td><td>Nuevos estados que la vista tiene que mostrar.</td></tr>
<tr><td><code>package-card.*</code>, <code>package-filter.ts</code></td><td><b>Sin cambios</b></td><td>No dependían de la fuente de datos.</td></tr></table>''')
R.append('<h4>Base de datos: tabla, restricciones y seguridad</h4>')
R.append(code('DI-supabase · supabase/migrations/20261130100000_logitrack_packages.sql', (PRJ_SUPA / 'supabase/migrations/20261130100000_logitrack_packages.sql').read_text(encoding='utf-8').rstrip(), 'txt', small=True))
R.append(fig2(SHOTS / 'supa-db-push.png', 'Terminal: <code>supabase db push</code> aplica la migración en el proyecto remoto.', '88%'))
R.append('''<p><b>Prueba de seguridad.</b> Para comprobar el concepto 4.1.9, se hicieron peticiones directas a la API REST con la <b>clave pública</b>, igual que haría alguien que la copiara de DevTools. La base de datos acepta lo permitido y rechaza todo lo demás:</p>''')
R.append(fig2(SHOTS / 'supa-rls.png', 'Terminal: con la clave publishable, <code>GET</code> devuelve los paquetes y el <code>PATCH</code> de <code>status</code> se acepta. El <code>PATCH</code> de <code>tracking_code</code>, el <code>POST</code> y el <code>DELETE</code> los rechaza PostgreSQL.', '92%'))
R.append('<h4>Acceso a datos en la app</h4>')
R.append(code('src/app/services/package.repository.ts', src('src/app/services/package.repository.ts'), small=True))
R.append(code('src/app/services/supabase-package.repository.ts', src('src/app/services/supabase-package.repository.ts'), small=True))
R.append(code('src/app/services/resilient-package.repository.ts', src('src/app/services/resilient-package.repository.ts'), small=True))
R.append(code('src/main.ts', src('src/main.ts'), small=True))
R.append(fig2(SHOTS / 'supa-online.png', 'App conectada a Supabase. En la pestaña Red de DevTools se ve la petición <code>warehouse_packages?select=…</code> con respuesta 200 y los 8 paquetes, servidos desde PostgreSQL. Consola: «No hay problemas».'))
R.append(fig2(SHOTS / 'supa-persist.png', 'Persistencia: se marcó LTK-A7K2-ES como inspeccionado y se <b>recargó la página</b>. La nueva petición <code>warehouse_packages</code> (200) lo devuelve «Inspeccionado» y el contador baja a 4 pendientes: el cambio está guardado en PostgreSQL, no en la memoria del navegador.'))
R.append(fig2(SHOTS / 'supa-demo.png', 'Modo de demostración <b>en un fallo real</b>: el proyecto de Supabase estaba pausado por inactividad y su dominio no resolvía (<code>ERR_NAME_NOT_RESOLVED</code> en la consola). La app agota los reintentos, muestra los datos en memoria y el aviso «Sin conexión con la base de datos» con el botón «Reconectar». El <code>console.warn</code> explica el motivo.'))
R.append(fig2(SHOTS / 'lh-demo.png', 'Lighthouse con Supabase bloqueado y la auditoría retrasada hasta que aparece el banner: <b>Accesibilidad 100</b>. El rendimiento baja (≈ 40) porque la página espera el timeout de 8 s antes de pintar la lista, que es el coste de no quedarse en blanco.', '75%'))
R.append('''<p class="note"><b>Hallazgo durante esta auditoría.</b> La primera medición del modo demo dio <b>96</b>: axe informaba de contraste 1,39:1 en el banner. A simple vista el texto era oscuro sobre fondo crema (12,3:1). Para averiguar quién tenía razón, se ejecutó axe-core directamente en Chrome con divs de prueba idénticos en distintas posiciones. Fallaban <b>solo los hijos directos de <code>ion-content</code></b>, porque axe tomaba el fondo de la capa de scroll del shadow DOM (<code>#121212</code>). El mismo div dentro de cualquier contenedor daba OK. Era un <b>falso positivo de la herramienta</b>, y se corrigió con un contenedor intermedio documentado en la plantilla (commit <code>fix(a11y)</code>). La lección es la contraria a la del apartado 4.1.11: la herramienta también se equivoca, y la forma de resolverlo es medir, no fiarse ni del ojo ni del número.</p>''')
R.append(code('.github/workflows/supabase-keepalive.yml', src('.github/workflows/supabase-keepalive.yml'), 'yaml', small=True))
R.append('''<p><b>Análisis.</b> Durante el desarrollo, el proyecto de Supabase se pausó por inactividad y la app dejó de recibir datos. Ese fallo real motivó las tres defensas de esta sección:</p>
<ol>
<li>el <b>keep-alive</b>, para que no vuelva a pausarse;</li>
<li>el <b>modo de demostración</b>, para que, si ocurre, la app siga siendo usable y lo diga;</li>
<li>los <b>tests</b> de ambos caminos, para que una regresión se detecte en el pipeline.</li>
</ol>''')

# 4.3.7 calidad
R.append(h(3, '4.3.7', 'Calidad del código: lint, tests y build', 'calidad'))
R.append(fig2(SHOTS / 'tests-lint-build.png', 'Estado final: <b>21 pruebas</b> en 6 ficheros en verde (servicio con rollback y error de carga, repositorio resiliente, filtro, componente y página), ESLint sin incidencias y build de producción.', '90%'))

# 4.3.8 Docker
R.append(h(3, '4.3.8', 'Despliegue local con Docker + AWS emulado (LocalStack)', 'docker') + '''
<p><b>Objetivo:</b> ejecutar y verificar la misma <i>build</i> en cualquier máquina con un solo comando, simulando el despliegue típico de una SPA en AWS (S3 static website) sin cuenta ni coste (concepto 4.1.13).</p>''' + DEPLOY_SVG)
R.append(code('Dockerfile', src('Dockerfile'), 'docker', small=True))
R.append(code('docker-compose.yml', src('docker-compose.yml'), 'yaml', small=True))
R.append(code('scripts/deploy-s3.sh', src('scripts/deploy-s3.sh'), 'sh', small=True))
R.append(fig(SHOTS / 'docker-compose.png', '<code>docker compose up --build -d</code>: LocalStack <i>healthy</i>, despliegue en S3 con salida 0 y <code>web</code> <i>healthy</i>.', '90%'))
R.append(fig(SHOTS / 'docker-smoke.png', 'Smoke tests: nginx responde 200, el sitio S3 devuelve el título y <code>awslocal s3 ls</code> lista el bucket.', '90%'))
R.append(fig(SHOTS / 'docker-nginx.png', 'La app servida por nginx en http://localhost:8080/home.'))
R.append(fig(SHOTS / 'docker-s3.png', 'La misma app servida desde el bucket S3 emulado.'))

# 4.3.9 CI/CD + Vercel
R.append(h(3, '4.3.9', 'CI/CD con GitHub Actions y producción en Vercel', 'cicd') + '''
<p>Pipeline con tres trabajos en cada PR o <i>push</i> a <code>main</code>: <b>calidad</b>, <b>accesibilidad</b> (falla si es menor que 100) y <b>docker-aws</b>. <code>concurrency</code> cancela las ejecuciones obsoletas. El proyecto de Vercel está <b>conectado al repositorio</b>: cada PR genera una previsualización y cada <i>merge</i> en <code>main</code> publica en producción (concepto 4.1.14).</p>''')
R.append(code('.github/workflows/ci-cd.yml', src('.github/workflows/ci-cd.yml'), 'yaml', small=True))
R.append(code('lighthouserc.json', src('lighthouserc.json'), 'yaml', small=True))
R.append(code('vercel.json', src('vercel.json'), 'yaml', small=True))
R.append(fig(SHOTS / 'lhci.png', 'Lighthouse CI con la misma configuración que el pipeline: todas las aserciones se cumplen.', '88%'))
R.append(fig2(SHOTS / 'gh-actions.png', 'Ejecución del pipeline en GitHub Actions sobre el PR: los tres trabajos en verde.'))
R.append(fig2(SHOTS / 'vercel-prod2.png', 'Producción en https://di-logitrack-express.vercel.app/home conectada a Supabase, con la petición a la API REST en la pestaña Red.'))
R.append(fig(LH / 'vercel-scores.png', 'Lighthouse sobre producción: Rendimiento 93 · <b>Accesibilidad 100</b> · Prácticas recomendadas 100 · SEO 100.', '75%'))
R.append('</section>')

# 4.4 ADR
ADR = '<section class="page">' + h(2, '4.4', 'Registro de decisiones de arquitectura', 'adr') + '''
<p>Resumen de las decisiones que se pueden defender, con la alternativa considerada en cada caso. Es el formato ADR (<i>Architecture Decision Record</i>): contexto, decisión y consecuencia.</p>
<table class="tbl"><tr><th>#</th><th>Decisión</th><th>Alternativa descartada</th><th>Motivo</th></tr>
<tr><td>1</td><td>Standalone + <code>inject()</code></td><td>NgModule + constructor</td><td>Dependencias visibles en cada componente y menos ficheros (4.1.2).</td></tr>
<tr><td>2</td><td>Signals como store</td><td>BehaviorSubject (RxJS)</td><td>Funciona sin zone.js, no hay suscripciones que cerrar y el estado derivado es <code>computed</code> (4.1.4).</td></tr>
<tr><td>3</td><td>Tarjeta presentacional (input/output)</td><td>Tarjeta que inyecta el servicio</td><td>Reutilizable y probable sin red (4.1.6).</td></tr>
<tr><td>4</td><td><code>newStatus: PackageStatus</code></td><td><code>newStatus: string</code></td><td>El compilador impide estados inexistentes (4.1.7).</td></tr>
<tr><td>5</td><td>Filtro con <code>computed</code> + debounce de Ionic</td><td>RxJS con debounceTime/switchMap</td><td>Filtrado local y síncrono: no hay nada que cancelar (4.1.12).</td></tr>
<tr><td>6</td><td>Patrón Repository</td><td>Llamar a Supabase desde el servicio</td><td>Cambiar de fuente de datos no afecta al resto de la app, y los tests no usan red (4.1.8).</td></tr>
<tr><td>7</td><td>Supabase (PostgreSQL)</td><td>Array · Spring Boot · Firebase</td><td>Persistencia real con SQL y API sin escribir backend (4.1.8).</td></tr>
<tr><td>8</td><td>Clave publishable + RLS + GRANT por columna</td><td>Login obligatorio · clave secret</td><td>Seguro sin cambiar el uso en la cinta. La clave secret nunca va al frontend (4.1.9).</td></tr>
<tr><td>9</td><td>Actualización optimista con rollback</td><td>Esperar al servidor (pesimista)</td><td>Respuesta inmediata en la cinta (4.1.10).</td></tr>
<tr><td>10</td><td>Plan B en memoria con aviso + keep-alive</td><td>Mostrar solo un error</td><td>La app nunca se queda vacía y nunca finge datos reales (4.1.10).</td></tr>
<tr><td>11</td><td>Accesibilidad 100 como regla del pipeline</td><td>Auditar solo al final</td><td>Las regresiones vienen de detalles pequeños (4.1.11).</td></tr>
<tr><td>12</td><td>LocalStack 4.14 fijado</td><td>AWS real · <code>latest</code></td><td>Sin coste, reproducible y <code>latest</code> exige licencia (4.1.13).</td></tr>
<tr><td>13</td><td>Vercel con integración Git</td><td>Despliegue manual con CLI</td><td>Producción siempre igual a <code>main</code> y verificada (4.1.14).</td></tr></table>
<h4>Balance global</h4>
<p>Cada concepto de 4.1 tiene su rama ⑥ con los pros y contras concretos. Este es el balance resumido por bloques:</p>
<table class="tbl"><tr><th>Bloque</th><th>Qué se gana</th><th>Qué precio se paga</th></tr>
<tr><td>Plataforma</td><td>Un solo código web para navegador, tablet y móvil.</td><td>Algo de rendimiento frente al nativo, inapreciable en una app de listas.</td></tr>
<tr><td>Arquitectura</td><td>Capas con una única responsabilidad: el cambio de base de datos no tocó la vista.</td><td>Más ficheros y disciplina para respetar las capas.</td></tr>
<tr><td>Reactividad</td><td>Repintado quirúrgico y estado sin suscripciones.</td><td>Hay que guardar todo el estado en signals; RxJS queda para los flujos en el tiempo.</td></tr>
<tr><td>Datos</td><td>PostgreSQL sin backend, seguridad en el servidor y app preparada para el fallo.</td><td>Dependencia de un proveedor que pausa los proyectos gratuitos; sin auditoría por operario.</td></tr>
<tr><td>Calidad y entrega</td><td>Todo lo importante se verifica automáticamente en cada cambio.</td><td>Configuración inicial y unos minutos de pipeline por PR.</td></tr></table></section>'''

C = '<section class="page">' + h(1, 5, 'CONCLUSIONES', 'conclusiones') + '''
<ul>
<li><b>Arquitectura (RA1):</b> modelo, acceso a datos, estado, ViewModel y vista están separados y unidos por contratos tipados. La prueba de cierre se hizo de verdad: al pasar de un array a PostgreSQL, el componente y el filtro <b>no cambiaron</b>.</li>
<li><b>Vista declarativa (RA2):</b> <code>@for/@if/@empty</code>, los cuatro tipos de binding y estados explícitos para carga, error, demo, lista y vacío. La consola queda sin avisos.</li>
<li><b>Componente (RA3):</b> la tarjeta es reutilizable y no depende de ningún servicio. Recibe datos con <code>input.required</code> y emite intenciones tipadas.</li>
<li><b>Accesibilidad (RA4):</b> se pasó de 84 a 100, y el 100 se mantiene con los estados nuevos y en producción. La lección es que la accesibilidad se vigila de forma automática, no al final.</li>
<li><b>Datos:</b> el código de la base de datos reproduce el contrato del frontend (tipos y restricciones <code>check</code>), y la seguridad vive en el servidor (RLS y permisos por columna), no en ocultar la clave.</li>
<li><b>Uso crítico de IA:</b> el código de la IA era convincente al leerlo, pero no compilaba y escondía una fuga latente. Compilarlo convirtió la sospecha en evidencia. La versión con <code>computed</code> resultó ser también la que mejor aguantó el cambio a Supabase.</li>
<li><b>Fiabilidad:</b> un fallo real, la pausa del proyecto de Supabase, se convirtió en tres defensas (keep-alive, plan B y tests). Diseñar para el fallo es parte del diseño.</li>
</ul></section>'''

F = '<section class="page">' + h(1, 6, 'LÍNEAS DE INVESTIGACIÓN FUTURAS', 'futuras') + '''
<ul>
<li><b>Autenticación por operario:</b> Supabase Auth con políticas RLS por rol (operario y supervisor) y una columna <code>updated_by</code> para auditar quién cambió cada estado.</li>
<li><b>Tiempo real:</b> Supabase Realtime (suscripción a cambios de PostgreSQL) para que una tablet vea al instante lo que marca otra. Aquí sí encajaría RxJS o un <code>effect</code> con limpieza en <code>DestroyRef</code>.</li>
<li><b>Modo sin conexión real:</b> cola de cambios en IndexedDB con sincronización al recuperar la red, en lugar del modo de demostración actual.</li>
<li><b>Lectura de códigos:</b> escáner de códigos de barras con Capacitor (ML Kit) para rellenar el buscador sin teclear.</li>
<li><b>Pruebas end-to-end de accesibilidad:</b> Playwright con axe-core y lectores de pantalla reales (TalkBack y VoiceOver).</li>
</ul></section>'''

B = '<section class="page">' + h(1, 7, 'BIBLIOGRAFÍA', 'bibliografia') + '''
<ul class="biblio">
<li>Angular. (2026). <i>Signals</i>, <i>Built-in control flow</i> y <i>Dependency injection</i>. https://angular.dev/guide/signals · https://angular.dev/guide/templates/control-flow · https://angular.dev/guide/di</li>
<li>Angular. (2026). <i>Zoneless</i> y <i>RxJS interop</i>. https://angular.dev/guide/zoneless · https://angular.dev/ecosystem/rxjs-interop</li>
<li>Ionic. (2026). <i>Ionic Framework Docs</i> y <i>Theming / CSS variables</i>. https://ionicframework.com/docs/api · https://ionicframework.com/docs/theming/</li>
<li>Supabase. (2026). <i>Row Level Security</i>, <i>API keys</i>, <i>Database migrations</i> y <i>supabase-js</i>. https://supabase.com/docs/guides/database/postgres/row-level-security · https://supabase.com/docs/guides/api/api-keys · https://supabase.com/docs/reference/javascript</li>
<li>PostgREST. <i>API documentation</i>. https://docs.postgrest.org/</li>
<li>PostgreSQL. (2025). <i>GRANT</i> (privilegios por columna) y <i>Row Security Policies</i>. https://www.postgresql.org/docs/17/sql-grant.html · https://www.postgresql.org/docs/17/ddl-rowsecurity.html</li>
<li>Fowler, M. <i>Repository</i> y <i>Presentation Model</i>. https://martinfowler.com/eaaCatalog/repository.html · https://martinfowler.com/eaaDev/PresentationModel.html</li>
<li>Refactoring.Guru. <i>Patrón Decorator</i>. https://refactoring.guru/es/design-patterns/decorator</li>
<li>W3C. (2018). <i>WCAG 2.1</i> y <i>Understanding WCAG 2.1</i>. https://www.w3.org/TR/WCAG21/ · https://www.w3.org/WAI/WCAG21/Understanding/</li>
<li>Google. (2026). <i>Lighthouse</i> y <i>Lighthouse CI</i>. https://developer.chrome.com/docs/lighthouse · https://github.com/GoogleChrome/lighthouse-ci</li>
<li>RxJS. <i>Operators</i>. https://rxjs.dev/api</li>
<li>Docker. <i>Multi-stage builds</i> y <i>Compose</i>. https://docs.docker.com/ · LocalStack. https://docs.localstack.cloud/</li>
<li>GitHub. <i>GitHub Actions</i>. https://docs.github.com/actions · Vercel. <i>Git integration</i> y <i>vercel.json</i>. https://vercel.com/docs</li>
<li>Nygard, M. (2011). <i>Documenting Architecture Decisions</i>. https://adr.github.io/</li>
</ul></section>'''

A = ['<section class="page">' + h(1, 8, 'ANEXOS', 'anexos')]
A.append(h(2, '8.1', 'Respuesta textual completa de la IA (Gemini)', 'anexo-ia'))
A.append(code('docs/ia/respuesta-gemini.md (sin editar)', src('docs/ia/respuesta-gemini.md'), 'txt', small=True))
A.append(h(2, '8.2', 'Código de apoyo y pruebas', 'anexo-codigo'))
A.append(code('src/app/shared/package-ui.ts', src('src/app/shared/package-ui.ts'), small=True))
A.append(code('src/app/services/package.service.spec.ts', src('src/app/services/package.service.spec.ts'), small=True))
A.append(code('src/app/services/resilient-package.repository.spec.ts', src('src/app/services/resilient-package.repository.spec.ts'), small=True))
A.append(code('src/app/components/package-card/package-card.component.spec.ts', src('src/app/components/package-card/package-card.component.spec.ts'), small=True))
A.append(code('nginx.conf', src('nginx.conf'), 'conf', small=True))
A.append(h(2, '8.3', 'Historial Git', 'anexo-git'))
A.append(fig2(SHOTS / 'git-log2.png', 'Ramas <code>feature/*</code> por tarea, incluida <code>feature/supabase</code>, con commits convencionales en español.', '90%'))
A.append(h(2, '8.4', 'Repositorios y URLs', 'anexo-urls') + '''
<table class="tbl"><tr><th>Recurso</th><th>Ubicación</th></tr>
<tr><td>Producción (Vercel)</td><td>https://di-logitrack-express.vercel.app</td></tr>
<tr><td>Repositorio de la app</td><td>https://github.com/clax-dev/DI-logitrack-express</td></tr>
<tr><td>Esquema de la base de datos</td><td>Repositorio <code>clax-dev/DI-supabase</code> → <code>supabase/migrations/</code></td></tr>
<tr><td>API REST (Supabase)</td><td><code>https://diwlbtqmfrdfniwlhfgq.supabase.co/rest/v1/warehouse_packages</code></td></tr>
<tr><td>Docker (local)</td><td><code>docker compose up --build</code> → http://localhost:8080</td></tr>
<tr><td>S3 emulado (LocalStack)</td><td>http://logitrack-express.s3-website.localhost.localstack.cloud:4566/</td></tr>
<tr><td>Pipelines</td><td><code>.github/workflows/ci-cd.yml</code> · <code>.github/workflows/supabase-keepalive.yml</code></td></tr>
<tr><td>Fuentes de esta memoria</td><td><code>docs/memoria-src/</code> (se regenera con <code>build.py</code>)</td></tr></table>''')
A.append('</section>')

O = '<section class="page">' + h(1, 9, 'OTROS PUNTOS', 'otros') + '''
<p><b>Aportaciones personales.</b> Además de lo que pide el enunciado:</p>
<ul>
<li>persistencia real en PostgreSQL con seguridad por fila y por columna;</li>
<li>arquitectura con patrón Repository y Decorator;</li>
<li>actualización optimista con rollback;</li>
<li>modo de demostración y keep-alive;</li>
<li>filtro puro testeable y 21 pruebas unitarias sin dependencia de la red;</li>
<li>tema oscuro pensado para la nave;</li>
<li>la cadena completa de entrega: Docker, S3 emulado, CI/CD con umbral de accesibilidad y Vercel conectado a Git.</li>
</ul>
<p><b>Retos profesionales.</b>
<ul>
<li>Trabajar con versiones más nuevas que las de la documentación del curso (Ionic 9 y Angular 22), contrastando cada fragmento con la documentación oficial.</li>
<li>Diagnosticar por qué LocalStack <code>latest</code> dejó de arrancar sin licencia.</li>
<li>Descubrir que el proyecto de Supabase se había pausado y convertir ese fallo en un diseño tolerante a fallos.</li>
</ul></p>
<p><b>Retos personales.</b> Pasar de «la app funciona» a «puedo explicar por qué está hecha así». Cada concepto de esta memoria responde a qué problema resuelve, cómo funciona, dónde está en el código, cómo se comprueba y qué alternativa se descartó.</p>
</section>'''

BODY = ''.join(P) + ''.join(D) + ''.join(R) + ADR + C + F + B + ''.join(A) + O
# teoria.py registra sus encabezados al importarse: ordenar el índice por posición real en el documento
TOC.sort(key=lambda t: BODY.index(f'id="{t[3]}"'))
BODY = BODY.replace('@@TOC@@', toc_html())
BODY = re.sub(r'(<table class="tbl[^"]*">)(<tr><th>.*?</tr>)', r'\1<thead>\2</thead>', BODY)

OUT.mkdir(exist_ok=True)
out = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>DI_P1_PratAstilleroGuillermo · LogiTrack Express</title><style>{CSS}{ARBOL_CSS}</style></head><body>{BODY}</body></html>'
(OUT / 'memoria.html').write_text(out, encoding='utf-8')
(OUT / 'toc.json').write_text(json.dumps([a for *_, a in TOC]), encoding='utf-8')
print('html ok', len(out) // 1024, 'KB ·', FIG[0], 'figuras ·', len(TOC), 'entradas de índice')
if PENDIENTES:
    print('FALTAN CAPTURAS:', ', '.join(PENDIENTES))
