"""Simulation: what fan-out does to latency when a coordinator waits for every worker.

Each worker's latency is lognormal with an 8 s median and sigma 0.6, a rough stand-in
for one LLM call. This is a simulation, not a benchmark of any real model.
A coordinator that waits for all N workers finishes when the slowest one does.
"""
import numpy as np

MEDIAN_S, SIGMA, TRIALS, SEED = 8.0, 0.6, 100_000, 42
TIMEOUT_S = 15.0

rng = np.random.default_rng(SEED)


def run(workers: int) -> np.ndarray:
    lat = rng.lognormal(np.log(MEDIAN_S), SIGMA, size=(TRIALS, workers))
    return lat


if __name__ == "__main__":
    print(f"{'workers':>7} {'p50 s':>6} {'p95 s':>6} {'any worker > 15 s':>18}")
    for n in (1, 5, 10, 20):
        lat = run(n)
        done = lat.max(axis=1)
        slow = (done > TIMEOUT_S).mean()
        print(f"{n:>7} {np.median(done):>6.1f} {np.percentile(done, 95):>6.1f} {slow:>18.0%}")

    lat = run(10)
    capped = np.minimum(lat, TIMEOUT_S).max(axis=1)
    partial = (lat > TIMEOUT_S).any(axis=1).mean()
    print(f"\n10 workers with a {TIMEOUT_S:.0f} s timeout per worker: p95 {np.percentile(capped, 95):.1f} s, "
          f"{partial:.0%} of runs return partial results")
