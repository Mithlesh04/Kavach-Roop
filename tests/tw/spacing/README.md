# tw: spacing

Padding and margin utilities: `p-*`, `px-*`, `py-*`, `pt-*` and the other sides, `m-*`, `mx-auto`, `-m-*` ([API 2.5](../../../docs/api/02-styles.md#25-utility-classes-the-tw-tag)). Each stands for the declarations Tailwind's documentation gives it, as listed in the catalog's `utilities-padding.toml` and `utilities-margin.toml`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card-padding](basic-card-padding.kav) | basic | positive | `p-4` is 16px, `px-2` 8px at the sides |
| [values.cases.toml](values.cases.toml) | values | positive, one row per catalog entry | `tw"<name>" == css"<its declarations>"` for every padding utility |
| [values-margin.cases.toml](values-margin.cases.toml) | values | positive, one row per catalog entry | the same for every margin utility |
