"""Runs the CSS checker over every sample and every bad value of the catalog.

    python scripts/check-styles.py <kavach>
"""
import glob
import os
import subprocess
import sys
import tempfile
import tomllib

rows = []
for path in sorted(glob.glob("catalog/styles-*.toml")):
    for p in tomllib.load(open(path, "rb"))["property"]:
        rows += [(p["name"], s["name"], "") for s in p["samples"]]
        rows += [(p["name"], b["value"], b["kind"]) for b in p["bad"]]
for path in sorted(glob.glob("catalog/utilities-*.toml")):
    for u in tomllib.load(open(path, "rb"))["utility"]:
        rows.append((None, u["css"], ""))

src = os.path.abspath("src")
with tempfile.TemporaryDirectory() as tmp:
    os.makedirs(f"{tmp}/src")
    for name in ("css_value", "css_props", "css_check", "css_color", "css_grammar", "css_shorthand", "css_decls", "gen_props", "gen_colors", "gen_refused"):
        f = f"{src}/{name}.kav"
        text = open(f, encoding="utf-8").read().replace("pub(out)", "pub")      # an application offers nothing
        open(f"{tmp}/src/{os.path.basename(f)}", "w", encoding="utf-8", newline="\n").write(text)
    open(f"{tmp}/kavach.toml", "w").write('[package]\nname = "styles_check"\nversion = "0.1.0"\nedition = "2026"\n')
    texts = [(f"{n}: {v}" if n else v, k) for n, v, k in rows]
    open(f"{tmp}/rows.txt", "w", encoding="utf-8", newline="\n").write("\n".join(f"{k}\t{t}" for t, k in texts))
    open(f"{tmp}/src/main.kav", "w", newline="\n").write('''use css_decls.{read_decls}
use css_value.{tokens}
use std.fs

fn main() ! Error uses Fs.read {
    const text = try fs.read_text("rows.txt")
    let wrong = 0
    for line in text.lines() {
        const parts = line.split("\\t")
        const found = read_decls(tokens(parts[1]), 0).problems
        const said = if found.is_empty() { "" } else { found[0].message }
        const ok = if parts[0] == "" { said == "" } else { said.starts_with(`[{parts[0]}]`) }
        if not ok {
            wrong += 1
            print(`{parts[1]}  |  expected {parts[0]}  |  got {said}`)
        }
    }
    print(`{text.lines().len()} declarations, {wrong} wrong`)
}
'''.replace('"\\t"', "`\\t`"))
    r = subprocess.run([sys.argv[1], "run"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", timeout=300)
    print(r.stdout[-9000:], "\n".join(l for l in r.stderr.split("\n") if "error" in l or "panic" in l or "  at" in l)[:3000])
    sys.exit(0 if " 0 wrong" in r.stdout else 1)
