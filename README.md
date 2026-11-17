# Industrial Merchant — Balance Lab

Monte Carlo economic simulation and balance tuning for **Industrial Merchant**, a 60-day industrial commodity trading game.

> **Status:** Specification phase. No simulator or experiments have been run yet.

## Purpose

- Run Monte Carlo simulations across many seeds
- Search economic parameter space
- Validate game balance and detect exploits
- Keep a permanent, round-by-round history of balancing experiments and the changes they justified
- Produce final recommended parameters for the game

## Relationship to other repositories

- Uses the engine from `industrial-merchant` pinned to an exact Git commit hash. Does **not** re-implement the economic engine.
- Uses agents from `industrial-merchant-agent-lab` pinned to an exact Git commit hash, recorded whenever agents are used.
- Recommended parameters are applied to `industrial-merchant` configuration by an explicit change that cites the round ID.

## Documentation

| Document | Contents |
|---|---|
| [BALANCING_PROTOCOL.md](docs/BALANCING_PROTOCOL.md) | What is validated and how a balancing round is run |
| [EXPERIMENT_RECORD_FORMAT.md](docs/EXPERIMENT_RECORD_FORMAT.md) | Required contents of each round record |
| [ROADMAP.md](docs/ROADMAP.md) | Phased plan |
| [experiments/README.md](experiments/README.md) | Round directory layout and immutability rules |
