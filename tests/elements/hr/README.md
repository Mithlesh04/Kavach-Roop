# roop.hr

`hr(…)` is a break between topics, as HTML's `<hr>`: a block drawn as a 1px inset border, with margins of 0.5em, whose role is `separator` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). It is a void element: it has no `children` parameter. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-separator](basic-separator.kav) | basic | positive | a separator between paragraphs |
| n/a | forms | | one form, the call |
| [layout-rule.cases.toml](layout-rule.cases.toml) | defaults, layout | web, 3 rows | alone, between paragraphs, 50% wide |
| [attrs-void.cases.toml](../attrs-void.cases.toml) | attrs | positive, 4 rows | id, `hidden`, title, label in the tree dump |
| n/a | events | | it takes the handlers every element takes and does nothing of its own; a 2px box is no fair click target |
| [basic-separator](basic-separator.kav) | a11y | positive | `separator` |
| n/a | inputs, places, edges | | it takes no values |
| [misuse-void-children.cases.toml](../misuse-void-children.cases.toml) | misuse | negative, row `hr` | children on an hr |
| [recipes-menu-sections](recipes-menu-sections.kav) | recipes | positive | rules between sections only |
| n/a | stages | | nothing differs between stages |
