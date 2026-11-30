// Photograph a brochure's front cover for its card on the brochures pages.
//
//     node tools/brochure_cover.js ip2-10886
//
// Opens brochures/<ref>.html (the original, with everything embedded) in Chromium and
// saves brochures/covers/brochure-<ref>-cover.jpg (811 x 1147). Run `npm install` in tests/ once.
const path = require('path');
const { chromium } = require(path.join(__dirname, '..', 'tests', 'node_modules', 'playwright-core'));

(async () => {
  const ref = (process.argv[2] || '').toLowerCase();
  if (!ref) { console.error('usage: node tools/brochure_cover.js <ref>'); process.exit(1); }
  const root = path.join(__dirname, '..');
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 700, height: 1060 }, deviceScaleFactor: 1.2 });
  // Only the book itself: no film, 3D tour or other outside requests
  await p.route('**/*', r => /^(file|data|blob):/.test(r.request().url()) ? r.fallback() : r.abort());
  await p.goto('file://' + path.join(root, 'brochures', ref + '.html'), { waitUntil: 'load', timeout: 120000 });
  await p.waitForTimeout(4500);
  await p.evaluate(() => { const h = document.getElementById('hint'); if (h) h.style.display = 'none'; });
  await p.waitForTimeout(300);
  const out = path.join(root, 'brochures', 'covers', `brochure-${ref}-cover.jpg`);
  await (await p.$('#book .leaf > .front')).screenshot({ path: out, type: 'jpeg', quality: 80 });
  console.log('cover:', out);
  await b.close();
})();
