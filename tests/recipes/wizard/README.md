# recipes/wizard

A form in steps, with Back, Next and Finish. The step number and every answer live in the wizard's own state, so a step that leaves the tree loses nothing; the step's view is built with `if` before it is given to the element. API [1.4](../../../docs/api/01-elements.md#14-children), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

Dumps are taken on steps with no typed text in a field: the review, the plan step (radios), or the empty first step.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-three-steps-to-review](recipes-three-steps-to-review.kav) | recipes | positive | name, plan, review |
| [recipes-back-keeps-answers](recipes-back-keeps-answers.kav) | recipes | positive | Back to the plan step: Pro is still checked |
| [recipes-next-waits-for-a-name](recipes-next-waits-for-a-name.kav) | recipes | positive | Next disabled while the name is empty |
| [recipes-finish-shows-welcome](recipes-finish-shows-welcome.kav) | recipes | positive | Finish replaces the wizard |
| [recipes-answers-in-one-record](recipes-answers-in-one-record.kav) | recipes | positive | one record of answers, changed with `with` |
