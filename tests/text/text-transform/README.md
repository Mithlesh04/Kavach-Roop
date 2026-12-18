# roop.behaviour.text-transform

`text-transform` changes the letters a person sees, by Unicode's full case mappings: `uppercase`, `lowercase`, `capitalize` (the first letter of each word) and `none`. A mapping may change the length, as ß to SS, and layout uses the changed text (CSS Text 3 section 2.1; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). The dumps show the text as shown, since `app.text()` is the text a person sees ([API 9.3](../../../docs/api/09-testing.md#93-dumps)); the tree keeps the text as given.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-uppercase-gets-longer](basic-uppercase-gets-longer.kav) | basic | positive | "straße" becomes 7 letters wide |
| [layout-shown.cases.toml](layout-shown.cases.toml) | layout | positive, 7 rows | each value, ß, accents, digits |
| n/a | misuse | | bad values are in `styles/text-transform/` |
