# tw: variants

A variant prefix makes a utility apply only in a state: `hover:`, `focus:`, `disabled:`, `dark:`, and the breakpoints `sm:` (640px), `md:` (768px) and `lg:` (1024px), which are `min-width` media queries ([API 2.5](../../../docs/api/02-styles.md#25-utility-classes-the-tw-tag); the states as in [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Variants are taken where the catalog lists them for a utility. Item `roop.tw`.

The cases use spacing and opacity utilities, whose values are the same in every Tailwind version (`p-4` is 1rem, `opacity-50` is 0.5), and give each styled element a twin that isn't in the state.

| Case | Category | Check | About |
|---|---|---|---|
| [states-hover](states-hover.kav) | states | positive | `hover:` with `Do.Hover` |
| [states-focus](states-focus.kav) | states | positive | `focus:` after a click |
| [states-disabled](states-disabled.kav) | states | positive | `disabled:` on a disabled and an enabled button |
| [states-dark](states-dark.kav) | states | positive | `dark:` with `Do.Prefs`, one line per render |
| [states-breakpoints.cases.toml](states-breakpoints.cases.toml) | states | positive, 7 rows | `sm:`, `md:`, `lg:` just below and at each width, with `Do.Resize` |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 3 rows | a variant the catalog doesn't take (`hovr:`, `active:`, `xl:`): `literal/tw-unknown-variant` |
