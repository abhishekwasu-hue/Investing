// SIMULATED viewport test in Chromium (not a physical device). Checks horizontal overflow and wide elements.
// usage: node viewport_check.js <html> <outdir> <width> <label>
const { chromium } = require('playwright');
(async () => {
  const [input, outdir, width, label] = process.argv.slice(2);
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: +width, height: 900 }, deviceScaleFactor: 1 });
  await page.goto('file://' + input);
  await page.waitForTimeout(400);
  const r = await page.evaluate(() => {
    const vw = document.documentElement.clientWidth;
    const wide = [...document.querySelectorAll('body *')].filter(e => {
      const b = e.getBoundingClientRect(); return b.width > 0 && b.right > vw + 1;
    }).map(e => e.tagName + (e.className ? '.' + String(e.className).split(' ')[0] : ''));
    return { scrollWidth: document.documentElement.scrollWidth, clientWidth: vw, overflowElements: wide.length, samples: wide.slice(0, 8) };
  });
  console.log(JSON.stringify({ label, width: +width, ...r }));
  await page.screenshot({ path: `${outdir}/${label}-top.png`, fullPage: false });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
