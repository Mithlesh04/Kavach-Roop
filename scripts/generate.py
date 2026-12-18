"""Writes the Kavach tables made from catalog/*.toml into src/gen_*.kav.

Run it from the repository's root after changing the catalog:
    python scripts/generate.py          write the files
    python scripts/generate.py --check  fail when a file isn't what the catalog gives
"""
import glob
import re
import sys
import tomllib

HEAD = "// Made by scripts/generate.py from the catalog: change catalog/ and run it again.\n\n"
OUT = {}


def entries(pattern, key):
    for path in sorted(glob.glob(f"catalog/{pattern}.toml")):
        with open(path, "rb") as f:
            yield from tomllib.load(f).get(key, [])


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def strings(items):
    return "[" + ", ".join(q(i) for i in items) + "]"


NEVER_NEGATIVE = re.compile(
    r"padding|border.*(width|radius)|^(min-|max-)?(width|height|block-size|inline-size)$|gap$"
    r"|flex-(grow|shrink|basis)|font-size|line-height|outline-width|duration|iteration-count|aspect-ratio"
)


def properties():
    lines = [HEAD + "use css_props.{Prop}\n\npub const props: [Prop] = [\n"]
    for p in entries("styles-*", "property"):
        words, kinds, calls = [], [], []
        for v in map(str, p["values"]):
            if v.startswith("<") and not v.startswith("<'"):
                kinds.append(v.strip("<>?"))
            elif v.endswith("()"):
                calls.append(v[:-2].lower())
            elif re.fullmatch(r"[A-Za-z][A-Za-z -]*", v):
                words.append(v.lower())
        initial = p["initial"]
        if initial == "depends on user agent":
            initial = "serif"
        lines.append(
            f"    Prop(name: {q(p['name'])}, words: {strings(words)}, kinds: {strings(kinds)}, calls: {strings(calls)}, "
            f"initial: {q(initial)}, inherited: {str(p['inherited']).lower()}, positive: {str(bool(NEVER_NEGATIVE.search(p['name']))).lower()}),\n"
        )
    OUT["gen_props"] = "".join(lines) + "]\n"


def colors():
    lines = [HEAD + "/// Each colour name's red, green and blue.\npub const named: {String: (Int, Int, Int)} = {\n"]
    for c in entries("colors", "color"):
        n = re.findall(r"[\d.]+", c["rgb"])
        if len(n) == 3:
            lines.append(f"    {q(c['name'].lower())}: ({', '.join(n)}),\n")
    OUT["gen_colors"] = "".join(lines) + "}\n"


def refused():
    props, values = [], []
    taken = {p["name"] for p in entries("styles-*", "property")}
    for r in entries("refused", "refused"):
        m = re.fullmatch(r"([a-z-]+): ([^{}]*)", r["text"])
        if not m or r["kind"] != "css-unsupported" or "!important" in r["text"]:
            continue
        if m[1] in taken:
            values.append((m[1], m[2].split("(")[0].split(" ")[0].lower(), r["instead"]))
        else:
            props.append((m[1], r["instead"]))
    text = HEAD + "/// Properties Roop refuses, with what to write instead.\npub const refused_props: {String: String} = {\n"
    text += "".join(f"    {q(a)}: {q(b)},\n" for a, b in props)
    text += "}\n\n/// `property value` pairs Roop refuses, with what to write instead.\npub const refused_values: {String: String} = {\n"
    text += "".join(f"    {q(a + ' ' + v)}: {q(b)},\n" for a, v, b in values)
    OUT["gen_refused"] = text + "}\n"


def main():
    for make in (properties, colors, refused):
        make()
    stale = []
    for name, text in OUT.items():
        path = f"src/{name}.kav"
        try:
            with open(path, encoding="utf-8", newline="") as f:
                same = f.read() == text
        except FileNotFoundError:
            same = False
        if not same:
            stale.append(path)
            if "--check" not in sys.argv:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
    if stale and "--check" in sys.argv:
        sys.exit("not what the catalog gives: " + ", ".join(stale))
    print(f"{len(OUT)} files, {len(stale)} changed")


main()
