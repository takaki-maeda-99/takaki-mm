"""Read files from the working tree, the index, or a commit of this repository."""
import os
import subprocess
import sys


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
