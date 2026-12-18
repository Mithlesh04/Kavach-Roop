# roop.Role

The `role` attribute, `role: roop.Role?`, changes what a screen reader calls an element, as ARIA's `role` does; `roop.Role` is a union whose variants are the catalog's `roles.toml`, so a role not in it is a compile error ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [API 8.5](../../../docs/api/08-accessibility.md#85-mistakes)). The matrix takes roles that carry no state or value of their own, so the dump is the role and the name alone.

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-catalog-roles.matrix.toml](a11y-catalog-roles.matrix.toml) | a11y | positive, 25 combinations | landmark, structure and widget roles from the catalog on a `div` |
| [misuse-unknown-role](misuse-unknown-role.kav) | misuse | negative | `roop.Role.Card` doesn't exist |
| [misuse-role-as-text](misuse-role-as-text.kav) | misuse | negative | `role: "button"` as HTML writes it |
