# roop.input.max_length

`max_length` limits the text a person can put in a text field, as HTML's `maxlength` ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). It counts UTF-16 code units, as HTML does, so an emoji outside the BMP counts 2. Keys past it change nothing, a paste is cut at it, and a longer `value` from the program is shown whole. Where a paste is cut inside a cluster is not in the API yet, so the paste rows use digits.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 8 rows | typing to and past the limit, UTF-16 units, paste, Backspace, a limit of 0 |
| [edges-longer-value-from-program](edges-longer-value-from-program.kav) | edges | positive | the program's longer value shows whole |
