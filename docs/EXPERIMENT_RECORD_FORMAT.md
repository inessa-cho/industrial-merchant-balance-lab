# Experiment Record Format

Every balancing round must record the following. Required **contents** and file formats are confirmed. File formats follow the main repo's `OP-DATA-09`: JSON for parameters, manifests, and results; JSONL for per-game or per-day logs; CSV only for optional human-readable summaries.

## 1. Required Fields (Confirmed)

| Field | Description |
|---|---|
| Round ID | `round-NNN`, sequential |
| Date | Date the round was run |
| Previous round | Round ID this round builds on, or `none` |
| Hypothesis | What this round tests |
| Input parameters | Full parameter set used, plus a diff against the previous round |
| Engine commit | Exact, full `industrial-merchant` commit hash (always required; main repo `OP-REPO-01`) |
| Agent commit | Exact, full `industrial-merchant-agent-lab` commit hash (required whenever agents are used) |
| RNG record | RNG implementation and version, and stream derivation method (main repo `OP-ECON-13`) |
| Agents | Agent names and agent parameters |
| Seed list | Every master seed used, fixed before running |
| Results | Raw or summarized per-seed outputs, including the net worth breakdown (cash, cargo valuation, house, car, ship, debt) |
| Summary | Key statistics per validation area |
| Rationale | Reasoning behind the proposed change |
| Decision | Proposed parameter change for the next round, or "accept" |

## 2. Suggested Round Directory Layout

```
experiments/
  round-001/
    README.md          # hypothesis, summary, rationale, decision
    params.json        # full input parameters
    params_diff.json   # change vs previous round
    manifest.json      # engine commit, agent commit, RNG record, agents, seeds, date
    results/           # per-seed outputs (*.json), per-day logs (*.jsonl)
    summary.json       # aggregated statistics
    summary.csv        # optional human-readable export of summary.json
```

`summary.json` is the source of truth; `summary.csv` is an optional view of it.

## 3. Rules (Confirmed)

- A completed round is immutable.
- All commit hashes are full hashes, not branch names.
- A round with missing required fields is not considered valid evidence for a parameter change.
