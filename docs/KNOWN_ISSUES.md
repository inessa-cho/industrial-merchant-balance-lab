# Known Issues, Workarounds and Deferred Items (2026-11-18)

Pinned dependencies on `main`: engine `6cecf127` (0.3.0) and Agent Lab `ec7e675` (0.2.0, since 2026-11-23; earlier rounds used `55dc337`, 0.1.0). Nothing below is fixed in a dependency during deployment.

## Agent Lab 0.1.0 defects (workarounds in Balance Lab)

| Defect | Reproduction | Workaround | Proper fix (Agent Lab follow-up) |
|---|---|---|---|
| Registering a custom agent before the registry's first use hides all 14 built-ins: `_ensure()` loads built-ins only while the registry is empty. | In a fresh process, run `from im_agent_lab.registry import register, names`, then `register(MyAgent)`; `names()` returns `['my_agent']`. | `im_balance_lab.deps.load()` calls `registry.names()` before anything can register. `spec.builtin_agents()` resolves `"agents": "all"` from class modules, so runtime registrations never enter plans. | `_ensure()` should load built-ins with a separate flag. |
| Agent Lab tests read `<agent-lab>/vendor/industrial-merchant/...` directly and ignore `IM_ENGINE_PATH` (`test_agents.py`, `test_boundaries.py`, `test_runner.py`). | With only `IM_ENGINE_PATH` set, 3 tests fail with `FileNotFoundError`. | `python3 -m im_balance_lab check-deps --run-suites` first runs Agent Lab's own `scripts/fetch_engine.sh` with this lab's pinned engine checkout as an offline source. That creates Agent Lab's git-ignored vendor checkout at the same commit, so tracked files stay clean. | Tests should use `im_agent_lab.engine.engine_path()`. |

## Missing agent capabilities (deferred; not implemented here)

| Item | Needed for | Current limitation |
|---|---|---|
| Delayed-upgrade agent (for example `upgrade_from_day` in the planner) | OP-BAL-07 / investigation A: the cost of early mistakes and late upgrades | Only `upgrade_policy` (`never` / `benefit` / `eager`) and `upgrade_payback` exist. |
| House resale-cycling agent | OP-HOUSE-06 anti-exploit check | `lifestyle` buys and holds; `random` sells only at random. |
| Oracle agents (full information, news oracle) | Upper bounds; value of information and of news | None exist. They must be Agent Lab `category: "oracle"` agents, reported separately; the standard interface must not be weakened. |
| Stronger generic news reader | Investigation D | The current reader detects about 38% of hidden direct effects with about 72% direction accuracy (smoke-001 economy probe). The news-value templates therefore separate news-system value (effect scale, noise) from reader quality. |

## Methodology open items

- **Final acceptance thresholds are undefined** (BALANCING_PROTOCOL §6). Evaluation uses `registry/acceptance_provisional.json`, labelled provisional in every report.
  - The owner approved `BL-ACC-01` as the lab-local ID and as a provisional diagnostic framework (2026-11-18).
  - The 13 proposed thresholds are in `reports/round-002-planning/BL-ACC-01_PROPOSAL.md`, awaiting review. None is final.
- **OP-BAL-01 identifier collision.** BALANCING_PROTOCOL §6 uses `OP-BAL-01` for "acceptance criteria / target ranges", while the canonical engine register (`industrial-merchant/docs/OPEN_PARAMETERS.md`) uses `OP-BAL-01` for the copper/steel directional bias.
  - **Proposal:** rename the Balance Lab-local item to **`BL-ACC-01`** (Balance Lab acceptance criteria). The `BL-` prefix marks a lab-local ID, as `OP-AGENT-` and `OP-IFACE-` do in Agent Lab, and cannot collide with the engine's `OP-*` namespace.
  - The engine register is unchanged.
  - Applying the rename to BALANCING_PROTOCOL.md and ROADMAP.md is a one-line spec edit awaiting owner approval. Until then, all Balance Lab code and reports use OP-BAL-01 only in the engine-register sense.

## Experiment-local overrides (verified)

- `news.effect_scale` and `supply_chain.weight_scale` generate in-memory `content_overrides` (plus the matching validation ranges) that are passed to `Config.load` and `Content.load`.
- The approved dataset files and both pinned checkouts are never written. This is checked by `tests/test_params_plan.py::test_dataset_and_config_files_unchanged`, by clean `git status` in both vendor checkouts after test runs, and on the Mac by the unchanged `content_manifest.json` hashes.

## Limits of the round-001 evidence (retained findings)

Owner decision 2026-11-18: the accident-loss rounding rule, the final cargo valuation rule, the insurance structure and the news mechanics are all retained unchanged. The evidence behind each retained finding is limited:

| Finding | Limit |
|---|---|
| Accident `floor()` immunity is non-dominant (0.42–0.52× arbitrage) | No agent combines a large core position with sub-threshold satellites |
| Day-60 valuation gains below 0.6% of net worth | Public-information agents only; **no oracle agent**, so the upper bound is unknown |
| Insurance mildly negative-EV at baseline (−3.1%) | One insured trading logic (conservative) ablated; hybrid not ablated |
| News value small in agent outcomes (news +0.4% vs arbitrage) | **Weak generic reader** (37.5% detection). The direct effect is about 7× daily noise, so the outcome reflects the reader, not the mechanics |
| Upgrade dominance (×4.8) | Measured for one trading logic. Only 3 of 14 agents upgrade, so the population confounds logic with policy (round-002 A1 proposed) |
| Low use of tier-2/3 goods | Agents under-visit the late countries D–F, where those goods' spreads lie (`reports/round-002-planning/UNLOCK_INVESTIGATION.md`) |

## Agent Lab 0.2.0 (adopted and deployed 2026-11-23)

- `upgrade_not_before_day` and `upgrade_max_tier` are implemented in Agent Lab commit `ec7e675` (tag `v0.2.0`).
- The Balance Lab dependency update was merged to `main` by fast-forward (`525a583`). Flip-2 runs release `bl-525a583`; the previous release `bl-c0ea0f4` (0.1.0) stays installed for rollback.
- **Regression:** all 10,040 archived round-001 games replay identically. The A2 `arbitrage__pb1` and `hybrid__pb1` arms are identical to A1 (0.1.0), and 1,800 D2 games replay identically under 0.2.0.
- **Under the 0.2.0 lock, specs pinned to 0.1.0 (round-001, round-002 batch 1, C1, C1b, D2) are refused by design.** Reproduce them from Balance Lab commit `c0ea0f4` (0.1.0 lock). New experiments must declare 0.2.0 in `dependencies`.
- **The payback rule rarely binds.** At baseline, the planner's `benefit` upgrade rule passes on Day 1 even at payback 3.0, so `eager`, `pb1` and `pb3` play identical games (round-002 A1). It binds only when the last tier step is small (diminishing capacity curve) or expensive (tier-3/4 price ×4, or ×2 on the linear and moderate curves, round-002 C1). When it binds it declines tier 4 and loses 7–20% against `eager`, so `pb1` is a conservative heuristic, not an optimal upgrade policy.

