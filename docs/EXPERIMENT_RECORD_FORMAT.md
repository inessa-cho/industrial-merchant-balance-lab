# Experiment Record Format

Every balancing round must record the following. The concrete file format is open (`OP-BAL-02`); the required **contents** are confirmed.

## 1. Required Fields (Confirmed)

| Field | Description |
|---|---|
| Round ID | `round-NNN`, sequential |
| Date | Date the round was run |
| Previous round | Round ID this round builds on, or `none` |
| Hypothesis | What this round tests |
| Input parameters | Full parameter set used, plus a diff against the previous round |
| Engine commit | Exact `industrial-merchant` commit hash |
| Agent commit | Exact `industrial-merchant-agent-lab` commit hash |
| Agents | Agent names and agent parameters |
| Seed list | Every seed used, fixed before running |
| Results | Raw or summarized per-seed outputs, including the net worth breakdown (cash, cargo valuation, house, car, ship, debt) |
| Summary | Key statistics per validation area |
| Rationale | Reasoning behind the proposed change |
| Decision | Proposed parameter change for the next round, or "accept" |

## 2. Suggested Round Directory Layout

```
experiments/
  round-001/
    README.md          # hypothesis, summary, rationale, decision
    params.*           # full input parameters
    params_diff.*      # change vs previous round
    manifest.*         # engine commit, agent commit, agents, seeds, date
    results/           # per-seed outputs
    summary.*          # aggregated statistics
```

File extensions are decided with `OP-BAL-02`.

## 3. Rules (Confirmed)

- A completed round is immutable.
- All commit hashes are full hashes, not branch names.
- A round with missing required fields is not considered valid evidence for a parameter change.
