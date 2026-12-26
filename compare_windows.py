import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/snapshot.csv",
    dtype={"event_id": str}
)

window = df[
    ["event_id", "y", "p_raw", "p1"]
].copy()

window = window.rename(
    columns={"p_raw": "p7"}
)

window.to_csv(
    "data/window_demo.csv",
    index=False
)

window["loss7"] = (
    window["p7"] - window["y"]
) ** 2

window["loss1"] = (
    window["p1"] - window["y"]
) ** 2

diff = (
    window["loss1"] - window["loss7"]
).to_numpy()

rng = np.random.default_rng(2026)

draws = rng.choice(
    diff,
    size=(5000, len(diff)),
    replace=True
)

means = draws.mean(axis=1)

comparison = pd.DataFrame([{
    "n": len(window),
    "brier7": window["loss7"].mean(),
    "brier1": window["loss1"].mean(),
    "difference": diff.mean(),
    "lo": np.quantile(means, 0.025),
    "hi": np.quantile(means, 0.975)
}])

print(comparison)

comparison.to_csv(
    "report/advanced/window_comparison.csv",
    index=False
)

results = []

for event in window["event_id"]:

    subset = window[
        window["event_id"] != event
    ]

    b7 = subset["loss7"].mean()
    b1 = subset["loss1"].mean()

    results.append({
        "removed_event": event,
        "n": len(subset),
        "brier7": b7,
        "brier1": b1,
        "difference": b1 - b7
    })

sensitivity = pd.DataFrame(results)

print(
    "Ranking reversals:",
    (sensitivity["difference"] > 0).sum()
)

sensitivity.to_csv(
    "report/advanced/sensitivity.csv",
    index=False
)