"""SAT start model (tri245.solve, case 231 encoding) for each job line: LABEL CT P O -> appends B cube order or UNSAT."""
import sys
from tri245 import eqs, solve
for line in sys.stdin:
    lab, ct, p, o = line.split()[:4]; ok, cub = solve(eqs(ct, int(p), int(o)), model=True)
    print(lab, ct, p, o, "".join(cub['B']) if ok else "UNSAT", flush=True)
