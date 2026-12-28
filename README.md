# Programming for Data Science: retail property expense analysis

| Type | Status | Data | Public release |
|---|---|---|---|
| Academic project | Academic, with a runnable demo | Synthetic only | Not approved: awaiting academic and teammate permission |

## Overview and objectives
Graduate team project (COP 6284, University of North Florida, Spring 2025, team of three) on monthly operating expenses across a portfolio of retail properties. Questions: how do location, size and occupancy relate to expenses; is there seasonality; can economic indicators help forecast?

**Academic integrity:** this repository holds no course instructions, course data, professor templates, assignment solution or classmates' names. Code and demo charts here are a **synthetic-data demonstration** of the techniques, written for this portfolio. They are not the submitted notebook or its results. Observations described in the presentation come from the original team analysis; its charts were recreated with synthetic data.

## Technologies used in the project
Python, pandas, NumPy, Matplotlib, Seaborn, Plotly, statsmodels, scikit-learn, XGBoost, PyTorch, DataCamp Workspace.

## My contributions, AI assistance and team attribution
- **Me:** led the majority of coding and technical development; imported and reshaped the four data sources; location, size and occupancy analysis; seasonality hypothesis and trend analysis; forecast setup and three model prototypes; revisions after feedback.
- **Team:** a teammate also imported and merged data and built economic indicator regressions; time series visuals and conclusions were created and reviewed jointly.
- **AI:** used as a development partner. I implemented the code and interpreted results. Some forecasting and chart code followed class templates.

## Technical evidence
| File | What it is |
|---|---|
| [Executive presentation (PDF, 7 slides)](pds-executive-presentation.pdf) | Case study; charts use synthetic data |
| [METHODOLOGY.md](METHODOLOGY.md) | Cleaning, exploration, modeling approach and its problems |
| [demo_synthetic.py](demo_synthetic.py) | Runnable demo on generated data |
| [synthetic-expense-by-state.png](synthetic-expense-by-state.png) | Demo output (synthetic) |
| [synthetic-monthly-trend.png](synthetic-monthly-trend.png) | Demo output (synthetic) |

## How to run
```
pip install -r requirements.txt
python demo_synthetic.py
```
Tested with Python 3.13.

## Limitations and lessons learned
- **The project's modeling cells ran on placeholder data. There are no validated model results, and none are reported.**
- Check what AI-generated code actually runs on. Confirm units and signs before reading a trend. Keep one clean dataset end to end. Test "this looks off" against a baseline.

## Links
- [Executive presentation (7 slides, Canva)](https://canva.link/ju39i1ekople7ix)

---
Maintained by Eryka Vincent, MSHI, PMP®. Private repository: restricted-access technical evidence.
This documentation was organized with AI assistance (Claude) in December 2026 from existing project materials.

## Presentation files

[PowerPoint](presentations/pds-executive-presentation.pptx) | [PDF](presentations/pds-executive-presentation.pdf) | [Folder](presentations/)
