import json
import sys
import tracemalloc
from time import perf_counter

from app.orders import parse_orders

SAMPLE = [
    "1,pen,10,1.50",
    "2,book,2,12.00"
]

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
    times.append(((end - start) * 1000) / REPEATS)

times.sort()

p95 = times[int(0.95 * len(times)) - 1]
p99 = times[int(0.99 * len(times)) - 1]

tracemalloc.start()
parse_orders(SAMPLE)
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

result = {
    "p95_ms": p95,
    "p99_ms": p99,
    "peak_memory_bytes": peak
}

with open(sys.argv[1], "w") as file:
    json.dump(result, file, indent=4)

print(f"p95: {p95:.6f} ms")
print(f"p99: {p99:.6f} ms")
print(f"Peak memory: {peak} bytes")
print(f"Results saved to {sys.argv[1]}")