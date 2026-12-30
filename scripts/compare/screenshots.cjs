const { chromium } = require('@playwright/test');
const fs = require('fs');
const [base, out, indexFile] = process.argv.slice(2);
const idx = JSON.parse(fs.readFileSync(indexFile));
const paths = Object.keys(idx).filter(p => (idx[p].ctype || '').includes('html'));
(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  for (const [name, vp] of [['d', { width: 1280, height: 800 }], ['m', { width: 390, height: 844 }]]) {
    const ctx = await browser.newContext({ viewport: vp, reducedMotion: 'reduce' });
    await ctx.route(/googletagmanager|google-analytics|usefathom|facebook|doubleclick/, r => r.abort());
    const page = await ctx.newPage();
    const errs = [];
    page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    page.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_FAILED|net::/.test(m.text())) errs.push('console: ' + m.text().slice(0, 200)); });
    fs.mkdirSync(`${out}/${name}`, { recursive: true });
    const log = {};
    for (const p of paths) {
      errs.length = 0;
      try {
        await page.goto(base + p, { waitUntil: 'networkidle', timeout: 45000 });
        await page.evaluate(async () => {
          document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
          await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 8000); })));
          await document.fonts.ready;
        });
        await page.addStyleTag({ content: '*{animation:none!important;transition:none!important;caret-color:transparent!important} video,iframe{visibility:hidden!important}' });
        await page.waitForTimeout(300);
        await page.screenshot({ path: `${out}/${name}/${idx[p].file}.png`, fullPage: true });
      } catch (e) { errs.push('NAV ' + String(e).slice(0, 200)); }
      log[p] = [...errs];
    }
    fs.writeFileSync(`${out}/${name}/_errors.json`, JSON.stringify(log, null, 1));
    await ctx.close();
  }
  await browser.close();
})();
