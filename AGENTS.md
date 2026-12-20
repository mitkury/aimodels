# AIModels repository

AIModels maintains one normalized model catalog and ships it as JavaScript, Python, and Rust packages.

If AIRul is missing, run `git submodule update --init vendor/airul` from the
repository root. Use the relevant [AIRul rules](vendor/airul/README.md#rules)
and [requested actions](vendor/airul/README.md#actions). Local rules take precedence.

Start with:

- [`README.md`](./README.md) - project purpose, structure, and validation
- [`docs/README.md`](./docs/README.md) - documentation map
- [`docs/dev/architecture.md`](./docs/dev/architecture.md) - data ownership and package parity
- [`docs/dev/how-to-edit-data.md`](./docs/dev/how-to-edit-data.md) - catalog editing rules
- [`docs/dev/rules-for-ai.md`](./docs/dev/rules-for-ai.md) - repository rules for AI agents
- [Working rules](docs/README.md#working-rules) - commits, reviews and documentation
- [`docs/dev/data/`](./docs/dev/data/) - creator-specific official sources

Keep this file as a short, hand-maintained index. Put detailed guidance in the
documents above instead of duplicating it here.
