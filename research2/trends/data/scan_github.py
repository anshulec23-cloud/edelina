"""S4: new public GitHub repositories by word, as a share of all new ones (uses `gh api`). Word list fixed before any count was seen."""
import subprocess, time, csv
from pathlib import Path
W = ["mcp", "agent", "rag", "fine-tuning", "kubernetes", "blockchain", "smart contract", "stablecoin", "prediction market", "zig", "rust", "webgpu", "webassembly",
     "godot", "unity", "risc-v", "fpga", "verilog", "quantum", "post-quantum", "lean4", "robotics", "ros2", "humanoid", "drone", "satellite", "self-hosted", "local-first",
     "home assistant", "digital twin", "bioinformatics", "protein design", "energy forecasting", "battery", "flutter", "scraper"]
def n(q):
    for i in range(5):
        r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={q}", "-f", "per_page=1", "--jq", ".total_count"], capture_output=True, text=True)
        time.sleep(6)
        if r.returncode == 0: return int(r.stdout)
        time.sleep(30)
    return None
Y = (2024, 2025, 2026); R = {y: f"created:{y}-01-01..{y}-12-31" for y in Y}
tot = {y: n(R[y]) for y in Y}; rows = [["(all)", *tot.values(), "", ""]]
for w in W:
    c = [n(f'"{w}" {R[y]}') for y in Y]
    s = [a / tot[y] if a else None for a, y in zip(c, Y)]
    rows.append([w, *c, *(round(s[i + 1] / s[i], 2) if s[i] and s[i + 1] else "" for i in (0, 1))])
with open(Path(__file__).parent / "github_words.csv", "w", newline="") as f:
    csv.writer(f).writerows([["word", *Y, "share_2025_over_2024", "share_2026_over_2025"], *rows])
