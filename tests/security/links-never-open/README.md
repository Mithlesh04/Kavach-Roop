# Links never open by themselves

The framework never opens a browser or a file on its own: a link calls the app's `on_link`, and only when a person clicks it or presses Enter on it ([API 6.1](../../../docs/api/06-app-and-desktop.md#61-opening-the-app)). A test app with no `on_link` records each link for `app.links()`, so an empty list means nothing was opened. What a link does when it *is* opened is in [app/links](../../app/links/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-url-in-text-is-not-a-link](basic-url-in-text-is-not-a-link.kav) | basic | positive | an address in text is not a link |
| [inputs-events-that-open-nothing.cases.toml](inputs-events-that-open-nothing.cases.toml) | inputs | positive, 7 rows | showing, hovering, focusing, Tab, right-click, a press alone, another key |
