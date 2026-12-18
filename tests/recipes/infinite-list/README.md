# recipes/infinite-list

A feed that grows by a page of rows per Load more click, inside a scrolling box. The rows are stateless, so each is told apart by its `id`. A reset sheet (`* { margin: 0; padding: 0; border: 0 }`) makes each row exactly one Ahem line, 16 px, so row `i` starts at `16 * i` and boxes can be checked with `app.box`. API [3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font), [4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys), [9.3](../../../docs/api/09-testing.md#93-dumps).

The Load more button sits below the 260 px feed, inside the 300 px window, so a click lands on it without scrolling.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-load-five-thousand](recipes-load-five-thousand.kav) | recipes | positive, `stress` tier | 99 clicks: 5000 rows in 100 renders |
| [recipes-scroll-then-load](recipes-scroll-then-load.kav) | recipes | positive | a scroll past the end stops at the bottom; loading more keeps it |

Loading when the scroll nears the end needs the scroll position in a handler; `roop.Wheel` gives only the deltas, and no call reads an element's scroll position, so that recipe is not written.
