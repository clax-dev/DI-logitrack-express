// Capturas del informe HTML de Lighthouse.
// uso: node lh-shot.mjs <informe.html> <prefijo-png>
//  -scores.png : cabecera con las 4 puntuaciones
//  -a11y.png   : categoría Accesibilidad con los fallos (plegados)
//  -<id>.png   : detalle desplegado de cada auditoría fallida (button-name, color-contrast, meta-viewport)
import { chromium } from 'playwright-core';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const [, , report, prefix] = process.argv;
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1000, height: 900 }, deviceScaleFactor: 1.5 });
await page.goto(pathToFileURL(path.resolve(report)).href);
await page.waitForTimeout(1500);
const failed = await page.evaluate(() => {
  document.querySelectorAll('.lh-sticky-header, .lh-topbar').forEach((e) => e.remove());
  const cat = document.querySelector('#accessibility')?.closest('.lh-category') ?? document.querySelector('.lh-category');
  cat.id = 'a11y-cat';
  cat.querySelectorAll('.lh-clump').forEach((c) => c.remove());
  return [...cat.querySelectorAll('.lh-audit--fail')].map((a) => a.id);
});
await page.locator('.lh-scores-header').first().screenshot({ path: `${prefix}-scores.png` });
await page.locator('#a11y-cat').screenshot({ path: `${prefix}-a11y.png` });
for (const id of failed) {
  await page.evaluate((id) => {
    const a = document.getElementById(id);
    a.querySelector('details').open = true;
    // limitar a las 5 primeras filas para que quepa en la memoria
    a.querySelectorAll('tbody').forEach((tb) => [...tb.children].slice(5).forEach((r) => r.remove()));
  }, id);
  await page.locator(`[id="${id}"]`).screenshot({ path: `${prefix}-${id}.png` });
}
await browser.close();
console.log('ok', failed.join(','));
