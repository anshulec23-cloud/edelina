# Labs: lessons for bets 1 and 2

Two interactive lessons for the first two bets in [research2/FINAL.md](../research2/FINAL.md). Each is one HTML file that works offline on a phone. You guess first, then the simulation shows the result.

| Lesson | File | Steps |
|---|---|---|
| Open chips | `open-chips.html` | Switch, adder, clock speed, random tests, hunt for ten bugs, making a wafer |
| Power electronics | `power-electronics.html` | Burning voltage, switching, smoothing, loss hunt, measuring a loss, holding up a grid |

**Before you start.** Three skills tested in weeks 1-6 (physics/engineering, logic, probability/statistics) overlap with these lessons. Using them before your last weekly test could move your scores and your interest log. Waiting is cleanest. If you start early, write the date in `human-model/ledger.md`.

## What was checked

The tests read the maths out of the pages, so they check the code you run.

| Check | Against |
|---|---|
| Adder, every gate step for seven sums | Icarus Verilog, a separate chip simulator |
| Adder answers, and the Verilog shown on the page | All 65,536 input pairs |
| Ripple in the 12 V to 5 V converter | ngspice, a separate circuit simulator, and the textbook formulas |
| Resistance and switching losses | Adding up volts times amps over time |
| Chances, wafer yield, meter errors | Many random runs and the exact formulas |
| Grid frequency | The exact solution, for the case with no reply from generators or batteries |

**Not checked against anything real.** No chip or converter was measured. The converter's part values, the gate delay, the speck rates and the battery delays are made up. The core loss, gate, dead-time and control-chip losses use standard simple formulas with no outside check. Each step on the page says what it leaves out.

## Run the tests

```
node --test labs/tests/*.test.mjs     # the maths; needs Node 22. Two parts are skipped without iverilog and ngspice
node labs/tests/browser.mjs           # both pages at four screen widths; needs Playwright
```

The headings use Red Hat Display and Barlow Condensed, both under the SIL Open Font License 1.1, stored inside the pages.
