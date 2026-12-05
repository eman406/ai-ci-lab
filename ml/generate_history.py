
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600

df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
})

# TODO 1: Create a failure score
score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    - 3.2
    + rng.normal(0, 0.3, n)
)

# TODO 2: Convert score into probability and generate failures
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)

df.to_csv("ml/build_history.csv", index=False)

# TODO 3: Generate test re-run history
test_data = []

test_probabilities = {
    "test_1": 0.0,
    "test_2": 0.0,
    "test_3": 0.35,
    "test_4": 0.40,
    "test_5": 0.45,
}

for test, fail_chance in test_probabilities.items():
    for run in range(1, 21):
        result = "fail" if rng.random() < fail_chance else "pass"
        test_data.append({
            "test": test,
            "run": run,
            "result": result
        })

test_df = pd.DataFrame(test_data)
test_df.to_csv("ml/test_runs.csv", index=False)

print("Build history and test runs generated successfully!")
print("Build history shape:", df.shape)
print("Test runs shape:", test_df.shape)
