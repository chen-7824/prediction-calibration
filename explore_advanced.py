from pathlib import Path
import hashlib
import math
import sys
import pandas as pd

def scores(y, p):
    q = p.clip(1e-15, 1 - 1e-15)
    loss = [-(t * math.log(v) + (1 - t) * math.log1p(-v))
            for t, v in zip(y, q)]
    return ((p - y).pow(2).mean(), sum(loss) / len(loss))

path = Path(sys.argv[1])
cut = pd.to_datetime(sys.argv[2], utc=True)
d = pd.read_csv(path, dtype={"event_id": str, "market_id": str,
                             "yes_token_id": str})
for col in ("reveal_ts", "label_known_ts", "quote_ts"):
    if not d[col].astype(str).str.endswith("Z").all():
        raise SystemExit(f"Use UTC timestamps ending in Z: {col}")
    d[col] = pd.to_datetime(d[col], utc=True, format="ISO8601")
for col in ("event_id", "market_id", "yes_token_id", "reveal_source",
            "label_source", "quote_source"):
    if d[col].fillna("").astype(str).str.strip().eq("").any():
        raise SystemExit(f"Missing source or identifier: {col}")
d["y"] = pd.to_numeric(d["y"])
d["p_raw"] = pd.to_numeric(d["p_raw"])
d["target_ts"] = d["reveal_ts"] - pd.Timedelta(days=7)
lag = d["target_ts"] - d["quote_ts"]
if (d.empty or d["event_id"].duplicated().any()
        or d["market_id"].duplicated().any()
        or not d["y"].isin([0, 1]).all()
        or not d["p_raw"].between(0, 1).all()
        or not lag.between(pd.Timedelta(0), pd.Timedelta(hours=48)).all()
        or not d["label_known_ts"].ge(d["reveal_ts"]).all()):
    raise SystemExit("Invalid snapshot. Check IDs, labels, prices and timing.")
train = d[d["label_known_ts"] < cut]
test = d[d["target_ts"] >= cut].copy()
if train.empty or test.empty or train["y"].nunique() < 2:
    raise SystemExit("Insufficient train/test coverage. Audit the sample.")
out = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("report")
out.mkdir(parents=True, exist_ok=True)
predictions = {"market": test["p_raw"],
               "constant_0.5": pd.Series(0.5, index=test.index),
               "train_rate": pd.Series(train["y"].mean(), index=test.index)}
table = pd.DataFrame.from_dict(
    {key: scores(test["y"], value) for key, value in predictions.items()},
    orient="index", columns=["brier", "log_loss"])
table["n_test"] = len(test)
table.to_csv(out / "scores.csv", index_label="model")
bins = pd.qcut(test["p_raw"], q=min(5, len(test)), duplicates="drop")
test["group"] = bins.cat.codes if bins.notna().all() else 0
rel = test.groupby("group").agg(n=("y", "size"), p=("p_raw", "mean"),
                               observed=("y", "mean"))
rel.to_csv(out / "calibration.csv")
# 坐标轴对应 0–1，SVG 可直接用浏览器查看。
def xy(prob, observed):
    return 75 + 420 * prob, 465 - 420 * observed

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="560" height="530" viewBox="0 0 560 530">',
       '<rect width="560" height="530" fill="white"/>',
       '<g font-family="sans-serif" font-size="13">',
       '<text x="285" y="25" text-anchor="middle">7-day calibration (test events)</text>',
       '<path d="M 75 45 V 465 H 495" fill="none" stroke="#222"/>',
       '<line x1="75" y1="465" x2="495" y2="45" stroke="#888" stroke-dasharray="5 4"/>']
for i in range(6):
    v = i / 5
    x, y = xy(v, v)
    svg.append(f'<text x="{x}" y="487" text-anchor="middle">{v:.1f}</text>')
    svg.append(f'<text x="63" y="{y+4}" text-anchor="end">{v:.1f}</text>')
for row in rel.itertuples():
    x, y = xy(row.p, row.observed)
    svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#176b92"/>')
    svg.append(f'<text x="{x+8}" y="{y-7}">n={row.n}</text>')
svg.extend(['<text x="285" y="512" text-anchor="middle">Mean reference probability</text>',
            '<text x="20" y="255" transform="rotate(-90 20 255)" text-anchor="middle">Observed Yes rate</text>',
            '</g></svg>'])
(out / "calibration.svg").write_text("".join(svg), encoding="utf-8")
print(f"Cutoff: {cut}; train={len(train)}, test={len(test)}, "
      f"between={len(d)-len(train)-len(test)}")
print("Snapshot SHA-256:", hashlib.sha256(path.read_bytes()).hexdigest())
print(table)

if len(test) < 10:
    raise SystemExit('Too few test events for this exercise')
records = []
for seed in range(500):
    draw = test.sample(n=len(test), replace=True, random_state=seed)
    gap = (draw['y'] - draw['p_raw']).groupby(draw['group']).mean()
    records.append(gap)
boot = pd.DataFrame(records)
result = pd.DataFrame({'lo': boot.quantile(.025), 'hi': boot.quantile(.975),
                       'valid_draws': boot.count(), 'original_n': rel['n']})
result.to_csv(out / 'bin_bias_bootstrap.csv', index_label='group')
