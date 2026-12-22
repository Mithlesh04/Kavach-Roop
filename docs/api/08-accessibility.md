# 8. Accessibility

Every window publishes an accessibility tree to the system's screen reader (UI Automation on Windows, AT-SPI on Linux, NSAccessibility on macOS) through Kavach's `std.window`, which uses AccessKit (a maintainer's choice, 2026-12-08). The tree is made from the element tree by the rules of WAI-ARIA and HTML-AAM, as a browser makes it.

## 8.1 Roles

The tree follows WAI-ARIA 1.2, HTML-AAM and AccName exactly. Where this page and those standards differ, the standards win.

Each element has the role HTML-AAM gives it: `button` is a `button`, `a` with `href` a `link`, `input(kind: InputKind.Checkbox)` a `checkbox`, `h1` a `heading` of level 1, `ul` a `list`, `img` an `img`. A password field is a `textbox` with the state `protected`. `div`, `span`, `b`, `i`, `small`, `pre`, and a `section` or `form` with no name are `generic`: left out of the tree, their children shown at their level. A top-level `header` is `banner`, `footer` `contentinfo`, `main` `main` and `nav` `navigation`. The role of each element is the `role` field of the catalog's `elements-*.toml` ([catalog/README.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md#the-elements)). The `role` attribute sets another, from [catalog/roles.toml](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/roles.toml); roles are written by their WAI-ARIA names, and `roop.Role`'s variants are those names in UpperCamelCase (`roop.Role.Alert`).

## 8.2 Names

An element's name is worked out as the W3C's "Accessible Name and Description Computation" says, in this order: `label`; for a control, the text of the `label(for_id: …)` element whose `for_id` is its `id`; `alt` for an image; the element's own text for roles that take their name from content (buttons, links, headings); then `title`.

- A list item takes its name from the author only (`label`, `title`): text inside it is a child, not its name.
- `label` on an element whose role prohibits a name (`generic`, `paragraph`, …) is ignored.

```kavach
li(children: [text("Tea")])          // listitem, with a child: text "Tea"
div(label: "Cart", children: [...])  // generic: the label is ignored
```

## 8.3 What is left out

`hidden`, `display: none` and `visibility: hidden` leave an element and its children out of the accessibility tree, as on the web. `img(alt: "")` is left out. `aria-hidden` is the attribute `hidden_from_readers: Bool`.

## 8.4 States and actions

States: `focused`, `disabled`, `checked`, `mixed`, `expanded`, `selected`, `required`, `invalid`, `readonly`, `protected` (a password field), and a control's `value` (never a password's). The attributes `expanded`, `selected` (1.3), `required`, `readonly`, `invalid` and `indeterminate` (5.3, which gives `mixed`) set them.

Actions a screen reader may take: `click` (calls what a click calls), `focus`, `set_value` (as typing it would), `scroll_into_view`, `increment` and `decrement` for a range. A test plays them with `Do.Reader(target: target, action: action)`, `action` a `roop.ReaderAction`: `Click`, `Focus`, `SetValue(value: String)`, `ScrollIntoView`, `Increment`, `Decrement` (9.2).

## 8.5 Mistakes

A package can make only some mistakes compile errors: those the types catch. The rest are warnings while running.

| Mistake | Result |
|---|---|
| `img` with no `alt` | Compile error `arguments`: `alt` is a required parameter |
| A `role` that isn't in the catalog | Compile error: `roop.Role` is a union, and the variant doesn't exist |
| A control whose name is empty when it renders (no `label`, no `title`, no `label(for_id:)` naming it) | Warning on standard error, once per element path: `roop: the input at body > form > input has no name`. A hidden control (`hidden`, `display: none`) gives none |
| A `label(for_id: "x")` naming no element | Warning: `roop: label for "x" names no element` |

The warning's element path is the chain of tag names from `body`, with `#id` where an element has one.

## 8.6 Details settled after the first corpus (2026-12-09)

- **`summary`** is a `button` with the state `expanded` when its `details` is open.
- **Elements with no role of their own** (`kbd`, `label`, `legend`, `code`, `mark`, `sub`, `sup`) are left out as generic ones are, their text shown at their level. A `legend` still names its `fieldset` (`group`).
- **A `menu_bar`** is a `menubar` line before the window's content, with its menus as `menu` and their items as `menuitem`. It adds nothing to `app.text()`.
