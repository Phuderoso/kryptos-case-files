#!/usr/bin/env python3
"""House rule (cycle 267, CORRECTIONS rows 30-31): a SHA256SUMS lists only files committed in the repo and never itself.

Checks every data/cycleN/SHA256SUMS and tools/cycleN/SHA256SUMS: (1) no line names the list itself; (2) every listed path,
relative to the list's directory, is a file tracked by git. Hash-only records of out-of-repo outputs go to SHA256SUMS.raw
(not checked here). Lists published before the rule with known, documented path defects were LEGACY (reported, not fatal);
see IDEAS I-538. Since cycle 267b (CORRECTIONS rows 32-36) LEGACY is empty: all lists are enforced. Exit 1 on any violation outside LEGACY.
Usage: python3 ci/check_sha256sums.py [repo_root]"""
import glob, os, re, subprocess, sys

# Empty since cycle 267b (CORRECTIONS rows 32-36): the five pre-rule lists (cycles 216, 217, 226, 255, 256)
# were fixed, so every list is now enforced.
LEGACY = set()
LINE = re.compile(r"^([0-9a-f]{64}) [ *](.+)$")


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    os.chdir(root)
    tracked = set(subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines())
    lists = sorted(glob.glob("data/cycle*/SHA256SUMS") + glob.glob("tools/cycle*/SHA256SUMS"))
    bad, legacy = [], []
    for lf in lists:
        d = os.path.dirname(lf)
        probs = []
        for k, raw in enumerate(open(lf, encoding="utf-8", errors="replace"), 1):
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            m = LINE.match(line)
            if not m:
                probs.append("%s:%d: not a sha256sum line" % (lf, k))
                continue
            p = os.path.normpath(os.path.join(d, m.group(2)))
            if os.path.basename(p) == "SHA256SUMS" and os.path.dirname(p) == d:
                probs.append("%s:%d: lists itself" % (lf, k))
            elif p not in tracked:
                probs.append("%s:%d: %s is not a committed file" % (lf, k, m.group(2)))
        (legacy if lf in LEGACY else bad).extend(probs)
    print("check_sha256sums: %d lists, %d violations, %d legacy lines (I-538)" % (len(lists), len(bad), len(legacy)))
    for b in bad:
        print("  FAIL " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
