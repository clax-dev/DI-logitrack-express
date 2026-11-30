// Auditoría Lighthouse (móvil) y guarda informe HTML + JSON + resumen de fallos de accesibilidad.
// uso: node lh.mjs <url> <prefijo-salida> [patrón-url-a-bloquear]
import fs from 'node:fs';
import * as chromeLauncher from 'chrome-launcher';
import lighthouse from 'lighthouse';

const [, , url, prefix, block] = process.argv;
const chrome = await chromeLauncher.launch({ chromeFlags: ['--headless=new', '--lang=es-ES'] });
const result = await lighthouse(url, {
  port: chrome.port,
  output: ['html', 'json'],
  locale: 'es',
  // con bloqueo se espera a que la app pase a modo demo (timeout de 8 s) antes de auditar
  ...(block ? { blockedUrlPatterns: [block], pauseAfterLoadMs: 12000, networkQuietThresholdMs: 12000 } : {}),
  onlyCategories: ['accessibility', 'best-practices', 'performance', 'seo'],
});
fs.writeFileSync(`${prefix}.html`, result.report[0]);
fs.writeFileSync(`${prefix}.json`, result.report[1]);
const lhr = result.lhr;
for (const [k, c] of Object.entries(lhr.categories)) console.log(k, Math.round(c.score * 100));
for (const ref of lhr.categories.accessibility.auditRefs) {
  const a = lhr.audits[ref.id];
  if (a.score !== null && a.score < 1 && ref.weight > 0) {
    console.log(`\nFAIL ${a.id}: ${a.title}`);
    for (const it of a.details?.items ?? []) console.log('   -', it.node?.snippet?.slice(0, 160), '|', it.node?.explanation?.split('\n')[1] ?? '');
  }
}
await chrome.kill();
