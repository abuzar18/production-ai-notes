# Agent fan-out tail latency

**Question:** what happens to latency when a coordinator fans work out to N parallel agents and waits for all of them?

**Simulation:** each worker's latency is lognormal with an 8 s median and sigma 0.6, a rough stand-in for one LLM call. 100,000 trials per setting, seed 42. Not a benchmark of any real model.

```
workers  p50 s  p95 s  any worker > 15 s
      1    8.0   21.5                15%
      5   15.7   32.1                55%
     10   19.7   37.4                80%
     20   23.9   42.8                96%

10 workers with a 15 s timeout per worker: p95 15.0 s, 80% of runs return partial results
```

**Takeaway:** fan out only for truly independent subtasks, give every worker a timeout and a fallback, and let the coordinator move on with what came back.

Written up in [Five Ways an Unreviewed AI Architecture Breaks in Production](https://abuzar18.github.io/blog/ai-architecture-review-failure-modes/).
