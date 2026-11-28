"""Simulate keeping a RAG index in sync with a changing document corpus.

Compares three sync strategies over 12 weekly cycles:
  full      - re-embed every chunk every week (always correct, most work)
  upsert    - re-embed chunks of changed/new docs, never delete (cheap, drifts)
  diff      - content-hash diff per chunk: re-embed only changed chunks,
              delete vectors whose source chunk is gone (cheap and correct)

And two chunking schemes for a single edit inside a document:
  fixed     - fixed-size windows: an insertion shifts every later boundary
  structural- chunks follow headings/paragraphs: an edit touches one chunk

This is a simulation with stated assumptions, not a benchmark of any vendor.
"""
import hashlib
import random

SEED = 7
DOCS = 5_000            # documents in the corpus at start
CHUNKS_PER_DOC = 12     # average chunks per document
WEEKS = 12
EDIT_RATE = 0.03        # share of docs edited each week
DELETE_RATE = 0.005     # share of docs removed each week
ADD_RATE = 0.01         # new docs per week, as a share of the starting corpus

rng = random.Random(SEED)


def h(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def make_doc(doc_id: int) -> list[str]:
    return [f"doc{doc_id}-para{i}-v0" for i in range(CHUNKS_PER_DOC)]


def edit(doc: list[str], week: int) -> list[str]:
    """Edit one paragraph in place (structural view of the change)."""
    doc = list(doc)
    i = rng.randrange(len(doc))
    doc[i] = doc[i].rsplit("-v", 1)[0] + f"-v{week}"
    return doc


def simulate():
    corpus = {d: make_doc(d) for d in range(DOCS)}
    next_id = DOCS
    # index: (doc_id, chunk_hash) set per strategy
    base = {(d, h(c)) for d, cs in corpus.items() for c in cs}
    idx = {"full": set(base), "upsert": set(base), "diff": set(base)}
    work = {"full": 0, "upsert": 0, "diff": 0}

    for week in range(1, WEEKS + 1):
        ids = list(corpus)
        edited = rng.sample(ids, int(len(ids) * EDIT_RATE))
        deleted = rng.sample([i for i in ids if i not in set(edited)],
                             int(len(ids) * DELETE_RATE))
        for d in edited:
            corpus[d] = edit(corpus[d], week)
        for d in deleted:
            del corpus[d]
        added = []
        for _ in range(int(DOCS * ADD_RATE)):
            corpus[next_id] = make_doc(next_id)
            added.append(next_id)
            next_id += 1

        truth = {(d, h(c)) for d, cs in corpus.items() for c in cs}

        # full rebuild
        idx["full"] = set(truth)
        work["full"] += len(truth)

        # upsert-only: re-embed every chunk of edited/new docs, add them,
        # but never remove old vectors (old versions and deleted docs linger)
        for d in edited + added:
            for c in corpus[d]:
                idx["upsert"].add((d, h(c)))
            work["upsert"] += len(corpus[d])

        # hash diff: embed what's missing, delete what's no longer true
        to_add = truth - idx["diff"]
        to_del = idx["diff"] - truth
        idx["diff"] |= to_add
        idx["diff"] -= to_del
        work["diff"] += len(to_add)

    truth = {(d, h(c)) for d, cs in corpus.items() for c in cs}
    print(f"Corpus after {WEEKS} weeks: {len(corpus):,} docs, {len(truth):,} chunks")
    print(f"{'strategy':<8} {'chunks embedded':>16} {'vs full':>8} {'stale vectors':>14} {'stale share':>12}")
    for s in ("full", "upsert", "diff"):
        stale = len(idx[s] - truth)
        share = stale / len(idx[s])
        print(f"{s:<8} {work[s]:>16,} {work[s] / work['full']:>7.1%} {stale:>14,} {share:>11.1%}")


def chunk_shift():
    """One 40-token insertion into a 6,000-token doc chunked at 500 tokens."""
    doc_tokens, window, trials = 6_000, 500, 10_000
    total = 0
    for _ in range(trials):
        pos = rng.randrange(doc_tokens)
        first = pos // window
        # every window from the edited one to the end changes content
        total += (doc_tokens + 40 + window - 1) // window - first
    fixed = total / trials
    print(f"\nOne insertion into a {doc_tokens:,}-token doc, {window}-token chunks, {trials:,} random positions:")
    print(f"fixed windows: {fixed:.1f} chunks re-embedded on average (of {doc_tokens // window})")
    print("structural chunks: 1 chunk re-embedded (the edited paragraph)")


if __name__ == "__main__":
    simulate()
    chunk_shift()
