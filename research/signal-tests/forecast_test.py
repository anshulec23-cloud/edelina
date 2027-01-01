"""Goods agent, Test A: World Bank October price forecasts against "no change" (that September's price).
Inputs in worldbank_forecasts.csv were read from the October 2021, 2023, 2024 and 2025 Commodity Markets Outlook tables and the
World Bank monthly price file of 2 December 2026. For the 2025 edition the outcome is the average of January to November 2026."""
from pathlib import Path
import numpy as np, pandas as pd
d = pd.read_csv(Path(__file__).parent / "worldbank_forecasts.csv")
d["bank"] = np.log(d.wb_forecast / d.actual_next_year).abs(); d["none"] = np.log(d.september_price / d.actual_next_year).abs()
for k, g in [*d.groupby("edition"), ("all", d)]: print(k, len(g), f"bank {g.bank.median():.3f}  no change {g.none.median():.3f}  bank closer {(g.bank < g.none).mean():.0%}")
