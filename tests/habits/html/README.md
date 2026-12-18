# habits/html

What people used to writing HTML by hand write with roop. Element and attribute names are HTML's, so most markup carries over; what changes is that attributes are typed (a `Bool` for `hidden`, a function for a handler, a `roop.Style` for `style`), names with `-` take `_`, and two HTML names are Kavach keywords (`type` is `kind:`, `for` is `for_id:`). Each `misuse` case has the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, and a `Fix:`. API [1.1](../../../docs/api/01-elements.md#11-an-element-is-a-function-call), [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-habits.cases.toml](misuse-habits.cases.toml) | misuse | negative, 14 rows | `type`, `for`, `onclick`, code in a string, `tabindex`, `aria-label`, `checked="checked"`, `hidden="hidden"`, a style string, `img` without `alt`, `br` with children, `form action`, `table`, `center` |
| [misuse-duplicate-id](misuse-duplicate-id.kav) | misuse | failure | two siblings with one `id`: a panic |
| [misuse-button-in-a-form-submits](misuse-button-in-a-form-submits.kav) | misuse | positive (wrong result) | a `button` in a `form` submits it by default; `ButtonKind.Button` doesn't |
| [misuse-text-is-not-inner-html](misuse-text-is-not-inner-html.kav) | misuse | positive (wrong result) | markup in a text is shown as typed |
| [recipes-link-goes-to-on-link](recipes-link-goes-to-on-link.kav) | recipes | positive | a link calls `on_link`; no browser opens |

The `type` and `for` rows expect `syntax`: Kavach spec 1.6 makes a keyword used as a name an error but names no code, and today's parser reads `type:` as a misplaced argument.
