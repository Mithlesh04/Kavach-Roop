# The test format

The framework's programs are Kavach programs, so its cases use **the Kavach corpus's format unchanged**: the same `.kav` cases, `.cases.toml` tables and `.matrix.toml` matrices, the same headers, `expect` lines, categories, strengths and IDs. Read it first: [tests/usage/format.md](https://github.com/Mithlesh04/kavach/blob/main/tests/usage/format.md) in the Kavach repository. One tool can then read both corpora.

This page lists only what the framework adds. How the corpus grows to millions of cases is [scale.md](scale.md).

## Where a case goes

```
tests/<group>/<item>/<category>-<variant>.kav
tests/<group>/<item>/<category>[-<variant>].cases.toml
tests/<group>/<item>/<category>[-<variant>].matrix.toml
tests/<group>/<dimension>.matrix.toml                    a matrix over a whole group
```

Four levels from the repository's root, never more. The groups are in [README.md](README.md#groups). The folder names only the subject; everything else a case touches goes in `Uses:`. A case's file name starts with its category (or, for a CSS property, its dimension): `events-bubbling.kav`, `values.matrix.toml`.

## Item IDs

| Item | ID | Example |
|---|---|---|
| An element | `roop.<element>` | `roop.button`, `roop.input` |
| An element's attribute | `roop.<element>.<attribute>` | `roop.input.placeholder` |
| A function or hook | `roop.<name>` | `roop.use_state`, `roop.style`, `roop.test_app` |
| A method | `roop.<Type>.<method>` | `roop.State.update`, `roop.App.wait` |
| A CSS property | `css.<property>` | `css.flex-direction` |
| A selector or at-rule | `css.selector.<form>`, `css.at.<name>` | `css.selector.nth-child`, `css.at.media` |
| A utility class | `tw.<name>` | `tw.gap-2` |
| A handler | `roop.handler.<name>` | `roop.handler.on_click` |
| A scripted event | `roop.Do.<event>` | `roop.Do.Click` |
| A behaviour with no single item | `roop.behaviour.<name>` | `roop.behaviour.bubbling`, `roop.behaviour.batching` |

## More categories

Kavach's 14 categories apply to elements, functions, hooks and methods. A UI adds these, for elements and behaviours:

| Category | It asks | For `button` |
|---|---|---|
| `defaults` | The element with no attributes and no styles: its default style, role and layout | `button()` with one text child |
| `attrs` | Each attribute, alone, with each kind of value | `disabled: true` |
| `layout` | Its box among others: inline or block, sizes, margins | a button in a `p` |
| `states` | `:hover`, `:active`, `:focus`, `:focus-visible`, `:disabled`, `:checked` | `.btn:disabled` styles |
| `events` | Each handler it takes, and the order handlers run | `on_click` on it and its parent |
| `focus` | Tab order, focus by click and by code, focus kept across renders | Tab from an input to it |
| `a11y` | Its role, name, states and actions | the name from its text |
| `script` | A short story: several events and renders, the dumps after each | type, press Enter, see the list grow |

Every element needs `basic`, `defaults`, `attrs`, `layout`, `events` (when it takes handlers), `a11y`, `misuse` and `recipes`. Every hook needs Kavach's function categories plus `script`.

## Dimensions of a CSS property

A CSS property is stored like a Kavach type: one folder, `tests/styles/<property>/`, with these tables and matrices:

| Dimension | Covers | For `gap` |
|---|---|---|
| `values` | Every keyword and every value type the catalog lists, each written in `css`, in `sheet` and through `style(...)` | `gap: 8px`, `gap: 1em 2%` |
| `initial` | The initial value, and `initial`, `inherit`, `unset` | `gap: normal` in flex is 0 |
| `inherit` | Whether a child gets the parent's value | `gap` doesn't inherit |
| `bad` | Each value the checker refuses, with its kind | `gap: -4px` is `css-bad-value` |
| `elements` | The property on each kind of element it applies to, and on one it doesn't | `gap` on a `p` does nothing |
| `combos` | With the properties it works with, pairwise | `gap` × `flex-wrap` × `justify-content` |
| `animate` | A transition of it, sampled with `Wait` | `transition: gap 200ms` at 100 ms |

## Axes from the catalog

`from = "values"` in Kavach's format reads `tests/usage/values.toml`. Here, `from` names any catalog file, and `where` picks entries by their fields:

```toml
[axes]
elem = { from = "elements-*", where = { kind = ["container", "text"] } }
prop = { from = "styles-*", where = { area = "layout" } }
```

An entry's fields are the axis's fields: `{elem.name}`, `{elem.sample}`, `{prop.initial}`. A list field gives one value per item when the axis says `each = "samples"`: `val = { from = "styles-*", each = "samples", where = { name = "display" } }` gives one value per sample of `display`.

## Expected results from the web

A case whose expected result is the web's (layout, computed styles, the accessibility tree for elements both share) may take it from the **web oracle** instead of from a hand-worked value. The matrix or table says so, and carries the same case as HTML:

```toml
expect_from = "web"
html = '''
<div style="display: flex; gap: {gap}; width: 300px">
  <span>ab</span><span>cd</span>
</div>
'''
template = '''
use roop.{div, span, text, css, test_app}

fn main() {
    const app = test_app(width: 400, height: 300)
    while app.wait() {
        app.show(div(style: css"display: flex; gap: {gap}; width: 300px", children: [
            span(children: [text("ab")]),
            span(children: [text("cd")]),
        ]))
    }
    print(app.layout())
}
'''
```

- The oracle renders `html` in the page of [API 3.1](../docs/api/03-layout-and-text.md#31-the-rule), in a headless browser, with every font family on every element, controls and `monospace` included, mapped to the test font: a font made with Ahem's metrics (each code point a 1 em square, ascent 0.8 em, descent 0.2 em) for all of Unicode, since Ahem covers only Latin ([API 3.4](../docs/api/03-layout-and-text.md#34-the-test-font)).
- The page holds the controls' default style, the catalog's `ua_style` with `font: inherit`, the same rules the framework uses, so a browser's own control styles never decide a result. It also has `body { display: flow-root }` (API 3.1).
- A table or matrix may set `width` and `height` (default 400 and 300): the template's `test_app` and the oracle's viewport (the page's `body`) both use them. The `html` twin may start with a `<style>` element holding the window's sheets.
- `tw` has no preflight: each `border*` width utility in the catalog sets `border-style: solid` too ([API 2.5](../docs/api/02-styles.md#25-utility-classes-the-tw-tag)), so a twin writes the catalog's declarations, never Tailwind's own sheet.
- The oracle then plays the template's `Do` events in the browser (pointer, keys, scrolling, resizing; `Wait` moves the page's animation clock), and after each render the template dumps, it makes the same dump by the same rules: `app.layout()` from each box's border box, `app.style(t, p)` from `getComputedStyle`, `app.a11y()` from the browser's accessibility tree. So the oracle reads the template too: its events, its targets and which dumps it prints; `html` gives only the page.
- Its results are written to `<file>.expected.jsonl` beside the file: one line per case ID, `{"id": …, "output": […], "browser": "chromium 140", "at": "2026-12-08"}`. That file is generated: never edited by hand, and exempt from the 500-line limit.
- Two browsers (Chromium and Firefox) render each case. Where they disagree, the case is listed in `tests/views/oracle-disputes.md` and gets no expected result until a person decides it from the CSS standard.
- Until the oracle has run, these cases have no expected result and are counted as `waiting` in the index, never as passing.
- The `template` and the `html` must say the same thing. The check compares the tree the template builds with the HTML's, element by element, once both run.

## Forms of the same case

The corpus writes the call form, which Kavach can compile today. Kavach 1.1.0 compiles the tag form too (API 1.6); it is to be made mechanically from each case, not done yet, as layout variants are: the ID gets `~tags`, `div(class: "a", children: [text("x")])` becomes `<div class="a">x</div>`, and the variant must give the same output. The dataset export marks each form, so models learn both.

## More headers

| Header | Table key | Meaning |
|---|---|---|
| `Tier:` | `tier` | `core` (the default), `web`, `visual`, `platform` or `stress`: which runs take the case ([scale.md](scale.md#tiers)) |
| `Api:` | `api` | The API sections the result comes from, as `4.3, 9.2`. Required. `Spec:` keeps meaning Kavach's spec, for a case that depends on a Kavach rule too. |
| `Needs:` | `needs` | Kavach's values, plus `window` (a real window on a real desktop: `platform` tier only) and `gpu` |
| `Only:` | `only` | Kavach's values, plus `cpu-renderer` and `gpu-renderer` |

`Api:` replaces `Spec:` as the required source header, since the framework's rules are in its API pages.

## Expect lines added

- `// expect image: <path> ±<n>`: the `visual` tier only. The window drawn by `app.pixels()` matches the reference PNG at `<path>` with no channel of any pixel off by more than `n`. Reference images come from the web oracle's screenshots, never from the framework.
- A warning the framework prints while running (an unknown class, an image that failed) is checked with Kavach's `expect stderr:`, since it isn't a compile warning.

## Rules added

- **No guessing a layout.** A hand-worked layout counts every default style the HTML standard gives (`p` margins, `button` padding and border, `h1`'s size). When that is hard to be sure of, the case resets them in a sheet (`* { margin: 0; padding: 0; border: 0 }`) or takes `expect_from = "web"`.
- **Every element in a recipe has an `id` or a role** a script can target, as real tests do.
- **Names are real.** `cart`, `total`, `save_button`; never `foo`.
- **Import exactly what is used.** An unused name, an import too, is a warning (`unused`, Kavach spec 13.6), and a warning no line marks fails a case that compiles. `use roop.{x}` doesn't bind `roop`: a case that writes `roop.X` needs `use roop` too.
- **One cause per case**, as in Kavach: a matrix holds at most one bad value per combination.
