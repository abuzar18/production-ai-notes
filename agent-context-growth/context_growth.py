"""How input tokens grow in an agent loop that re-sends its full history.

Assumptions (change them to match your system):
  S      tokens in the system prompt plus tool definitions
  T      tokens of tool output added per step
  WINDOW number of recent tool results kept verbatim when windowing;
         older results are replaced by a summary of about T tokens

This is arithmetic on assumptions, not a benchmark. The shape of the curve is the point.
"""

S, T, WINDOW = 2_000, 1_500, 4


def full_history(n: int) -> int:
    """Total input tokens across n steps when every step re-sends everything so far."""
    return sum(S + k * T for k in range(1, n + 1))


def windowed(n: int) -> int:
    """Total input tokens when only the last WINDOW results plus one summary are re-sent."""
    return sum(S + min(k, WINDOW) * T + (T if k > WINDOW else 0) for k in range(1, n + 1))


if __name__ == "__main__":
    print(f"{'steps':>5} {'full history':>13} {'avg/step':>9} {'windowed':>9} {'saving':>7}")
    for n in (5, 10, 20, 40):
        f, w = full_history(n), windowed(n)
        print(f"{n:>5} {f:>13,} {f // n:>9,} {w:>9,} {1 - w / f:>7.0%}")
    print(f"\n20 to 40 steps multiplies total input by {full_history(40) / full_history(20):.1f}x")
