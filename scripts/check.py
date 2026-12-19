#!/usr/bin/env python3
"""Checks the English chapters in docs/, GLOSSARY.md and README.md against the rules in AGENTS.md.

Usage: python3 scripts/check.py [TARGET ...]
A TARGET is a two-digit chapter number, "glossary" or "readme". No target checks everything present.
References to Orca's source are resolved in the checkout that scripts/orca-src.sh prints,
or in $ORCA_SRC when that is set.
"""
import json
import os
import re
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SOURCE = os.path.join(ROOT, "source", "zh")
GLOSSARY = os.path.join(ROOT, "GLOSSARY.md")
README = os.path.join(ROOT, "README.md")

CHINESE = re.compile("[\u3400-\u9fff\uf900-\ufaff]")
REF = re.compile(r"`((?:src|docs/site/content|skills)/[^`:\s]+):(\d+)(?:-(\d+))?`")
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
README_LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
README_HTML = re.compile(r"<(?:img|a|picture|source|video)\b", re.I)
README_REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*\S")
FIGURES = os.path.join(ROOT, "figures")
CAPTION = re.compile(r"\*Figure (\d+), translated from the original\.\*")
FIGURE_IMAGE = re.compile(r"!\[[^\]]+\]\(img/figure-(\d+)\.jpg\)")
NO_CLAIMS = "No claims about Orca's behavior in this section."
VERDICTS = ("confirmed", "corrected", "not in code")
CLAIM_HEADER = ["#", "Claim", "Verdict", "Evidence"]
GLOSSARY_HEADER = ["Chinese", "English", "Kind", "Evidence", "Notes"]

_orca = {"dir": None, "error": None, "tried": False}
_line_counts = {}


def rel(path):
    return os.path.relpath(path, ROOT)


def orca_dir():
    """The Orca checkout, located on first use. Returns None and records why on failure."""
    if not _orca["tried"]:
        _orca["tried"] = True
        env = os.environ.get("ORCA_SRC")
        if env:
            _orca["dir"] = env
        else:
            try:
                out = subprocess.run(
                    [os.path.join(ROOT, "scripts", "orca-src.sh")],
                    check=True,
                    stdout=subprocess.PIPE,
                    text=True,
                ).stdout.strip()
                _orca["dir"] = out or None
            except (OSError, subprocess.CalledProcessError) as err:
                _orca["error"] = str(err)
        if _orca["dir"] is not None and not os.path.isdir(_orca["dir"]):
            _orca["dir"] = None
    return _orca["dir"]


def line_count(path):
    if path not in _line_counts:
        with open(path, "rb") as f:
            data = f.read()
        _line_counts[path] = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    return _line_counts[path]


def prose_lines(text):
    """(line number, line) for every line outside fenced code blocks."""
    fenced = False
    for n, line in enumerate(text.split("\n"), 1):
        if re.match(r"`{3,}", line):
            fenced = not fenced
            continue
        if not fenced:
            yield n, line


def cells(row):
    parts = re.split(r"(?<!\\)\|", row.strip())
    return [c.strip() for c in parts[1:-1]]


def is_separator(row):
    cs = cells(row)
    return bool(cs) and all(re.fullmatch(r":?-+:?", c) for c in cs)


def find_table(lines, header):
    """Data rows (as cell lists) of the first table whose header cells equal `header`, or None."""
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|") or cells(line) != header:
            continue
        rows = []
        j = i + 1
        if j < len(lines) and lines[j].lstrip().startswith("|") and is_separator(lines[j]):
            j += 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            rows.append(cells(lines[j]))
            j += 1
        return rows
    return None


def references(lines):
    return [(m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))) for line in lines for m in REF.finditer(line)]


def resolve_references(lines, problems):
    refs = references(lines)
    if not refs:
        return 0
    base = orca_dir()
    if base is None:
        problems.append("cannot locate Orca source")
        return len(refs)
    base_real = os.path.realpath(base)
    for path, start, end in refs:
        full = os.path.realpath(os.path.join(base, path))
        inside = full == base_real or full.startswith(base_real + os.sep)
        if not (inside and os.path.isfile(full) and 1 <= start <= end and line_count(full) >= end):
            problems.append(f"bad reference {path}:{start}" + (f"-{end}" if end != start else ""))
    return len(refs)


def spec_problems(path):
    """Why figures/figure-NN.json cannot rebuild its translated image cleanly, or an empty list."""
    try:
        with open(path, encoding="utf-8") as f:
            spec = json.load(f)
    except (OSError, UnicodeDecodeError, ValueError) as err:
        return [f"not a readable spec ({err})"]
    problems = []
    for key in ("source", "sha256", "width", "height", "lines"):
        if key not in spec:
            problems.append(f'spec has no "{key}"')
    for n, line in enumerate(spec.get("lines", []), 1):
        if not isinstance(line, dict):
            problems.append(f"spec line {n}: not an object")
            continue
        if "fill" in line and not re.fullmatch(r"#[0-9a-fA-F]{6}", str(line["fill"])):
            problems.append(f"spec line {n}: fill must be #rrggbb")
        box = line.get("box")
        if not (isinstance(box, list) and len(box) == 4 and all(isinstance(v, int) for v in box)):
            problems.append(f"spec line {n}: box must be four integers [x, y, w, h]")
        text = line.get("text", "")
        if line.get("keep"):
            if CHINESE.search(line.get("zh", "")):
                problems.append(f"spec line {n}: keep leaves Chinese text in the image")
        elif not text:
            problems.append(f"spec line {n}: no English text and not keep")
        elif CHINESE.search(text):
            problems.append(f"spec line {n}: Chinese text in the English")
    return problems


def check_chapter(name):
    """Returns (problems, claims, refs) for docs/<name>.md."""
    path = os.path.join(DOCS, name + ".md")
    problems = []
    with open(path, encoding="utf-8") as f:
        text = f.read()
    raw = text.split("\n")
    prose = list(prose_lines(text))
    prose_text = [line for _, line in prose]

    if not os.path.isfile(os.path.join(SOURCE, name + ".md")):
        problems.append(f"no source/zh/{name}.md")
    if not raw or not raw[0].startswith("# "):
        problems.append("first line is not an H1")
    for n, line in enumerate(raw, 1):
        if CHINESE.search(line):
            problems.append(f"Chinese text at line {n}")
            break

    headings = [(n, line) for n, line in prose if line.startswith("## ")]
    claims = 0
    corrected = 0
    if len(headings) < 2 or [h for _, h in headings[-2:]] != [
        "## Verified against Orca",
        "## Changes from the source",
    ]:
        problems.append('must end with "## Verified against Orca" then "## Changes from the source"')
    else:
        (v_line, _), (c_line, _) = headings[-2:]
        verified = [line for n, line in prose if v_line < n < c_line]
        changes = [line for n, line in prose if n > c_line]

        if NO_CLAIMS in (line.strip() for line in verified):
            pass
        else:
            rows = find_table(verified, CLAIM_HEADER)
            if not rows:
                problems.append("no claims table")
            else:
                for row in rows:
                    label = row[0] if row else ""
                    if len(row) != 4:
                        problems.append(f"row {label}: expected 4 cells")
                        continue
                    claims += 1
                    verdict = row[2]
                    if verdict not in VERDICTS:
                        problems.append(f'row {label}: bad verdict "{verdict}"')
                        continue
                    if verdict == "corrected":
                        corrected += 1
                    if verdict in ("confirmed", "corrected") and not REF.search(row[3]):
                        problems.append(f"row {label}: no evidence")

        stripped = [line.strip() for line in changes]
        has_none = "None." in stripped
        has_bullet = any(line.startswith("- ") for line in stripped)
        if not (has_none or has_bullet):
            problems.append('"Changes from the source" is empty')
        elif has_none and corrected:
            problems.append("corrected rows but no changes listed")

    refs = resolve_references(prose_text, problems)

    shown = [line for line in prose_text if line.strip()]
    for i, line in enumerate(shown):
        caption = CAPTION.fullmatch(line.strip())
        if caption:
            number = int(caption.group(1))
            image = FIGURE_IMAGE.fullmatch(shown[i - 1].strip()) if i else None
            if not image or int(image.group(1)) != number:
                problems.append(f"figure {number}: the caption is not directly under img/figure-{number:02d}.jpg")

    for line in prose_text:
        for m in LINK.finditer(line):
            target = m.group(1)
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target_path = target.split("#", 1)[0]
            full = os.path.normpath(os.path.join(DOCS, target_path))
            if os.path.exists(full):
                figure = re.fullmatch(r"figure-(\d+)\.jpg", os.path.basename(full))
                if figure and os.path.isfile(full):
                    spec = os.path.join(FIGURES, f"figure-{figure.group(1)}.json")
                    if not os.path.isfile(spec):
                        problems.append(f"figure {target_path}: no figures/figure-{figure.group(1)}.json to rebuild it from")
                    else:
                        for why in spec_problems(spec):
                            problems.append(f"figure {target_path}: {why}")
                continue
            sibling = os.path.dirname(full) == os.path.normpath(DOCS) and full.endswith(".md")
            if sibling and os.path.isfile(os.path.join(SOURCE, os.path.basename(full))):
                continue
            problems.append(f"broken link {target}")

    return problems, claims, refs


def check_glossary():
    """Returns (problems, terms, refs) for GLOSSARY.md."""
    problems = []
    with open(GLOSSARY, encoding="utf-8") as f:
        text = f.read()
    prose_text = [line for _, line in prose_lines(text)]
    rows = find_table(prose_text, GLOSSARY_HEADER)
    terms = 0
    if not rows:
        problems.append("no glossary table")
    else:
        seen = set()
        for row in rows:
            term = row[0] if row else ""
            if len(row) != 5:
                problems.append(f'row "{term}": expected 5 cells')
                continue
            terms += 1
            _, english, kind, evidence, _ = row
            if kind not in ("orca", "author"):
                problems.append(f'row "{term}": bad kind "{kind}"')
            if not english:
                problems.append(f'row "{term}": no English')
            if term in seen:
                problems.append(f'duplicate term "{term}"')
            seen.add(term)
            if kind == "orca" and not REF.search(evidence):
                problems.append(f'row "{term}": no evidence')
    refs = resolve_references(prose_text, problems)
    return problems, terms, refs


def anchor(heading):
    """The id GitHub gives a heading: lower case, punctuation dropped, spaces to hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def exists_exact(path):
    """Whether path, relative to the repo root, exists with this exact case (GitHub's file system is case-sensitive)."""
    parts = os.path.normpath(path).split(os.sep)
    if parts[0] == "..":
        return False
    here = ROOT
    for part in parts:
        if part == ".":
            continue
        try:
            if part not in os.listdir(here):
                return False
        except OSError:
            return False
        here = os.path.join(here, part)
    return True


def readme_links(line):
    """(is_image, alt, target) for every inline image and link on a line, images inside links included."""
    for m in README_LINK.finditer(line):
        is_image = m.group(1) == "!"
        yield is_image, m.group(2), m.group(3)
        if not is_image:
            yield from readme_links(m.group(2))


def check_readme():
    """Returns (problems, images, links) for README.md: every image and link must resolve."""
    with open(README, encoding="utf-8") as f:
        text = f.read()
    lines = [line for _, line in prose_lines(text)]
    anchors = {anchor(m.group(1)) for line in lines if (m := re.match(r"#{1,6}\s+(.*)", line))}
    problems = []
    images = links = 0
    for line in lines:
        if README_HTML.search(line):
            problems.append("HTML image or link tag: use ![alt](path) or [text](path), which this check reads")
        if README_REFERENCE.match(line):
            problems.append("reference-style link definition: use an inline [text](path), which this check reads")
        for is_image, alt, target in readme_links(line):
            if is_image:
                images += 1
                if not alt.strip():
                    problems.append(f"image with no alt text: {target}")
                if target.startswith(("http://", "https://")):
                    problems.append(f"image is not a file in this repo: {target}")
                    continue
            else:
                links += 1
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
            path, _, fragment = target.partition("#")
            path = urllib.parse.unquote(path.partition("?")[0])
            if not path:
                if fragment not in anchors:
                    problems.append(f"broken anchor #{fragment}")
            elif not exists_exact(path):
                problems.append(f"broken {'image' if is_image else 'link'} {target}")
    return list(dict.fromkeys(problems)), images, links


def chapter_name(number):
    if os.path.isdir(SOURCE):
        for entry in sorted(os.listdir(SOURCE)):
            if entry.startswith(number + "-") and entry.endswith(".md"):
                return entry[:-3]
    return None


def main(argv):
    jobs = []  # (label, kind, name)
    failures = []  # (label, [reasons])
    if argv:
        for target in argv:
            if target == "glossary":
                jobs.append(("GLOSSARY.md", "glossary", None))
            elif target == "readme":
                jobs.append(("README.md", "readme", None))
            elif re.fullmatch(r"\d\d", target):
                name = chapter_name(target)
                if name is None:
                    failures.append((target, ["no such chapter"]))
                else:
                    jobs.append((f"docs/{name}.md", "chapter", name))
            else:
                failures.append((target, ['not a two-digit chapter number, "glossary" or "readme"']))
    else:
        if os.path.isdir(DOCS):
            for entry in sorted(os.listdir(DOCS)):
                if entry.endswith(".md"):
                    jobs.append((f"docs/{entry}", "chapter", entry[:-3]))
        if os.path.isfile(GLOSSARY):
            jobs.append(("GLOSSARY.md", "glossary", None))
        if os.path.isfile(README):
            jobs.append(("README.md", "readme", None))

    ok = 0
    for label, kind, name in jobs:
        path = {"glossary": GLOSSARY, "readme": README}.get(kind) or os.path.join(DOCS, name + ".md")
        if not os.path.isfile(path):
            failures.append((label, ["missing"]))
            continue
        if kind == "readme":
            problems, images, links = check_readme()
            summary = f"{images} images, {links} links resolve"
        elif kind == "glossary":
            problems, count, refs = check_glossary()
            summary = f"{count} terms, {refs} refs resolve"
        else:
            problems, count, refs = check_chapter(name)
            summary = f"{count} claims, {refs} refs resolve"
        if problems:
            failures.append((label, problems))
        else:
            ok += 1
            print(f"ok {label}: {summary}")

    for label, reasons in failures:
        for reason in reasons:
            print(f"FAIL {label}: {reason}")
    total = ok + len(failures)
    if failures:
        print(f"check: {len(failures)} of {total} files failed")
        return 1
    print(f"check: {ok} files ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
