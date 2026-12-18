# tw: transitions

Transition utilities: `transition`, `transition-colors`, `duration-*`, `ease-*`, `delay-*`, … ([API 2.5](../../../docs/api/02-styles.md#25-utility-classes-the-tw-tag), timing in [2.6](../../../docs/api/02-styles.md#26-transitions-and-animations)). The catalog keeps them in `utilities-effects.toml`, so the [effects](../effects/README.md) table checks each one against its declarations.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-duration](basic-duration.kav) | basic | positive | `duration-200` is `0.2s` |
| [values.cases.toml](../effects/values.cases.toml) | values | positive, rows of the effects table | `tw"<name>" == css"<its declarations>"` for every transition utility |
