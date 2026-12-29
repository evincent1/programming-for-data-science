# Methodology

## Data preparation and cleaning
Four sources: property expenses, occupancy, national CPI and the 10-year Treasury yield (provided for the project, not shared).
1. Reshape wide monthly columns to one row per property per month (`pandas.melt`).
2. Standardize month, year and state codes.
3. Join on property and month; check gaps and zeros.
4. Zero and missing values in two sources were raised with faculty instead of being filled by guesswork.

## Exploratory analysis
Location, size and occupancy comparisons, plus monthly trend. In the real analysis, leasable area was concentrated in a few states and occupancy varied little, so it explained little. Expenses were stored as negative numbers, so a falling trend line meant costs were growing; the notebook summary read it the other way.

## Experimental machine learning
Time-based split (train 2012-2023, test 2024); XGBoost, Random Forest and a PyTorch feed-forward network on leasable area, percent leased, CPI and yield.

**Not valid as results:** AI-suggested code created sample values when a variable was missing, which silently replaced the real dataset. The model comparison table used example values, and the indicator regressions were fit to a few made-up rows.

## What a valid version needs
Rerun on the real joined data, compare with a seasonal-naive baseline, report true 2024 errors, and test seasonality with a decomposition. The demo script shows the split and baseline on synthetic data only.
