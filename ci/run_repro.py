#!/usr/bin/env python3
"""Runner do CI de reproducao. SO LE o repo (escreve apenas em diretorios temporarios).

uso:
  ci/run_repro.py --base <sha>         ciclos tocados por `git diff <sha> HEAD`
  ci/run_repro.py --cycles 248,246     ciclos explicitos
  ci/run_repro.py --case 234           caso -> ciclo (via VERDICTS.csv)
  ci/run_repro.py --all-compile        compila + confere sha de todos os ciclos (sem reexecutar nada)
Para cada ciclo: (1) compila os .c (executavel se tem main(); biblioteca compartilhada -shared -fPIC -fopenmp se nao tem); (2) confere os sha256 de HASHES*/SHA256SUMS dos arquivos presentes no repo;
(3) se ci/reduced.yaml registra uma receita, reexecuta com as sementes registradas e confere o resultado publicado.
Qualquer divergencia = codigo de saida 1. Mensagens deixam claro o que foi REDUZIDO e o que NAO tem repro registrada."""
import argparse, csv, glob, hashlib, os, re, subprocess, sys, tempfile

import yaml

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or os.getcwd()
os.chdir(ROOT)
CFG = yaml.safe_load(open("ci/reduced.yaml", encoding="utf-8"))
SUMMARY = []
FAILS = []


def say(msg=""):
    print(msg, flush=True)
    SUMMARY.append(msg)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cycles_from_base(base):
    names = subprocess.run(["git", "diff", "--name-only", base, "HEAD"], capture_output=True, text=True).stdout.split()
    cyc, infra = set(), False
    case_cycle = {}
    if os.path.exists("VERDICTS.csv"):
        for r in csv.DictReader(open("VERDICTS.csv", encoding="utf-8")):
            if r["cycle"]:
                case_cycle[r["case_id"]] = int(r["cycle"].split("-")[0])
    for n in names:
        m = re.match(r"(?:tools|data|analysis)/cycle(\d+)/", n)
        if m:
            cyc.add(int(m.group(1)))
            continue
        m = re.match(r"ci/recipes/c(\d+)\.sh$", n)
        if m:
            cyc.add(int(m.group(1)))
            continue
        m = re.match(r"case-file/(\d+)-", n)
        if m and m.group(1) in case_cycle:
            cyc.add(case_cycle[m.group(1)])
            continue
        if n.startswith(("ci/", ".github/", "tools/verdicts", "VERDICTS")):
            infra = True
    return sorted(cyc), infra


def has_main(src):
    """True se o .c define main (deteccao grosseira: a palavra main seguida de '(')."""
    with open(src, encoding="utf-8", errors="replace") as f:
        return bool(re.search(r"\bmain\s*\(", f.read()))


def compile_cycle(n):
    srcs = sorted(glob.glob("tools/cycle%d/*.c" % n))
    out = tempfile.mkdtemp(prefix="cc%d_" % n)
    ok = True
    for s in srcs:
        done = False
        outbase = os.path.join(out, os.path.basename(s)[:-2])
        if has_main(s):
            tpls = CFG["compile"]["commands"]
            kind = ""
        else:
            tpls = CFG["compile"].get("library_commands") or [
                "gcc -O2 -w -shared -fPIC -fopenmp -o {out}.so {src} -lm",
                "gcc -O2 -w -march=native -shared -fPIC -fopenmp -o {out}.so {src} -lm",
            ]
            kind = " (shared)"
        for tpl in tpls:
            cmd = tpl.format(out=outbase, src=s)
            if subprocess.run(cmd, shell=True, capture_output=True).returncode == 0:
                done = True
                break
        say("  compila %-40s %s%s" % (s, "ok" if done else "FALHOU", kind if done else ""))
        ok &= done
    if not srcs:
        say("  compila: nenhum .c em tools/cycle%d" % n)
    return ok


def check_hashes(n):
    selfn = set(CFG["hashes"]["self_names"])
    files = glob.glob("tools/cycle%d/HASHES*.txt" % n) + glob.glob("tools/cycle%d/SHA256SUMS" % n) + glob.glob("data/cycle%d/SHA256SUMS" % n)
    ok, bad, miss, old = 0, [], 0, []
    for hf in sorted(files):
        entries = {}
        for line in open(hf, encoding="utf-8", errors="replace"):
            m = re.match(r"^([0-9a-f]{64})\s+\*?(\S+)", line)
            if m and m.group(2) not in selfn:
                entries.setdefault(m.group(2), []).append(m.group(1))
        d = os.path.dirname(hf)
        for name, shas in entries.items():
            cands = [os.path.join(d, name), "tools/cycle%d/%s" % (n, name), "data/cycle%d/%s" % (n, name),
                     os.path.join("data/support", name), os.path.join("tools", name)]
            p = next((c for c in cands if os.path.isfile(c)), None)
            if not p:
                miss += 1
                continue
            h = sha256(p)
            if h == shas[-1]:
                ok += 1
            elif h in shas:
                old.append("%s (%s bate so com sha anterior da lista)" % (name, hf))
                ok += 1
            else:
                bad.append("%s em %s" % (name, hf))
    say("  sha256: %d ok, %d fora do repo (pulados: binarios/dados regeneraveis), %d divergentes" % (ok, miss, len(bad)))
    for o in old:
        say("  AVISO sha: " + o)
    for b in bad:
        say("  DIVERGE sha: " + b)
    return not bad


def run_recipe(n, spec):
    say("  receita: %s (subset: %s)" % (spec["recipe"], spec.get("subset", "?")))
    if spec.get("subset") == "reduced":
        say("  REDUZIDO: células/sementes registradas = %s | %s" % (spec.get("cells"), spec.get("seeds")))
    say("  esperado: %s" % spec.get("expected", ""))
    try:
        p = subprocess.run(["bash", spec["recipe"]], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                           timeout=60 * CFG["limits"]["recipe_timeout_minutes"])
    except subprocess.TimeoutExpired:
        say("  receita estourou o tempo")
        return False
    tail = "\n".join("    | " + l for l in p.stdout.strip().split("\n")[-12:])
    say(tail)
    say("  receita: %s" % ("OK" if p.returncode == 0 else "FALHOU (codigo %d)" % p.returncode))
    return p.returncode == 0


def do_cycle(n):
    say("## ciclo %d" % n)
    spec = (CFG.get("cycles") or {}).get(n)
    ok = compile_cycle(n)
    ok &= check_hashes(n)
    if spec and spec.get("mode") == "recipe":
        ok &= run_recipe(n, spec)
    else:
        why = (spec or {}).get("reason", "nenhuma receita registrada em ci/reduced.yaml")
        heavy = " [pesado: subconjunto reduzido %s]" % spec.get("reduced") if spec and spec.get("heavy") else ""
        say("  SEM REPRO REGISTRADA: só compilação + sha256 (%s)%s" % (why, heavy))
    if not ok:
        FAILS.append(n)
    say("  => ciclo %d: %s" % (n, "OK" if ok else "FALHOU"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--cycles")
    ap.add_argument("--case")
    ap.add_argument("--all-compile", action="store_true")
    a = ap.parse_args()
    cyc, infra = [], False
    if a.cycles:
        cyc = [int(x) for x in a.cycles.split(",") if x]
    if a.case:
        for r in csv.DictReader(open("VERDICTS.csv", encoding="utf-8")):
            if r["case_id"] == a.case and r["cycle"]:
                cyc.append(int(r["cycle"].split("-")[0]))
                break
        else:
            say("caso %s sem ciclo em VERDICTS.csv" % a.case)
            FAILS.append("caso " + a.case)
    if a.base:
        c, infra = cycles_from_base(a.base)
        cyc += c
    if a.all_compile:
        cyc = sorted(int(re.search(r"cycle(\d+)", d).group(1)) for d in glob.glob("tools/cycle*") if os.path.isdir(d))
    cyc = sorted(set(cyc))
    compile_all_infra = False
    if infra and not cyc:
        # Mudanca so em ci/ ou .github/ antes so testava o ciclo 248 e deixaria
        # passar um .c-biblioteca (sem main) em outro ciclo. Compila+hash de
        # todos primeiro; a receita do 248 continua como teste de fumaca.
        compile_all_infra = True
        cyc = [248]
        say("(so a infra mudou: compilando todos os ciclos + repro do 248 como teste de fumaça)")
    if not cyc:
        say("nenhum ciclo tocado: nada a reproduzir.")
    if compile_all_infra:
        alln = sorted(int(re.search(r"cycle(\d+)", d).group(1)) for d in glob.glob("tools/cycle*") if os.path.isdir(d))
        for n in alln:
            say("## ciclo %d (compile+hash, infra)" % n)
            cok = compile_cycle(n)
            cok &= check_hashes(n)
            if not cok and n not in FAILS:
                FAILS.append(n)
            say("  => ciclo %d: %s" % (n, "OK" if cok else "FALHOU"))
    for n in cyc:
        do_cycle(n)
    # Regra da casa (ciclo 267): SHA256SUMS so lista arquivos commitados e nunca a si mesmo (ci/check_sha256sums.py).
    r = subprocess.run([sys.executable, "ci/check_sha256sums.py", "."], capture_output=True, text=True)
    for l in r.stdout.splitlines():
        say(l)
    if r.returncode != 0:
        FAILS.append("SHA256SUMS")
    say("")
    say("RESULTADO: %s" % ("FALHOU em " + ", ".join(map(str, FAILS)) if FAILS else "OK (%d ciclo(s))" % len(cyc)))
    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a", encoding="utf-8") as f:
            f.write("### Repro (somente leitura)\n```\n" + "\n".join(SUMMARY) + "\n```\n")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
