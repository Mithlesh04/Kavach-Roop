"""Runs the single cases (.kav) of tests/, and the programs of docs/, against this package.

    python scripts/run-cases.py <kavach> [-j N] [-v] [path or text ...]

Each case is a program of its own project that depends on this folder. With no
path, every case runs; a path or a part of one picks some. Cases of the tiers
`platform` and `visual` are left out: they need a real window or pictures.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKAGE = ROOT.as_posix()
SYSTEM = {"Windows": "windows", "Darwin": "macos"}.get(platform.system(), "linux")


def read(path):
    text = path.read_text(encoding="utf-8")
    case = {"path": path, "code": text, "output": None, "stderr": [], "panic": None, "compile_error": False, "errors": [], "tier": "core", "only": "", "test": False}
    for n, line in enumerate(text.split("\n"), 1):
        if m := re.match(r"// expect output:(.*)$", line):
            case["output"] = (case["output"] or []) + [m[1][1:] if m[1].startswith(" ") else m[1]]
        elif m := re.match(r"// expect stderr: (.*)$", line):
            case["stderr"].append(m[1])
        elif m := re.match(r"// expect panic: (.*)$", line):
            case["panic"] = m[1]
        elif line.startswith("// expect test pass"):
            case["test"] = True
        elif line.startswith("// expect compile error"):
            case["compile_error"] = True
        elif m := re.match(r"// Only: (.*)", line):
            case["only"] = m[1]
        elif m := re.match(r"// Tier: (\w+)", line):
            case["tier"] = m[1]
        elif not line.startswith("//") and (m := re.search(r"// (?:error|warning): ([\w/ ,-]+)", line)):
            case["errors"] += [(n, e.strip()) for e in m[1].split(",")]
    return case


def run(kavach, case, timeout):
    with tempfile.TemporaryDirectory(prefix="roop-case-") as tmp:
        os.makedirs(f"{tmp}/src")
        pathlib.Path(tmp, "kavach.toml").write_text(
            f'[package]\nname = "case"\nversion = "0.1.0"\nedition = "2026"\n\n[dependencies]\nroop = {{ path = "{PACKAGE}", can = ["Window", "Input", "Clock", "Clipboard"] }}\nroop_media = {{ path = "{PACKAGE}/media", can = ["Audio", "Window", "Input", "Clock", "Clipboard"] }}\n', encoding="utf-8", newline="\n")
        pathlib.Path(tmp, "src/main.kav").write_text(case["code"], encoding="utf-8", newline="\n")
        assets = case["path"].parent / "assets"
        if assets.is_dir():
            shutil.copytree(assets, f"{tmp}/assets")
        if case["compile_error"] or case["errors"]:
            r = subprocess.run([kavach, "check", "--format", "json"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
            return check_errors(case, r.stdout + r.stderr)
        r = subprocess.run([kavach, "test" if case["test"] else "run"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
        return check_run(case, r)


def check_errors(case, text):
    got = []
    for line in text.split("\n"):
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if isinstance(m, dict) and m.get("severity", m.get("level")) in ("error", "warning") and "main.kav" in str(m.get("file", "")):
            kind = re.search(r"\[((?:css|tw)-[\w-]+)\]", m.get("message", ""))
            got.append((m.get("line"), m.get("code", ""), kind[1] if kind else "", m.get("message", "")))
    for line, want in case["errors"]:
        code, _, kind = want.partition("/")
        if not any(g[0] == line and g[1] == code and (not kind or g[2] == kind) for g in got):
            return f"no {want} on line {line}; got {[g[:3] + (g[3][:90],) for g in got][:4]}"
    wanted = {line for line, _ in case["errors"]}
    extra = [g for g in got if g[0] not in wanted]
    return f"also {extra[0][:2]} {extra[0][3][:140]}" if extra else ""


def check_run(case, r):
    err = r.stderr
    if case["panic"] is not None:
        return "" if case["panic"] in err and r.returncode else f"no panic {case['panic']!r}: {first(err)}"
    if r.returncode:
        return "failed: " + first(err)
    if case["output"] is not None:
        got = r.stdout.replace("\r\n", "\n").rstrip("\n").split("\n")
        want = "\n".join(case["output"]).rstrip("\n").split("\n")
        if [g.rstrip() for g in got] != [w.rstrip() for w in want]:
            i = next((i for i, (a, b) in enumerate(zip(got, want)) if a.rstrip() != b.rstrip()), min(len(got), len(want)))
            return f"line {i + 1}: want {want[i] if i < len(want) else '(end)'!r}, got {got[i] if i < len(got) else '(end)'!r}"
    said = [m for m in re.findall(r"(?m)^.*?\.kav:\d+: (roop: .*)$", err)]
    if said != case["stderr"]:
        return f"stderr {said}, want {case['stderr']}"
    if re.search(r"warning:(?:.*\n)\s*--> src.main\.kav", err):
        return "a warning: " + first(err)
    return ""


def first(err):
    lines = [l for l in err.split("\n") if l.strip()]
    i = next((i for i, l in enumerate(lines) if l.startswith(("error", "panic", "warning"))), 0)
    return " ".join(l.strip() for l in lines[i:i + 3])[:260]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("kavach")
    p.add_argument("-j", type=int, default=2)
    p.add_argument("-v", action="store_true", help="say every failure's reason")
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--out", help="write the failures here")
    p.add_argument("--package", help="test this copy of the package instead")
    p.add_argument("pick", nargs="*")
    a = p.parse_intermixed_args()  # flags may come between the names, on older Pythons too
    global PACKAGE
    PACKAGE = pathlib.Path(a.package).resolve().as_posix() if a.package else PACKAGE
    paths = [f for f in sorted([*(ROOT / "tests").rglob("*.kav"), *(ROOT / "docs").rglob("*.kav")]) if not a.pick or any(k.replace("\\", "/") in f.as_posix() for k in a.pick)]
    cases = [c for c in map(read, paths) if c["tier"] not in ("platform", "visual") and (not c["only"] or SYSTEM in c["only"])]
    groups, bad = {}, []

    def one(case):
        try:
            return run(a.kavach, case, a.timeout)
        except subprocess.TimeoutExpired:
            return "timed out"

    with concurrent.futures.ThreadPoolExecutor(a.j) as pool:
        for case, why in zip(cases, pool.map(one, cases)):
            rel = case["path"].relative_to(ROOT).as_posix().removeprefix("tests/")
            g = groups.setdefault(rel.split("/")[0], [0, 0])
            g[0] += not why
            g[1] += 1
            if why:
                bad.append(f"{rel}: {why}")
    if a.out:
        pathlib.Path(a.out).write_text("\n".join(bad) + "\n", encoding="utf-8")
    if a.v:
        print("\n".join(bad))
    for g, (ok, n) in groups.items():
        print(f"{g:18} {ok:4} / {n}")
    print(f"{'all':18} {sum(g[0] for g in groups.values()):4} / {len(cases)}")
    raise SystemExit(1 if bad else 0)


main()
