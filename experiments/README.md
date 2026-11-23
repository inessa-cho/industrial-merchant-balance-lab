# Experiments

Balancing round history. One directory per round.

## Rules

- Directory names: `round-001`, `round-002`, `round-003`, ...
- Create a new directory for every round. **Never** overwrite or edit a completed round.
- Each round records input parameters, engine commit, agent commit, seed list, results, and rationale. See [../docs/EXPERIMENT_RECORD_FORMAT.md](../docs/EXPERIMENT_RECORD_FORMAT.md).

## Index

| Round | Date | Hypothesis | Decision |
|---|---|---|---|
| [round-001](round-001/README.md) | 2026-11-18 | Exploratory baseline plus OP-BAL-07, OP-BAL-06, OP-EVAL-04/OP-BAL-05 (10,040 games, Flip-2, identical to the Mac) | None: evidence only; findings, candidate changes and BL-ACC-01 threshold proposals await owner review |
| [round-002 batch 1](round-002/batch-1/README.md) | 2026-11-18/19 | Upgrade policy × trading logic (A1), capacity curves (B1), tier-3/4 prices (B2), exploration of new countries (D1); 12,900 games on Flip-2, identical to the Mac | None: evidence only |
| [round-002 batch 2](round-002/batch-2/README.md) | 2026-11-23 | Capacity × tier-3/4 price (C1), working-capital arms on the shortlisted curves (C1b), economy-side unlock sensitivity (D2), upgrade timing and per-tier contribution (A2, Agent Lab 0.2.0); 7,700 games on Flip-2, identical to the Mac | None: evidence only; awaiting owner review |
