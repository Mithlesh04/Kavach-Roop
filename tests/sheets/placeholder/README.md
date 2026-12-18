# css.selector.placeholder

`::placeholder` styles the placeholder text of a text field ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), `placeholder` in [5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). It is the one pseudo-element the API takes.

How a test reads the placeholder's own computed colour is not in the API yet (`app.style` names elements), so only the field's colour is checked here. The pixels are a case for the visual tier once that is decided.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-field-keeps-its-color](basic-field-keeps-its-color.kav) | basic | positive | the rule compiles and leaves the field's own colour alone |
