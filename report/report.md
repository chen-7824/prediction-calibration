# Polymarket price calibration and forecast accuracy

## Findings

Across 38 contracts, the seven-day market forecast had a Brier score of **0.086291**, compared with **0.250000** for a fixed 50% forecast. At one day the score fell to **0.053092**. The one-day price was closer to the outcome in 31 cases, farther away in five and unchanged in accuracy in two.

Calibration asks a separate question. When prices imply a probability near 70%, how often does Yes occur? The five contracts in the 60–80% range averaged 71.93% and three resolved Yes. With five observations, one outcome changes the observed rate by 20 percentage points. That makes the observed 11.93-point gap difficult to interpret as a persistent pattern.

## Sample selection

The [Polymarket events API](https://gamma-api.polymarket.com/events) request log dates the six event pages to 19 December 2026 UTC. The sample covers the first 120 closed parent events ordered by ID with scheduled end dates in June 2026 UTC. The filter applies to the parent event. A contract's actual result may have become public outside June.

| Stage | Remaining | Selection rule |
|---|---:|---|
| Parent events | 120 | First six pages of 20 |
| Contracts within those events | 2,378 | Expand each parent into its markets |
| Closed binary candidates | 2,355 | Exclude 22 open markets and one non-Yes/No market |
| Eligible contracts | 2,013 | Screen for sports, elections and economic releases with identifiable outcomes |
| One contract per eligible parent | 59 | Sort eligible market IDs as text and take the first per parent |
| Initial snapshot | 51 | Exclude four timing or contract ambiguities and four missing seven-day quotes |
| Final Grade A sample | 38 | Exclude seven Grade B and six Grade C records |

Grade B cases could have been decided earlier than the documented result, for example through elimination. Grade C cases lacked a sufficiently precise public result time. The retained sample contains 16 Yes and 22 No outcomes. The [audit log](data_audit.md) documents individual decisions. See also the [sample flow](sample_flow.md) and [protocol](protocol.md).

## How the forecasts were evaluated

The [snapshot](../data/snapshot.csv) separates the recorded public result time (`reveal_ts`) from the time the final market label was available (`label_known_ts`). The public result time anchors both targets. A documented announcement is evidence of publication, though earlier disclosure remains possible.

For each event, subtract seven days or one day from the recorded result time. Select the latest Yes quote from the preceding 48 hours, including both endpoints. Thus a one-day quote may actually precede the announcement by up to three days. The same rule applies at seven days, giving a lead time of seven to nine days.

For example, market 564161 had a [recorded announcement](https://x.com/NBAPR/status/2056158691401801971) at 2026-05-17 23:43:28 UTC. Its seven-day target was 10 May at 23:43:28 UTC. The last eligible quote was 0.008 at 12:00 UTC that day. Its one-day quote was 0.0045. The contract resolved No.

The analysis scores all 38 contracts at both horizons. It uses no fitted model, training sample or cutoff. Each event receives equal weight. The Brier score averages squared differences between probability and outcome (Yes = 1, No = 0). Log loss penalizes confident errors more heavily. Lower values are better for both measures.

## Forecast accuracy

| Forecast | Events | Brier score | Log loss |
|---|---:|---:|---:|
| Seven-day Yes price | 38 | 0.086291 | 0.276384 |
| One-day Yes price | 38 | 0.053092 | 0.175384 |
| Fixed 50% | 38 | 0.250000 | 0.693147 |

Both market forecasts beat the fixed benchmark on both metrics. These [scores](main/scores.csv) summarize prediction error. To assess calibration, the next section compares prices with outcome frequencies.

## Seven-day calibration

Five equal-width groups divide the probability scale. Each includes its lower endpoint and excludes its upper endpoint, except the final group, which includes 100%. The gap equals the observed Yes rate minus the mean price. A negative gap means the market assigned a higher average probability than the observed rate.

| Price range | Yes / total | Mean price | Yes rate | Gap (pp) | 95% bootstrap range (pp) |
|---|---:|---:|---:|---:|---:|
| 0–20% | 1 / 16 | 7.17% | 6.25% | −0.92 | −8.37 to +11.45 |
| 20–40% | 1 / 5 | 26.99% | 20.00% | −6.99 | −26.70 to +28.81 |
| 40–60% | 1 / 2 | 52.75% | 50.00% | −2.75 | −55.50 to +50.00 |
| 60–80% | 3 / 5 | 71.93% | 60.00% | −11.93 | −54.33 to +27.60 |
| 80–100% | 10 / 10 | 94.05% | 100.00% | +5.95 | +2.85 to +9.70 |

![Seven-day calibration by price range](main/calibration.svg)

The ranges use 5,000 draws with replacement within each group, preserving its size. Each draw resamples whole forecast–outcome pairs and recomputes the gap. The table gives the 2.5th and 97.5th percentiles in percentage points (pp), using NumPy's default random generator seeded at 2026 and processing groups in ascending order.

All ten events in the highest group resolved Yes. Every resample therefore has a 100% Yes rate. Its positive range cannot establish systematic underpricing because the resampling procedure cannot introduce a No outcome absent from the group.

[Calibration data](main/calibration.csv) · [Bootstrap results](advanced/bin_bias_bootstrap.csv)

## Paired comparison and sensitivity

All 38 events had [quotes at both horizons](../data/window_demo.csv). The difference in Brier score, one day minus seven days, was **−0.033200**. Resampling the 38 events with replacement 5,000 times, keeping both prices and the outcome together, gave a central 95% range of **−0.065930 to −0.004534** using a fresh NumPy generator seeded at 2026.

To check whether one event drove the result, the analysis removed each event in turn and recalculated the difference on the other 37. The differences ranged from **−0.038454 to −0.024137**. The one-day score remained lower in all 38 checks. This comparison allows for more information to arrive closer to the outcome. It does not establish improved calibration at one day.

[Window comparison](advanced/window_comparison.csv) · [Leave-one-out results](advanced/sensitivity.csv)

### Additional timestamp sensitivity check

Market 525570 concerns Scottie Scheffler's chances of
winning the 2025 U.S. Open. Although the final outcome
was confirmed, the exact time of mathematical elimination
could not be established.

Excluding this contract reduced the sample to 37 events.
The seven-day Brier score was 0.087054, compared with
0.054521 at one day.

The relative performance of the two forecast horizons
remained unchanged.

## Limitations and reproduction

This retrospective sample is restricted to one platform, the first six pages and events with sufficient evidence. Related contracts can respond to common news, making event-level bootstrap ranges too narrow. Small groups and uncertainty about the earliest disclosure further limit generalization.

Follow the [reproduction instructions](../README.md#reproduce-the-analysis) using the frozen snapshot. The event-page retrieval date does not establish when historical quotes were downloaded. Individual evidence links are stored in the snapshot.

Snapshot SHA-256

```text
A4C6A60C2AFD3145AE99C11DDFB5FF4DA11A05DB17B4C333FB35BB6AAD26AC5E
```
