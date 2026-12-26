# How well do Polymarket prices predict outcomes?

A retrospective study of 38 Yes/No contracts. **One-day prices had lower prediction error than seven-day prices on 31 of 38 contracts.** The calibration question is harder to answer. For example, the five contracts priced between 60% and 80% averaged 71.93%, and three resolved Yes (60%).

[Full report](report/report.md) · [Research protocol](report/protocol.md) · [Sample flow](report/sample_flow.md) · [Data audit](report/data_audit.md)

## Results

All three forecasts cover the same 38 events. Lower scores indicate smaller prediction errors.

| Forecast | Brier score | Log loss |
|---|---:|---:|
| Seven days before the recorded announcement | 0.086291 | 0.276384 |
| One day before the recorded announcement | 0.053092 | 0.175384 |
| Fixed 50% | 0.250000 | 0.693147 |

The [seven-day calibration table](report/main/calibration.csv) compares the average price in each probability range with the share of Yes outcomes. The diagonal represents perfect agreement. Group sizes range from 2 to 16, so individual outcomes can move the observed rates substantially.

![Seven-day market probabilities and observed Yes frequencies](report/main/calibration.svg)

[Scores](report/main/scores.csv) · [Bootstrap estimates](report/advanced/bin_bias_bootstrap.csv) · [Paired comparison](report/advanced/window_comparison.csv)

## Sample and design

The first six pages of closed events ordered by ID yielded 120 parent events scheduled to end in June 2026 UTC. The June filter applies to the parent event's scheduled end date. Actual announcements can fall outside June.

Screening and selecting one contract per eligible event yielded 59 candidates. After timing, price and evidence checks, 38 met the project's Grade A criteria. The [frozen snapshot](data/snapshot.csv) contains both prices, outcomes and evidence links.

Each target is measured from the recorded public announcement. The analysis takes the latest available Yes quote at or before the target, allowing up to 48 hours of lookback. It evaluates existing prices directly across all 38 events. No model is fitted and no time split is used.

## Reproduce the analysis

Use the updated scripts from this revision. Open PowerShell in the repository root on Windows with Python 3.13 installed.

### 1. Set up the environment

Skip environment creation if the project already has a working Python 3.13 virtual environment.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --timeout 120 --retries 10 -r requirements-lock.txt
```

### 2. Verify the input

```powershell
(Get-FileHash data/snapshot.csv -Algorithm SHA256).Hash
```

Expected SHA-256 for the exact CSV used here

```text
A4C6A60C2AFD3145AE99C11DDFB5FF4DA11A05DB17B4C333FB35BB6AAD26AC5E
```

If the hash differs, check the file revision, encoding and line endings before comparing results. The frozen CSV is sufficient for scoring. Raw API downloads are only needed to reconstruct the quotes.

### 3. Run the scripts in order

```powershell
.\.venv\Scripts\python.exe analyze.py
.\.venv\Scripts\python.exe explore_advanced.py
.\.venv\Scripts\python.exe compare_windows.py
```

| Script | Expected output |
|---|---|
| `analyze.py` | Scores, calibration table and SVG chart in `report/main/` |
| `explore_advanced.py` | Within-group bootstrap estimates in `report/advanced/bin_bias_bootstrap.csv` |
| `compare_windows.py` | Paired prices in `data/window_demo.csv` and comparison and sensitivity tables in `report/advanced/` |

Check for 38 observations, 16 Yes outcomes and seven-day group counts of 16, 5, 2, 5 and 10 in ascending price order.

## Scope

This is a small sample from one platform. Selection by event ID and availability of timestamp evidence may affect the results. Lower one-day error does not establish better calibration or a trading advantage.
