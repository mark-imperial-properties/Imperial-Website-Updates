// Check a published brochure against its original: same picture after four page turns.
//
//     node tests/check-brochure.js ip2-10886
//
// Opens brochures/<ref>.html (everything embedded) and the live /brochures/<ref>.html (photos and
// fonts from the CDN), turns four pages in each and compares screenshots. Film and 3D tour embeds
// are left out of both, so only the brochure itself is compared.
const path = require('path');
const { chromium } = require('playwright-core');

(async () => {
  const ref = (process.argv[2] || '').toLowerCase();
  if (!ref) { console.error('usage: node tests/check-brochure.js <ref>'); process.exit(1); }
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', proxy: process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined });
  const shots = {};
  let failed = false;
  for (const [kind, url] of [['original', 'file://' + path.join(__dirname, '..', 'brochures', ref + '.html')], ['live', `https://www.imperial-properties.com/brochures/${ref}.html`]]) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
    const errs = [], missing = [];
    p.on('pageerror', e => errs.push(e.message));
    p.on('requestfailed', r => { if (/realtyware|imperial/.test(r.url())) missing.push(r.url()); });
    await p.route(/vimeo|matterport/, r => r.abort());
    await p.goto(url, { waitUntil: 'load', timeout: 120000 });
    await p.waitForTimeout(4000);
    for (let i = 0; i < 4; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(1600); }
    shots[kind] = await p.screenshot();
    console.log(kind.padEnd(8), errs.length ? 'errors: ' + errs.join(' | ') : 'no errors', missing.length ? '| missing: ' + missing.join(', ') : '');
    failed = failed || errs.length > 0 || missing.length > 0;
    await p.close();
  }
  const same = shots.original.equals(shots.live);
  console.log(ref, same ? 'live is identical to the original' : 'LIVE DIFFERS FROM THE ORIGINAL');
  await b.close();
  process.exit(same && !failed ? 0 : 1);
})();
