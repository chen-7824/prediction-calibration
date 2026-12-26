# Research protocol

## 1. Data source and scope

The study covers 120 Polymarket parent events from the first six pages of the original JSON download. The date filter applies to each parent event’s scheduled end date, from 1 to 30 June 2026 inclusive (UTC). This sample covers only part of the market.

## 2. Contract selection

Include settled Yes/No contracts on sports, elections and economic data releases. Exclude contracts that settle on whether someone makes a statement. Select one contract per parent event by sorting eligible market IDs as strings and taking the first. If that contract later fails a check, do not substitute another.

### 2.1 Reproducing the selection

The [event screening log](event_screening.csv) records category decisions and reasons for exclusion. These judgments were compiled from existing candidate and audit records. Python applies them consistently to the original data.

The [selection script](../rebuild_candidates.py) reads six JSON pages and performs the following checks.

1. Verify scheduled end dates and check for duplicate parent event IDs.
2. List all contracts under each parent event.
3. Keep closed, resolved contracts with exactly two outcomes, Yes and No.
4. Apply the recorded category decisions.
5. Select the first eligible market ID in lexicographic order for each parent.
6. Match the Yes outcome to its token ID.
7. Read each price history and check for duplicate timestamps.

This process yields [59 candidates](step23_candidates.csv). Applying the [exclusion list](exclusions.csv) leaves 38 Grade A contracts.

## 3. Verifying timestamps

- `reveal_ts` records a verifiable public announcement time
  supported by official announcements, competition records
  or reputable media reports.
- When the exact announcement time is unavailable, the
  original publication time of a credible report may be used.
- The recorded timestamp may differ from the earliest
  public disclosure. Any known discrepancy must be documented.
- Market settlement timestamps must not be used as substitutes
  for public announcement timestamps.
- `label_known_ts` records the verified final on-chain
  settlement time.
- Supporting evidence must be retained for each record.
- Keep evidence links for each record.

## 4. Evidence grades

| Grade | Evidence | Decision |
|---|---|---|
| A | A credible source documents a specific public result time. | Include |
| B | A result is documented, but the contract may have been decided earlier. | Exclude |
| C | The public result time cannot be verified. | Exclude |

### Timestamp uncertainty

Market 525570 was retained in the exploratory analysis
with a documented timestamp limitation.

The final outcome was confirmed, but the exact time
of mathematical elimination remains uncertain.

A separate sensitivity check was conducted by excluding
this observation.

## 5. Price selection

Set the main target seven days before the recorded announcement and the comparison target one day before it. For each target, use the latest Yes quote in the preceding 48 hours, including both endpoints. Never use a later quote. Paired comparisons require valid prices at both horizons.

## 6. Statistical analysis

Evaluate all eligible contracts together. No model is trained and no train/test split is used. Compare forecasts with a constant 50% benchmark using Brier score and log loss. Assess calibration in five equal-width probability groups.

Use 5,000 bootstrap resamples with random seed 2026. For the horizon comparison, keep each event’s two prices and outcome together during resampling. Check sensitivity by removing one event at a time.

## 7. Audit requirements

- Manually verify at least 20% of recorded announcement times.
- Document discrepancies and reasons for exclusion.
- Preserve raw data and maintain a record of changes.


## 8. Frozen dataset

The [frozen snapshot](../data/snapshot.csv) contains 38 Grade A contracts. Both horizons use the 48-hour lookback described above. All 38 contracts enter the analysis.

**SHA-256**

`A4C6A60C2AFD3145AE99C11DDFB5FF4DA11A05DB17B4C333FB35BB6AAD26AC5E`
