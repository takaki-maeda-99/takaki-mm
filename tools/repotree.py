"""Read files from the working tree, the index, or a commit of this repository."""
import os
import re
import subprocess
import sys

ID_LINE = re.compile(r"^(\s*)- [A-Z]{2,4}-[0-9a-z]+: ")
RULE_DEF = re.compile(r"^\s*- ([A-Z]{2,4}-[0-9a-z]+): ")
FM_ID = re.compile(r"^id: ([A-Z]{2,4}-[0-9a-z]+)\s*$")


def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r


ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()


class Tree:
    """Files of the working tree, the index, or a commit."""

    def __init__(self, mode):
        self.mode = mode  # "worktree" | "index" | <rev>
        if mode == "worktree":
            out = git("ls-files", "--cached", "--others", "--exclude-standard").stdout
            self.paths = [p for p in out.splitlines() if os.path.isfile(os.path.join(ROOT, p))]
        elif mode == "index":
            self.paths = git("ls-files", "--cached").stdout.splitlines()
        else:
            r = git("ls-tree", "-r", "--name-only", mode, check=False)
            self.paths = r.stdout.splitlines() if r.returncode == 0 else []

    def read(self, path):
        if self.mode == "worktree":
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                return f.read()
        spec = f":{path}" if self.mode == "index" else f"{self.mode}:{path}"
        return git("show", spec).stdout


def rule_lines(text):
    """Yield (line number, text) of ID lines and the indented lines under them."""
    indent = None
    for n, line in enumerate(text.splitlines(), 1):
        m = ID_LINE.match(line)
        if m:
            indent = len(m.group(1))
            yield n, line
        elif indent is not None and line.strip() and len(line) - len(line.lstrip()) > indent:
            yield n, line
        else:
            indent = None


def frontmatter_id(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None
    for i, line in enumerate(lines[1:], start=2):
        if line == "---":
            return None
        m = FM_ID.match(line)
        if m:
            return m.group(1), i
    return None


def definitions(tree):
    """{id: [(path, line)]} for every ID defined in markdown files."""
    defs = {}
    for path in tree.paths:
        if not path.endswith(".md"):
            continue
        text = tree.read(path)
        found = [(m.group(1), n) for n, line in enumerate(text.splitlines(), 1)
                 if (m := RULE_DEF.match(line))]
        fm = frontmatter_id(text)
        if fm:
            found.append(fm)
        for id_, n in found:
            defs.setdefault(id_, []).append((path, n))
    return defs
