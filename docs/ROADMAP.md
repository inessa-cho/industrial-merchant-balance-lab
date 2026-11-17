# Roadmap

## Phase 0 — Initialization (current)

- [x] Repository and specifications
- [ ] No simulator code in this phase

## Phase 1 — Harness

Blocked until the headless engine (`industrial-merchant`) and baseline agents (`industrial-merchant-agent-lab`) exist.

- Pin exact engine and agent commit hashes
- Monte Carlo runner across seed lists
- Record writer following `EXPERIMENT_RECORD_FORMAT.md`

## Phase 2 — Acceptance criteria

- Define target ranges (`OP-BAL-01`)

## Phase 3 — Round 001

- First baseline round with initial parameter guesses

## Phase 4 — Iterative rounds

- Rounds 002+ covering news order, price runaway, inventory depletion, arbitrage concentration, ship, bank, insurance, house exploit, starting cash

## Phase 5 — Recommendation

- Final recommended parameter set with justifying round IDs
- Hand off to `industrial-merchant`

## Hardware

- Development on Mac.
- Bulk simulation on Flip-2 (CPU) after engine and harness exist. Nothing is deployed to Flip-2 in Phase 0.
