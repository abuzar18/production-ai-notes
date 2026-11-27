"""How sure is a pass rate measured from a handful of agent eval runs?

Agents are non-deterministic, so one run of an eval set says little. Run each task
several times and report the pass rate with a 95% Wilson score interval.
Two versions whose intervals overlap heavily have not been shown to differ.
"""
from math import sqrt

Z = 1.96  # 95%


def wilson(passes: int, runs: int) -> tuple[float, float]:
    if runs == 0:
        return (0.0, 1.0)
    p = passes / runs
    denom = 1 + Z**2 / runs
    centre = (p + Z**2 / (2 * runs)) / denom
    half = Z * sqrt(p * (1 - p) / runs + Z**2 / (4 * runs**2)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


if __name__ == "__main__":
    print(f"{'passes/runs':>11} {'rate':>5}  95% interval")
    for passes, runs in ((4, 5), (12, 15), (13, 15), (40, 50), (80, 100)):
        lo, hi = wilson(passes, runs)
        print(f"{passes:>5}/{runs:<5} {passes / runs:>5.0%}  {lo:.0%} to {hi:.0%}")
    a, b = wilson(12, 15), wilson(13, 15)
    print(f"\n12/15 vs 13/15: intervals {a[0]:.0%}-{a[1]:.0%} and {b[0]:.0%}-{b[1]:.0%} overlap almost fully,"
          " so 15 runs cannot tell these two versions apart.")
