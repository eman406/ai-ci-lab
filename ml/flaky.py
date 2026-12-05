import pandas as pd

df = pd.read_csv("ml/test_runs.csv")

df["failed"] = (df["result"] == "fail").astype(int)

results = []

for test, group in df.groupby("test"):
    group = group.sort_values("run")

    flips = group["failed"].diff().abs().sum()
    runs = len(group)

    flip_rate = flips / (runs - 1) if runs > 1 else 0

    results.append({
        "test": test,
        "flips": int(flips),
        "flip_rate": flip_rate
    })

summary = pd.DataFrame(results)

summary = summary.sort_values(
    "flip_rate",
    ascending=False
)

print("Flaky Test Ranking")
print("------------------")
print(summary.to_string(index=False))

quarantined = summary[
    summary["flip_rate"] >= 0.20
]["test"].tolist()

with open("quarantine.txt", "w") as file:
    for test in quarantined:
        file.write(test + "\n")

print("\nQuarantined Tests:")
print(quarantined)

print("\nFlaky test detection completed!")