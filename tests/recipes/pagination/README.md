# recipes/pagination

A long list shown a page at a time: the page number in `use_state`, a slice of the list (`orders[start:start + page_size]`, cut to the list's end, Kavach spec 2.19), and Previous and Next buttons disabled at the ends. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [8.4](../../../docs/api/08-accessibility.md#84-states-and-actions), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-first-page](recipes-first-page.kav) | recipes | positive | page 1; Previous disabled |
| [recipes-next-page](recipes-next-page.kav) | recipes | positive | page 2; Next keeps focus |
| [recipes-last-page-is-short](recipes-last-page-is-short.kav) | recipes | positive | page 3 holds one order; `:disabled` opacity |
| [recipes-page-number-buttons](recipes-page-number-buttons.kav) | recipes | positive | a button per page, made in a loop |

On the last page the Next button was focused when it became disabled, so it loses focus and nothing is focused. The text dump is `innerText`: each order is a `p`, with a blank line around it.
