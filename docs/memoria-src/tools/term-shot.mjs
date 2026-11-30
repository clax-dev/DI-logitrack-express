// Renderiza la salida REAL de un comando (fichero de log) como ventana de terminal PowerShell y la captura.
// uso: node term-shot.mjs <spec.json>   spec = [{ out, title, blocks:[{cmd, log, maxLines?, tail?}] }]
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const specs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const clean = (s) =>
  s.replace(/^\uFEFF/, '').replace(/\x1b\[[0-9;]*[A-Za-z]/g, '').replace(/\[(?:\d+;?)+m/g, '').replace(/\r(?!\n)/g, '\n').replace(/\r\n/g, '\n');
const colorize = (l) => {
  const e = esc(l);
  if (/error|✖|FAIL/i.test(l)) return `<span class="r">${e}</span>`;
  if (/warn/i.test(l)) return `<span class="y">${e}</span>`;
  if (/✔|√|passed|OK\]|complete|Healthy|Started|Created|Built|ready|200|100|All files pass|✓/i.test(l)) return `<span class="g">${e}</span>`;
  if (/^(CREATE|UPDATE)/.test(l)) return `<span class="g">${e}</span>`;
  return e;
};
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1100, height: 400 }, deviceScaleFactor: 1.5 });
for (const spec of specs) {
  let body = '';
  for (const b of spec.blocks) {
    let lines = b.text ?? clean(fs.readFileSync(b.log, 'utf8'));
    lines = lines.split('\n');
    if (b.grepOut) lines = lines.filter((l) => !new RegExp(b.grepOut).test(l));
    if (b.tail) lines = lines.slice(-b.tail);
    if (b.maxLines && lines.length > b.maxLines) lines = [...lines.slice(0, b.maxLines), `… (${lines.length - b.maxLines} líneas más)`];
    const prompt = b.prompt ?? `PS ${b.cwd ?? 'C:\\DAM\\Segundo\\DI\\Actividades_Individuales\\logitrack-express'}>`;
    body += `<div><span class="p">${esc(prompt)}</span> <span class="c">${esc(b.cmd)}</span></div>`;
    body += lines.map((l) => `<div>${colorize(l) || '&nbsp;'}</div>`).join('');
  }
  await page.setContent(`<!doctype html><meta charset="utf-8"><style>
    body{margin:0;background:#f3f3f3;padding:12px;font-family:'Segoe UI',sans-serif}
    .win{background:#0c0c0c;border-radius:8px;overflow:hidden;box-shadow:0 4px 16px #0004;width:1060px}
    .bar{background:#202020;color:#ddd;font-size:13px;padding:8px 14px;display:flex;gap:10px;align-items:center}
    .tab{background:#0c0c0c;padding:4px 12px;border-radius:6px 6px 0 0}
    pre{margin:0;padding:12px 16px;color:#cccccc;font:13px/1.45 'Cascadia Mono','Consolas',monospace;white-space:pre-wrap;word-break:break-all}
    .p{color:#e5e5e5}.c{color:#f9f1a5}.g{color:#16c60c}.y{color:#f9f1a5}.r{color:#e74856}
  </style><div class="win"><div class="bar"><span class="tab">⚡ ${esc(spec.title ?? 'Windows PowerShell')}</span></div><pre>${body}</pre></div>`);
  await page.locator('.win').screenshot({ path: spec.out });
  console.log('ok', spec.out);
}
await browser.close();
