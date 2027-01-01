"""Patent fields: does growth in share 2014-2019 repeat in 2019-2024? Numbers typed from WIPO, World Intellectual Property Indicators 2026, tables A17 and A20 (published applications). Not planned in advance; the two periods share the 2019 count, which pushes the result down."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import spearmanr
d = pd.read_csv(Path(__file__).parent / "patents_wipo.csv"); T = {"2014": 2380375, "2019": 3227798, "2024": 3468359}
d["g1"] = d["2019"] / d["2014"] - 1; d["g2"] = d["2024"] / d["2019"] - 1
a = d[d["set"] == "all"]; print("sums", a[["2014", "2019", "2024"]].sum().to_dict(), "table totals", T)
print("rank correlation, 35 fields:", np.round(spearmanr(a.g1, a.g2), 3))
top = a.nlargest(9, "g1"); print("top quarter 2014-19 still beating the middle field in 2019-24:", (top.g2 > a.g2.median()).sum(), "of 9:", *top.field, sep=" | ")
print(d.assign(g1=(d.g1 * 100).round(0), g2=(d.g2 * 100).round(0)).sort_values("g2", ascending=False).head(12).to_string(index=False))
