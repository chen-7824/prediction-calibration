# Project Log

This document records the data processing, quality control,
technical issues and reproducibility checks performed during
the Polymarket probability calibration study.

## 1. Data Collection

- Retrieved six pages of closed events from the Polymarket Gamma API.
- Collected 120 parent events containing 2,378 contracts.
- Applied the scheduled parent-event end date filter from
  1 June 2026 to 30 June 2026 (UTC).
- Preserved the original JSON responses and API request logs
  for subsequent verification.

### Historical Price API Migration

The original CLOB price history endpoint returned an error
indicating that the service had been retired.

The historical price collection process was updated to use
the replacement Data API endpoint:

https://data-api.polymarket.com/v2/prices-history

Historical price data was retrieved using 12-hour intervals
and stored locally for reproducible price extraction.

## 2. Data Screening

Applied deterministic filtering rules and documented
event-category decisions to construct the candidate sample.

| Screening stage | Remaining records |
|---|---:|
| Original contracts | 2,378 |
| Resolved binary contracts | 2,355 |
| Category-eligible contracts | 2,013 |
| One contract per parent event | 59 |
| Eligible after initial timing and rule checks | 55 |
| Valid seven-day price coverage | 51 |
| Grade A evidence | 38 |
| Valid paired observations | 38 |

The screening script was reconstructed using the original
event data and documented category decisions.

All 59 candidate records and 15 fields were reproduced
consistently with the original candidate file.

Related files:

- `rebuild_candidates.py`
- `report/event_screening.csv`
- `report/step23_candidates.csv`
- `report/exclusions.csv`

## 3. Timestamp and Evidence Review

Market settlement timestamps may occur later than the
actual public announcement of an outcome. Using settlement
timestamps as announcement proxies could introduce
information leakage into historical forecasts.

To reduce this risk, announcement timestamps were reviewed
using official publications, competition records and
reputable media reports.

The 51 initially eligible contracts were classified into
three evidence grades.

| Grade | Records | Decision |
|---|---:|---|
| A | 38 | Retained |
| B | 7 | Excluded due to potential earlier outcome determination |
| C | 6 | Excluded due to insufficient timestamp evidence |

Only Grade A contracts were retained for the main analysis.

Announcement timestamps and final settlement timestamps
were recorded separately. Supporting evidence was preserved
for individual contracts.

Detailed screening decisions and independent review records
are maintained in [data_audit.md](data_audit.md).

### Manual Verification

The review procedure was revised from independent
verification to manual verification by the researcher.

Eight of the 38 retained contracts (21.1%) were manually
reviewed against supporting evidence.

The review covered announcement timestamps, time zone
conversions, outcome consistency and source reliability.

Known discrepancies and remaining uncertainties were
documented in the data audit.

## 4. Data Quality Validation

The following validation checks were performed before
statistical analysis.

| Validation check | Result |
|---|---|
| Unique parent event IDs | Passed |
| Unique market IDs | Passed |
| Missing values in the final snapshot | None |
| Binary outcome labels | Passed |
| Probability values within [0, 1] | Passed |
| Duplicate historical price timestamps | None detected |
| Seven-day quotation window | Passed |
| One-day quotation window | Passed |
| Settlement timestamp consistency | Passed |
| Contract identity consistency across datasets | Passed |

For each contract, the latest available quotation at or
before the target timestamp was selected, with a maximum
lookback of 48 hours.

All 38 retained contracts had valid quotations at both
forecast horizons.

## 5. Snapshot Integrity

The final analytical dataset was frozen in
`data/snapshot.csv`.

- Total observations: 38
- Yes outcomes: 16
- No outcomes: 22
- Hash algorithm: SHA256

Frozen snapshot SHA256:

`A4C6A60C2AFD3145AE99C11DDFB5FF4DA11A05DB17B4C333FB35BB6AAD26AC5E`

### Git Line Ending Correction

Automatic line ending conversion by Git previously caused
a SHA256 mismatch between local and cloned CSV files.

The following rule was added to `.gitattributes` to preserve
the original snapshot bytes:

    data/snapshot.csv -text

The snapshot was subsequently reconstructed from the
historical price files. The reconstructed snapshot produced
the same SHA256 hash as the frozen dataset.

Verification result: Passed.

## 6. Reproducibility Check

The Python dependency versions were recorded in
`requirements-lock.txt`.

A separate virtual environment was created to verify
that the main analysis could be reproduced independently.

The same frozen dataset and analysis script were executed
in both environments.

| Output file | SHA256 comparison |
|---|---|
| `report/main/scores.csv` | Identical |
| `report/main/calibration.csv` | Identical |

Both environments produced consistent numerical results.

Verification result: Passed.

## 7. Statistical Analysis Verification

### 7.1 Probability Calibration

All 38 observations were evaluated using five equal-width
probability intervals.

The group sizes were 16, 5, 2, 5 and 10, respectively.

The sum of the group sizes matched the total number of
observations in the frozen snapshot.

### 7.2 Bootstrap Analysis

Within-group bootstrap resampling was performed to assess
the uncertainty of calibration gaps.

- Bootstrap iterations: 5,000
- Random seed: 2026
- Sampling method: Sampling with replacement
- Interval method: 2.5th and 97.5th percentiles
- Original group sizes preserved: Yes

The bootstrap results were independently recalculated
and matched the stored output.

### 7.3 Forecast Horizon Comparison

Seven-day and one-day forecasts were compared using
the same 38 contracts.

| Forecast | Brier Score | Log Loss |
|---|---:|---:|
| Seven-day market price | 0.086291 | 0.276384 |
| One-day market price | 0.053092 | 0.175384 |
| Constant 50% forecast | 0.250000 | 0.693147 |

The paired Brier score difference was calculated as the
one-day score minus the seven-day score.

- Mean difference: -0.033200
- Bootstrap 95% interval: [-0.065930, -0.004534]

### 7.4 Sensitivity Analysis

A leave-one-out sensitivity analysis was performed by
removing one event at a time and recalculating both
Brier scores.

- Total iterations: 38
- Observations per iteration: 37
- Ranking reversals: 0

The one-day forecast maintained a lower Brier score
throughout all 38 iterations.

This result indicates that the observed performance
ranking was not driven by a single event.

## 8. Validation Summary

The frozen dataset, historical quotation extraction,
main statistical analysis, bootstrap estimates and
sensitivity analysis were checked for consistency.

The study remains exploratory due to the limited sample
size, potential dependence between events and uncertainty
surrounding the earliest public disclosure of outcomes.

Detailed findings and research limitations are documented
in the [research report](report.md).