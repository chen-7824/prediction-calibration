from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent

out = ROOT / "report/main"

out.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    ROOT / "data/snapshot.csv",
    dtype={
        "event_id": str,
        "market_id": str,
        "yes_token_id": str
    }
)

assert not df.empty

assert df["event_id"].is_unique
assert df["market_id"].is_unique

assert not df.isna().any().any()

assert df["y"].isin([0, 1]).all()

assert df["p_raw"].between(0, 1).all()
assert df["p1"].between(0, 1).all()

reveal = pd.to_datetime(
    df["reveal_ts"], utc=True
)

label = pd.to_datetime(
    df["label_known_ts"], utc=True
)

assert (label >= reveal).all()

for days, col in [(7, "quote_ts"), (1, "quote1_ts")]:

    target = reveal - pd.Timedelta(days=days)

    quote = pd.to_datetime(df[col], utc=True)

    lag = target - quote

    assert lag.between(
        pd.Timedelta(0),
        pd.Timedelta(hours=48)
    ).all()

print("Validation passed")
print("Sample size:", len(df))

def scores(y, p):

    q = np.clip(p, 1e-15, 1 - 1e-15)

    brier = np.mean((p - y) ** 2)

    log_loss = -np.mean(
        y * np.log(q)
        + (1 - y) * np.log(1 - q)
    )

    return brier, log_loss

predictions = {
    "market_7d": df["p_raw"],
    "market_1d": df["p1"],
    "constant_0.5": np.full(len(df), 0.5)
}

results = []

for name, p in predictions.items():

    brier, loss = scores(df["y"], p)

    results.append({
        "model": name,
        "brier": brier,
        "log_loss": loss,
        "n": len(df)
    })

table = pd.DataFrame(results)

print(table)

table.to_csv(
    out / "scores.csv",
    index=False
)

df["group"] = (
    (df["p_raw"] * 5)
    .astype(int)
    .clip(upper=4)
)

cal = df.groupby("group").agg(
    n=("y", "size"),
    predicted=("p_raw", "mean"),
    observed=("y", "mean")
)

cal["bias"] = cal["observed"] - cal["predicted"]

print(cal)

cal.to_csv(out / "calibration.csv")

plt.figure(figsize=(7, 7))

plt.plot(
    [0, 1], [0, 1],
    linestyle="--",
    color="gray",
    label="Perfect calibration"
)

plt.scatter(
    cal["predicted"],
    cal["observed"],
    color="teal",
    s=70,
    label="Market"
)

plt.xlabel("Mean predicted probability")
plt.ylabel("Observed event frequency")
plt.title("7-day Probability Calibration")

plt.xlim(-0.03, 1.03)
plt.ylim(-0.03, 1.03)

plt.legend()
plt.grid(alpha=0.3)

plt.savefig(
    out / "calibration.svg",
    bbox_inches="tight"
)