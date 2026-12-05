
import csv
import platform
import random
import sys
import time
from pathlib import Path

SIZES = {
    "Small": 1_000,
    "Medium": 10_000,
    "Large": 100_000,
}
REPEATS = 3
OUTPUT_FILE = Path(__file__).resolve().parent / "mission3_results.csv"


def benchmark_sorting():
    rows = []

    print("Mission 3 - Workload vs. Performance")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"Repeats per input size: {REPEATS}\n")

    for label, n in SIZES.items():
        # Generate the same unsorted input for each repeat.
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        times = []

        for run_number in range(1, REPEATS + 1):
            values = data.copy()
            start = time.perf_counter()
            values.sort()
            elapsed = time.perf_counter() - start
            times.append(elapsed)
            rows.append({
                "input": label,
                "n": n,
                "run": run_number,
                "time_seconds": f"{elapsed:.6f}",
            })
            print(f"{label:6} N={n:>6} | Run {run_number}: {elapsed:.6f} seconds")

        average = sum(times) / len(times)
        print(f"       Average: {average:.6f} seconds\n")

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["input", "n", "run", "time_seconds"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Detailed results saved to: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    benchmark_sorting()
