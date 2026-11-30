# 4.1 Fundamentación teórica en modo árbol.
from arbol import arbol, pieza, rama
from arbol import concepto as _concepto
from balance_data import BALANCE


def concepto(num, *a, **k):
    """Concepto con sus 5 ramas + la rama ⑥ (eficiencia, pros y contras) de balance_data.py."""
    return _concepto(num, *a, balance_html=BALANCE[num], **k)
from lib import code, h

T = []
add = T.append

add(h(2, '4.1', 'Fundamentación teórica: árbol de conceptos', 'fundamentacion') + '''
<p>Esta sección explica <b>por qué</b> la aplicación está construida así antes de mostrar <b>qué</b> se construyó (apartado 4.3). Los conceptos se presentan como un árbol que va de lo general a lo concreto: primero la plataforma, después la arquitectura y la reactividad, luego los datos y su seguridad, y por último la calidad y la entrega.</p>
<p>Todos los conceptos se desarrollan con las mismas seis ramas, para que se puedan comparar entre sí:</p>
<ol>
<li><b>① ¿Qué problema resuelve?</b> El motivo por el que existe la tecnología. Sin el problema, la solución no se entiende.</li>
<li><b>② ¿Cómo funciona por dentro?</b> El mecanismo y sus piezas. Es lo que permite razonar ante un fallo.</li>
<li><b>③ ¿Cómo se aplica en LogiTrack?</b> El código real y el camino que sigue el dato.</li>
<li><b>④ Evidencia.</b> Dónde se comprueba que funciona: un test, una auditoría o una captura.</li>
<li><b>⑤ Decisión y alternativa descartada.</b> Qué otra opción había y por qué no se eligió.</li>
<li><b>⑥ Eficiencia, pros y contras.</b> Qué gana la opción elegida y qué precio se paga por ella. Ninguna decisión es gratis.</li>
</ol>''')

add('<h4>Mapa general</h4>' + arbol(
    'LogiTrack Express',
    rama('Plataforma', '',
         rama('4.1.1', 'Aplicación híbrida · Ionic · Web Components · Capacitor'),
         rama('4.1.2', 'Angular standalone · <code>bootstrapApplication</code> · inyección de dependencias')),
    rama('Arquitectura y reactividad', '',
         rama('4.1.3', 'Component-Driven · MVVM · flujo unidireccional'),
         rama('4.1.4', 'Detección de cambios · zone.js → zoneless · <code>signal</code> / <code>computed</code>'),
         rama('4.1.5', 'Plantillas declarativas · 4 tipos de binding · <code>@for/@if/@empty</code>'),
         rama('4.1.6', 'Componentes reutilizables · <code>input()</code> / <code>@Output</code> · OnPush'),
         rama('4.1.7', 'TypeScript estricto · tipos unión · <code>readonly</code>')),
    rama('Datos', '',
         rama('4.1.8', 'Patrón Repository · Supabase · PostgreSQL · API REST automática'),
         rama('4.1.9', 'Seguridad · clave publishable · RLS · permisos por columna'),
         rama('4.1.10', 'Resiliencia · actualización optimista · timeout · plan B · keep-alive')),
    rama('Calidad', '',
         rama('4.1.11', 'Accesibilidad WCAG 2.1 AA · Lighthouse'),
         rama('4.1.12', 'RxJS · suscripciones · fugas de memoria · auditoría de IA')),
    rama('Entrega', '',
         rama('4.1.13', 'Contenedores · Docker multi-etapa · nginx · LocalStack (S3)'),
         rama('4.1.14', 'CI/CD · GitHub Actions · Vercel')),
    cls='mapa'))

# ---------------------------------------------------------------- 4.1.1
add(concepto(
    '4.1.1', 'Aplicación híbrida e Ionic', 'c-hibrida',
    'Una sola base de código web se ejecuta en navegador, Android e iOS. Ionic aporta los componentes con aspecto y comportamiento móvil; Capacitor, el acceso al dispositivo.',
    '''<p>Una app nativa exige escribir el mismo producto dos veces, en Kotlin para Android y en Swift para iOS, y mantener dos equipos. Una web normal se escribe una sola vez, pero no tiene ni el aspecto ni los gestos de una app (deslizar filas, menús emergentes, barras táctiles) ni acceso al hardware. El almacén de LogiTrack usa tablets de distintos fabricantes y ordenadores de supervisión, así que necesita <b>un único código que funcione en todos ellos</b>.</p>''',
    '''<p>La aplicación es una web (HTML, CSS y TypeScript) que se ejecuta en un navegador o, empaquetada, dentro de un <i>WebView</i> nativo. Encima se apilan tres capas:</p>''',
    '''<p>La vista usa componentes Ionic de forma declarativa:</p>
<ul>
<li><code>ion-toolbar</code> para la cabecera;</li>
<li><code>ion-searchbar</code> con <code>[debounce]</code> para la búsqueda;</li>
<li><code>ion-select</code> en modo <i>popover</i> para el filtro de prioridad;</li>
<li><code>ion-item-sliding</code> para las acciones al deslizar;</li>
<li><code>ion-badge</code> para el estado.</li>
</ul>
<p>El tema oscuro para baja luminosidad se consigue redefiniendo variables CSS como <code>--background</code> o <code>--color</code>. No se sobrescribe el HTML interno de los componentes.</p>''',
    'Capturas en emulación móvil Pixel 7 (412×915) de las tareas 2 y 3, y la misma build servida en Docker, S3 y Vercel (apartados 4.3.8 y 4.3.9).',
    '''<p><b>Descartado: Flutter o React Native.</b> Habrían dado un rendimiento más cercano al nativo, pero el módulo trabaja con Angular. Además, el resultado no podría servirse como web en un S3 o en Vercel sin otra base de código. Para una interfaz de formularios y listas, el coste de rendimiento de un WebView no se nota.</p>''',
    piezas=(
        pieza('Web Components', 'Cada <code>ion-*</code> es un <i>custom element</i> estándar del navegador con su propio Shadow DOM. Su estructura interna está encapsulada y se personaliza desde fuera con variables CSS (<code>--background</code>, <code>--color</code>). Por eso no hay que pisar sus clases internas.'),
        pieza('Modo de plataforma', 'Ionic aplica el estilo <i>md</i> (Material) o <i>ios</i> según el dispositivo, sin cambiar el código.'),
        pieza('Capacitor', 'Es el puente entre el JavaScript y las APIs nativas (cámara, hápticos, barra de estado). Envuelve la carpeta <code>www/</code> en un proyecto Android o iOS. En este proyecto no se usa todavía, porque el enunciado no pide llevar la app a Android, pero ya está configurado en <code>capacitor.config.ts</code>.'),
    )))

# ---------------------------------------------------------------- 4.1.2
add(concepto(
    '4.1.2', 'Angular standalone e inyección de dependencias', 'c-standalone',
    'Cada componente declara lo que usa. El arranque dice qué implementación concreta recibe cada dependencia, y por eso cambiar de base de datos es cambiar una línea.',
    '''<p>Antes de Angular 14, todo componente tenía que pertenecer a un <code>NgModule</code>, un fichero intermedio que agrupaba declaraciones, importaciones y proveedores. Para saber qué usaba un componente había que buscar en otro fichero, y los módulos crecían hasta convertirse en «cajones de sastre».</p>''',
    '''<p>Un componente <i>standalone</i> lleva sus dependencias en su propio decorador. La aplicación arranca con <code>bootstrapApplication(AppComponent, { providers })</code>, sin módulo raíz.</p>''',
    '''<p>El arranque es el <b>único sitio</b> que decide de dónde salen los datos. Ningún componente sabe que existe Supabase:</p>''' + code('src/main.ts (extracto)', '''{ provide: RouteReuseStrategy, useClass: IonicRouteStrategy },
// Único sitio donde se decide de dónde salen los datos (cambiar aquí = cambiar de BD).
// Supabase con plan B: si no responde, datos de demostración en memoria.
{ provide: PackageRepository, useExisting: ResilientPackageRepository },''', small=True) + '''<p>En los tests, la misma línea apunta a <code>InMemoryPackageRepository</code>, y el servicio y la página se prueban sin red.</p>''',
    'No existe ningún <code>NgModule</code> en <code>src/</code>. Los tests sustituyen el proveedor (<code>package.service.spec.ts</code>, <code>home.page.spec.ts</code>) y pasan sin conexión.',
    '''<p><b>Descartado: <code>NgModule</code> y el constructor con parámetros.</b> Con NgModules sería la plantilla del enunciado de Ionic 8, pero con más ficheros y el mismo comportamiento. La inyección por constructor también es válida, pero <code>inject()</code> permite declarar la dependencia junto al campo que la usa y es la forma recomendada en Angular 22.</p>''',
    piezas=(
        pieza('imports: [...]', 'Cada componente declara aquí los componentes Ionic y los pipes que usa su plantilla. El compilador elimina (<i>tree-shaking</i>) lo que no se importa, así que el bundle solo incluye lo necesario.'),
        pieza('inject()', 'Pide una dependencia al inyector: <code>private readonly repository = inject(PackageRepository)</code>. Es el equivalente a recibirla por el constructor, pero se puede escribir directamente en la declaración del campo.'),
        pieza('providers', 'Es la tabla «token → implementación». <code>{ provide: A, useExisting: B }</code> significa «cuando alguien pida A, dale la instancia de B». Es inversión de dependencias, la D de SOLID: el servicio depende de una abstracción y el arranque elige la implementación concreta.'),
        pieza("providedIn: 'root'", 'Registra el servicio como <i>singleton</i> para toda la aplicación. Así <code>PackageService</code> es la fuente única de verdad y todas las vistas ven los mismos paquetes.'),
    )))

# ---------------------------------------------------------------- 4.1.3
add(concepto(
    '4.1.3', 'Arquitectura dirigida por componentes y MVVM', 'c-mvvm',
    'Cada pieza tiene una sola razón para cambiar. Los datos bajan por inputs, los eventos suben por outputs y solo el servicio modifica el estado.',
    '''<p>Si la plantilla filtra la lista, la tarjeta llama a la base de datos y el servicio decide colores, cualquier cambio obliga a tocar varios ficheros, y un error en una parte rompe otra. El enunciado exige un patrón <b>desacoplado</b> (Component-Driven / MVVM) precisamente para evitarlo.</p>''',
    '''<p>MVVM (<i>Model-View-ViewModel</i>, el <i>Presentation Model</i> de Fowler) separa tres papeles. Encima se añade una capa de acceso a datos (Repository) para aislar la persistencia.</p>''',
    '''<p>Estos son los roles concretos y la regla de dependencia: cada capa solo conoce a la de debajo.</p>
<table class="tbl"><tr><th>Capa</th><th>Pieza</th><th>Responsabilidad única</th></tr>
<tr><td>Modelo</td><td><code>WarehousePackage</code>, <code>StatusChange</code></td><td>Define los datos y sus valores válidos. No importa nada de Angular.</td></tr>
<tr><td>Acceso a datos</td><td><code>PackageRepository</code> y sus implementaciones</td><td>Lee y escribe en la fuente de datos. Traduce de las columnas SQL al modelo.</td></tr>
<tr><td>Estado (store)</td><td><code>PackageService</code></td><td>Es la fuente única de verdad en memoria. Gestiona la carga, los errores y la actualización optimista.</td></tr>
<tr><td>ViewModel</td><td><code>HomePage</code></td><td>Guarda el estado de la UI (búsqueda, filtro) y deriva la lista visible.</td></tr>
<tr><td>Vista</td><td><code>home.page.html</code>, <code>PackageCardComponent</code></td><td>Pinta y emite intenciones del usuario. No decide nada.</td></tr></table>''',
    'Diagrama de la figura del apartado 4.3.1 y la prueba de cierre: al pasar del array a Supabase solo se añadieron ficheros en <code>services/</code> y una línea en <code>main.ts</code>. La vista y el componente <b>no cambiaron</b>; el único cambio en la home fue añadir los estados de carga y error.',
    '''<p><b>Descartado: que la tarjeta inyecte el servicio</b> («componente listo»). Sería más corto, pero la tarjeta quedaría atada a esta pantalla y a esta fuente de datos. La rúbrica (RA3) premia expresamente el componente «totalmente desacoplado».</p>''',
    piezas=(
        pieza('Modelo', 'Qué es un paquete y qué valores son válidos.'),
        pieza('ViewModel', 'Qué ve el usuario ahora mismo: la lista filtrada, cuántos paquetes quedan pendientes y si se está cargando.'),
        pieza('Vista', 'Cómo se ve y qué ha pulsado el usuario.'),
        pieza('Flujo unidireccional', 'Los datos van hacia abajo (servicio → página → <code>[pkg]</code> → tarjeta) y los eventos hacia arriba (tarjeta → <code>(statusChange)</code> → página → servicio). Como el estado solo cambia en un sitio, siempre se sabe quién lo cambió.'),
    )))

# ---------------------------------------------------------------- 4.1.4
add(concepto(
    '4.1.4', 'Reactividad: detección de cambios, zoneless y Signals', 'c-signals',
    'Un signal es un valor que sabe quién lo lee. Cuando cambia, Angular repinta solo lo que dependía de él, sin revisar toda la página.',
    '''<p>Cuando cambia un dato, el framework tiene que saber <b>qué parte de la pantalla</b> repintar. Durante años Angular lo resolvió con <code>zone.js</code>, una librería que intercepta todos los eventos asíncronos del navegador (clics, temporizadores, peticiones). Tras cada uno, recorría <b>todo el árbol de componentes</b> por si algo había cambiado. Funcionaba, pero tenía tres problemas: era costoso, era «mágico» (no se sabía qué había disparado el repintado) y fallaba con código que se ejecutaba fuera de la zona.</p>''',
    '''<p>Angular 22 funciona <b>sin zone.js</b> (<i>zoneless</i>): solo repinta cuando lo avisa una fuente reactiva. Esa fuente son los <i>Signals</i>.</p>''',
    '''<p>El servicio y la página forman un grafo de dependencias. Cuando Supabase responde, <code>_packages.set(...)</code> invalida <code>pendingCount</code> y <code>visiblePackages</code>, y Angular repinta solo los nodos de la plantilla que los leen:</p>''' + code('Grafo reactivo de LogiTrack', '''_packages (signal, servicio) ─┬─► pendingCount (computed) ──► badge «N pendientes»
                              └─► visiblePackages (computed) ─► @for de la lista
searchTerm (signal, página) ──► normalizedTerm (computed) ──┘
priorityFilter (signal, página) ────────────────────────────┘''', 'txt', small=True) + '''<p>Detalle importante: tras un <code>await</code> (la respuesta de Supabase) no hay ninguna zona que avise a Angular. <b>Solo funciona porque el resultado se guarda en un signal.</b> Con una propiedad normal, la pantalla no se actualizaría.</p>''',
    'Test «recalcula pendingCount al cambiar un estado» y capturas antes y después de la Tarea 3: el contador baja de 5 a 4 sin recargar la página.',
    '''<p><b>Descartado: <code>BehaviorSubject</code> de RxJS como store.</b> Funciona, pero obliga a suscribirse, a desuscribirse y a usar el pipe <code>async</code>. Además, en un entorno zoneless no avisa a Angular por sí solo. Para el estado <i>síncrono</i> de la interfaz, los signals son más simples y más seguros (ver 4.1.12).</p>''',
    piezas=(
        pieza('signal(v)', 'Valor con lectura <code>s()</code> y escritura <code>s.set(v)</code> o <code>s.update(fn)</code>. Al leerlo dentro de una plantilla o de un <code>computed</code>, se registra automáticamente quién depende de él.'),
        pieza('computed(fn)', 'Valor derivado y de solo lectura. Es <b>perezoso</b> (no calcula nada hasta que alguien lo lee) y está <b>memoizado</b> (solo se recalcula si cambia alguna dependencia). Si el resultado es igual al anterior, no propaga el cambio. Por eso equivale a <code>distinctUntilChanged</code>.'),
        pieza('asReadonly()', 'Expone el signal sin <code>set</code>. Así ninguna vista puede modificar el estado del servicio, lo que es encapsulación aplicada a la reactividad.'),
        pieza('Inmutabilidad', 'Un signal compara por referencia. Para que detecte el cambio hay que crear un array y un objeto nuevos (<code>list.map(p =&gt; ({ ...p, status }))</code>), no modificar el existente.'),
        pieza('OnPush', 'Un componente con esta estrategia solo se revisa cuando cambian sus inputs o un signal que lee. Por eso, al marcar un paquete, solo se repinta su tarjeta.'),
    )))

# ---------------------------------------------------------------- 4.1.5
add(concepto(
    '4.1.5', 'Plantillas declarativas y data binding', 'c-binding',
    'La plantilla describe qué se ve para cada estado y Angular se encarga de mantener el DOM sincronizado. Nunca se toca el DOM a mano.',
    '''<p>Con JavaScript «imperativo» hay que buscar los elementos (<code>getElementById</code>), crearlos, borrarlos y actualizarlos uno a uno, y es fácil que el DOM y los datos se desincronicen. Una plantilla <b>declarativa</b> (RA2, CE 2.b) describe el resultado deseado y deja el «cómo» al framework.</p>''',
    '''<p>Hay cuatro formas de conectar la clase con la plantilla, y cada una indica en qué dirección viaja el dato:</p>
<table class="tbl"><tr><th>Sintaxis</th><th>Dirección</th><th>Ejemplo en LogiTrack</th></tr>
<tr><td><code>{{ expr }}</code></td><td>clase → texto</td><td><code>{{ visiblePackages().length }} paquetes en cinta</code></td></tr>
<tr><td><code>[prop]="expr"</code></td><td>clase → propiedad</td><td><code>[color]="statusColor()"</code>, <code>[disabled]</code>, <code>[attr.aria-label]</code></td></tr>
<tr><td><code>(evento)="m()"</code></td><td>plantilla → clase</td><td><code>(statusChange)="onStatusChange($event)"</code>, <code>(click)="retry()"</code></td></tr>
<tr><td><code>[(ngModel)]</code></td><td>en los dos sentidos</td><td><code>[(ngModel)]="searchTerm"</code>, escrito directamente sobre un signal</td></tr></table>''',
    '''<p>La plantilla de la home combina los cuatro tipos con el control de flujo para cubrir todos los estados de la pantalla:</p>
<ol>
<li><b>Cargando</b> (spinner);</li>
<li><b>Error</b> (mensaje y «Reintentar»);</li>
<li><b>Modo demostración</b> (aviso y «Reconectar»);</li>
<li><b>Lista</b> (<code>@for</code>);</li>
<li><b>Vacío</b> (<code>@empty</code>).</li>
</ol>''',
    'Código completo de <code>home.page.html</code> (apartado 4.3.2), consola sin avisos y <code>strictTemplates</code>: el compilador comprueba los tipos de cada binding.',
    '''<p><b>Descartado: <code>*ngFor</code>/<code>*ngIf</code>.</b> Son directivas estructurales anteriores que necesitan importar <code>CommonModule</code> y no tienen bloque <code>@empty</code>. La rúbrica valora el «uso idiomático» del control de flujo moderno.</p>''',
    piezas=(
        pieza('@for … track', 'Repite un bloque por cada elemento. <code>track pkg.id</code> da a cada fila una identidad estable: cuando la lista cambia, Angular reutiliza los nodos existentes en lugar de destruirlos y recrearlos. Usar <code>track $index</code> o un campo repetido provocaría repintados innecesarios.'),
        pieza('@if / @else', 'Muestra u oculta un bloque. <code>@if (error(); as message)</code> guarda el valor en una variable local.'),
        pieza('@empty', 'Es la rama del <code>@for</code> que se pinta cuando la lista está vacía. Gracias a ella, el estado vacío no necesita un <code>@if</code> aparte.'),
        pieza('[class] y [color]', 'Son estilos dinámicos según el estado del paquete: <code>[class]="\'status-\' + pkg.status.toLowerCase()"</code> colorea el borde de la fila. El estado también se escribe con texto en la insignia, porque el color nunca puede ser la única pista (WCAG 1.4.1).'),
    )))

# ---------------------------------------------------------------- 4.1.6
add(concepto(
    '4.1.6', 'Componentes reutilizables: comunicación padre-hijo', 'c-componente',
    'El hijo recibe datos y emite intenciones, nada más. Quien decide qué hacer con esas intenciones es el padre.',
    '''<p>Sin componentes, cada pantalla repetiría el mismo HTML de la tarjeta, y un cambio de diseño habría que hacerlo en todos los sitios. Pero un componente que «hace demasiado» (por ejemplo, llamar a la base de datos) tampoco se puede reutilizar. El reto (RA3) es encapsular <b>la presentación</b> sin encapsular <b>la lógica de negocio</b>.</p>''',
    '''<p>El contrato del componente es su API pública: lo que recibe y lo que emite.</p>''',
    '''<p><code>PackageCardComponent</code> recibe el paquete, deriva con <code>computed</code> el texto y el color del estado, y, al pulsar ✓ o ✕, <b>solo emite</b> <code>{ id, newStatus }</code>. El padre traduce ese evento en una llamada al servicio:</p>''' + code('Integración en home.page.html y home.page.ts', '''<app-package-card [pkg]="pkg" (statusChange)="onStatusChange($event)"></app-package-card>

onStatusChange(change: StatusChange): void {
  void this.packageService.updateStatus(change.id, change.newStatus);
}''', small=True),
    'Tests de la tarjeta: pinta el código recibido por input, emite <code>{id, newStatus}</code> y no emite si el estado no cambia. Capturas antes y después en el apartado 4.3.3.',
    '''<p><b>Descartado: <code>newStatus: string</code></b>, que es lo que propone el enunciado. Se usó el tipo <code>PackageStatus</code>: así el compilador impide emitir un estado inexistente. Es un contrato más estricto sin coste alguno.</p>''',
    piezas=(
        pieza('input.required<T>()', 'Es un input basado en signal, obligatorio y tipado. El hijo lo lee como <code>pkg()</code> y no puede modificarlo, porque los datos pertenecen al padre.'),
        pieza('@Output() + EventEmitter', 'Es el canal de salida. El hijo hace <code>emit()</code> y el padre se entera con <code>(statusChange)</code>. Es el patrón Observer, sin que el hijo sepa quién escucha.'),
        pieza('Componente de presentación', 'No inyecta servicios. Por eso se puede reutilizar en un histórico, en el panel de un supervisor o en otra aplicación, y se prueba sin simular la red.'),
    )))

# ---------------------------------------------------------------- 4.1.7
add(concepto(
    '4.1.7', 'TypeScript estricto como contrato', 'c-ts',
    'Los tipos hacen que los estados imposibles no se puedan ni escribir: el error aparece al compilar, no delante del operario.',
    '''<p>JavaScript acepta <code>pkg.status = \'ROTO\'</code> o <code>pkg.weigth</code> (con una errata) sin quejarse, y el fallo aparece en producción. En una aplicación con varias capas, los tipos son el <b>contrato</b> entre ellas.</p>''',
    '''<p>La opción <code>"strict": true</code> activa todas las comprobaciones estrictas (<code>strictNullChecks</code>, <code>noImplicitAny</code>, etc.). <code>strictTemplates</code> extiende el tipado a las plantillas HTML.</p>''',
    code('src/app/models/package.model.ts (extracto)', '''export type PackagePriority = 'CRITICAL' | 'STANDARD' | 'LOW';
export type PackageStatus = 'IN_TRANSIT' | 'INSPECTED' | 'REJECTED';

export interface WarehousePackage {
  readonly id: string;
  readonly trackingCode: string;   // LTK-XXXX-ES
  readonly priority: PackagePriority;
  readonly status: PackageStatus;
  readonly timestamp: Date;
  // ...
}''', small=True) + '''<p>El mismo contrato se repite en la base de datos: <code>check (status in (\'IN_TRANSIT\', \'INSPECTED\', \'REJECTED\'))</code>. Es <b>defensa en profundidad</b>, porque aunque alguien se salte el frontend, la base de datos rechaza el valor.</p>''',
    '<code>tsconfig.json</code> con <code>strict</code> y <code>strictTemplates</code>. El build de producción compila sin errores ni avisos. En la Tarea 5, el compilador rechazó el código de la IA (TS2307, TS2339).',
    '''<p><b>Descartado: <code>enum</code> de TypeScript.</b> Los tipos unión de literales no generan código JavaScript, se escriben igual que los valores de la base de datos (<code>\'INSPECTED\'</code>) y se serializan a JSON sin conversión.</p>''',
    piezas=(
        pieza('Tipos unión literales', '<code>\'CRITICAL\' | \'STANDARD\' | \'LOW\'</code>: solo admiten esos tres valores, y el editor los autocompleta.'),
        pieza('readonly', 'Prohíbe modificar un paquete después de crearlo. Obliga a crear copias, que es lo que necesitan los signals (4.1.4).'),
        pieza('Record<K, V>', '<code>STATUS_LABEL: Record&lt;PackageStatus, string&gt;</code>: si mañana se añade un estado nuevo, el compilador avisa de que falta su texto y su color.'),
    )))

# ---------------------------------------------------------------- 4.1.8
add(concepto(
    '4.1.8', 'Persistencia: patrón Repository y Supabase', 'c-repository',
    'El servicio no sabe si los paquetes vienen de un array o de PostgreSQL: pide «dame los paquetes» a un contrato, igual que un DAO en Java.',
    '''<p>Con un array en memoria, los datos se pierden al recargar la página y cada tablet ve una lista distinta. Un almacén real necesita una <b>fuente de verdad compartida y persistente</b>: si un operario rechaza un paquete, el supervisor tiene que verlo. Montar un backend propio (API, base de datos y servidor) sería un proyecto en sí mismo.</p>''',
    '''<p>El acceso a datos se divide en dos niveles: el <b>patrón</b>, que aísla la aplicación, y el <b>servicio</b>, que guarda los datos.</p>''',
    code('src/app/services/package.repository.ts (contrato)', '''export abstract class PackageRepository {
  readonly mode: Signal<'online' | 'demo'> = signal<'online' | 'demo'>('online').asReadonly();
  abstract findAll(): Promise<WarehousePackage[]>;
  abstract updateStatus(id: string, status: PackageStatus): Promise<void>;
}''', small=True) + '''<p>Recorrido del dato en la carga inicial:</p>
<ol>
<li><code>PackageService</code> llama a <code>repository.findAll()</code>.</li>
<li><code>SupabasePackageRepository</code> hace <code>GET /rest/v1/warehouse_packages?select=…&amp;order=created_at.asc</code>.</li>
<li>PostgREST traduce la petición a SQL, PostgreSQL aplica RLS y devuelve JSON.</li>
<li>La función <code>toPackage()</code> convierte cada fila (<code>tracking_code</code>, <code>created_at</code> como texto) al modelo (<code>trackingCode</code>, <code>timestamp</code> como <code>Date</code>).</li>
<li>El servicio hace <code>_packages.set(...)</code> y la vista se repinta.</li>
</ol>''',
    'Migración <code>20261130100000_logitrack_packages.sql</code> aplicada con <code>supabase db push</code>, petición a la API REST desde la terminal y pestaña Red de DevTools con la llamada a Supabase (apartado 4.3.6).',
    '''<p><b>Alternativas descartadas:</b></p>
<ul>
<li><b>Seguir con el array.</b> Cumplía el enunciado, pero sin persistencia la app no sirve para un almacén real.</li>
<li><b>Backend propio en Spring Boot.</b> Da control total, pero añade un servidor que desplegar y mantener, y se sale del alcance de la actividad.</li>
<li><b>Firebase.</b> Es una alternativa equivalente, pero es NoSQL y no tiene SQL ni restricciones <code>check</code>.</li>
</ul>
<p>Supabase da PostgreSQL real con la API ya hecha, y el array no desaparece: pasa a ser <code>InMemoryPackageRepository</code> (tests y plan B).</p>''',
    piezas=(
        pieza('Repository (patrón)', 'Es un contrato con las operaciones del dominio (<code>findAll</code>, <code>updateStatus</code>) que oculta <b>cómo</b> y <b>dónde</b> se guardan los datos. Es el DAO de Java/JDBC: hoy la implementación es Supabase y mañana podría ser una API Spring, sin tocar el servicio.',
              rama('SupabasePackageRepository', 'Producción. Es el único fichero que conoce Supabase y los nombres de columna.'),
              rama('InMemoryPackageRepository', 'El array original congelado (<code>MOCK_PACKAGES</code>). Se usa en los tests y como plan B.'),
              rama('ResilientPackageRepository', 'Decorador que envuelve a los dos anteriores (ver 4.1.10).')),
        pieza('Supabase', 'Es un <i>Backend-as-a-Service</i> sobre PostgreSQL. Incluye la base de datos, autenticación, almacenamiento y una API generada automáticamente.',
              rama('PostgreSQL 17', 'Base de datos relacional: tipos, <code>unique</code>, <code>check</code> y transacciones.'),
              rama('PostgREST', 'Lee el esquema de la base de datos y expone cada tabla como un recurso REST: <code>GET</code> = SELECT, <code>PATCH</code> = UPDATE. No hay que escribir controladores.'),
              rama('supabase-js', 'Cliente que construye esas peticiones con una API fluida: <code>from(\'warehouse_packages\').update({ status }).eq(\'id\', id)</code>.')),
        pieza('Migraciones', 'El esquema se versiona como SQL en el repositorio <code>DI-supabase</code> y se aplica con <code>supabase db push</code>. Así la base de datos se puede reconstruir desde cero y cada cambio queda en el historial de Git, igual que el código.'),
    )))

# ---------------------------------------------------------------- 4.1.9
add(concepto(
    '4.1.9', 'Seguridad de datos: clave publishable, RLS y permisos por columna', 'c-rls',
    'La clave del frontend es pública a propósito. La seguridad no está en ocultarla, sino en lo que la base de datos permite hacer a quien la usa.',
    '''<p>Una SPA se descarga entera al navegador, así que cualquier clave que lleve el código la puede leer cualquiera con DevTools. Si esa clave diera acceso total, un usuario podría borrar todos los paquetes con una sola petición.</p>''',
    '''<p>Supabase separa dos tipos de clave y delega la autorización en PostgreSQL, que la comprueba en dos niveles: filas y columnas.</p>''',
    code('supabase/migrations/20261130100000_logitrack_packages.sql (seguridad)', '''alter table public.warehouse_packages enable row level security;

create policy "Leer paquetes" on public.warehouse_packages
  for select to anon, authenticated using (true);
create policy "Cambiar estado de paquetes" on public.warehouse_packages
  for update to anon, authenticated using (true) with check (true);

revoke insert, update, delete on public.warehouse_packages from anon, authenticated;
grant update (status) on public.warehouse_packages to anon, authenticated;''', 'txt', small=True) + '''<p>Resultado: con la clave pública <b>solo</b> se puede leer y cambiar el estado. Crear, borrar o modificar el código, el peso o el destino lo rechaza PostgreSQL, aunque alguien escriba la petición a mano.</p>''',
    'Pruebas desde la terminal con la clave pública (apartado 4.3.6): la lectura y el <code>PATCH</code> de <code>status</code> se aceptan, y el <code>PATCH</code> de <code>tracking_code</code>, el <code>POST</code> y el <code>DELETE</code> se rechazan.',
    '''<p><b>Descartado: exigir inicio de sesión.</b> Sería lo correcto con varios turnos y auditoría por operario, pero el enunciado no lo pide y complicaría el uso en la cinta. Queda como línea futura (apartado 6). Lo que <b>nunca</b> se haría es usar la clave <i>secret</i>/<i>service_role</i> en el frontend.</p>''',
    piezas=(
        pieza('Clave publishable', 'Rol <code>anon</code>. Está pensada para ir en el frontend (<code>environment.ts</code>). Solo puede hacer lo que permitan las políticas.'),
        pieza('Clave secret', 'Se salta RLS y solo debe usarse en un servidor. No aparece en ningún fichero del proyecto.'),
        pieza('RLS (Row Level Security)', 'Políticas por operación que deciden <b>qué filas</b> ve o modifica cada rol. Sin una política, la operación se deniega. Se usa <code>using (true)</code> porque todos los paquetes son visibles en la cinta.'),
        pieza('GRANT por columna', 'Decide <b>qué columnas</b> se pueden escribir. <code>grant update (status)</code> limita el <code>UPDATE</code> a la columna de estado, algo que RLS por sí solo no puede expresar.'),
        pieza('Restricciones check', 'El formato <code>LTK-XXXX-ES</code> (expresión regular), <code>weight_kg &gt; 0</code> y los valores válidos se validan en la propia base de datos.'),
    )))

# ---------------------------------------------------------------- 4.1.10
add(concepto(
    '4.1.10', 'Resiliencia: actualización optimista, timeout, plan B y keep-alive', 'c-resiliencia',
    'Una app que depende de la red tiene que decidir de antemano qué hace cuando la red falla. LogiTrack nunca se queda en blanco ni pierde un cambio sin avisar.',
    '''<p>Al pasar de un array a una base de datos remota aparecen fallos que antes no existían:</p>
<ul>
<li>la red puede ir lenta;</li>
<li>Supabase puede no responder;</li>
<li>el plan gratuito pausa el proyecto tras 7 días sin actividad (ocurrió durante el desarrollo);</li>
<li>un guardado puede fallar a medias.</li>
</ul>
<p>En una cinta transportadora, el operario no puede esperar a la red cada vez que toca un botón.</p>''',
    '''<p>Hay cuatro mecanismos y cada uno resuelve un fallo distinto:</p>''',
    code('src/app/services/package.service.ts · updateStatus (extracto)', '''const previousStatus = this._packages().find((p) => p.id === id)?.status;
if (!previousStatus) return false;
this.setStatusLocally(id, newStatus);               // 1. la UI cambia ya
try {
  await this.repository.updateStatus(id, newStatus); // 2. se guarda en Supabase
  return true;
} catch (e) {
  this.setStatusLocally(id, previousStatus);         // 3. rollback de ESE paquete
  this._error.set(e instanceof Error ? e.message : 'Error desconocido al guardar.');
  return false;
}''', small=True),
    'Tests: «deshace el cambio (rollback) y guarda el error si la BD falla», «expone el error si la carga inicial falla» y los tres tests de <code>ResilientPackageRepository</code>. Captura del modo demostración con Supabase caído y Lighthouse 100 en ese estado.',
    '''<p><b>Descartado: actualización pesimista</b>, es decir, esperar la confirmación del servidor antes de cambiar la pantalla. Es más simple, pero cada toque tarda lo que tarda la red. También se descartó <b>mostrar solo un error</b> si Supabase cae, porque el profesor o el operario verían una pantalla vacía. El plan B se avisa siempre con un banner: nunca se finge que los datos son reales.</p>''',
    piezas=(
        pieza('Actualización optimista', 'La interfaz aplica el cambio al instante y lo confirma después con el servidor. Si el servidor falla, se deshace (<i>rollback</i>) <b>solo ese paquete</b>, para no pisar otros cambios hechos mientras tanto.'),
        pieza('Timeout (8 s)', 'Una promesa sin límite puede quedarse colgada para siempre. <code>withTimeout()</code> compite contra un temporizador y, si gana el temporizador, convierte la espera en un error controlado.'),
        pieza('Plan B (patrón Decorator)', '<code>ResilientPackageRepository</code> cumple el mismo contrato y envuelve a Supabase. Si falla, sirve los datos en memoria y cambia <code>mode()</code> a <code>\'demo\'</code>. La home muestra un aviso con el botón «Reconectar».'),
        pieza('Keep-alive', 'Workflow de GitHub Actions (<code>supabase-keepalive.yml</code>) que hace una consulta de solo lectura cada lunes y jueves, para que el proyecto nunca llegue a los 7 días de inactividad.'),
    )))

# ---------------------------------------------------------------- 4.1.11
add(concepto(
    '4.1.11', 'Accesibilidad WCAG 2.1 nivel AA', 'c-wcag',
    'Accesible no significa «bonito para todos», significa que se puede usar sin ver bien, sin ratón y con guantes. Y que eso se puede medir.',
    '''<p>El operario trabaja con poca luz, con guantes y a veces con un lector de códigos o un teclado externo. Una interfaz que solo se entiende por colores, con botones pequeños o sin nombre, provoca errores de clasificación y excluye a personas con discapacidad visual o motora. WCAG es el estándar del W3C que convierte esto en criterios comprobables.</p>''',
    '''<p>WCAG se organiza en cuatro principios, conocidos como <b>POUR</b>. Cada uno tiene criterios de conformidad con nivel A, AA o AAA, y el enunciado exige el nivel <b>AA</b>.</p>''',
    '''<p>Criterios aplicados y su solución:</p>
<ul>
<li><b>4.1.2:</b> <code>[attr.aria-label]</code> en los botones de icono.</li>
<li><b>1.4.3:</b> contraste de 9,1:1 con el token <code>--lt-text-secondary</code>.</li>
<li><b>1.4.4:</b> viewport sin bloqueo de zoom.</li>
<li><b>2.4.7:</b> anillo de foco visible.</li>
<li><b>2.5.5:</b> objetivos táctiles de 48 px, pensados para usar con guantes.</li>
<li><b>4.1.3:</b> <code>role="status"</code> y <code>aria-live</code> en el contador y en los avisos de carga y modo demo, y <code>role="alert"</code> en los errores.</li>
</ul>''',
    'Lighthouse: de 84 a 100/100 (apartado 4.3.4), el pipeline exige 100 en cada PR, y también 100 con Supabase caído y el banner de modo demo visible.',
    '''<p><b>Descartado: dar por válido el 100 de Lighthouse.</b> La herramienta solo detecta una parte de los problemas. El foco visible y el tamaño táctil se revisaron a mano porque Lighthouse no los comprueba.</p>''',
    piezas=(
        pieza('Perceptible', 'El contenido se puede percibir: contraste, alternativas al color y texto ampliable.'),
        pieza('Operable', 'Se puede usar con teclado y con objetivos táctiles suficientes, y el foco es visible.'),
        pieza('Comprensible', 'Idioma declarado (<code>lang="es"</code>), mensajes claros y comportamiento predecible.'),
        pieza('Robusto', 'Las tecnologías de asistencia entienden cada control: nombre, función y valor (ARIA).'),
        pieza('Lighthouse', 'Auditoría automática basada en axe-core. Da una puntuación de 0 a 100 y la lista de elementos que fallan.'),
    )))

# ---------------------------------------------------------------- 4.1.12
add(concepto(
    '4.1.12', 'RxJS, suscripciones y fugas de memoria (auditoría de IA)', 'c-rxjs',
    'RxJS sirve para gestionar el tiempo y la asincronía, y los signals para el estado. Cada .subscribe() abre una suscripción que alguien tiene que cerrar.',
    '''<p>Un <code>Observable</code> es un flujo de valores en el tiempo: teclas, respuestas HTTP o eventos de un websocket. Al suscribirse, se registra un <i>callback</i> que sigue vivo mientras la suscripción no se cancele. Si el componente se destruye y nadie la cancela, el callback mantiene referencias al componente en memoria, lo que se conoce como <b>fuga de memoria</b>, y sigue ejecutándose sobre una vista que ya no existe.</p>''',
    '''<p>La IA propuso la cadena clásica de operadores para la búsqueda. Estas son sus piezas y la alternativa moderna de cada una:</p>''',
    '''<p>El filtrado de LogiTrack es <b>local y síncrono</b> (de 8 a 200 elementos), así que no hay ninguna operación asíncrona que cancelar. La solución final usa <code>[debounce]="250"</code> del <code>ion-searchbar</code> y dos <code>computed</code>, sin ningún <code>subscribe()</code>. La fuga de memoria no se evita con disciplina, sino que <b>no puede existir</b> porque no hay suscripción.</p>''',
    'Análisis crítico, diff y tests en el apartado 4.3.5. Respuesta completa de la IA en el Anexo 8.1.',
    '''<p><b>Cuándo sí se usaría RxJS:</b> si la búsqueda fuera contra una API (<code>toObservable(term).pipe(debounceTime(300), distinctUntilChanged(), switchMap(...))</code> convertido con <code>toSignal()</code>). En LogiTrack, las llamadas a Supabase son peticiones únicas, para las que basta con <code>async/await</code>.</p>''',
    piezas=(
        pieza('debounceTime(ms)', 'Espera a que el usuario deje de teclear. → El atributo <code>[debounce]</code> de Ionic hace lo mismo en el origen.'),
        pieza('distinctUntilChanged()', 'Ignora valores repetidos. → <code>computed</code> no propaga si el valor no cambia.'),
        pieza('switchMap()', 'Cancela la petición anterior cuando llega una nueva. → No aplica: no hay petición por cada tecla.'),
        pieza('takeUntilDestroyed()', 'Cancela la suscripción al destruirse el componente. → No hace falta porque no hay suscripción. Era lo que <b>le faltaba</b> al código de la IA.'),
    )))

# ---------------------------------------------------------------- 4.1.13
add(concepto(
    '4.1.13', 'Contenedores y AWS emulado (Docker + LocalStack)', 'c-docker',
    'Un contenedor empaqueta la app con todo lo que necesita para ejecutarse. «En mi máquina funciona» pasa a ser «en cualquier máquina funciona igual».',
    '''<p>La app compilada es un conjunto de ficheros estáticos que necesita un servidor web bien configurado: sin la reescritura de rutas de una SPA, recargar <code>/home</code> da error 404. Configurar ese servidor a mano en cada equipo es lento y propenso a errores. Además, practicar un despliegue en AWS real requiere una cuenta y cuesta dinero.</p>''',
    '''<p>Docker construye imágenes a partir de un <code>Dockerfile</code>, y <code>docker compose</code> levanta varios contenedores conectados por una red privada.</p>''',
    '''<p>Un solo comando, <code>docker compose up --build</code>, construye la app, la sirve en http://localhost:8080 y la publica en un bucket S3 emulado. La versión de LocalStack está fijada a la 4.14 porque <code>latest</code> exige licencia desde 2026.</p>''',
    'Capturas de <code>docker compose</code>, de los smoke tests y de la app servida desde nginx y desde S3 (apartado 4.3.8).',
    '''<p><b>Descartado: desplegar en AWS real.</b> Supone coste, credenciales y riesgo de dejar recursos encendidos. LocalStack reproduce la misma API de S3 en local y en el pipeline, sin cuenta.</p>''',
    piezas=(
        pieza('Multi-etapa', 'La etapa <code>build</code> (node:24-alpine) compila, y la etapa <code>web</code> copia solo <code>www/</code> a nginx. La imagen final (94 MB) no lleva Node ni <code>node_modules</code>.'),
        pieza('nginx', 'Hace la reescritura SPA (<code>try_files … /index.html</code>), guarda en caché durante un año los ficheros con hash, sirve <code>index.html</code> sin caché y añade cabeceras de seguridad.'),
        pieza('LocalStack', 'Emulador de los servicios de AWS. Se usa el modo <i>static website</i> de S3, que es el despliegue típico de una SPA.'),
        pieza('healthcheck + depends_on', 'Garantizan el orden de arranque: la subida a S3 espera a que LocalStack esté sano.'),
    )))

# ---------------------------------------------------------------- 4.1.14
add(concepto(
    '4.1.14', 'Integración y despliegue continuos (CI/CD) con GitHub Actions y Vercel', 'c-cicd',
    'Cada cambio pasa por las mismas comprobaciones automáticas antes de llegar a producción. Si algo baja la calidad, el PR se queda en rojo.',
    '''<p>Si las comprobaciones (tests, lint, accesibilidad) dependen de que alguien se acuerde de ejecutarlas, tarde o temprano se olvidan. Y si desplegar es un proceso manual, producción acaba sin coincidir con el repositorio.</p>''',
    '''<p><b>CI</b> (integración continua) verifica cada <i>push</i> o PR. <b>CD</b> (despliegue continuo) publica automáticamente lo que llega a <code>main</code>.</p>''',
    '''<p>El flujo completo de un cambio:</p>
<ol>
<li>Rama <code>feature/*</code>.</li>
<li>PR hacia <code>main</code>: GitHub Actions ejecuta los tres trabajos y Vercel genera una URL de previsualización.</li>
<li>Revisión y <i>merge</i>.</li>
<li>Vercel publica en https://di-logitrack-express.vercel.app.</li>
</ol>''',
    'Ficheros <code>.github/workflows/ci-cd.yml</code> y <code>supabase-keepalive.yml</code>, ejecuciones en GitHub Actions y despliegue en Vercel (apartado 4.3.9).',
    '''<p><b>Descartado: desplegar solo con <code>vercel deploy</code> desde el ordenador.</b> Era como se hizo al principio. Funciona, pero nada garantiza que lo publicado coincida con <code>main</code> ni que haya pasado los tests. Por eso se conectó el proyecto de Vercel al repositorio de GitHub.</p>''',
    piezas=(
        pieza('calidad', 'Ejecuta <code>npm ci</code>, lint, tests y build, y guarda <code>www/</code> como artefacto para los siguientes trabajos.'),
        pieza('accesibilidad', 'Lighthouse CI sobre ese artefacto. <b>Falla si Accesibilidad es menor que 100.</b>'),
        pieza('docker-aws', 'Levanta el compose completo y hace los smoke tests contra nginx y contra el S3 emulado.'),
        pieza('Vercel (integración Git)', 'Cada PR genera una URL de previsualización y cada merge en <code>main</code> publica en producción. Usa <code>vercel.json</code> con la misma reescritura SPA y las mismas cabeceras que nginx.'),
    )))


def html():
    return ''.join(T)
