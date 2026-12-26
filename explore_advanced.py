from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent

out = ROOT / "report/advanced"

out.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(ROOT / "data/snapshot.csv")

df["group"] = (
    (df["p_raw"] * 5)
    .astype(int)
    .clip(upper=4)
)

rng = np.random.default_rng(2026)

results = []

for group, data in df.groupby("group"):

    errors = (
        data["y"] - data["p_raw"]
    ).to_numpy()

    samples = rng.choice(
        errors,
        size=(5000, len(errors)),
        replace=True
    )

    biases = samples.mean(axis=1)

    results.append({
        "group": group,
        "n": len(errors),
        "bias": errors.mean(),
        "lo": np.quantile(biases, 0.025),
        "hi": np.quantile(biases, 0.975)
    })

result = pd.DataFrame(results)

print(result)

result.to_csv(
    out / "bin_bias_bootstrap.csv",
    index=False
)