
import json
import sys
from time import perf_counter

from app.orders import parse_orders

SAMPLE = [
    "1,pen,10,1.50",
    "2,book,2,12.00"
]

# Warm up Python before measuring.
for _ in range(20000):
    parse_orders(SAMPLE)

times = []
REPEATS = 10000
SAMPLES = 100

for _ in range(SAMPLES):
    start = perf_counter()

    for _ in range(REPEATS):
        parse_orders(SAMPLE)

    end = perf_counter()

    average_ms = ((end - start) * 1000) / REPEATS
    times.append(average_ms)

times.sort()

p95_index = int(0.95 * len(times)) - 1
p95 = times[p95_index]

result = {
    "p95_ms": p95
}

with open(sys.argv[1], "w") as file:
    json.dump(result, file, indent=4)

print(f"p95 execution time: {p95:.6f} ms")
print(f"Results saved to {sys.argv[1]}")
