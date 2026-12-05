import json
import sys

with open("perf/baseline.json") as file:
    baseline = json.load(file)["p95_ms"]

with open("perf/current.json") as file:
    current = json.load(file)["p95_ms"]

limit = baseline * 1.10

print(f"Baseline p95: {baseline:.4f} ms")
print(f"Current p95:  {current:.4f} ms")
print(f"Allowed limit: {limit:.4f} ms")

if current > limit:
    print("Performance regression detected!")
    sys.exit(1)

print("Performance OK")