import json
import os
import sys

with open("perf/baseline.json") as f:
    baseline = json.load(f)

with open("perf/current.json") as f:
    current = json.load(f)

P95_LIMIT = float(os.getenv("P95_MAX_REGRESSION", "0.10"))
P99_LIMIT = float(os.getenv("P99_MAX_REGRESSION", "0.20"))
MEMORY_LIMIT = float(os.getenv("MEMORY_MAX_REGRESSION", "0.15"))

checks = [
    ("p95_ms", P95_LIMIT),
    ("p99_ms", P99_LIMIT),
    ("peak_memory_bytes", MEMORY_LIMIT),
]

failed = False

for metric, limit in checks:
    old = baseline[metric]
    new = current[metric]

    if old <= 0:
        print(f"Invalid baseline for {metric}")
        failed = True
        continue

    regression = (new - old) / old

    print(
        f"{metric}: baseline={old:.6f}, "
        f"current={new:.6f}, regression={regression:.2%}, "
        f"limit={limit:.0%}"
    )

    if regression > limit:
        print(f"FAIL: {metric} exceeded its limit")
        failed = True
    else:
        print(f"PASS: {metric}")

if failed:
    print("Performance Gate FAILED")
    sys.exit(1)

print("Performance Gate PASSED")