import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {model, answer, has, near} from './page.mjs';

const M = model('power-electronics');

test('step 1: energy is conserved in the linear regulator', () => {
  for (const [v, i] of [[12, 2], [24, .3], [6, 1]]) { const r = M.linear(v, 5, i); assert.ok(near(5 * i + r.heat, v * i, 1e-12)); assert.ok(near(r.eff, 5 * i / (v * i), 1e-12)); }
  assert.equal(Math.round(M.linear(12, 5, 2).eff * 100), 42); assert.match(answer('power-electronics', 1), /42%/);
});

test('step 2: 5 V needs a duty of 5/12', () => { assert.equal(Math.round(M.DUTY * 100), 42); });

test('step 3: the solved circuit repeats, averages 5 V and agrees with the textbook ripple formulas', () => {
  for (const [f, L, C] of [[1e5, 10e-6, 22e-6], [2e5, 10e-6, 22e-6], [5e5, 22e-6, 47e-6], [1e6, 47e-6, 1e-4]]) {
    const b = M.buck({f, L, C}); assert.ok(near(b.vavg, 5, 1e-3)); assert.ok(near(b.di, M.rippleI(f, L), .02)); assert.ok(near(b.dv, M.rippleV(f, L, C), .02));
    const mean = b.pts.reduce((a, p) => a + p.i, 0) / b.pts.length; assert.ok(near(mean, 2, .01));       // 5 V over 2.5 ohm
  }
});

test('step 3: twice as fast halves the coil ripple and quarters the voltage ripple', () => {
  const a = M.buck({f: 1e5, L: 10e-6, C: 22e-6}), b = M.buck({f: 2e5, L: 10e-6, C: 22e-6});
  assert.ok(near(a.di / b.di, 2, .02)); assert.ok(near(a.dv / b.dv, 4, .02)); assert.match(answer('power-electronics', 3), /quarter/);
});

test('step 3: ngspice, a separate circuit simulator, finds the same ripple', {skip: has('ngspice', '-v') ? false : 'ngspice is not installed'}, () => {
  for (const [f, L, C] of [[1e5, 10e-6, 22e-6], [2e5, 10e-6, 22e-6], [4e5, 5e-6, 10e-6]]) {
    const T = 1 / f, b = M.buck({f, L, C}), d = fs.mkdtempSync(path.join(os.tmpdir(), 'buck-')), deck = path.join(d, 'b.cir');
    fs.writeFileSync(deck, `buck\nV1 x 0 PULSE(0 12 0 1p 1p ${T * 5 / 12} ${T})\nL1 x o ${L} IC=${b.pts[0].i}\nC1 o 0 ${C} IC=${b.pts[0].v}\nR1 o 0 2.5\n.tran ${T / 2000} ${T * 20} ${T * 10} ${T / 2000} UIC\n.meas tran di PP i(L1)\n.meas tran dv PP v(o)\n.meas tran va AVG v(o)\n.end\n`);
    const out = spawnSync('ngspice', ['-b', deck]).stdout.toString(); fs.rmSync(d, {recursive: true});
    const get = k => +out.match(new RegExp(`^${k}\\s*=\\s*(\\S+)`, 'm'))[1];
    assert.ok(near(get('di'), b.di, .01), `di ${get('di')} ${b.di}`); assert.ok(near(get('dv'), b.dv, .01), `dv ${get('dv')} ${b.dv}`); assert.ok(near(get('va'), 5, .002));
  }
});

test('step 4: resistance losses match a sum of i squared R over the real waveform', () => {
  const P = M.PART; for (const [I, f] of [[3, 5e5], [.5, 2e5], [5, 1e6]]) {
    const b = M.buck({f, L: P.L, C: 1e-3, R: 5 / I}); let q = 0; b.pts.forEach((p, k) => { const n = b.pts[k + 1] || {t: b.T, i: b.pts[0].i}; q += (p.i ** 2 + n.i ** 2) / 2 * (n.t - p.t); });
    const r = M.losses(I, f).part, rms2 = q / b.T;
    assert.ok(near(r['Coil wire resistance'], rms2 * P.Rcoil, .01)); assert.ok(near(r['Switch resistance'], rms2 * P.Rsw, .01));
  }
});

test('step 4: half-open loss matches adding up volts times amps through both edges', () => {
  const P = M.PART, n = 20000, I = 3, f = 5e5; let e = 0;                  // current ramps first, then voltage falls: each takes half the edge
  for (let k = 0; k < n; k++) { const u = (k + .5) / n, i = Math.min(1, 2 * u) * I, v = Math.min(1, 2 - 2 * u) * 12; e += v * i * P.tEdge / n; }
  assert.ok(near(M.losses(I, f).part['Half-open moments'], 2 * e * f, 1e-3));
});

test('step 4: totals add up, 8% goes missing at 3 A, light load is far worse, and a best speed exists', () => {
  const a = M.losses(3, 5e5), b = M.losses(.1, 5e5), e = k => M.losses(3, k * 1e3).eff;
  assert.ok(near(a.out / a.eff, a.out + a.total, 1e-12)); assert.ok(near(Object.values(a.part).reduce((x, y) => x + y), a.total, 1e-12));
  assert.ok(Math.abs(a.eff - .92) < .002); assert.ok(b.eff < .7 && b.total < a.total); assert.match(answer('power-electronics', 4), /falls a lot/);
  const ks = Array.from({length: 71}, (_, k) => 100 + k * 20), top = ks.reduce((p, k) => e(k) > e(p) ? k : p); assert.ok(top > 100 && top < 1500);
});

test('step 5: the worst case is the worst of all 16 sign combinations, almost 50%', () => {
  for (const [eff, m] of [[.92, .01], [.85, .03], [.99, .002]]) {
    let w = 0; for (let k = 0; k < 16; k++) w = Math.max(w, Math.abs(M.lossError(eff, [0, 1, 2, 3].map(j => k >> j & 1 ? m : -m))));
    assert.ok(near(M.worst(eff, m, false), w, 1e-9));
  }
  assert.ok(near(M.worst(.92, .01, false), .48, .01)); assert.ok(near(M.worst(.92, .01, true), .0201, .01)); assert.match(answer('power-electronics', 5), /almost 50%/);
});

test('step 5: simulated labs spread as error theory says and never beat the worst case', () => {
  const x = M.labs(.92, .01, false, 200000, M.rng(2)), sd = Math.sqrt(x.reduce((a, v) => a + v * v, 0) / x.length);
  const u = .01 / Math.sqrt(3); assert.ok(near(sd, u * Math.sqrt(2 + 2 * .92 ** 2) / .08, .01)); assert.ok(Math.max(...x.map(Math.abs).slice(0, 50000)) <= M.worst(.92, .01, false));
  const y = M.labs(.92, .01, true, 50000, M.rng(2)); assert.ok(y.every(v => Math.abs(v) <= M.worst(.92, .01, true) + 1e-12));
});

test('step 6: the grid follows the exact solution when nothing replies, and half the weight falls twice as fast', () => {
  const H = 4, lost = .05, r = M.grid({H, lost, gov: false}); for (const p of r.pts) assert.ok(Math.abs(p.hz - 60 * (1 - lost * (1 - Math.exp(-p.t / (2 * H))))) < 1e-3);
  const fall = h => 60 - M.grid({H: h, lost: .06}).pts[1].hz; assert.ok(near(fall(2.5) / fall(5), 2, .02)); assert.ok(near(fall(5) / .05, M.grid({H: 5, lost: .06}).rate, .02)); assert.match(answer('power-electronics', 6), /Twice/);
});

test('step 6: smaller time steps do not change the answer, and the page story holds', () => {
  for (const mode of ['none', 'follow', 'form']) for (const H of [.5, 2.5, 5]) assert.ok(Math.abs(M.grid({H, lost: .06, mode}).low - M.grid({H, lost: .06, mode, dt: .0005}).low) < .01);
  const low = (H, mode) => M.grid({H, lost: .06, mode}).low;
  assert.ok(low(5, 'none') > 59.3 && low(2.5, 'none') < 59.3 && low(2.5, 'follow') > 59.3 && low(2.5, 'form') > low(2.5, 'follow'));
});
