// Captura rápida de la app en viewport móvil + log de consola.
// uso: node shot.mjs <url> <out.png> [acciones-json]
import { chromium, devices } from 'playwright-core';

const [, , url, out, actionsJson] = process.argv;
const browser = await chromium.launch({ channel: 'chrome' });
const ctx = await browser.newContext({ ...devices['Pixel 7'] });
const page = await ctx.newPage();
const logs = [];
page.on('console', (m) => logs.push(`[${m.type()}] ${m.text()}`));
page.on('pageerror', (e) => logs.push(`[pageerror] ${e.message}`));
await page.goto(url, { waitUntil: 'networkidle' });
await page.waitForTimeout(1200);
for (const a of JSON.parse(actionsJson || '[]')) {
  if (a.click) await page.locator(a.click).first().click();
  if (a.fill) await page.locator(a.fill).first().fill(a.value);
  if (a.type) await page.keyboard.type(a.value, { delay: 60 });
  if (a.wait) await page.waitForTimeout(a.wait);
}
await page.waitForTimeout(600);
await page.screenshot({ path: out });
console.log(logs.join('\n') || '(consola vacía)');
await browser.close();
