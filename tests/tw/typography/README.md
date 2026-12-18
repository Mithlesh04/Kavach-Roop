# tw: typography

Text utilities: `text-sm` and the other sizes, `font-*` weights, `text-left`/`center`/`right`, `leading-*`, `tracking-*`, `uppercase`, `truncate`, `whitespace-*`, … ([API 2.5](../../../docs/api/02-styles.md#25-utility-classes-the-tw-tag)), as listed in the catalog's `utilities-typography.toml`, and text colours, in `utilities-text-color.toml`. Some declarations hold quotes (font family names), so the tables write `css` in backticks, which a tag without parameters reads raw.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-bold-centred](basic-bold-centred.kav) | basic | positive | `font-bold text-center` |
| [values.cases.toml](values.cases.toml) | values | positive, one row per catalog entry | `tw"<name>" == css"<its declarations>"` for every typography utility |
| [values-text-color.cases.toml](values-text-color.cases.toml) | values | positive, one row per catalog entry | the same for every text colour utility |
