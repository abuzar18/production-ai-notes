# RAG index sync

Simulates keeping a vector index in step with a changing document corpus over 12 weekly cycles.

- **full**: re-embed everything every week
- **upsert**: re-embed edited and new docs, never delete
- **diff**: per-chunk content hash; embed only new hashes, delete vectors whose source chunk is gone

It also measures how many chunks one small insertion forces you to re-embed with fixed-size windows versus structure-aware chunks.

Assumptions (edit the constants at the top of `index_sync.py`): 5,000 docs, 12 chunks each, weekly 3% edited, 0.5% removed, new docs at 1% of the starting corpus; one 40-token insertion into a 6,000-token doc with 500-token chunks. Seeded, so the output is reproducible. This is a simulation, not a benchmark of any vector store.

## Run

```bash
python index_sync.py
```

## Output

```
Corpus after 12 weeks: 5,296 docs, 63,552 chunks
strategy  chunks embedded  vs full  stale vectors  stale share
full              743,280  100.0%              0        0.0%
upsert             29,340    3.9%          5,493        8.0%
diff                9,045    1.2%              0        0.0%

One insertion into a 6,000-token doc, 500-token chunks, 10,000 random positions:
fixed windows: 7.5 chunks re-embedded on average (of 12)
structural chunks: 1 chunk re-embedded (the edited paragraph)
```
