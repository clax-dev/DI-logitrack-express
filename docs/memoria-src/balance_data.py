# Rama ⑥ de cada concepto de 4.1: por qué es más eficiente + pros y contras.
from arbol import balance

BALANCE = {
    '4.1.1': balance(
        'Se escribe una vez y se despliega en todas partes. La misma <i>build</i> se sirve en Docker, S3 y Vercel, y se podría empaquetar para Android sin reescribir nada.',
        ['Un solo código y un solo equipo.', 'Funciona en navegador, tablet y móvil.', 'Encaja con el Angular del módulo.'],
        ['Algo menos de rendimiento que el nativo, porque corre dentro de un WebView.', 'Las animaciones complejas o los juegos van peor.', 'Para el hardware avanzado depende de plugins.']),
    '4.1.2': balance(
        'Hay menos ficheros, las dependencias se ven en el propio componente y el <i>tree-shaking</i> deja fuera del bundle lo que no se importa. Cambiar de base de datos o de entorno es cambiar <b>una línea</b> en <code>main.ts</code>, y los tests usan la versión en memoria, sin red y más rápidos.',
        ['Componentes autocontenidos.', 'Bundle más pequeño.', 'Inversión de dependencias (la D de SOLID): se prueba sin red.'],
        ['Mucho material antiguo usa <code>NgModule</code>.', 'Los <code>imports: [...]</code> se repiten en cada componente.', 'Hay que entender tokens y <code>useExisting</code>/<code>useClass</code>.']),
    '4.1.3': balance(
        'Cada cambio toca una sola capa. Se comprobó con el cambio de fuente de datos: del array a PostgreSQL <b>sin tocar</b> la tarjeta ni el filtro.',
        ['Se sabe dónde está cada cosa.', 'Cada capa se prueba de forma aislada.', 'El estado solo cambia en un sitio, así que siempre se sabe quién lo cambió.'],
        ['Más ficheros para una app pequeña.', 'Exige disciplina para respetar las capas.']),
    '4.1.4': balance(
        'El repintado es quirúrgico: al marcar un paquete solo cambian su tarjeta y el contador, no se revisa todo el árbol como con zone.js. Además se elimina la librería zone.js del bundle. La comparación por referencia de datos inmutables es una sola operación.',
        ['Más rápido y predecible.', 'Se sabe qué disparó cada repintado.', 'El estado derivado (<code>computed</code>) se actualiza solo.'],
        ['Un dato guardado en una variable normal tras un <code>await</code> <b>no repinta</b>.', 'Es una API nueva y hay poca documentación todavía.', 'La inmutabilidad crea objetos nuevos, algo irrelevante con 8 a 200 paquetes.']),
    '4.1.5': balance(
        '<code>@for … track pkg.id</code> reutiliza los nodos del DOM en lugar de destruirlos y recrearlos, y Angular mantiene el DOM sincronizado sin tocarlo a mano. <code>@empty</code> evita un <code>@if</code> extra.',
        ['Plantilla legible, que describe cada estado.', 'Con <code>strictTemplates</code>, el compilador comprueba los tipos de los bindings.', 'No necesita importar <code>CommonModule</code>.'],
        ['Sintaxis nueva: los apuntes y los PDF usan <code>*ngFor</code>/<code>*ngIf</code>.', 'Un <code>track</code> mal elegido (<code>$index</code>) provoca repintados innecesarios.']),
    '4.1.6': balance(
        'La tarjeta se reutiliza en cualquier pantalla y, con <code>OnPush</code>, Angular solo la revisa cuando cambia su <i>input</i>.',
        ['Reutilizable en otras pantallas o apps.', 'Se prueba sin red ni servicios.', 'Cumple el «totalmente desacoplado» de la rúbrica (RA3).'],
        ['El padre tiene que hacer de intermediario.', 'Con muchos niveles, los eventos tienen que subir uno a uno (<i>prop drilling</i>).']),
    '4.1.7': balance(
        'Los errores aparecen al compilar, no delante del operario. Los tipos unión no generan código JavaScript y se escriben igual que los valores de la base de datos.',
        ['Los estados imposibles no compilan.', 'Autocompletado en el editor.', 'Con <code>Record</code>, el compilador avisa si falta el texto o el color de un estado.'],
        ['Compilador más exigente: más errores al principio.', 'El contrato se repite en los <code>check</code> de SQL, aunque es una defensa en profundidad buscada.']),
    '4.1.8': balance(
        'Da base de datos relacional y API REST <b>sin escribir backend</b>. El Repository permite cambiar a otra fuente, como una API Spring, <b>añadiendo una clase</b> sin tocar el resto, y el esquema se versiona como migraciones SQL.',
        ['SQL real con restricciones (<code>unique</code>, <code>check</code>).', 'Muy rápido de montar.', 'Los tests no usan red (<code>InMemoryPackageRepository</code>).'],
        ['El plan gratuito <b>se pausa tras 7 días</b> sin actividad (ocurrió durante el desarrollo).', 'Dependencia de un proveedor externo.', 'Más clases que un CRUD directo.']),
    '4.1.9': balance(
        'La seguridad no depende de ocultar nada: aunque alguien copie la clave desde DevTools, PostgreSQL solo le deja leer y cambiar <code>status</code>. Se consigue sin login, así que el operario no pierde tiempo en la cinta.',
        ['Seguridad en el servidor, imposible de saltar desde el cliente.', 'Sin pantalla de login que entorpezca el trabajo.', 'Las reglas se versionan en la migración.'],
        ['Sin login no se audita qué operario hizo cada cambio.', 'Cualquiera con la URL puede cambiar estados.']),
    '4.1.10': balance(
        'La espera percibida es de 0 ms en cada toque, porque la pantalla no espera a la red. El timeout evita esperas infinitas y el keep-alive ataca la causa raíz, la pausa del proyecto.',
        ['Respuesta inmediata en la cinta.', 'El rollback por paquete no pisa otros cambios.', 'La app nunca se queda en blanco y siempre avisa del modo demo.'],
        ['Durante milisegundos la pantalla muestra algo aún no guardado.', 'En modo demo los cambios <b>no se guardan</b>.', 'Lighthouse puntúa peor el rendimiento en modo demo (≈ 40) por la espera de 8 s.']),
    '4.1.11': balance(
        'Al ser una regla del pipeline, las regresiones, que vienen de detalles pequeños como una opacidad o el viewport, se detectan en cada PR y no el día de la entrega.',
        ['La calidad se mantiene sola.', 'Evidencia objetiva y repetible.', 'Mejora el uso para todos: guantes, poca luz, teclado.'],
        ['La herramienta también se equivoca (falso 96 por el banner, ver 4.3.6).', 'El foco visible y el tamaño táctil se revisan a mano.']),
    '4.1.12': balance(
        '<code>computed</code> es perezoso y memoizado: no recalcula si nada cambió. Además, sin suscripción, la fuga de memoria no puede existir. Compilar el código de la IA convirtió una sospecha en evidencia en segundos.',
        ['Menos código y nada que desuscribir.', 'Reaccionó sola a los datos de Supabase.', 'Función pura que se prueba sin Angular.'],
        ['No sirve para flujos asíncronos complejos (cancelar HTTP, websockets): ahí RxJS sigue siendo la herramienta adecuada.']),
    '4.1.13': balance(
        'Un solo comando reproduce el despliegue en cualquier máquina. La imagen final (94 MB) solo lleva nginx y los estáticos, sin Node ni <code>node_modules</code>.',
        ['Reproducible y gratis.', 'El mismo entorno en local y en el CI.', 'Practica el despliegue típico de una SPA en AWS sin riesgo.'],
        ['LocalStack <code>latest</code> exige licencia, así que la versión está fijada a la 4.14.', 'El emulador no es idéntico al 100 % a AWS.']),
    '4.1.14': balance(
        'Producción coincide siempre con <code>main</code> y siempre ha pasado los tests, sin depender de que alguien se acuerde de comprobarlo.',
        ['Nada llega a producción sin verificarse.', 'URL de previsualización por cada PR.', 'El historial de ejecuciones sirve de evidencia.'],
        ['Unos 2 minutos de pipeline por PR.', 'Más configuración inicial (YAML).']),
}
