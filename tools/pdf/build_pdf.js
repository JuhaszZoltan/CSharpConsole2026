// használat: node build_pdf.js <bemenet.html> <kimenet.pdf> <láblécszöveg> [hivatkozások alapcíme]
// Az alapcím a repó mappája a GitHubon, a végén perjellel (például …/blob/v1.0.3/): a Markdown relatív
// hivatkozásai (data/…, samples/…) a PDF-ben oda mutatnak. Alapcím nélkül sima szöveg lesz belőlük.
const { chromium } = require('playwright');
const pageBreaks = require('./page_breaks.js');
const [,, input, output, footer = '', base = ''] = process.argv;
// A CSS méretei 100%-ra vannak megadva; a nyomtatási kép ennyire kicsinyítve fér el jól A4-en.
const SCALE = 0.9;
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + require('path').resolve(input));
  await page.evaluate(() => document.fonts.ready);
  // Ha valami szélesebb az oldalnál, a böngésző magától lekicsinyítené az egész oldalt: ezt jelezzük.
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  if (overflow > 0) console.error(`FIGYELEM: a tartalom ${overflow}px-lel szélesebb az oldalnál.`);
  // Relatív hivatkozások átírása: enélkül a PDF-ben a saját gép mappájára mutató file:/// cím lenne belőlük.
  await page.evaluate((base) => {
    for (const a of document.querySelectorAll('a[href]')) {
      const href = a.getAttribute('href');
      if (/^(#|[a-z][a-z0-9+.-]*:)/i.test(href)) continue;
      if (base) a.href = new URL(href, base).href;
      else a.removeAttribute('href');
    }
  }, base);
  // A kimeneti minta (kódblokk) feladatonként külön blokkba kerül, hogy oldaltörés csak két feladat közé eshessen.
  await page.evaluate(() => {
    const start = /^\s*\d+\. feladat:/;
    for (const code of document.querySelectorAll('pre:not(.con) > code')) {   // a színes mintákat az előfeldolgozó már felbontotta
      const lines = code.textContent.replace(/\n$/, '').split('\n');
      if (lines.filter(l => start.test(l)).length < 2) continue;
      const groups = [];
      for (const line of lines) {
        if (start.test(line) || groups.length === 0) groups.push([]);
        groups[groups.length - 1].push(line);
      }
      code.textContent = '';
      code.parentElement.classList.add('task-output');
      for (const g of groups) {
        const block = document.createElement('span');
        block.className = 'task-out';
        const m = g[0].match(/^(\s*\d+\. feladat:)(.*)$/);
        if (m) {
          const label = document.createElement('b');
          label.textContent = m[1];
          block.append(label, m[2] + (g.length > 1 ? '\n' + g.slice(1).join('\n') : ''));
        } else {
          block.textContent = g.join('\n');
        }
        code.append(block);
      }
    }
  });
  // Szakaszok a hosszú kódblokkokban, címkesorok megjelölése (page_breaks.js).
  const breaks = await pageBreaks.run(page);
  if (breaks.heightChanged.length) console.error('FIGYELEM: a szakaszolás megváltoztatta a kódblokk magasságát:', JSON.stringify(breaks.heightChanged));
  await page.pdf({
    path: output, format: 'A4', printBackground: true, scale: SCALE,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-family:'Inter Display',Inter,'Segoe UI',Arial,sans-serif;font-size:6.6pt;letter-spacing:0.04em;width:100%;padding:0 16mm;display:flex;justify-content:space-between;color:#5d6878"><span>${footer}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
    margin: { top: '14mm', bottom: '16mm', left: '16mm', right: '16mm' },
  });
  await browser.close();
})();
