#!/usr/bin/env python3
"""Compare two text files allowing floating-point drift (I-441).

Non-numeric text must be identical. Numbers (including scientific notation)
are compared with abs(a-b) <= atol + rtol * max(|a|, |b|), default
rtol=1e-12 and atol=1e-12. atol is required so a printed refit residual of
0 vs 1.15e-14 (OpenBLAS DYNAMIC_ARCH on a different CPU kernel) is
PLATFORM-DRIFT, while a planted 1e-10 change still FAILs.

Exit 0: byte-identical, or only PLATFORM-DRIFT.
Exit 1: a content difference (text, structure, or a number outside tolerance).

usage:
  ci/cmp_float.py A B
  ci/cmp_float.py --selftest
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NUM = re.compile(r"[+-]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?")
RTOL = 1e-12
ATOL = 1e-12


def close(a: float, b: float, rtol: float = RTOL, atol: float = ATOL) -> bool:
    return abs(a - b) <= atol + rtol * max(abs(a), abs(b))


def first_byte_diff(a: bytes, b: bytes) -> tuple[int, int]:
    """1-based byte index and 1-based line of the first differing byte."""
    n = min(len(a), len(b))
    i = 0
    while i < n and a[i] == b[i]:
        i += 1
    # if one is a prefix of the other, the first diff is at n (the extra byte)
    line = a[:i].count(b"\n") + 1
    return i + 1, line


def compare(pa: Path, pb: Path, rtol: float = RTOL, atol: float = ATOL) -> int:
    ba, bb = pa.read_bytes(), pb.read_bytes()
    if ba == bb:
        print("%s: OK (byte-identical)" % pa.name)
        return 0
    sa, sb = ba.decode("utf-8"), bb.decode("utf-8")
    nums_a = [float(m.group(0)) for m in NUM.finditer(sa)]
    nums_b = [float(m.group(0)) for m in NUM.finditer(sb)]
    sk_a, sk_b = NUM.sub("\0", sa), NUM.sub("\0", sb)
    byte, line = first_byte_diff(ba, bb)
    loc = "byte %d, line %d" % (byte, line)
    if sk_a != sk_b or len(nums_a) != len(nums_b):
        print("%s %s differ: %s (non-numeric text or number count)" % (pa, pb, loc), file=sys.stderr)
        return 1
    bad = []
    drifted = []
    for i, (x, y) in enumerate(zip(nums_a, nums_b)):
        if x == y:
            continue
        ad, rd = abs(x - y), abs(x - y) / max(abs(x), abs(y), 1e-300)
        if not close(x, y, rtol=rtol, atol=atol):
            bad.append((i, x, y, ad, rd))
        else:
            drifted.append((i, x, y, ad, rd))
    if bad:
        i, x, y, ad, rd = bad[0]
        print(
            "%s %s differ: %s (number[%d] %s vs %s, abs=%.3g rel=%.3g; %d outside rtol=%g atol=%g)"
            % (pa, pb, loc, i, x, y, ad, rd, len(bad), rtol, atol),
            file=sys.stderr,
        )
        return 1
    i, x, y, ad, rd = drifted[0]
    print(
        "PLATFORM-DRIFT: %s vs %s at %s (e.g. %s vs %s, abs=%.3g rel=%.3g; %d number(s) within rtol=%g atol=%g)"
        % (pa, pb, loc, x, y, ad, rd, len(drifted), rtol, atol)
    )
    return 0


def selftest() -> int:
    import tempfile

    d = Path(tempfile.mkdtemp(prefix="cmpfloat_"))
    fails = 0

    def pair(name, left, right):
        a, b = d / (name + "_a.txt"), d / (name + "_b.txt")
        a.write_text(left); b.write_text(right)
        return a, b

    def expect(name, left, right, code):
        nonlocal fails
        a, b = pair(name, left, right)
        rc = compare(a, b)
        ok = rc == code
        print("  %s: got %d expected %d %s" % (name, rc, code, "OK" if ok else "FAIL"))
        fails += not ok

    expect("identical", "# refit = 0\n", "# refit = 0\n", 0)
    # exact CI failure (c251): residual 0 vs OpenBLAS Haswell 1.15e-14
    expect(
        "c251-byte39",
        "# refit check max|beta - published| = 0\n",
        "# refit check max|beta - published| = 1.15e-14\n",
        0,
    )
    # exact CI failure (c250): last digits of b1
    expect(
        "c250-byte758",
        "bootstrap 95%: b1 (0.03462246715874396, 0.11996512254844162)\n",
        "bootstrap 95%: b1 (0.03462246715874357, 0.1199651225484417)\n",
        0,
    )
    # I-441 controls
    expect("plant-1e-15", "v 0.03462246715874396\n", "v 0.03462246715874496\n", 0)  # +1e-15
    expect("plant-1e-10", "v 0.03462246715874396\n", "v 0.03462246725874396\n", 1)  # +1e-10
    expect("text-change", "hello 1.0\n", "hallo 1.0\n", 1)
    expect("count-change", "1 2 3\n", "1 2\n", 1)
    expect("near-zero-1e-10", "r = 0\n", "r = 1e-10\n", 1)
    expect("near-zero-1e-15", "r = 0\n", "r = 1e-15\n", 0)
    print("selftest: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


def main() -> int:
    args = sys.argv[1:]
    if args == ["--selftest"]:
        return selftest()
    if len(args) != 2 or any(a.startswith("-") for a in args):
        print("usage: ci/cmp_float.py A B | ci/cmp_float.py --selftest", file=sys.stderr)
        return 2
    return compare(Path(args[0]), Path(args[1]))


if __name__ == "__main__":
    sys.exit(main())
