# Prediction Market Probability Calibration

## Research question

How closely did Polymarket Yes prices seven days before the recorded outcome announcement match the frequency of Yes outcomes? Did those prices predict outcomes more accurately than two constant forecasts?

## Data and timestamp audit

The [sample flow](sample_flow.md) starts with the first six pages of closed events ordered by ID, with scheduled end dates in June 2026 (UTC). The date filter applied to scheduled end dates, so some results became public outside June.

| Selection stage | Count |
|---|---:|
| Parent events retrieved | 120 |
| Contracts reviewed after category screening and selecting one per parent | 59 |
| Contracts with a qualifying seven-day quote | 55 |
| Frozen sample after setting aside four timing or contract ambiguities | 51 |

For each eligible parent, I selected the first market ID in lexicographic order. The [audit log](data_audit.md) records the selected contracts and exclusions. Of the 51 retained events, 28 had independent evidence of the announcement time. For the other 23, the market settlement announcement served as a proxy.

## Methods and holdout design

For each event, I used the latest Yes price at or before the seven-day target, allowing a lookback of up to 48 hours. At the UTC cutoff of 2026-06-15 00:00, 34 events with labels already known formed the training set, 14 with targets at or after the cutoff formed the test set, and three spanning the cutoff were excluded from scoring. I compared the market with a constant 50% forecast and the training Yes rate (10/34), then grouped test prices into five approximately equal-sized buckets.

## Results

On the same 14 test events, market prices had lower Brier scores and log loss than both baselines. Lower values indicate better predictive performance for both measures.

| Forecast | Brier score | Log loss |
|---|---:|---:|
| Seven-day market price | 0.044491 | 0.166705 |
| Constant 50% | 0.250000 | 0.693147 |
| Training Yes rate | 0.321799 | 0.848575 |

[Source scores](main/scores.csv)

### Calibration by price bucket

The largest absolute gap occurred in bucket 2. Both events resolved Yes, compared with a mean forecast of 70.75%, a difference of 29.25 percentage points. This estimate rests on only two observations.

| Bucket | Events | Mean Yes price | Observed Yes rate | Observed minus forecast (percentage points) |
|---|---:|---:|---:|---:|
| 0 | 3 | 0.83% | 0% | −0.83 |
| 1 | 3 | 28.17% | 0% | −28.17 |
| 2 | 2 | 70.75% | 100% | +29.25 |
| 3 | 3 | 89.05% | 100% | +10.95 |
| 4 | 3 | 97.48% | 100% | +2.52 |

![Calibration](main/calibration.svg)

[Bucket data](main/calibration.csv) · [Bootstrap estimates](advanced/bin_bias_bootstrap.csv)

Across 500 event-level bootstrap resamples, bucket 2 appeared in 449 draws. Its central 95% range for the gap was +22.5 to +36.0 percentage points. Resampling two observed Yes outcomes cannot capture the possibility of a No outcome in that bucket, so this range is descriptive.

### One-day comparison

All 14 test events had qualifying prices at both horizons (100% coverage). Using the same 48-hour lookback and [the same events](../data/window_demo.csv), the Brier score fell from 0.044491 at seven days to 0.014531 at one day. This shows lower average squared error in this sample. It does not establish better calibration at one day.

## Limitations

The sample covers one platform and a limited set of events, with only two or three observations per bucket. Shared news may make outcomes dependent and event-level bootstrap ranges too narrow. Settlement announcements can lag public results, so some reference prices may reflect information that was unavailable at the intended forecast time.

## Reproduction and sources

The [Polymarket events API](https://gamma-api.polymarket.com/events) request log records retrieval on 19 December 2026 UTC. This date applies to the event pages. The historical price downloads have no separately verified retrieval date.

For example, [Colorado Democratic Senate primary](https://polymarket.com/event/colorado-democratic-senate-primary-winner) is event 80037, market 679583. The [snapshot](../data/snapshot.csv) lists the market IDs, Yes token IDs, announcement evidence, settlement transactions and [price history](https://data-api.polymarket.com/v2/prices-history?token_id=48714878742478150158250551677796960499441604349676131777687291362760275604844&interval=max&bucket_seconds=43200) sources for individual contracts.

Run the following in PowerShell from the project root with the project environment installed. The commands use the frozen inputs and do not download live data.

```powershell
$cutoff = (Get-Content report/cutoff.txt -Raw).Trim()
.\.venv\Scripts\python.exe analyze.py data/snapshot.csv $cutoff report/main
.\.venv\Scripts\python.exe explore_advanced.py data/snapshot.csv $cutoff report/advanced
.\.venv\Scripts\python.exe -c "import pandas as pd; d=pd.read_csv('data/window_demo.csv'); print(len(d), ((d.p7-d.y)**2).mean(), ((d.p1-d.y)**2).mean())"
```

Frozen snapshot SHA-256: `4F92781A110280B6336D510C222F54E5241EF1920D079981652BF984B9C7892F`.
