// Captura de una página pública (p. ej. la ejecución de GitHub Actions) en escritorio.
// uso: node gh-shot.mjs <url> <out.png>
import { chromium } from 'playwright-core';
const [, , url, out] = process.argv;
const b = await chromium.launch({ channel: 'chrome' });
const p = await b.newPage({ viewport: { width: 1400, height: 820 }, deviceScaleFactor: 1.25, locale: 'es-ES', colorScheme: 'light' });
await p.goto(url, { waitUntil: 'networkidle' });
await p.waitForTimeout(2000);
await p.screenshot({ path: out });
await b.close();
console.log('ok', out);
