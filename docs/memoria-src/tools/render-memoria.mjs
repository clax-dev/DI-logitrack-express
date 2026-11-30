// memoria.html -> PDF con cabecera (logo Nebrija) y nº de página, como la plantilla.
// uso: node render-memoria.mjs <memoria.html> <salida.pdf>
import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const here = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const [, , htmlIn, out] = process.argv;
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(here, '..', 'neb', 'p1_0.png')).toString('base64');

const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage();
await page.goto(pathToFileURL(path.resolve(htmlIn)).href, { waitUntil: 'load' });
await page.pdf({
  path: out,
  format: 'A4',
  preferCSSPageSize: true,
  printBackground: true,
  displayHeaderFooter: true,
  // logo en la misma posición que la plantilla (x 396–550 pt, y 30–90 pt)
  headerTemplate: `<div style="width:100%;height:100%;position:relative;-webkit-print-color-adjust:exact">
      <img src="${logo}" style="position:absolute;left:396pt;top:30pt;width:154pt;height:60pt"></div>`,
  footerTemplate: `<div style="width:100%;font:10pt Calibri,Arial;text-align:right;padding-right:45pt;padding-bottom:18pt">
      <span class="pageNumber"></span></div>`,
  outline: true,
  tagged: true,
});
await browser.close();
console.log('pdf ok', out);
