#!/usr/bin/env python3
"""Valida VERDICTS.csv (schema v1): colunas, vocabulario de rotulos, ids de caso, formatos.
Uso: python3 tools/verdicts_check.py [VERDICTS.csv] [--git] [--repo auto|kryptos-case-files|voynich-case-files]
     (--git: confere que os commits existem; --repo: perfil do repositorio, padrao auto)
As checagens do schema v1 sao as mesmas para os dois repositorios irmaos (kryptos-case-files e voynich-case-files).
O que e proprio de cada repositorio fica no perfil PROFILES: nome esperado na coluna repo, onde estao os arquivos de
caso, como o nome do arquivo vira case_id, se numeros repetidos ganham sufixo de letra e se todo caso precisa de linha.
Deteccao automatica (--repo auto): remote origin do git, depois os nomes em case-file/, depois a coluna repo do CSV;
se nada decidir, vale o perfil kryptos-case-files (comportamento anterior).
Sai com codigo 1 se achar qualquer problema."""
import csv, glob, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verdicts_build import COLUMNS, VOCAB  # noqa: E402

PROFILES = {
    # kryptos-case-files: case-file/NN-titulo.md; numero repetido (100) vira 100a, 100b, ...; todo caso precisa de linha.
    "kryptos-case-files": dict(
        repo="kryptos-case-files",
        case_globs=["case-file/*.md"],
        file_re=r"(\d+)",
        prefixed=False,
        letter_suffix=True,
        where="case-file/",
        require_coverage=True,
        corr_id=r"[0-9]+[a-g]?",
    ),
    # voynich-case-files: case-file/CNNN-titulo.md e expeditions/<expedicao>/case-file/{K,LA,PE,RR}NNN-titulo.md;
    # o case_id e o prefixo de letras + o numero como esta no nome (C001, K100). Arquivos auxiliares com o mesmo id
    # (as duas revisoes cegas da Kryptos salvas ao lado de C124) nao criam ids novos.
    "voynich-case-files": dict(
        repo="voynich-case-files",
        case_globs=["case-file/*.md", "expeditions/*/case-file/*.md"],
        file_re=r"([A-Z]+\d+)-",
        prefixed=True,
        letter_suffix=False,
        where="case-file/ ou expeditions/*/case-file/",
        require_coverage=False,
        corr_id=r"[A-Z]+[0-9]+",
    ),
}

ALIASES = {"kryptos": "kryptos-case-files", "voynich": "voynich-case-files"}


def parse_args(argv):
    path, use_git, repo = None, False, "auto"
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--git":
            use_git = True
        elif a == "--repo":
            i += 1
            if i >= len(argv):
                sys.exit("--repo precisa de um valor: auto|kryptos-case-files|voynich-case-files")
            repo = argv[i]
        elif a.startswith("--repo="):
            repo = a.split("=", 1)[1]
        elif a in ("-h", "--help"):
            print(__doc__.strip())
            sys.exit(0)
        elif a.startswith("--"):
            pass  # opcao desconhecida: ignorada, como antes
        elif path is None:
            path = a
        i += 1
    repo = ALIASES.get(repo, repo)
    if repo != "auto" and repo not in PROFILES:
        sys.exit("--repo desconhecido: %r (use auto|kryptos-case-files|voynich-case-files)" % repo)
    return path or "VERDICTS.csv", use_git, repo


def detect_repo(path):
    url = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
    names = [n for n in PROFILES if re.search(re.escape(n) + r"(\.git)?/?$", url)]
    if len(names) == 1:
        return names[0]
    files = [os.path.basename(f) for f in glob.glob("case-file/*.md")]
    pref = sum(1 for f in files if re.match(r"[A-Z]+\d+-", f))
    num = sum(1 for f in files if re.match(r"\d", f))
    if pref and not num:
        return "voynich-case-files"
    if num and not pref:
        return "kryptos-case-files"
    try:
        with open(path, encoding="utf-8", newline="") as fh:
            vals = {r.get("repo", "") for r in csv.DictReader(fh)}
        vals &= set(PROFILES)
        if len(vals) == 1:
            return vals.pop()
    except OSError:
        pass
    return "kryptos-case-files"


def case_sort_key(x):
    m = re.match(r"([A-Z]*)0*(\d+)(.*)", x)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (x, 0, "")


def load_cases(p):
    """ids de caso existentes segundo o perfil."""
    files = sorted({f for g in p["case_globs"] for f in glob.glob(g)})
    if not p["prefixed"]:
        by_num = {}
        for f in files:
            m = re.match(p["file_re"], os.path.basename(f))
            if not m:  # nome fora do padrao do perfil (ex.: perfil kryptos num repo com C0xx): ignora, sem quebrar
                continue
            by_num.setdefault(int(m.group(1)), []).append(f)
        cases = set()
        for n, fs in by_num.items():
            if len(fs) == 1 or not p["letter_suffix"]:
                cases.add(str(n))
            else:
                cases.update(str(n) + "abcdefg"[i] for i in range(len(fs)))
        return cases
    return {re.match(p["file_re"], os.path.basename(f)).group(1) for f in files
            if re.match(p["file_re"], os.path.basename(f))}


path, use_git, repo_arg = parse_args(sys.argv[1:])
PROFILE_NAME = detect_repo(path) if repo_arg == "auto" else repo_arg
P = PROFILES[PROFILE_NAME]
errs = []
notes = []


def err(i, msg):
    errs.append("linha %d: %s" % (i, msg))


CASES = load_cases(P)
CORR_RE = re.compile(r"([a-z0-9-]+):(%s):(.*)" % P["corr_id"])

with open(path, encoding="utf-8", newline="") as fh:
    rd = csv.reader(fh)
    header = next(rd)
    if header != COLUMNS:
        errs.append("cabecalho diferente do schema v1.\n  esperado: %s\n  obtido:   %s" % (",".join(COLUMNS), ",".join(header)))
        print("\n".join(errs))
        sys.exit(1)
    seen = set()
    n = 0
    covered = set()
    for i, row in enumerate(rd, start=2):
        n += 1
        if len(row) != len(COLUMNS):
            err(i, "numero de campos %d != %d" % (len(row), len(COLUMNS)))
            continue
        r = dict(zip(COLUMNS, row))
        key = tuple(row)
        if key in seen:
            err(i, "linha duplicada")
        seen.add(key)
        if r["repo"] != P["repo"]:
            err(i, "repo inesperado: %r" % r["repo"])
        if r["case_id"] not in CASES:
            err(i, "case_id %r nao tem arquivo em %s" % (r["case_id"], P["where"]))
        covered.add(r["case_id"])
        if r["label"] and r["label"] not in VOCAB:
            err(i, "rotulo fora do vocabulario: %r" % r["label"])
        if r["cycle"] and not re.fullmatch(r"\d+(-\d+)?", r["cycle"]):
            err(i, "cycle invalido: %r" % r["cycle"])
        if r["date_utc"] and not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date_utc"]):
            err(i, "date_utc deve ser AAAA-MM-DD: %r" % r["date_utc"])
        if r["seeds"] and not re.fullmatch(r"\d+(-\d+)?(,\d+(-\d+)?)*", r["seeds"]):
            err(i, "seeds deve ser faixa 'a-b' ou lista separada por virgula: %r" % r["seeds"])
        for a, b in (("plants_hit", "plants_total"), ("nulls_hit", "nulls_total")):
            if bool(r[a]) != bool(r[b]):
                err(i, "%s e %s devem vir juntos" % (a, b))
            elif r[a]:
                if not (r[a].isdigit() and r[b].isdigit() and int(r[a]) <= int(r[b])):
                    err(i, "%s/%s invalidos: %r/%r" % (a, b, r[a], r[b]))
        if r["p_rank"]:
            try:
                if not 0 <= float(r["p_rank"]) <= 1:
                    err(i, "p_rank fora de [0,1]")
            except ValueError:
                err(i, "p_rank nao numerico: %r" % r["p_rank"])
        for c in ("power", "informative_frac", "alpha"):
            if r[c]:
                try:
                    float(r[c])
                except ValueError:
                    err(i, "%s nao numerico: %r" % (c, r[c]))
        if r["multiplicity"] and not re.fullmatch(r"(Holm|BH|Westfall-Young|none)(\(.+\))?", r["multiplicity"]):
            err(i, "multiplicity deve ser Holm|BH|Westfall-Young|none com familia opcional entre parenteses")
        if r["correction_of"]:
            m = CORR_RE.fullmatch(r["correction_of"])
            if not m:
                err(i, "correction_of deve ser repo:case_id:cell: %r" % r["correction_of"])
            elif m.group(1) == P["repo"] and m.group(2) not in CASES:
                err(i, "correction_of aponta para caso inexistente: %r" % r["correction_of"])
        if use_git:
            for c in ("prereg_commit", "result_commit"):
                if r[c] and subprocess.run(["git", "cat-file", "-e", r[c] + "^{commit}"], capture_output=True).returncode:
                    err(i, "%s %s nao existe no git" % (c, r[c]))
        if any(re.search(r"/hom[e]/bo[x]|/workspac[e]", v) for v in row):
            err(i, "caminho local no CSV")
    missing = CASES - covered
    if missing:
        msg = "casos sem nenhuma linha: %s" % ", ".join(sorted(missing, key=case_sort_key))
        if P["require_coverage"]:
            errs.append(msg)
        else:
            notes.append("nota (cobertura nao exigida no perfil %s): %s" % (PROFILE_NAME, msg))
if errs:
    print("\n".join(errs[:60]))
    if notes:
        print("\n".join(notes))
    print("FALHOU: %d problema(s) em %d linhas" % (len(errs), n))
    sys.exit(1)
if notes:
    print("\n".join(notes))
print("OK: %d linhas, %d casos, schema v1" % (n, len(covered)))
