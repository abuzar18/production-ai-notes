# Production AI Notes

Small, runnable scripts behind the numbers in my writing on production AI: agents, RAG, evals and LLM cost.

Every figure I publish should be checkable. Each folder holds one script, its assumptions and the output it prints. Most of these are arithmetic or simulations, labelled as such, not benchmarks of a specific model. Change the assumptions to match your system; the shape of the result is usually the point.

| Note | What it shows | Script | Written up in |
|---|---|---|---|
| [Agent context growth](agent-context-growth/) | Re-sending full history makes input tokens grow with the square of the step count; windowing cuts 51% at 20 steps and 72% at 40 | `context_growth.py` | [Five Ways an Unreviewed AI Architecture Breaks in Production](https://abuzar18.github.io/blog/ai-architecture-review-failure-modes/) |
| [Agent fan-out tail latency](agent-fanout-tail-latency/) | A coordinator waiting on 10 parallel workers has a median 2.5x a single worker's; per-worker timeouts cap p95 | `tail_latency.py` | [Five Ways an Unreviewed AI Architecture Breaks in Production](https://abuzar18.github.io/blog/ai-architecture-review-failure-modes/) |
| [Long-context pricing](long-context-pricing/) | On Gemini 4 Argon, input over 200K tokens bills the whole call at the long-context rate: 190K to 210K tokens doubles the cost | `long_context_cost.py` | Upcoming post |
| [Eval repeat runs](eval-repeat-runs/) | Pass rates from 15 runs carry wide intervals; 12/15 and 13/15 cannot be told apart | `wilson_interval.py` | Upcoming post |
| [RAG index sync](rag-index-sync/) | Upsert-only sync leaves 8% stale vectors after 12 weeks; hash diff with deletes re-embeds 1.2% of a full rebuild and stays exact | `index_sync.py` | Upcoming post |

## Run

```bash
pip install numpy
python agent-context-growth/context_growth.py
```

Python 3.10+. Only `tail_latency.py` needs NumPy.

## Related

- Portfolio and case studies: [abuzar18.github.io](https://abuzar18.github.io/)
- [Llama Agentic RAG](https://github.com/abuzar18/llama-agentic-rag): citation-grounded, self-correcting RAG with an evaluation harness
- [Agentic AI Control Plane](https://github.com/abuzar18/agentic-ai-control-plane): policy gates and human approval for agents
- [AWS MLOps Reference Platform](https://github.com/abuzar18/aws-mlops-reference-platform): release gates for ML and LLM systems

MIT licensed.
