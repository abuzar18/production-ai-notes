# Eval repeat runs

**Question:** how much can you trust a pass rate from a few runs of an agent eval?

Agents are non-deterministic, so run each task several times and report the pass rate with a 95% Wilson score interval.

```
passes/runs  rate  95% interval
    4/5       80%  38% to 96%
   12/15      80%  55% to 93%
   13/15      87%  62% to 96%
   40/50      80%  67% to 89%
   80/100     80%  71% to 87%
```

**Takeaway:** 12/15 against 13/15 is noise. Before calling a prompt or model change an improvement, check that the intervals separate, or run more trials.
