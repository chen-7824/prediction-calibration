# How well did Polymarket prices predict outcomes?

Across 38 contracts, the one-day price was closer to the outcome than the seven-day price in **31 cases**. The seven-day price was closer in five cases, and two were tied.

[Full report](report/report.md) · [Research protocol](report/protocol.md) · [Sample selection](report/sample_flow.md) · [Data audit](report/data_audit.md) · [Project log](report/log.md)

## Forecast accuracy

Each forecast was scored against the same 38 outcomes, including 16 Yes results. Lower scores indicate smaller errors.

| Forecast | Brier score | Log loss |
|---|---:|---:|
| Seven-day Yes price | 0.086291 | 0.276384 |
| One-day Yes price | 0.053092 | 0.175384 |
| Fixed 50% | 0.250000 | 0.693147 |

The one-day Brier score was 0.0332 lower on average. The difference stayed negative in all 38 [leave-one-out comparisons](report/advanced/sensitivity.csv).

[Scores](report/main/scores.csv) · [Paired comparison](report/advanced/window_comparison.csv)

## Seven-day calibration

How often did contracts priced near 70% actually resolve Yes? Five contracts fell in the 60–80% range. Their average price implied a 71.93% probability, and three resolved Yes (60%). A single outcome changes the observed rate in this group by 20 percentage points.

![Seven-day calibration. The diagonal shows where average prices equal observed Yes rates.](report/main/calibration.svg)

The five [price groups](report/main/calibration.csv) contain 16, 5, 2, 5 and 10 contracts, respectively. The [bootstrap estimates](report/advanced/bin_bias_bootstrap.csv) describe variation within these small groups. Lower prediction error at one day alone does not establish better calibration.

## From 2,378 contracts to 38 observations

The first six pages of closed Polymarket events, ordered by ID, contained 120 parent events scheduled to end in June 2026 UTC. The date filter applies to the parent event. An individual result may have been announced outside June.

| Stage | What happens | Output |
|---|---|---|
| [Explore the API response](notebooks/01_raw_explore.ipynb) | Inspect five trial events and identify outcome labels and token IDs. | Field definitions and examples in the notebook |
| [Screen contracts](rebuild_candidates.py) | Keep settled Yes/No markets, apply the [recorded category decisions](report/event_screening.csv), then select the first eligible market ID in string order per parent. | [59 candidates](report/step23_candidates.csv) |
| [Select the sample](notebooks/02_sample_selection.ipynb) | Apply [21 documented exclusions](report/exclusions.csv) and check contract IDs against the available snapshots. | [38 selected contracts](data/selected_markets.csv) |
| [Rebuild prices](notebooks/03_price_selection.ipynb) | Read [reviewed timestamps](data/snapshot_working.csv), retrieve both quotes from local histories and compare the rebuilt file with the frozen snapshot. | [38 paired observations](data/snapshot.csv) |

For each contract, the targets are seven days and one day before the recorded public announcement. Each price is the last Yes quote at or before its target, with a maximum lookback of 48 hours. The study evaluates market prices directly, with no model fitting or train/test split.

## Reproduce the analysis

The frozen CSV contains everything needed to reproduce the scores, chart and statistical comparisons. Run the following commands from the repository root in Windows PowerShell with Python 3.13 installed.

### 1. Set up the environment

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --timeout 120 --retries 10 -r requirements-lock.txt
```

### 2. Verify the input

```powershell
(Get-FileHash data/snapshot.csv -Algorithm SHA256).Hash
```

Expected SHA-256 for the frozen snapshot

```text
A4C6A60C2AFD3145AE99C11DDFB5FF4DA11A05DB17B4C333FB35BB6AAD26AC5E
```

If the hash differs, check the file revision, encoding and line endings before comparing results.

### 3. Run the analysis

```powershell
.\.venv\Scripts\python.exe analyze.py
.\.venv\Scripts\python.exe explore_advanced.py
.\.venv\Scripts\python.exe compare_windows.py
```

- [analyze.py](analyze.py) writes the scores, calibration table and chart to `report/main/`.
- [explore_advanced.py](explore_advanced.py) resamples observations within each price group 5,000 times.
- [compare_windows.py](compare_windows.py) creates the [paired dataset](data/window_demo.csv), resamples whole events and repeats the comparison with each event removed in turn. Both bootstrap analyses use seed 2026 and write results to `report/advanced/`.

### Rebuilding the sample from raw data

The original API downloads are stored locally under `data/raw/` and excluded from Git. The exploration notebook needs `event_trial.json`. Candidate screening needs the six event pages and the candidate price histories. Rebuilding the paired quotes needs the retained contracts’ historical prices. The sample selection notebook can run from the committed CSV files alone.

## Limitations

The sample covers one platform and a limited set of events. Related outcomes may reflect the same news. A recorded announcement can also follow the first public disclosure.

For market 525570, the winner is known, but the exact time Scottie Scheffler was eliminated remains uncertain. Excluding this contract leaves 37 observations. The one-day Brier score remains lower (0.054521 versus 0.087054 at seven days).

