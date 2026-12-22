# prediction-calibration

How well did Polymarket prices predict outcomes a week ahead? A small study of 51 contracts, with 14 held out for evaluation.

[Full report](report/report.md) · [Sample flow](report/sample_flow.md) · [Audit log](report/data_audit.md) · [Research protocol](report/protocol.md)

## Question

When a Yes contract trades at 70 cents, do similar events resolve Yes about 70% of the time? This project compares quoted probabilities with observed frequencies and measures prediction error against two simple benchmarks.

## Data

The sample starts with the first 120 closed Polymarket events ordered by ID and scheduled to end in June 2026 UTC. The [events API](https://gamma-api.polymarket.com/events) returned 2,378 contracts across those events on 19 December 2026. The date filter applies to scheduled end dates, so actual announcements can fall outside June.

After screening by category, I chose one eligible Yes/No contract per parent event by sorting market IDs as strings and taking the first. Of 59 candidates, four lacked a timely price and four had unresolved timing or contract ambiguities. The [frozen snapshot](data/snapshot.csv) contains the remaining 51 records with links to price, announcement and settlement evidence.

## Method

- **Reference price.** Subtract seven days from the recorded announcement time. Use the latest Yes quote at or before that target, going back at most 48 hours.
- **Time split.** The cutoff is 15 June 2026 at 00:00 UTC. Training uses outcomes known before the cutoff. Testing uses targets at or after it. Three events crossed the cutoff and were excluded from scoring.
- **Evaluation.** Compare market prices with a fixed 50% forecast and the training Yes rate (10/34). Measure Brier score and log loss, then compare forecast and observed frequencies in five groups ordered by price.

## Results

The market had the lowest prediction error on the 14 held-out events. Lower scores are better for both measures.

| Forecast | Brier score | Log loss |
|---|---:|---:|
| Seven-day Yes price | 0.044491 | 0.166705 |
| Fixed 50% | 0.250000 | 0.693147 |
| Training Yes rate | 0.321799 | 0.848575 |

The largest calibration gap was in the middle group. Its two events had a mean forecast of 70.75% and both resolved Yes, a gap of 29.25 percentage points.

![Observed Yes frequency versus mean market price](report/main/calibration.svg)

[Scores](report/main/scores.csv) · [Calibration table](report/main/calibration.csv)

## Reproduction

Download the repository or clone it with Git. Open PowerShell in the project root, where `analyze.py` is located. These commands use Python 3.13 on Windows.

**1. Create a virtual environment and install the recorded dependencies.**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --timeout 120 --retries 10 -r requirements-lock.txt
```

**2. Check the installation with the six practice events.**

```powershell
.\.venv\Scripts\python.exe analyze.py data/practice.csv 2026-07-01T00:00:00Z report/practice
```

Expected split: `train=2, test=3, between=1`.

**3. Verify the frozen input.** Use `data/snapshot.csv` from the same project revision as the report. If it is missing, obtain the original frozen CSV from the project maintainer. The raw API downloads are unnecessary for scoring. A fresh API query may return different data.

```powershell
Get-FileHash data/snapshot.csv -Algorithm SHA256
```

Expected SHA-256: `4F92781A110280B6336D510C222F54E5241EF1920D079981652BF984B9C7892F`.

**4. Reproduce the main analysis.** The cutoff file should contain `2026-06-15T00:00:00Z`.

```powershell
$cutoff = (Get-Content report/cutoff.txt -Raw).Trim()
.\.venv\Scripts\python.exe analyze.py data/snapshot.csv $cutoff report/main
Get-ChildItem report/main
```

Expected split: `train=34, test=14, between=3`. Check for `scores.csv`, `calibration.csv` and `calibration.svg` in `report/main/`. The [full report](report/report.md) includes the optional bootstrap and one-day comparison.

## Limitations

Each group contains only two or three events. Related events may also respond to the same news. The results describe this sample and cannot establish a general pattern of miscalibration across Polymarket or other platforms.

For 23 of 51 events, a settlement announcement served as a proxy for the first public result. A delay in settlement can shift the reference price later than intended. The remaining 28 events had separate public evidence for the announcement time.
