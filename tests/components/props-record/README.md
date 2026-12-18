# A props record and `with`

A component with many props may take one record. A caller makes a variant of a shared base with `with`, which copies the record and changes the fields it names; the base keeps its values. There is no spread syntax ([API 1.5](../../../docs/api/01-elements.md#15-components), Kavach spec 2.4).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-with](basic-with.kav) | basic | positive | a base and a `with` copy styled by class; the base is unchanged |
| n/a | forms | | the other form, props as separate parameters, is [../props/](../props/README.md) |
| n/a | layout | | made by the tool from the other cases |
| [inputs-with.cases.toml](inputs-with.cases.toml) | inputs | positive, 7 rows | the base, one or two fields changed, a copy of a copy, a new record, an unseen field |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 4 rows | missing and unknown fields, a wrong type, changing a `const` record |
| n/a | types | | a record prop is one type; field types are as for any record |
| n/a | edges | | edge values of fields are those of [../props/](../props/README.md) |
| n/a | fails | | records are checked while compiling |
| n/a | recipes | | the basic case is the recipe of API 1.5 |
| n/a | stages | | the same at every stage |
