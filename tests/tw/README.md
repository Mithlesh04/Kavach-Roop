# tw

The `tw` tag: Tailwind CSS's utility names, each standing for the declarations Tailwind's documentation gives it ([API 2.5](../../docs/api/02-styles.md#25-utility-classes-the-tw-tag)). The taken names and their declarations are the catalog's utility files.

Each family folder has a table per catalog file it covers, which reads its rows from the catalog, `rows_from = "utilities-<family>"` (`bg`, `borders`, `effects`, `flex`, `grid`, `interaction`, `layout`, `margin`, `padding`, `sizing`, `text-color`, `typography`), and checks `tw"<name>" == css"<declarations>"`: the program prints `true`, so the expected result is the template's and needs no oracle. A family's table grows with the catalog and holds no copy of its facts.

Each family also has a hand-written case that reads computed values with `app.style`, using utilities whose value is the same in every Tailwind version.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [tag/](tag/README.md) | tag | 8 cases | `roop.tw` itself: several names, `and`, unknown names (`literal/tw-unknown-class`) |
| [variants/](variants/README.md) | states | 11 cases | `hover:`, `focus:`, `disabled:`, `dark:`, `sm:`/`md:`/`lg:` |
| [layout/](layout/README.md) | family | 1 case + catalog rows | display, position, inset, z-index, overflow |
| [flexbox-grid/](flexbox-grid/README.md) | family | 1 case + catalog rows | flex and grid containers and items, gaps |
| [spacing/](spacing/README.md) | family | 1 case + catalog rows | padding and margin |
| [sizing/](sizing/README.md) | family | 1 case + catalog rows | widths and heights |
| [typography/](typography/README.md) | family | 1 case + catalog rows | font size and weight, alignment, line height, text colour |
| [backgrounds/](backgrounds/README.md) | family | 1 case + catalog rows | background colours and gradients |
| [borders/](borders/README.md) | family | 1 case + catalog rows | border widths, colours, radii |
| [effects/](effects/README.md) | family | 1 case + catalog rows | shadows, opacity |
| [transitions/](transitions/README.md) | family | 1 case | transitions, durations, easing (their rows are in the effects table) |
| [interactivity/](interactivity/README.md) | family | 1 case + catalog rows | cursor, selection, pointer events |

Not written: transform utilities (`scale-*`, `rotate-*`, `translate-*`), as the catalog has none yet. Two utilities that set one property in one literal (`tw"p-2 p-4"`) are the habits group's (API 2.5).
