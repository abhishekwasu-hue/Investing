// Renders the book HTML to an A5 PDF with the pre-installed Chromium (Playwright).
// usage: node render.js <in.html> <out.pdf> [plain]
const { chromium } = require('playwright');
(async () => {
  const [input, output, mode, footerText] = process.argv.slice(2);
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.goto('file://' + input, { waitUntil: 'networkidle' });
  await page.waitForTimeout(500);
  const plain = mode === 'plain';
  const footer = `<div style="font-size:8pt;width:100%;padding:0 14mm;color:#7a5a2a;font-family:'Noto Sans Devanagari',sans-serif;display:flex;justify-content:space-between"><span>${footerText || 'अष्टावक्र गीता — मराठी अर्थ व विवरण'}</span><span class="pageNumber"></span></div>`;
  await page.pdf({ path: output, format: 'A5', printBackground: true, displayHeaderFooter: !plain,
    headerTemplate: '<span></span>', footerTemplate: plain ? '<span></span>' : footer,
    margin: plain ? { top: '0', bottom: '0', left: '0', right: '0' } : { top: '14mm', bottom: '16mm', left: '13mm', right: '13mm' } });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
