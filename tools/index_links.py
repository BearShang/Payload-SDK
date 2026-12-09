"""Check the project's relative Markdown navigation, without contacting devices or websites."""

import argparse
import os
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[(?:[^\[\]\\]|\\.)*\]\(\s*(?:<([^>]+)>|((?:[^\s()]|\([^()]*\))+))(?:\s+\"[^\"]*\")?\s*\)")


def pages(root):
    result = {root / "index.md"}
    for section in ("history", "reference"):
        result.update((root / section).rglob("*.md"))
    for section in ("firmware", "hardware"):
        for entry in (root / section).glob("*/index.md"):
            for folder, dirs, names in os.walk(entry.parent):
                dirs[:] = [name for name in dirs if not name.startswith(".") and
                           name.lower() not in {"build", "objects", "listings", "tmp", "third_party"}]
                result.update(Path(folder) / name for name in names
                              if name.endswith(".md") and name not in {"AGENTS.md", "README.md"})
    return result


def read_page(path):
    anchors, links = set(), []
    counts = Counter()
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1]
            elif marker[1].startswith(fence):
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading:
            slug = re.sub(r"[^\w -]", "", heading[1].lower()).replace(" ", "-")
            suffix = counts[slug]
            anchors.add(slug if not suffix else f"{slug}-{suffix}")
            counts[slug] += 1
        line = re.sub(r"(`+).*?\1", "", line)
        anchors.update(re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", line, re.I))
        links.extend((number, m[1] or m[2]) for m in LINK.finditer(line))
    return anchors, links


def inspect_index(root):
    root = root.resolve()
    managed = pages(root)
    entry = root / "index.md"
    if not entry.is_file():
        return ["Missing root index.md"]
    errors, visited, pending, parsed = [], set(), [entry], {}
    while pending:
        page = pending.pop()
        if page in visited:
            continue
        visited.add(page)
        if page not in parsed:
            parsed[page] = read_page(page)
        for number, target in parsed[page][1]:
            url = urlsplit(target)
            if url.scheme in {"http", "https", "mailto"}:
                continue
            path = unquote(url.path)
            dest = (page.parent / path).resolve() if path else page
            message = f"{page.relative_to(root).as_posix()}:{number}: {target}"
            if url.scheme or url.netloc or path.startswith(("/", "\\")) or not dest.is_relative_to(root):
                errors.append("Outside root: " + message)
            elif not dest.exists():
                errors.append("Missing target: " + message)
            elif dest.is_file() and dest.suffix.lower() == ".md":
                if url.fragment:
                    if dest not in parsed:
                        parsed[dest] = read_page(dest)
                    if unquote(url.fragment) not in parsed[dest][0]:
                        errors.append("Missing heading: " + message)
                if dest in managed:
                    pending.append(dest)
    errors.extend("Unreachable: " + p.relative_to(root).as_posix() for p in sorted(managed - visited))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    problems = inspect_index(parser.parse_args().root)
    for problem in problems:
        print(problem)
    print(f"Index check: {len(problems)} error(s)")
    raise SystemExit(bool(problems))
