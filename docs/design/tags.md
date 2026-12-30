# Tags: HTML-shaped calls in Kavach

**Status: approved by a maintainer (2026-12-19), with every answer proposed at its end. Built: Kavach 1.1.0 has tags (its spec 1.16, experimental), and Roop's `Node` implements `std.markup.FromText` (2026-12-30).** Reviewed by the Kavach session on 2026-12-19, whose points are worked in; it found no need for a new edition, and a maintainer chose Kavach 2.0.0 for it, then moved it to 1.1.0 (2026-12-23). It is a change to the Kavach language, so it becomes a decision record and a spec section in the Kavach repository. Both start from this page.

## Why

People who know React, HTML or Vue expect to write a screen as tags. Today a screen is nested calls:

```kavach
div(class: "card", children: [
    h1(children: [text("Cart")]),
    p(children: [text(`Items: {count.get()}`)]),
    button(on_click: () => count.update(n => n + 1), children: [text("Add")]),
])
```

With tags it is:

```kavach
<div class="card">
    <h1>Cart</h1>
    <p>Items: {count.get()}</p>
    <button on_click={() => count.update(n => n + 1)}>Add</button>
</div>
```

It can't be done well in Roop alone. A tagged template (`` html`…` ``) would leave attribute names and types unchecked, could not call components, and would read its text again while running.

## The one rule

**A tag is a function call.** `<name a={x} b="y">content</name>` means `name(a: x, b: "y", children: […content…])`.

Everything else follows from it. Types, defaults, missing arguments, unknown arguments, hooks, `uses` and errors all work as for the call. There is no new kind of value, and no cost while running. Calls keep working, and the two forms can be mixed.

It is not only for Roop. Any package may offer functions with a `children` parameter: a web server's HTML, an email, an XML file.

| Written | Means |
|---|---|
| `<hr />` | `hr()` |
| `<div class="a">…</div>` | `div(class: "a", children: […])` |
| `<button disabled>Save</button>` | `button(disabled: true, children: […])` |
| `<cart_row item={i} key={i.id} />` | `cart_row(item: i, key: i.id)` |
| `<roop.main>…</roop.main>` | `roop.main(children: […])` |

## Names

- **A name is a function's name,** or a module and a function: `<p>`, `<cart_row>`, `<roop.main>`. Components are written as they are declared, in `snake_case`. `<CartRow>` is an error that offers `cart_row`.
- **Only functions are looked up.** In `for p in prices { <p>{p}</p> }`, the tag is the element and `{p}` is the price. A variable could never be meant there: a function value takes no named arguments (Kavach spec 3.4). Without this rule, every loop variable named `p`, `i`, `a` or `b` would break an element. Modules are skipped too, so `use std.time` doesn't hide a `<time>`. Spec 1.15 says a name has one meaning in a scope, so it must name this exception.
- A component can't be named like a built-in function (`print`, `ask`), as today. A module may offer one under that name, and then it is written with its module: `<log.print>`.
- The closing tag repeats the name. A different one is an error that shows both places.
- `<br>` with no `/` or closing tag is an error that says to write `<br />`.

## Attributes

| Form | Gives |
|---|---|
| `class="card"` | The text between the quotes, as Kavach's `"…"` reads it: no escapes, no holes |
| `width={120}` | Any expression |
| `disabled` | `true` |

- Attributes are named arguments, so a wrong name, a wrong type or one given twice is the error it is for a call.
- A name that differs only in capitals or `_` is offered: `onClick` → `on_click`. (Kavach gives no such help for calls today; both should get it.)
- Not taken: `{...props}` (a maintainer's choice, 2026-12-06), `a-b` names, and a value with neither quotes nor braces.
- A Kavach keyword can't be an attribute (`type`, `for`, `match`), as it can't name a parameter.
- `children={…}` together with content is an error. `children={list}` alone is fine.

## Content

Content is the items of the list given to `children`, in order.

**Text** is shown as written. White space follows JSX's rules, so people's habits and pasted code keep their meaning:

- A line break, with the spaces around it, at the start or end of the content is dropped.
- Lines of text are joined with one space. Blank lines count for nothing.
- Spaces inside a line stay. `Hello <b>Anna</b>` keeps its space; `{" "}` writes one where a line ends.

**Holes** `{…}` hold an expression. Line breaks in a hole work as inside `( )`: they never end it, so JSX's habit of breaking lines anywhere is safe. Inside the braces of an `if` or `for` they end statements, as always. What happens depends on its type, known while compiling. `T` is the item type of `children`:

| The hole's type | Gives |
|---|---|
| `T` | That item |
| `[T]` | Its items, in order: `{names.map(n => <li>{n}</li>)}` |
| `T?` | The item, or nothing for `none` |
| Text, a number, or another type a template can show | A text item |
| An optional of one of those | A text item, or nothing |
| `Bool` | An error. `{ok and <p>Hi</p>}` says to write `{if ok { <p>Hi</p> }}` |
| A `secret` value as text | An error, as in a template (Kavach spec 8.7) |
| Anything else | `type-mismatch`, at the hole |

- **`if`, `if let`, `match` and `for`** in a hole work as in a list literal (decision 0201): an `if` with no `else` may give nothing, and a `for` gives one item a round. Their values follow the table too, so `{if late { "Late" }}` works.
- **Several items a round or a branch** need one element around them. Roop's `<fragment>` is for that. `<>…</>` is left out: it has no function to call, so it would be a second rule.
- **A comment** is `{/* … */}`, as in JSX. A text line that starts with `//` is an error: it would show on the screen.
- **`{`, `}`, `<` and `>`** as text go in a hole: `{"{"}`.
- **`&nbsp;` and other HTML entities** are an error that says to write the character itself. Shown as they are written, they would be a surprise; a table of 2,000 names doesn't belong in the language.

**Text and shown values side by side are one text item.** `Items: {count.get()}` is `` `Items: {count.get()}` ``, not two texts. Only values that are always there join. An optional, an `if`, a `match` or a `for` is an item of its own, so `Items: {maybe}` is the text `Items: `, then a second text when there is one. That is what people write by hand today, and it keeps a sentence whole for line breaking, screen readers and translation.

### How text becomes an item

Kavach must not know Roop's `text`. So the item type says it can be made from text, by implementing an interface of a new standard module, `std.markup`:

```kavach
// in std.markup
pub interface FromText {
    fn from_text(value: String) -> Self
}

// in Roop
pub(out) type Node: FromText { … }
```

A text item is then `Node.from_text("Cart")`. When `T` is `String`, the text is the item. For any other type, text in the content is an error that names the type and the interface.

**What `children` may be:** a list `[T]` whose `T` is known where the tag is written. Content for a `children` that is optional, frozen or limited in length is an error, and so is content whose `T` is a type parameter nothing else decides. With an interface type as `T`, items are fine and text is an error.

A module, not a built-in name: a new built-in name needs a new edition (Kavach spec 10.8), a new module doesn't. A program needn't `use` it, and no longer imports `text`.

## Order, hooks and provided values

- Attributes are worked out first, in the order written, then the content, then `key`, wherever `key` stands. That is the order of the call.
- A tag whose function is a hook is a hook call in that place, with every rule of spec 3.11. In a `for` or an `if` it needs `key={…}`.
- `key` on a function that keeps no state is an error today, and stays one. React asks for a key on every list item, so the message must help: `` `li` keeps no state, so it takes no key ``.

**Children are worked out before the component that holds them.** This is how a call works, and it differs from React:

```kavach
<dark_theme><page /></dark_theme>               // page() runs first: it doesn't see the theme
{provide Theme = Theme(dark: true) { <page /> }}   // it does
```

So a React `<ThemeProvider>` becomes Kavach's `provide` (spec 3.12). I tested this with calls in Kavach 1.0.2: the first form gives the light theme, the second the dark one. The other way round, children kept as a function that runs later, was considered and dropped: Kavach's hooks can't be called in a lambda.

## Reading the source

**A `<` starts a tag when a value may start there and a letter comes right after it.** That is: after an operator, `(`, `[`, `{`, `,`, `=`, `:`, `=>`, a keyword that a value follows (`return`, `and`, `in`, `try`, …), or at the start of a statement. After a name, a value, `self`, `true`, `false`, `none`, `)`, `]`, or a `}` on the same line, it is "less than" or a type argument, as today.

- **No program changes meaning.** No expression can start with `<` today, so all of this is a syntax error now. Spec 1.1 already says that a line starting with `<` doesn't continue the line before. So it needs no new edition.
- Between a tag's `>` and the next `<` or `{`, the text is raw: `'`, `"`, `` ` ``, `//` inside a line and keywords are plain characters.
- Inside `( )` and `[ ]`, a line break doesn't start a statement, so there only the token before decides.
- A missing comma before a tag on a new line of `[ ]` or `( )` therefore reads as "less than". The error for that says: put a comma before `<b>`.
- The lexer does this alone, from the token before, as it already does for a template's holes. The `>` that ends a tag is a token of its own.
- **Unfinished code must not spoil the rest of the file.** While someone types `<di`, or forgets `</p>`, raw text ends at the first line that starts, with no space before it, with a word that begins a declaration (`fn`, `pub`, `type`, `const`, `use`, `hook`, `test`, …). The one error is at the tag left open, and the rest of the file keeps its colours, errors and completion. The formatter always indents content, so real text never starts there.
- **The parser makes the call,** with its content as list items (as 0201's lists), and the checker picks each item's conversion. Names, hooks and `uses` are found as for any call, and both engines only see calls. An error in a conversion points at the text or the hole, never at code the compiler made.

## Errors people will meet

| Written | Message says | Code |
|---|---|---|
| `className="a"` | no argument `className`; write `class` | `arguments` |
| `onClick={…}` | did you mean `on_click`? | `arguments` |
| `type="checkbox"` | `type` is a keyword; Roop's is `kind` (the second half from the package) | `syntax` |
| `on_click={save()}` | needs a function: `() => save()` | `type-mismatch` |
| `<CartRow />` | components are functions: `<cart_row />` | `not-kavach` |
| `<>…</>`, `{...props}` | what to write instead | `not-kavach` |
| `{ok && <p>Hi</p>}` | `{if ok { … }}` | `not-kavach` |
| `<main>` beside `fn main` | `<roop.main>` | `arguments` |
| `<p>` never closed | both the opening place and where a close was expected | `syntax` |

`className` has no near name, so a package should be able to say what to write instead. That is an open question below.

## Tools

- **Formatter:** indents by tags as it does by brackets, and changes nothing else on a line. A hole's lines stay as they are. It never joins or splits lines of content, since that could add or remove a space.
- **Editor:** colours for tags, attributes and text, from the language server: VS Code's colour patterns alone can't tell `a <b` from a tag; closing tags typed for you; completion of elements and their attributes, from the function's parameters; rename of a component in both its tags.
- **Imports:** a screen names many elements, so `use roop.{…}` gets long. `use roop.*` stays refused (decision 0101). Instead, completing a tag, and the fix for an unknown one, add the name to the `use` line.
- **`kavach fix`** could turn calls into tags later. It isn't part of this.

## What Roop changes

1. `Node` implements `FromText`. `text(...)` stays for calls.
2. API page 1.6 says that capitalised tags are components. That goes: components are `snake_case`.
3. The pages and examples show tags first, calls second.
4. Every case gets a `~tags` form made by the corpus's tool, which must give the same output.

## How to test it

- Every Kavach file in the repository gives the same tokens before and after the change.
- A file cut off at any character gives one error for an open tag, and every declaration after it is still found.
- Each rule above gets a conformance test, and each row of the error table too.
- Roop's 688 single cases in tag form give the output of their call form, in both engines.
- Formatting a file twice changes nothing the second time, and never changes what it prints.
- White space rules are checked against JSX's on the same inputs.

## Left out on purpose

Type arguments on a tag, tags that call methods, spreading, `<>`, namespaces, and several items in a `for` body. Each can be added later without breaking anything.

## Settled by a maintainer (2026-12-19)

| # | Question | Answer | Other way |
|---|---|---|---|
| 1 | Component names | `<cart_row />`, the function's own name | Also accept `<CartRow />` for `cart_row`. Closer to React, but one thing then has two names |
| 2 | Variables in tag position | Skipped, so a loop variable `p` doesn't hide `<p>` | The usual rule, with an error at each clash |
| 3 | HTML entities | An error that shows the character | Read them as JSX does |
| 4 | Text beside a value | One text item | Two, as React makes |
| 5 | Where it starts | Experimental (spec 12.8), in a minor version, so it may still change after real use | Stable at once |

**Open, not settled here:** how a package says "write `class` instead of `className`". One way is a list on the function; another is that Kavach knows React's few names. It can come after the first version.
