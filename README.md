<p align="center"><img src="docs/assets/logo.png" width="128" alt="Roop's logo: a window of boxes"></p>

# Roop

A UI framework for [Kavach](https://github.com/Mithlesh04/kavach): desktop apps for Windows and Linux (macOS later), written the way the web is written (HTML-shaped elements, CSS, React-style hooks) and compiled to native code. No browser and no JavaScript.

**Site:** https://mithlesh04.github.io/Kavach-Roop/ — learning pages, examples and the API, built from [docs/](docs/README.md).

**Install:** [docs/install.md](docs/install.md): Kavach, a project, Roop, a window and an executable, step by step.

**Status: early.** Elements, hooks, CSS, layout, events, drawing and the test app work, and `roop.open` opens a real window, drawn by the GPU. It needs Kavach 1.3.0 or later. The test corpus came first. It is the definition of done for the code, and the dataset that teaches AI models to write apps with the framework. Run its single cases with `python scripts/run-cases.py <path to kavach>`; its tables and matrices have not been run yet.

*Roop* means "form, look". The package is `roop`. Kavach has no `std.ui`: UI frameworks are packages ([Kavach decision 0191](https://github.com/Mithlesh04/kavach/blob/main/docs/decisions/0191-ui-frameworks-as-packages.md)).

| Folder | Holds |
|---|---|
| [src/](src/lib.kav) | The package. `gen_*.kav` are made from the catalog by `scripts/generate.py` |
| [media/](media/README.md) | `roop_media`, a package of its own: sound and video, so only programs that play something give `Audio` |
| [docs/design/](docs/design/README.md) | Approved designs for what comes next |
| [docs/api/](docs/api/README.md) | The draft API: the source of truth every expected result comes from |
| [catalog/](catalog/README.md) | Facts written once, as data: every element, style property, value, event, key and role. Test matrices read their axes from here |
| [tests/](tests/README.md) | The test corpus: its format, how it scales to millions of cases, and the cases |

## License

[MIT](LICENSE).
