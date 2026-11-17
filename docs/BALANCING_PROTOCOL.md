# Balancing Protocol

## 1. Validation Areas (Confirmed)

| Area | Question |
|---|---|
| Multi-seed Monte Carlo | How do outcomes vary across many seeds? |
| News order | How much does the within-band news shuffle change difficulty? |
| Price runaway | Do prices hit their bounds too often or spiral? |
| Inventory depletion | Do markets run dry in ways that block play? |
| Arbitrage concentration | Is profit dominated by one country pair or one commodity? |
| Ship | Are upgrade costs and capacities worth it, and at the right time? |
| Bank | Do interest rates make loans meaningful but not free money? |
| Insurance | Are premiums, accident rates, and compensation fair and meaningful? |
| House exploit | Can repeated house buy/sell become a profit strategy? (must not) |
| Starting cash and outcomes | Is the starting cash appropriate, and what is the final net worth distribution? |

## 2. Parameters Under Test

The parameter set is defined by the open items marked **Balance** in `industrial-merchant/docs/OPEN_PARAMETERS.md`. This lab never invents rules; it only tunes values the main spec leaves open, and proposes design changes as recommendations.

## 3. Round Procedure

1. **Define** the hypothesis and the parameters changed from the previous round.
2. **Pin** the engine commit (`industrial-merchant`) and agent commit (`industrial-merchant-agent-lab`).
3. **Fix** the seed list before running. Do not change seeds after seeing results.
4. **Run** all configured agents across all seeds.
5. **Record** inputs, outputs, and summary statistics (see [EXPERIMENT_RECORD_FORMAT.md](EXPERIMENT_RECORD_FORMAT.md)).
6. **Analyse** against the validation areas.
7. **Decide** the proposed change and write its rationale.
8. **Commit** the round as a new directory. Never modify a completed round.

## 4. Round Naming and Immutability (Confirmed)

- Rounds are numbered sequentially: `round-001`, `round-002`, `round-003`, ...
- Each round is a new directory. Earlier results are **never** overwritten.
- Corrections to a completed round are made by a new round that references it.

## 5. Agent Use

- Standard agents are used to evaluate player-realistic outcomes.
- Oracle agents are used only to measure the upper bound and are reported separately.

## 6. Acceptance Criteria

Target ranges (e.g. acceptable net worth spread, max share of profit per route, max bound-hit frequency) are open and will be defined before Round 001: `OP-BAL-01`.

## 7. Output

- A final recommended parameter set, with the round ID that justifies each value.
- Applied to `industrial-merchant` through a reviewed change citing the round ID.
