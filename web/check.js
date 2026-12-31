// Checks web/parts.html: accessibility rules in 16 pairs of theme and accent, layout at seven sizes, and that every part has its styles in web/parts.css.
// Checks manual/index.html: nothing runs over the foot or the side of a page, every link inside it works, and print shows the same as the screen.
//   npm install playwright axe-core && npx playwright install chromium && node web/check.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const axe = fs.readFileSync(process.env.AXE || require.resolve('axe-core/axe.min.js'), 'utf8');
const url = 'file://' + path.resolve(__dirname, '../web/parts.html');

async function rules(browser) {
  const found = {};
  let runs = 0;
  await Promise.all(['light', 'paper', 'dark', 'contrast'].map(async theme => {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    for (const accent of ['blue', 'teal', 'violet', 'graphite']) {
      await page.goto(`${url}?theme=${theme}&accent=${accent}&series=${accent === 'blue' ? 'calm' : 'colourful'}`);
      await page.evaluate(axe);
      const result = await page.evaluate(() => axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] }));
      runs++;
      for (const v of result.violations) (found[`${v.id}: ${v.help}`] ??= new Set()).add(`${theme}/${accent} ${v.nodes[0].html.slice(0, 120)}`);
    }
  }));
  console.log(`accessibility: ${runs} runs, ${Object.keys(found).length} broken rules`);
  for (const rule in found) console.log('  ' + rule, [...found[rule]].slice(0, 2));
  return Object.keys(found).length;
}

// A part copied into an app gets its look from dist/coypu.css and web/parts.css alone.
async function styles(browser) {
  const page = await browser.newPage();
  await page.goto(url);
  const css = fs.readFileSync(path.resolve(__dirname, '../web/parts.css'), 'utf8');
  const used = await page.evaluate(() => [...new Set([...document.querySelectorAll('.show *')].flatMap(e => [...e.classList]))]);
  const arrangement = ['cap', 'chip', 'chips', 'frame', 'icons', 'pal', 'right', 'row', 'stack', 'tall', 'three', 'two', 'types'];
  const missing = used.filter(c => !arrangement.includes(c) && !new RegExp(`\\.${c}(?![\\w-])`).test(css));
  console.log(`styles: ${used.length} classes, ${missing.length} missing in web/parts.css`, missing);
  return missing.length;
}

async function layout(browser) {
  let faults = 0;
  const page = await browser.newPage();
  for (const [width, zoom] of [[1440, 1], [1280, 1], [1280, 1.5], [1280, 2], [1024, 1], [768, 1], [390, 1]]) {
    await page.setViewportSize({ width, height: 800 });
    await page.goto(`${url}?zoom=${zoom}`);
    const out = await page.evaluate(() => {
      const list = [];
      const name = e => `${e.tagName.toLowerCase()} "${(e.textContent || '').trim().slice(0, 30)}"`;
      if (document.documentElement.scrollWidth > innerWidth) list.push('page is wider than the window');
      for (const e of document.querySelectorAll('.part *')) {
        const r = e.getBoundingClientRect();
        const box = e.closest('.show')?.getBoundingClientRect();
        if (r.width && !e.closest('.scroll') && (r.right > innerWidth + 1 || (box && r.right > box.right + 2))) list.push(name(e));
      }
      for (const e of document.querySelectorAll('.show button, .show select, .show summary, .show input')) {
        const r = e.getBoundingClientRect();
        if (r.width && (r.height < 24 || r.width < 24) && !e.closest('.choice')) list.push('smaller than 24 px: ' + name(e));
      }
      return list;
    });
    faults += out.length;
    console.log(`layout: ${width} px at ${zoom * 100} %, ${out.length} faults`, out.slice(0, 4));
  }
  return faults;
}

async function manual(browser) {
  const page = await browser.newPage({ viewport: { width: 1040, height: 1450 } });
  await page.goto('file://' + path.resolve(__dirname, '../manual/index.html'));
  await page.evaluate(() => document.fonts.ready);
  const [count, faults] = await page.evaluate(() => {
    const list = [];
    const pages = [...document.querySelectorAll('.page')];
    for (const sheet of pages) {
      const box = sheet.getBoundingClientRect();
      const foot = Math.min(sheet.querySelector(':scope > footer')?.getBoundingClientRect().top ?? box.bottom, box.bottom);
      for (const e of sheet.querySelectorAll('.m-body *')) {
        const r = e.getBoundingClientRect();
        if (!r.width || e.closest('svg') && e.tagName !== 'svg' || e.closest('.m-cut, .m-crop')) continue;
        const text = [...e.childNodes].some((n) => n.nodeType === 3 && n.data.trim());
        if ((text && r.bottom > foot + 1) || r.right > box.right + 1) { list.push(`${sheet.id}: ${e.tagName.toLowerCase()} "${e.textContent.trim().slice(0, 40)}"`); break; }
      }
      for (const a of sheet.querySelectorAll('a[href^="#"]')) if (!document.getElementById(a.getAttribute('href').slice(1))) list.push(`${sheet.id}: link to ${a.getAttribute('href')} leads nowhere`);
      for (const i of sheet.querySelectorAll('img')) if (!i.naturalWidth) list.push(`${sheet.id}: picture ${i.getAttribute('src')} is missing`);
    }
    return [pages.length, list];
  });
  // the PDF must show everything that the screen shows
  const seen = () => page.evaluate(() => [...document.querySelectorAll('.page *')].map((e) => e.getClientRects().length ? '' : `${e.closest('.page').id}: ${e.tagName.toLowerCase()}.${e.getAttribute('class') || ''}`));
  const screen = await seen();
  await page.emulateMedia({ media: 'print' });
  const print = await seen();
  const lost = print.filter((x, i) => x && !screen[i]);
  if (lost.length) faults.push(`${lost.length} things are missing in print, first ${lost[0]}`);
  console.log(`manual: ${count} pages, ${faults.length} faults`, faults.slice(0, 6));
  return faults.length;
}

(async () => {
  const browser = await chromium.launch();
  const faults = (await Promise.all([rules(browser), styles(browser), layout(browser), manual(browser)])).reduce((a, b) => a + b);
  await browser.close();
  process.exit(faults ? 1 : 0);
})();
