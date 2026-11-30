// Abre Chrome real con DevTools acoplado y hace captura de PANTALLA (ventana completa).
// uso: node devtools-shot.mjs <url> <out.png> [acciones-json] [panel]
import { chromium } from 'playwright-core';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [, , url, out, actionsJson, panel = 'console'] = process.argv;
const here = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const profile = path.join(here, 'chrome-profile');
fs.rmSync(profile, { recursive: true, force: true });
fs.mkdirSync(path.join(profile, 'Default'), { recursive: true });
const s = (v) => JSON.stringify(v);
const prefs = {
  devtools: {
    preferences: {
      currentDockState: s('right'),
      'panel-selected-tab': s(panel),
      'panel-selectedTab': s(panel),
      'emulation.show-device-mode': 'true',
      'emulation.showDeviceMode': 'true',
      'emulation.device-mode-value': s({ device: 'Pixel 7', orientation: 'vertical', mode: 'default' }),
      'inspector-view.split-view-state': s({ vertical: { size: 760 } }),
      'inspectorView.splitViewState': s({ vertical: { size: 760 } }),
      'drawer-view-selected-tab': s('console-view'),
      'console.show-settings-toolbar': 'false',
      'ui-theme': s('dark'),
      'help.show-release-note': 'false',
      'help.release-note-version-seen': '999',
      'disable-self-xss-warning': 'true',
      language: s('es'),
      'emulation.device-width': s(412),
      'emulation.device-height': s(915),
      'emulation.device-scale': s(2.625),
      'emulation.device-ua': s('mobile'),
      'inspector.drawer-split-view-state': s({ horizontal: { size: 300, showMode: 'Both' } }),
      'inspector-view.drawer-split-view-state': s({ horizontal: { size: 300, showMode: 'Both' } }),
      'inspectorView.drawerSplitViewState': s({ horizontal: { size: 300, showMode: 'Both' } }),
      'drawer-view-tab-order': s({ 'console-view': 10 }),
    },
  },
};
fs.writeFileSync(path.join(profile, 'Default', 'Preferences'), JSON.stringify(prefs));

const W = 1600, H = 980;
const ctx = await chromium.launchPersistentContext(profile, {
  channel: 'chrome',
  headless: false,
  devtools: true,
  viewport: null,
  args: [`--window-size=${W},${H}`, '--window-position=0,0', '--lang=es-ES', '--no-first-run', '--disable-infobars', '--auto-open-devtools-for-tabs'],
  ignoreDefaultArgs: ['--enable-automation', '--no-sandbox'],
});
const page = ctx.pages()[0] ?? (await ctx.newPage());
await page.goto(url, { waitUntil: 'networkidle' });
await page.waitForTimeout(2500);
for (const a of JSON.parse(actionsJson || '[]')) {
  if (a.click) await page.locator(a.click).first().click();
  if (a.fill) await page.locator(a.fill).first().fill(a.value);
  if (a.type) await page.keyboard.type(a.value, { delay: 80 });
  if (a.eval) await page.evaluate(a.eval);
  if (a.reload) await page.reload({ waitUntil: 'networkidle' });
  if (a.wait) await page.waitForTimeout(a.wait);
}
await page.bringToFront();
await page.waitForTimeout(1500);
const title = await page.title();
execFileSync('powershell', ['-NoProfile', '-File', path.join(here, 'capture.ps1'), title, out]);
await ctx.close();
console.log('ok', out);
