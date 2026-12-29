"""Synthetic-data demonstration of techniques used in the project.
No provided data, assignment instructions or solutions are included. All numbers are generated."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
months = pd.period_range("2019-01", "2024-12", freq="M")
states = ["CA", "CO", "FL", "GA", "NC", "NY", "OH", "TX"]
ids = [f"P{i:02d}" for i in range(40)]
props = pd.DataFrame({"PropertyID": ids,
                      "State": [states[i % 8] for i in range(40)],
                      "SquareFeet": rng.integers(40_000, 200_000, 40)})

# Wide tables: one column per month, like many source spreadsheets
season = 1 + 0.08 * np.sin(2 * np.pi * np.arange(len(months)) / 12)
growth = 1 + 0.002 * np.arange(len(months))
expense_wide = props.copy()
leased_wide = props[["PropertyID"]].copy()
for j, m in enumerate(months):
    expense_wide[str(m)] = props.SquareFeet * 0.22 * season[j] * growth[j] * rng.normal(1, .03, 40)
    leased_wide[str(m)] = rng.normal(95, 1.5, 40).clip(85, 100)
cpi = pd.DataFrame({"Month": months, "CPI": 250 + 0.7 * np.arange(len(months))})

# Reshape wide to long, standardize keys, join, validate
expense = expense_wide.melt(id_vars=["PropertyID", "State", "SquareFeet"],
                            var_name="Month", value_name="MonthlyExpense")
leased = leased_wide.melt(id_vars="PropertyID", var_name="Month", value_name="PercentLeased")
for t in (expense, leased):
    t["Month"] = pd.PeriodIndex(t["Month"], freq="M")
merged = expense.merge(leased, on=["PropertyID", "Month"], how="left").merge(cpi, on="Month", how="left")
if len(merged) != len(expense):
    raise ValueError("join must not duplicate rows")
if merged[["CPI", "PercentLeased"]].isna().any().any():
    raise ValueError("every row should match")
print("rows:", len(merged), "columns:", list(merged.columns))

# Explore
by_state = merged.groupby("State")["MonthlyExpense"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(by_state.index, by_state.values / 1000)
ax.set(title="Average monthly expense by state (SYNTHETIC)", ylabel="$ thousands")
fig.savefig("synthetic-expense-by-state.png", dpi=120)

total = merged.groupby("Month")["MonthlyExpense"].sum()
x = np.arange(len(total))
slope, intercept = np.polyfit(x, total.values, 1)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(total.index.to_timestamp(), total.values / 1e6, label="Total")
ax.plot(total.index.to_timestamp(), (intercept + slope * x) / 1e6, "--", label="Linear trend")
ax.set(title="Total monthly expense (SYNTHETIC)", ylabel="$ millions")
ax.legend()
fig.savefig("synthetic-monthly-trend.png", dpi=120)

# Time-based split: train 2019-2023, test 2024. Baseline = same month last year.
last_year = total.shift(12)
test = total[total.index.year == 2024]
mape = (abs(test - last_year[test.index]) / test).mean() * 100
print(f"seasonal-naive baseline MAPE on synthetic 2024: {mape:.1f}% (demonstration only)")
