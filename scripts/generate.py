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


HANDLERS = [("before", "fn(Event)"), ("click", "fn() | fn(Click)"), ("double_click", "fn() | fn(Click)"), ("context_menu", "fn(Point)"), ("outside", "fn()"), ("pointer", "fn(Pointer)"), ("wheel", "fn(Wheel)"),
            ("key", "fn(KeyPress)"), ("focus", "fn(Bool)"), ("drop", "fn([Dropped])")]
OWN_HANDLERS = {"input": [("input", "fn(String)"), ("change", "fn(Change)")], "textarea": [("input", "fn(String)"), ("change", "fn(Change)")],
                "select": [("change", "fn(Change)")], "form": [("submit", "fn()")], "details": [("toggle", "fn(Bool)")], "dialog": [("close", "fn()")]}
COMMON = [("title", "String", '""'), ("hidden", "Bool", "false"), ("tab_index", "Int?", "none"), ("label", "String", '""'), ("role", "Role?", "none"),
          ("expanded", "Bool?", "none"), ("selected", "Bool?", "none"), ("dir", "Dir?", "none"), ("hidden_from_readers", "Bool", "false")]
BY_HAND = {"text", "fragment", "nothing", "img", "video", "canvas"}


def item(name, kind, default):
    """The list item that keeps attribute `name` when it isn't its default."""
    made = {"String": f"Val.Text(s: {name})", "Bool": f"Val.Flag(on: {name})", "Int": f"Val.Whole(n: {name})", "Float": f"Val.Real(n: {name})"}
    base = kind.rstrip("?")
    if kind.endswith("?"):
        value = made.get(base, f"Val.Word(name: {name}.name())").replace(name, "v", 1) if base in made else "Val.Word(name: v.name())"
        return f'if let v = {name} {{ Attr(name: "{name}", value: {value}) }}'
    if base in ("ButtonKind", "InputKind"):
        return f'if {name} != {default} {{ Attr(name: "{name}", value: Val.Word(name: {name}.name())) }}'
    if default is None:
        return f'Attr(name: "{name}", value: {made[base]})'
    test = {"true": name, "false": name}.get(default, f"{name} != {default}")
    return f'if {test} {{ Attr(name: "{name}", value: {made[base]}) }}'


def elements():
    roles = [r["variant"] for r in entries("roles", "role") if r["variant"]]
    names = "".join(f"    {q(r['variant'])}: {q(r['name'])},\n" for r in entries("roles", "role") if r["variant"])
    OUT["gen_roles"] = (HEAD + "/// What a screen reader calls an element (API 8.1).\npub(out) type Role = " + " | ".join(roles)
                        + "\n\n/// Each role's WAI-ARIA name.\npub const role_names: {String: String} = {\n" + names + "}\n")
    facts = [HEAD + "/// What the catalog says of an element: its default style and its role.\npub type Fact {\n    pub kind: String\n    pub style: String\n    pub role: String\n}\n\npub const facts: {String: Fact} = {\n"]
    used = {}
    for e in entries("elements-*", "element"):
        if e["kind"] not in ("desktop", "no-box"):
            facts.append(f"    {q(e['name'])}: Fact(kind: {q(e['kind'])}, style: {q(e['ua_style'])}, role: {q(e['role'])}),\n")
        if e["kind"] == "desktop" or e["name"] in BY_HAND:
            continue
        own = []
        for a in e["attrs"]:
            m = re.fullmatch(r"(\w+):([^=]+?)(?:=(.*))?", a)
            kind, default = m[2].replace("roop.", ""), m[3]
            if default and default.startswith("<"):
                default = '""'
            if kind in ("ButtonKind", "InputKind"):
                default = f"{kind}.{default}"
            own.append((m[1], kind, default))
        taken = {n for n, _, _ in own}
        common = [c for c in COMMON if c[0] not in taken]
        handlers = HANDLERS + OWN_HANDLERS.get(e["name"], [])
        params = ['id: String = ""', 'class: String = ""', "style: Style = Style()"]
        params += [f"{n}: {k}" + (f" = {d}" if d is not None else "") for n, k, d in own]
        params += [f"{n}: {k} = {d}" for n, k, d in common]
        params += [f"on_{n}: ({t})? = none" for n, t in handlers]
        kids = e["children"] != "none"
        if kids:
            params.append("children: [Node] = []")
        items = [item(*a) for a in common + own]
        on = ", ".join(f"{n}: on_{n}" for n, _ in handlers)
        body = (f"/// `<{e['name']}>` (API 1.3).\npub(out) fn {'main_area' if e['name'] == 'main' else e['name']}({', '.join(params)}) -> Node {{\n"
                f"    const attrs = [{', '.join(items)}]\n"
                f"    make({q(e['name'])}, id, class, style, attrs, Handlers({on}), {'children' if kids else '[]'})\n}}\n\n")
        used.setdefault(e["kind"], []).append((e["name"], body))
    plain = next(e["ua_style"] for e in entries("elements-control", "element") if e["name"] == "input")
    for t in entries("elements-control", "input_type"):
        style = t["ua_style"].replace("as input", plain)
        facts.append(f"    {q('input:' + t['kind'])}: Fact(kind: \"control\", style: {q(style)}, role: {q(t['role'])}),\n")
    OUT["gen_facts"] = "".join(facts) + "}\n"
    for kind, made in used.items():
        text = "".join(b for _, b in made)
        wanted = ["Attr", "Change", "ButtonKind", "Dir", "Dropped", "Click", "Event", "Handlers", "InputKind", "KeyPress", "Node", "Point", "Pointer", "Val", "Wheel", "make"]
        OUT[f"gen_{kind}"] = (HEAD + "use css_tags.{Style}\nuse gen_roles.{Role}\nuse model.{"
                             + ", ".join(w for w in wanted if re.search(rf"\b{w}\b", text)) + "}\n\n" + text.rstrip("\n") + "\n")
    print("elements:", {k: [n for n, _ in v] for k, v in used.items()})


def camel(word):
    return "".join(w.capitalize() for w in word.split("-"))


def styles():
    """`roop.style(...)`: one typed argument per property, and the keywords' unions."""
    unions, params, items = [], [], []
    words_of = {p["name"]: list(map(str, p["values"])) for p in entries("styles-*", "property")}
    names = []
    for p in entries("styles-*", "property"):
        forms = [s["style_value"] for s in p["samples"] if s["style_value"]]
        if not forms:
            continue
        arg = p["name"].replace("-", "_")
        if p["name"] == "line-height":
            kind, value = "Length | Float", "line_height_value(v)"
        elif any(re.match(r"roop\.(hex|rgba?|colors)", f) for f in forms):
            kind, value = "Color", "v.value()"
        elif any(re.match(r"roop\.m?s\(", f) for f in forms):
            kind, value = "Time", "v.value()"
        elif any(re.match(r"roop\.[A-Z]", f) for f in forms):
            kind = camel(p["name"])
            values = [v for q_ in map(str, p["values"]) for v in (words_of[q_.strip("<>'")] if q_.startswith("<'") else [q_])]
            words = [w for w in dict.fromkeys(values) if re.fullmatch(r"[a-z][a-z-]*", w) and w not in ("safe", "unsafe")]
            unions.append(f"pub(out) type {kind} = " + " | ".join(f"{camel(w)} = {q(w)}" for w in words) + "\n")
            names.append(kind)
            value = "Value.Word(name: v.value())"
        elif any(re.match(r"roop\.", f) for f in forms):
            kind, value = "Length", "v.value()"
        elif all("." in f for f in forms):
            kind, value = "Float", "Value.Num(n: v)"
        else:
            kind, value = "Int", "Value.Num(n: Float(v))"
        params.append(f"{arg}: ({kind})? = none" if "|" in kind else f"{arg}: {kind}? = none")
        items.append(f"        if let v = {arg} {{ ({q(p['name'])}, {value}) }},\n")
    OUT["gen_style"] = (HEAD + "use css_tags.{Style}\nuse css_value.{Value}\nuse style_values.{Color, Length, Time, line_height_value, made_style}\n\n"
                        + "".join(unions) + "\n/// A style from values known only while running (API 2.2).\npub(out) fn style(" + ", ".join(params)
                        + ") -> Style {\n    const given = [\n" + "".join(items) + "    ]\n    made_style(given)\n}\n")
    OUT["colors"] = (HEAD + "use style_values.{Color}\n\n" + "".join(
        f"pub(out) const {c['name'].lower()} = Color(r: {n[0]}, g: {n[1]}, b: {n[2]}, a: {float(n[3]) if len(n) > 3 else 1.0})\n"
        for c in entries("colors", "color") if len(n := re.findall(r"[\d.]+", c["rgb"])) >= 3))
    return names


def utilities():
    lines = [HEAD + "/// Each utility class and its declarations.\npub const utilities: {String: String} = {\n"]
    for u in entries("utilities-*", "utility"):
        lines.append(f"    {q(u['name'])}: {q(u['css'])},\n")
    variants = [v["name"] for v in entries("utilities-*", "variant")]
    half = len(lines) // 2
    OUT["gen_tw_a"] = "".join(lines[:half]) + "}\n"
    OUT["gen_tw_b"] = (HEAD + "/// The rest of the utility classes.\npub const utilities: {String: String} = {\n" + "".join(lines[half:])
                       + "}\n\npub const variants = " + strings(variants) + "\n")


def main():
    for make in (properties, colors, refused, elements, styles, utilities):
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
