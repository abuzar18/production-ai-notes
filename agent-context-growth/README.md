# Agent context growth

**Question:** how fast do input tokens grow when an agent loop re-sends its whole history on every step?

**Assumptions:** 2,000-token system prompt plus tools, 1,500 tokens of tool output per step, windowing keeps the last 4 results plus a summary.

```
steps  full history  avg/step  windowed  saving
    5        32,500     6,500    32,500      0%
   10       102,500    10,250    80,000     22%
   20       355,000    17,750   175,000     51%
   40     1,310,000    32,750   365,000     72%

20 to 40 steps multiplies total input by 3.7x
```

**Takeaway:** cap steps per task, set a context policy, and track cost per task as a metric.

Written up in [Five Ways an Unreviewed AI Architecture Breaks in Production](https://abuzar18.github.io/blog/ai-architecture-review-failure-modes/).
