# Class names from user input

`class` holds names separated by spaces, matched by the window's sheets and by nothing else ([API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes), [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). A name no sheet has prints `roop: no style sheet has the class "…"` once and changes nothing. So text a person typed can choose among the classes the program's sheets declare, but can never add a declaration of its own.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-hostile-class-names.cases.toml](inputs-hostile-class-names.cases.toml) | inputs | positive, 8 rows | declarations, braces, markup, custom properties, `!important`, dots, pseudo-classes, case |
| n/a | inputs | | class text holding spaces splits into several names; the order of their warnings is not in the API |
