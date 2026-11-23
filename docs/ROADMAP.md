# Roadmap

## Phase 0 — Initialization (complete)

- [x] Repository and specifications

## Phase 1 — Harness

Complete 2026-11-18 (Balance Lab 0.1.0).

- [x] Pin exact engine and agent commit hashes (`deps.lock.json`: engine `6cecf127`, Agent Lab `55dc337`)
- [x] Monte Carlo runner across seed lists: deterministic plans, SQLite store, bounded resumable executor, partitions
- [x] Record writer following `EXPERIMENT_RECORD_FORMAT.md` (`round` command, immutable round directories)
- [x] Parameter registry, investigation templates for OP-BAL-01..07 and OP-EVAL-04, metrics, paired statistics, provisional evaluation
- [x] Smoke experiment smoke-001 (lab validation, not a round) and benchmark

## Phase 2 — Acceptance criteria

- [ ] Define target ranges. The protocol calls this `OP-BAL-01`, which collides with the engine register's OP-BAL-01; see README. Provisional thresholds exist in `registry/acceptance_provisional.json`.

## Phase 3 — Round 001

- [ ] First baseline round with initial parameter guesses (`specs/baseline-characterization.json`), after the acceptance criteria are defined

## Phase 4 — Iterative rounds

- Rounds 002+ covering news order, price runaway, inventory depletion, arbitrage concentration, ship, bank, insurance, house exploit, starting cash

## Phase 5 — Recommendation

- Final recommended parameter set with justifying round IDs
- Hand off to `industrial-merchant`

## Hardware

- Development on Mac.
- Bulk simulation on Flip-2 (CPU): deployed and verified 2026-11-18 as a Flip Farm job (docs/FLIP2_OPERATIONS.md, reports/FLIP2_DEPLOYMENT_001.md). Round-001 (priority subset, 10,040 games) completed 2026-11-18: experiments/round-001/README.md. Round-002 batch 1 (A1, B1, B2, D1; 12,900 games) completed 2026-11-19: experiments/round-002/batch-1/README.md. Batch 2 (A2, C1, C1b, D2) proposed; waits for owner approval. Agent Lab 0.2.0 (upgrade timing keys) prepared on branch agent-lab-0.2.0, regression-verified, not merged or deployed.
