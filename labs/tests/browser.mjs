// Opens both lessons in Chromium like a phone user would. Needs Playwright: node labs/tests/browser.mjs [folder for screenshots]
import {createRequire} from 'node:module';
import assert from 'node:assert/strict';
const {chromium} = createRequire(import.meta.url)('playwright'), shots = process.argv[2];
const b = await chromium.launch();
for (const name of ['open-chips', 'power-electronics']) for (const [w, dark, still] of [[360, false, true], [390, true, false], [820, false, false], [1280, false, true]]) {
  const ctx = await b.newContext({viewport: {width: w, height: 800}, colorScheme: dark ? 'dark' : 'light', reducedMotion: still ? 'reduce' : 'no-preference'}), p = await ctx.newPage(), bad = [], id = `${name} ${w}px`;
  p.on('pageerror', e => bad.push(e.message)); p.on('console', m => m.type() === 'error' && bad.push(m.text())); p.on('request', r => /^(file|data|blob):/.test(r.url()) || bad.push('outside request ' + r.url()));
  const wide = async when => { const o = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); assert.ok(o <= 0, `${id}: ${o}px too wide ${when}`); };
  await p.goto(new URL(`../${name}.html`, import.meta.url).href); await wide('at load');
  assert.equal(await p.locator('.after:visible').count(), 0, id + ': results shown before the guess');
  if (shots) await p.screenshot({path: `${shots}/${name}-${w}-top.png`});
  for (let n = 1; n <= 6; n++) { await p.locator(`#s${n} .guess button`).nth(n % 3 === 0 ? 3 : 0).click(); assert.ok(await p.locator(`#s${n} .after`).isVisible()); assert.ok((await p.locator(`#s${n} .verdict`).textContent()).length > 5); }
  await wide('after guessing');
  for (const r of await p.locator('input[type=range]').all()) for (const k of ['End', 'Home']) { await r.focus(); await p.keyboard.press(k); await wide('with ' + await r.getAttribute('id') + ' at ' + k); }
  if (w < 780) for (const r of await p.locator('input[type=range]').all()) {
    const hidden = await r.evaluate(e => { e.scrollIntoView({block: 'end'}); const s = e.closest('.work').querySelector('.pin') || e.closest('.work').querySelector('.sim'), b = s.getBoundingClientRect(); return !s.matches('.tall') && (b.top < -1 || b.bottom > e.getBoundingClientRect().top + 1); });
    assert.ok(!hidden, `${id}: simulation off screen or covering ${await r.getAttribute('id')}`);
  }
  for (const c of await p.locator('input[type=checkbox]').all()) { await c.check(); await c.uncheck(); }
  const text = await p.locator('main').innerText(); assert.ok(!/NaN|undefined|Infinity/.test(text), id + ': broken number');
  const small = await p.evaluate(() => [...document.querySelectorAll('button,nav a')].filter(e => e.offsetParent && e.offsetHeight < 44).map(e => e.textContent)); assert.deepEqual(small, [], id + ': small touch targets');
  const keep = await p.locator('#score').textContent(); await p.reload(); assert.equal(await p.locator('.after:visible').count(), 6, id + ': guesses forgotten'); assert.equal(await p.locator('#score').textContent(), keep);
  assert.match(keep, /guessed 4 of 6/);
  await p.evaluate(() => { localStorage.clear(); }); await p.reload(); assert.equal(await p.locator('.after:visible').count(), 0);
  if (shots) { for (let n = 1; n <= 6; n++) await p.locator(`#s${n} .guess button`).nth(0).click(); await p.waitForTimeout(still ? 600 : 6000); for (let n = 1; n <= 6; n++) await p.locator('#s' + n).screenshot({path: `${shots}/${name}-${w}-s${n}.png`}); await p.locator('#next').screenshot({path: `${shots}/${name}-${w}-end.png`}); }
  await p.locator('#reset').click(); await p.waitForTimeout(300); assert.equal(await p.locator('.after:visible').count(), 0, id + ': reset');
  assert.deepEqual(bad, [], id); console.log('ok', id); await ctx.close();
}
await b.close();
