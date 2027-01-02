import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {model, code, answer, has, near} from './page.mjs';

const M = model('open-chips'), EDGE = [0, 1, 127, 128, 254, 255];
const verilog = has('iverilog', '-V') ? false : 'iverilog is not installed';
function simulate(src) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'chips-'));
  try { fs.writeFileSync(path.join(d, 't.v'), src); execFileSync('iverilog', ['-g2012', '-o', path.join(d, 't'), path.join(d, 't.v')]); return execFileSync('vvp', ['-n', path.join(d, 't')], {maxBuffer: 1 << 28}).toString(); }
  finally { fs.rmSync(d, {recursive: true}); }
}

test('step 1: NAND is 0 only for 1,1', () => {
  assert.deepEqual([[0, 0], [0, 1], [1, 0], [1, 1]].map(p => M.nand(...p)), [1, 1, 1, 0]);
  assert.equal(answer('open-chips', 1), '0');
});

test('step 2: the adder settles to a + b for all 65,536 pairs, within the slowest path', () => {
  const slow = M.slowest();
  for (const [a, b] of M.every()) { const t = M.trace(a, b); assert.equal(t.steps.at(-1).value, a + b); assert.ok(t.ready <= slow); }
});

test('step 2: also when the inputs change from any earlier sum', () => {
  const r = M.rng(1), v = () => r() * 256 | 0;
  for (let k = 0; k < 20000; k++) { const a = v(), b = v(), t = M.trace(a, b, v(), v()); assert.equal(t.steps.at(-1).value, a + b); assert.ok(t.steps.length - 1 <= M.slowest()); }
});

test('step 2: 255 + 1 is the slowest of the three sums offered', () => {
  const t = [[3, 4], [170, 85], [255, 1]].map(p => M.trace(...p).ready);
  assert.ok(t[2] > t[0] && t[2] > t[1]); assert.equal(answer('open-chips', 2), '255 + 1');
});

test('step 2: a Verilog simulator gives the same wires at every step', {skip: verilog}, () => {
  const sums = [[3, 4], [170, 85], [255, 1], [255, 255], [99, 157], [128, 128], [77, 51]];
  let g = '`timescale 1ns/1ps\nmodule t; reg [7:0] a=0,b=0; wire [7:0] s; wire [8:0] c; assign c[0]=0;\ngenvar i; generate for(i=0;i<8;i=i+1) begin:g wire n1,n2,n3,n4,n5,n6,n7;\n';
  g += 'nand #1 (n1,a[i],b[i]); nand #1 (n2,a[i],n1); nand #1 (n3,b[i],n1); nand #1 (n4,n2,n3); nand #1 (n5,n4,c[i]); nand #1 (n6,n4,n5); nand #1 (n7,c[i],n5); nand #1 (s[i],n6,n7); nand #1 (c[i+1],n1,n5);\nend endgenerate\ninteger k; initial begin\n';
  for (const [a, b] of sums) g += `a=0;b=0;#100; a=${a};b=${b}; #0.5; for(k=0;k<30;k=k+1) begin $write("%0d ",{c[8],s}); #1; end $write("\\n"); #0.5;\n`;
  simulate(g + '$finish(0); end endmodule').trim().split('\n').forEach((line, n) => {
    const t = M.trace(...sums[n]).steps.map(x => x.value), seen = line.trim().split(' ').map(Number);
    seen.forEach((v, k) => assert.equal(v, t[Math.min(k, t.length - 1)], `${sums[n]} at step ${k}`));
  });
});

test('step 3: a fast clock stores a wrong number while easy sums pass', () => {
  const at = (p, mhz) => M.captured(M.trace(...p), mhz);
  const t = M.trace(255, 1).ready * M.STEP_NS, just = 1000 / t;          // the speed at which 255 + 1 only just fits
  assert.equal(at([255, 1], just * .99), 256); assert.notEqual(at([255, 1], just * 1.02), 256);
  assert.equal(at([3, 4], just * 1.02), 7); assert.equal(at([170, 85], just * 1.02), 255);
  const safe = 1000 / (M.slowest() * M.STEP_NS);
  for (const [a, b] of M.every()) assert.equal(M.captured(M.trace(a, b), safe), a + b);
});

test('step 4: the chance of a hit matches real random runs, and is about 63%', () => {
  assert.ok(near(M.pHit(1, 65536), 1 - Math.exp(-1), 1e-4)); assert.equal(answer('open-chips', 4), 'About 63%');
  const r = M.rng(3), runs = 1500; let hit = 0, cover = 0;
  for (let k = 0; k < runs; k++) for (let i = 0; i < 65536; i++) if ((r() * 65536 | 0) === 44346) { hit++; break; }
  assert.ok(Math.abs(hit / runs - M.pHit(1, 65536)) < 4 * Math.sqrt(.63 * .37 / runs));
  const seen = new Uint8Array(65536); for (let i = 0; i < 65536; i++) seen[r() * 65536 | 0] = 1;
  for (const v of seen) cover += v; assert.ok(Math.abs(cover / 65536 - .632) < .01);
  assert.ok(near(M.yearsFor(64, 1e9), 584.5, .001));
});

test('step 5: ten different bugs, and each method finds what the page says', () => {
  const found = list => M.BUGS.filter(b => M.runTests(b, list)).length;
  assert.equal(M.BUGS.length, 10);
  assert.equal(M.edges(EDGE).length, 36); assert.equal(found(M.edges(EDGE)), 8);
  assert.equal(M.BUGS.filter(b => M.runTests(b, M.every())).length, 9);
  assert.equal(M.BUGS.filter(b => !M.explore(b).ok).length, 10);
  const r = M.rng(9); let sum = 0, beaten = 0; for (let k = 0; k < 300; k++) { const n = found(M.randoms(1000, r)); sum += n; beaten += n < 8; }
  assert.ok(sum / 300 > 4.8 && sum / 300 < 5.3); assert.equal(beaten, 300); assert.equal(answer('open-chips', 5), '36 hand-picked tests');
});

test('step 5: a correct design passes every check (no false alarms)', () => {
  const good = {f: M.right}; assert.equal(M.runTests(good, M.every()), null); assert.deepEqual(M.explore(good), {ok: true, checks: 65536, states: 1});
});

test('step 5: the reported sequence for the memory bug really fails', () => {
  const r = M.explore(M.BUGS[9]); assert.equal(r.states, 3); assert.ok(M.runTests(M.BUGS[9], [...r.before, [r.a, r.b]]));
});

test('step 6: wafer counts match the yield formula, and 4x the area gives far fewer than a quarter', () => {
  const r = M.rng(4);
  for (const [side, d] of [[10, .5], [20, .5], [7, 1], [15, .1]]) {
    let good = 0, all = 0; for (let k = 0; k < 400; k++) { const w = M.wafer(side, d, r); good += w.dies.length - w.dead.size; all += w.dies.length; }
    assert.ok(Math.abs(good / all - M.yieldOf(side, d)) < .015, `${side} mm, ${d}`);
  }
  const n = s => M.dies(s).length * M.yieldOf(s, .5); assert.ok(n(20) < n(10) / 4 / 2); assert.equal(answer('open-chips', 6), 'Far fewer than a quarter');
  for (const [x, y] of M.dies(10)) assert.ok([[0, 0], [10, 0], [0, 10], [10, 10]].every(([i, j]) => Math.hypot(x + i, y + j) <= 100));
  assert.ok(1 - Math.exp(-.16 * .1 / 100) < .001);                         // a Tiny Tapeout tile is rarely hit, even at 1 speck per cm2
});

test('the Verilog shown on the page is right for all 65,536 pairs', {skip: verilog}, () => {
  const out = simulate(code('open-chips', 'vlog') + '\nmodule t; reg [7:0] a,b; wire [7:0] y; satadd d(a,b,y); integer i,bad=0; initial begin for(i=0;i<65536;i=i+1) begin {a,b}=i; #1; if (y !== ((i/256+i%256>255)?255:i/256+i%256)) bad=bad+1; end $display("bad %0d",bad); $finish(0); end endmodule');
  assert.match(out, /bad 0\b/);
});
