import { chromium } from 'playwright-core'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const b = await chromium.launch({ channel: 'chrome' }); const p = await b.newPage();
await p.goto(pathToFileURL(path.resolve('../lh/inicial.html')).href); await p.waitForTimeout(1500);
console.log(await p.evaluate(() => {
  const sticky=[...document.querySelectorAll('[class*=sticky]')].map(e=>e.className).slice(0,5);
  const fails=[...document.querySelectorAll('[id="button-name"],[id="color-contrast"]')].map(e=>e.tagName+' '+e.className+' | first child: '+e.firstElementChild?.tagName);
  return JSON.stringify({sticky,fails});
}));
await b.close();
