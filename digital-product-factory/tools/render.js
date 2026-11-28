// Renders HTML to PDF or PNG with the pre-installed Chromium (Playwright).
// usage: node render.js pdf <in.html> <out.pdf> <footer-text>
//        node render.js png <in.html> <out.png> <width> <height>
const { chromium } = require('playwright');
(async () => {
  const [mode, input, output, a, b] = process.argv.slice(2);
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  const page = await browser.newPage(mode === 'png' ? { viewport: { width: +a, height: +b }, deviceScaleFactor: 1 } : {});
  await page.goto('file://' + input);
  await page.waitForTimeout(300);
  if (mode === 'png') {
    await page.screenshot({ path: output, fullPage: false });
  } else {
    const footer = a === 'plain' ? '<span></span>' : `<div style="font-size:7.5pt;width:100%;padding:0 16mm;color:#5b6475;font-family:Helvetica,Arial,sans-serif;display:flex;justify-content:space-between"><span>${a}</span><span><span class="pageNumber"></span></span></div>`;
    await page.pdf({ path: output, format: 'A5', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>', footerTemplate: footer,
      margin: a === 'plain' ? { top: '0', bottom: '0', left: '0', right: '0' } : { top: '18mm', bottom: '20mm', left: '16mm', right: '16mm' } });
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
