# How the corpus scales to millions of cases

The corpus has two jobs: it decides when the framework is done, and it is the dataset that trains AI models to write apps with it. Both want it large: every element, property, hook and event, in every combination that can break. This page is how it grows to millions of cases without the repository, the runs or the dataset breaking.

## 1. Store sources, not cases

A case is made from a source file. Most sources make many cases:

| Source | Makes | Example |
|---|---|---|
| `.kav` | 1 case | a recipe |
| `.cases.toml` | 1 case per row | 40 named colours |
| `.matrix.toml` | the combinations its strength asks for | 20 elements × 30 properties × 6 values, pairwise or full |
| a case of any kind | × its forms and layout variants | `~tags`, `~lines`, `~comments` |
| a matrix with `[run]` axes | × each run value | scale 1, 1.5, 2; light and dark |

So the stored files grow with the number of **things** (elements, properties, hooks), and the cases with the number of **combinations**. A rough count for the first release:

| Area | Things | Sources | Cases at `full` strength |
|---|---|---|---|
| CSS properties | ~150 | ~1,050 (7 dimensions each) | ~2,000,000 (values × elements × combos) |
| Layout (block, flex, grid, position) | ~60 behaviours | ~300 | ~1,500,000 |
| Elements and attributes | ~60 elements, ~250 attributes | ~700 | ~300,000 |
| Hooks, state, events, input, focus | ~80 | ~600 | ~200,000 |
| Recipes and habits | ~400 topics | ~1,200 | ~20,000, growing by packs |
| **Total** | | **~4,000 files** | **~4,000,000** |

The counts are estimates to size the design, not targets.

Expanded cases are **never committed**. The tool makes them when it runs or exports, from the same files, with the same IDs, on every machine.

## 2. IDs that never change

- A case's ID is its source's path, then its row's first column or its axis values: `styles/gap/combos#gap=8px,wrap=wrap,justify=center`. Kavach's rules for IDs hold.
- An ID is never reused for a different case. A case that is wrong is fixed in place with a `Changed:` line; one that is no longer true is marked `Deprecated:`, not deleted, until the next major version.
- Adding a value to an axis adds cases and never changes an existing ID, because IDs name values, not positions.

## 3. A tree that stays small

- At most four levels: `tests/<group>/<item>/<file>`.
- At most about 200 entries in one folder. An item with more splits its files by category into variants (`values-keywords`, `values-lengths`), never into deeper folders.
- At most 500 lines in a file. A table that would pass it is split by topic, and a matrix that would pass it is split by its fixed axis.
- **Packs for hand-written cases.** Past a few hundred hand-written cases on one topic, new ones go in packs: a table whose template is the whole program, `template = '''{code}'''`, with columns `name`, `about`, `code`, `output`. Each pack holds up to 500 lines, is numbered (`pack-0001.cases.toml`), is only ever added to, and is never renumbered. One file then holds 10 to 40 cases instead of one, so a million hand-written cases are about 40,000 files, not a million.
- People who don't work on the corpus leave `tests/` out with a sparse checkout.

## 4. Expected results that scale

- A hand-written case carries its expected output in its own `expect` lines.
- A matrix's expected output is a template (`expect_output = ["{fill.len}"]`), or comes from the web oracle into a generated `.expected.jsonl` beside it ([format.md](format.md#expected-results-from-the-web)).
- When the generated expected files pass 100 MB in all, they move to Git LFS, and the repository keeps only the hash of each one, in its matrix, as `expected_sha256`.

## 5. Tiers: what runs when

| Tier | Holds | Runs | How much |
|---|---|---|---|
| `core` | Text dumps from the test app: no window, no GPU | Every change | The cases of the items the change touches (through `Uses:` and the catalog), at `each` strength |
| `web` | Cases with `expect_from = "web"` | Every change to layout or styles; all nightly | `pairwise`; `full` before a release |
| `visual` | `expect image` cases, drawn by the CPU renderer | Nightly | All |
| `platform` | Real windows, menus, IME, screen readers, on Windows, Linux (X11 and Wayland) and macOS | Before a release | All, each in a throwaway virtual machine |
| `stress` | Big trees, long scripts, `3-wise` concurrency, `repeat` | Before a release | All |

A run can always be cut down: `--shard 3/16` takes the cases whose ID hash falls in shard 3 of 16, so 16 machines share a run; `--sample 1%` takes a fixed, seeded 1% for a quick check.

## 6. Runs that don't repeat work

- **Cache.** A case's result is kept under the hash of the Kavach binary, the framework's build, and the case's expanded program. When none changed, it isn't run again.
- **Affected cases only.** A change to the framework runs the cases whose items it touches; a change to the catalog runs the cases whose axes read the changed entries.
- **Grouped failures.** Failures are reported grouped by cause, as Kavach's `failing` report does: a bug that breaks 300,000 combinations is one line.
- **One machine's limits.** Each case runs isolated, with its own time and memory limit. A runner never starts more jobs than the machine's free memory allows.

## 7. The dataset

The export is one JSON line per case, with Kavach's fields ([usage-tests.md](https://github.com/Mithlesh04/kavach/blob/main/docs/architecture/usage-tests.md#the-dataset-export)) and these:

| Field | Holds |
|---|---|
| `framework` | The framework's version and commit |
| `api` | The API sections the case follows |
| `form` | `calls` or `tags` |
| `dumps` | The dumps the case printed, by name (`layout`, `a11y`, `text`): what the program shows, for models that learn to predict a UI |
| `tier` | The case's tier |

Rules that keep the dataset good for training, beyond the tests' needs:

- **Train and eval are split by source file, not by case.** All combinations of one matrix are near copies of each other; splitting them across train and eval would let a model pass eval by memory. A source's split is chosen by the hash of its path. Whole items are also held out now and then (`held_out = true` in the catalog), to check that a model can use an element it never saw.
- **Each source is capped in the training mix.** A matrix with 200,000 combinations contributes at most a fixed number to one training mix (`--max-per-source 200`, chosen by ID hash), so a big matrix doesn't drown the recipes. The test runs still use every combination.
- **Wrong code is marked.** `misuse` and `habits` cases have `valid: false` and carry the fix, so a model learns the mistake, its error and the fix, never the mistake as right.
- **Duplicates are dropped.** Two cases whose programs are equal after `kavach fmt` are one case in the export, with both IDs.
- **Nothing private.** No case holds a real person's name, address, key or file; samples are made up.
- **Every version is a new export**, and `--after <version>` exports only what is new or changed since that version.

## 8. Writing at scale with AI

Most cases will be written by AI agents, as Kavach's corpus was. What keeps them right:

- An agent writes only from the API pages, the catalog and the web standards, never from what the framework does.
- An agent writes only in the groups it was given, and never runs anything.
- Every new source is reviewed against the API by a second agent that didn't write it, before it lands; a person reviews samples.
- The check refuses a source that cites no `Api:` section, uses a name not in the catalog, or fails the format checks.
- When the oracle and a hand-worked expected result disagree, the case is held for a person.
