# Rules for Working on Roop

These rules apply to everyone who changes this repository: people, AI assistants and AI agents. `CLAUDE.md` imports this file.

- **The [draft API](docs/api/README.md) is the source of truth.** A change to what Roop does starts there; code and cases follow in the same change. If the API doesn't say how something works, ask; don't invent it in code.
- **Web names keep web meaning.** An element, attribute or CSS property with a web name behaves as the HTML and CSS standards say, or is refused. Where browsers do something badly, Roop does it right instead, and the difference is listed ([events.md](docs/design/events.md#6-where-roop-is-better-than-browsers-on-purpose)).
- **Facts live once,** in the [catalog](catalog/README.md): elements, properties, values, events, keys and roles.
- **Where things go:** package code in `src/<topic>.kav`, one responsibility per file; cases in `tests/<group>/<item>/` ([format](tests/format.md)); helper scripts in `scripts/`.
- **No file we write is longer than 500 lines.** Near 400, split it by responsibility.
- **Every bug fix comes with a case** that fails before it and passes after it.
- **Never claim something works without running it.** If you couldn't run it, say so.
- **Plain, simple English.** Examples use international names and items, from no one country.
- **Commits:** a subject of at most 60 characters in the imperative, saying what changed; an optional short body saying why.
