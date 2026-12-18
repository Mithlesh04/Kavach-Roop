# roop.behaviour.margin-collapsing

Vertical margins of block boxes that touch collapse into one, as CSS 2 section 8.3.1 says: between siblings, between a parent and its first or last child, and through an empty box. Padding, a border, a new formatting context (`overflow` other than `visible` or `clip`, flex, grid, inline-block) or a fixed height stop it. The framework keeps block flow and collapsing as on the web ([API README, choice 2](../../../docs/api/README.md#choices-a-maintainer-settled); [API 3.1, 3.2](../../../docs/api/03-layout-and-text.md#31-the-rule)).

Most cases put the boxes in a root with `padding: 10px`, so no margin reaches `body`. What happens when one does is [edges-through-the-window](edges-through-the-window.cases.toml).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-siblings](basic-siblings.kav) | basic | positive | 30px and 10px make a 30px gap |
| [basic-paragraph-defaults](basic-paragraph-defaults.kav) | basic | positive | two `p`s with their default 1em margins |
| [basic-parent-and-first-child](basic-parent-and-first-child.kav) | basic | positive | the child's margin moves the parent down too |
| [basic-padding-stops-it](basic-padding-stops-it.kav) | basic | positive | 1px of padding keeps the margin inside |
| [layout-siblings.cases.toml](layout-siblings.cases.toml) | layout | positive, 8 rows | positive, negative and mixed sibling margins, em and % |
| [layout-parent-and-first-child.matrix.toml](layout-parent-and-first-child.matrix.toml) | layout | positive, matrix, web | what stops a first child's margin, × child and parent margins, full |
| [layout-parent-and-last-child.matrix.toml](layout-parent-and-last-child.matrix.toml) | layout | positive, matrix, web | the last child's bottom margin against heights and guards, pairwise |
| [layout-empty-boxes.matrix.toml](layout-empty-boxes.matrix.toml) | layout | positive, matrix, web | an empty box's margins, and what stops them collapsing through it, full |
| [edges-empty-box-collapses-through](edges-empty-box-collapses-through.kav) | edges | positive | four touching margins make one 30px gap |
| [edges-through-the-window.cases.toml](edges-through-the-window.cases.toml) | edges | positive, 3 rows, web | a first margin with nothing above it |
| n/a | misuse | | margins take every length; bad values are in `styles/margin/` |
