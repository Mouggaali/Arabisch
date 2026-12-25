// Test een blok lessen in Chromium op de gebouwde versie (dist/): goed, fout, weergave op 375 px en resten van mini-opmaak.
// Gebruik: node tools/build-dist.mjs, dan node tools/test-blok.mjs da-j1-p1-l02 da-j1-p1-l03 …   (schermafdrukken: DARB_SHOTS=<map>)
import { spawn } from 'node:child_process';
import { chromium } from '@playwright/test';
const ids = process.argv.slice(2), PORT = Number(process.env.DARB_PORT) || 4175, shots = process.env.DARB_SHOTS;
const server = spawn(process.execPath, ['tools/serve.mjs', String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
await new Promise((ok) => server.stdout.once('data', ok));
const browser = await chromium.launch();
let bad = 0;
const report = (ok, text) => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'FOUT', text); };

async function one(id) {
  const ctx = await browser.newContext({ viewport: { width: 375, height: 812 }, serviceWorkers: 'block' });
  const page = await ctx.newPage(), errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  await page.addInitScript((c) => { sessionStorage.setItem('darb.gekozen', '1'); localStorage.setItem('darb.cursus', c); }, id.startsWith('da-') ? 'darija' : 'fusha');
  await page.goto(`http://127.0.0.1:${PORT}/#/vandaag`);
  await page.locator('.hero-today').waitFor({ timeout: 30_000 });
  for (const part of ['woorden', 'grammatica', 'oefeningen', 'toets']) {
    await page.evaluate((h) => { location.hash = h; }, `#/les/${id}/${part}`);
    await page.waitForTimeout(600);
    await page.waitForFunction(() => { const t = document.querySelector('main#view').innerText; return t.length > 40 && !/Laden…/.test(t); }, null, { timeout: 15_000 }).catch(() => {});
    const r = await page.evaluate(() => { const t = document.querySelector('main#view').innerText; return { t, wide: document.documentElement.scrollWidth - innerWidth, tabel: [...document.querySelectorAll('.table-scroll')].map((x) => x.scrollWidth - x.clientWidth).filter((n) => n > 1) }; });
    const rest = r.t.match(/.{0,20}(\*|\{ar\||\{tr\||«|»|undefined|\[object).{0,20}/);
    report(!rest && r.wide <= 0 && !r.tabel.length && !/Laden…|ging iets mis/.test(r.t) && r.t.length > 40, `${id} ${part}${rest ? ' rest: ' + rest[0] : ''}${r.wide > 0 ? ' te breed: ' + r.wide : ''}${r.tabel.length ? ' tabel te breed: ' + r.tabel : ''}`);
    if (shots) await page.screenshot({ path: `${shots}/${id}-${part}.png`, fullPage: true });
  }
  for (const fn of ['run', 'runFout']) {
    const out = await page.evaluate(async ([fn, id]) => (await import('/tools/selftest.js'))[fn]([id]), [fn, id]);
    report(fn === 'run' ? out.trim().split('\n').length === 1 && /100%/.test(out) : /afwijkingen: 0$/.test(out), `${id} ${fn}: ${out}`);
  }
  report(!errors.length, `${id} console ${errors.join(' | ')}`);
  await ctx.close();
}
try {
  const queue = ids.slice();
  await Promise.all([0, 1, 2].map(async () => { for (let id; (id = queue.shift());) await one(id).catch((e) => report(false, `${id} ${e.message}`)); }));
} finally { await browser.close(); server.kill(); }
console.log(bad ? `${bad} fouten` : 'Blok in orde.');
process.exitCode = bad ? 1 : 0;
