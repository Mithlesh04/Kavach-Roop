# roop.tw

`tw"flex gap-2 p-4"` is a tagged literal whose checker gives a `roop.Style` while compiling, made of the declarations each utility name stands for ([API 2.5](../../../docs/api/02-styles.md#25-utility-classes-the-tw-tag)). A name not in the catalog is a compile error of kind `tw-unknown-class`, code `literal`, whose hint is the nearest name; the `Fix:` of each row writes that name. A `tw` style joins others with `and` as any style does ([2.2](../../../docs/api/02-styles.md#22-values-known-only-while-running-uistyle)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card](basic-card.kav) | basic | positive | four utilities in one literal |
| [mix-and-css](mix-and-css.kav) | mix | positive | `tw"p-4".merge(css"padding-top: 2px")` |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 6 rows | misspelt names, each one edit or two from the name meant |
| [edges-later-wins](edges-later-wins.kav) | edges | positive | two utilities that set one property in one literal: the later wins |
