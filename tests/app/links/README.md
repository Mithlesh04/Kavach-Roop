# Links

`a(href: …)` calls the app's `on_link` with its link when clicked, or activated with Enter. With no `on_link`, a link does nothing: the framework never opens a browser or a file itself ([API 6.1](../../../docs/api/06-app-and-desktop.md#61-opening-the-app)). A test app given no `on_link` records the links for `app.links()` ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). That links never open by themselves is in [security/links-never-open](../../security/links-never-open/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-on-link-called](basic-on-link-called.kav) | basic | positive | a click calls `on_link` with the href |
| [inputs-recorded-in-a-test](inputs-recorded-in-a-test.kav) | inputs | positive | `app.links()` lists each link clicked, in order |
| [events-enter-on-a-focused-link](events-enter-on-a-focused-link.kav) | events | positive | Enter on a focused link opens it |
| [edges-no-href-is-no-link](edges-no-href-is-no-link.kav) | edges | positive | an `a` with no `href` opens nothing |
| [misuse-on-link-on-the-element](misuse-on-link-on-the-element.kav) | misuse | negative | `on_link` is the app's, not the element's |
