"""Check the vendored Git tree offline, or sync it from a fetched cursor/plugins checkout."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/astack"
SNAPSHOT = PLUGIN / "upstream/pstack"


def git(directory, *args):
    return subprocess.check_output(["git", *args], cwd=directory).strip()


def snapshot_tree(directory):
    with tempfile.TemporaryDirectory() as repo:
        git(repo, "init", "-q")
        git(repo, "--work-tree", str(directory), "add", "-f", "-A")
        return git(repo, "write-tree").decode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", type=Path, metavar="LOCAL_REPO")
    args = parser.parse_args()
    lock = json.loads((PLUGIN / "source-lock.json").read_text())
    expected = lock["tree"]
    current = snapshot_tree(SNAPSHOT)
    if args.sync:
        source = args.sync
        ref = lock["commit"] + ":" + lock["path"]
        if git(source, "rev-parse", ref).decode() != expected:
            raise SystemExit("Pinned commit and tree disagree")
        if current != expected:
            prefix = SNAPSHOT.relative_to(ROOT).as_posix()
            if git(ROOT, "rev-parse", "HEAD:" + prefix).decode() != current:
                raise SystemExit("Local changes in upstream snapshot")
            patch = subprocess.check_output(
                ["git", "diff", "--no-renames", "--binary", "--no-ext-diff", current, expected], cwd=source
            )
            subprocess.run(
                ["git", "apply", "--whitespace=nowarn", "--directory=" + prefix],
                input=patch, cwd=ROOT, check=True,
            )
            current = snapshot_tree(SNAPSHOT)
    if current != expected:
        raise SystemExit("Expected %s, got %s" % (expected, current))
    print(current)


if __name__ == "__main__":
    main()
