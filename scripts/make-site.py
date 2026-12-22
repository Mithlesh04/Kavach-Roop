"""Fills the site's pages from programs the test runner checks.

    python scripts/make-site.py [--check]

- docs/learn/*.md: the text between `<!-- program: NAME.kav -->` and
  `<!-- end program -->` becomes that program, without its case header, and
  what it prints.
- docs/examples/: one page for each recipe in tests/recipes/, and an index.

With --check, nothing is written: it fails if a page isn't current.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REPO = "https://github.com/Mithlesh04/Kavach-Roop/blob/main/"
LONGEST = 440                    # lines of a page, under the 500 of every file


def program(path):
    """The code of a case without its header, and the lines it prints."""
    lines = path.read_text(encoding="utf-8").split("\n")
    outs = [m[1].removeprefix(" ") for l in lines if (m := re.match(r"// expect output:(.*)$", l))]
    i = 0
    while i < len(lines) and lines[i].startswith("//"):
        i += 1
    return "\n".join(lines[i:]).strip("\n"), outs


def shown(path):
    code, outs = program(path)
    out = f"```kavach\n{code}\n```\n"
    if outs:
        out += "\nIt prints:\n\n```text\n" + "\n".join(outs) + "\n```\n"
    return out


def learn_page(text, folder):
    def fill(m):
        return f"<!-- program: {m[1]} -->\n{shown(folder / m[1])}<!-- end program -->"
    return re.sub(r"<!-- program: (\S+) -->\n.*?<!-- end program -->", fill, text, flags=re.S)


def relink(text, folder):
    """Links of a recipe's README, made to work from docs/examples/."""
    def fix(m):
        target, anchor = m[2], m[3] or ""
        if re.match(r"\w+:", target):
            return m[0]
        full = (folder / target).resolve()
        if full.is_relative_to(DOCS):
            rel = pathlib.Path("..") / full.relative_to(DOCS)
            return f"[{m[1]}]({rel.as_posix()}{anchor})"
        return f"[{m[1]}]({REPO}{full.relative_to(ROOT).as_posix()}{anchor})"
    return re.sub(r"\[([^\]]+)\]\(([^)#\s]+)(#[^)\s]*)?\)", fix, text)


def example_pages():
    pages, rows = {}, []
    for folder in sorted(p for p in (ROOT / "tests/recipes").iterdir() if p.is_dir()):
        readme = (folder / "README.md").read_text(encoding="utf-8")
        title = folder.name.replace("-", " ").capitalize()
        intro = relink(readme.split("\n\n")[1].strip(), folder)
        parts = [[]]
        for case in sorted(folder.glob("*.kav")):
            about = re.search(r"^// About: (.*)$", case.read_text(encoding="utf-8"), re.M)[1]
            section = f"## {about}\n\n{shown(case)}"
            if parts[-1] and sum(x.count("\n") + 1 for x in parts[-1]) + section.count("\n") > LONGEST:
                parts.append([])
            parts[-1].append(section)
        for i, part in enumerate(parts):
            name = folder.name if i == 0 else f"{folder.name}-{i + 1}"
            more = "" if i + 1 == len(parts) else f"\nMore: [{title}, part {i + 2}]({folder.name}-{i + 2}.md).\n"
            head = f"# {title}" + ("" if len(parts) == 1 else f", part {i + 1}")
            pages[f"{name}.md"] = f"{head}\n\n{intro}\n\n" + "\n".join(part).rstrip("\n") + "\n" + more
        rows.append(f"| [{title}]({folder.name}.md) | {intro.split('. ')[0].rstrip('.')}. |")
    index = ["# Examples", "", "Small apps written as a developer would write them. Each program here is a test case, run against Roop on every change, and prints what it shows.", "",
             "| Example | What it shows |", "|---|---|"] + rows
    pages["README.md"] = "\n".join(index) + "\n"
    return pages


def main():
    check = "--check" in sys.argv
    wanted = {}
    for page in sorted((DOCS / "learn").glob("*.md")):
        wanted[page] = learn_page(page.read_text(encoding="utf-8"), page.parent)
    for name, text in example_pages().items():
        wanted[DOCS / "examples" / name] = text
    stale = [p for p, t in wanted.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if check:
        for p in stale:
            print(f"not current: {p.relative_to(ROOT).as_posix()}")
        raise SystemExit(1 if stale else 0)
    for p in stale:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(wanted[p], encoding="utf-8", newline="\n")
    print(f"{len(wanted)} pages, {len(stale)} changed")


main()
