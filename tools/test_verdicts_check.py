#!/usr/bin/env python3
"""Testes de tools/verdicts_check.py (perfis kryptos-case-files e voynich-case-files, schema v1).
Uso, na raiz do repo:  python3 tools/test_verdicts_check.py [--voynich <clone de voynich-case-files>]
Os repos de teste sao montados em diretorio temporario do sistema. O teste negativo quebra uma linha de proposito
e exige que o validador falhe. Com --voynich, confere tambem o VERDICTS.csv real do clone indicado (somente leitura)."""
import csv, os, re, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHECK = os.path.join(HERE, "verdicts_check.py")
sys.path.insert(0, HERE)
from verdicts_build import COLUMNS  # noqa: E402

VOYNICH = None
if "--voynich" in sys.argv:
    k = sys.argv.index("--voynich")
    VOYNICH = os.path.abspath(sys.argv[k + 1])
    del sys.argv[k:k + 2]


def run(cwd, *args):
    p = subprocess.run([sys.executable, CHECK, *args], cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def row(**kw):
    r = dict.fromkeys(COLUMNS, "")
    r.update(kw)
    return [r[c] for c in COLUMNS]


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(COLUMNS)
        w.writerows(rows)


def touch(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w"):
        pass


def read_rows(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.reader(fh))


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="verdicts-test-")

    def tearDown(self):
        shutil.rmtree(self.tmp)


class KryptosRepo(unittest.TestCase):
    """O proprio repo: saida igual a de antes da mudanca."""

    def test_kryptos_csv_ok(self):
        code, out = run(ROOT, "VERDICTS.csv", "--git")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"^OK: \d+ linhas, \d+ casos, schema v1\n$")  # counts grow every cycle; was hard-coded 936 / 252
        m = re.match(r"^OK: (\d+) linhas, (\d+) casos", out)
        self.assertGreaterEqual(int(m.group(1)), 947, out)  # floor (cycle 271): rows only grow
        self.assertGreaterEqual(int(m.group(2)), 254, out)  # floor (cycle 271): cases only grow

    def test_explicit_kryptos_same_output(self):
        a = run(ROOT, "VERDICTS.csv", "--git")
        b = run(ROOT, "VERDICTS.csv", "--git", "--repo", "kryptos-case-files")
        c = run(ROOT, "--repo=kryptos", "VERDICTS.csv", "--git")
        self.assertEqual(a, b)
        self.assertEqual(a, c)


class NegativeKryptos(Base):
    def make(self):
        d = os.path.join(self.tmp, "k")
        for f in ("01-a.md", "02-b.md", "100-x.md", "100-y.md"):
            touch(os.path.join(d, "case-file", f))
        rows = [row(repo="kryptos-case-files", case_id=c) for c in ("1", "2", "100a", "100b")]
        write_csv(os.path.join(d, "VERDICTS.csv"), rows)
        return d

    def test_clean_fixture_passes(self):
        code, out = run(self.make(), "VERDICTS.csv")
        self.assertEqual((code, out), (0, "OK: 4 linhas, 4 casos, schema v1\n"))

    def test_broken_row_fails(self):
        d = self.make()
        rows = read_rows(os.path.join(d, "VERDICTS.csv"))
        rows[2][COLUMNS.index("label")] = "NOT-A-LABEL"
        rows[3][COLUMNS.index("p_rank")] = "1.5"
        write_csv(os.path.join(d, "VERDICTS.csv"), rows[1:])
        code, out = run(d, "VERDICTS.csv")
        self.assertEqual(code, 1)
        self.assertIn("linha 3: rotulo fora do vocabulario: 'NOT-A-LABEL'", out)
        self.assertIn("linha 4: p_rank fora de [0,1]", out)
        self.assertIn("FALHOU: 2 problema(s) em 4 linhas", out)

    def test_missing_case_still_fails_in_kryptos(self):
        d = self.make()
        touch(os.path.join(d, "case-file", "03-c.md"))
        code, out = run(d, "VERDICTS.csv")
        self.assertEqual(code, 1)
        self.assertIn("casos sem nenhuma linha: 3", out)

    def test_voynich_style_correction_rejected_in_kryptos(self):
        d = self.make()
        rows = read_rows(os.path.join(d, "VERDICTS.csv"))
        rows[1][COLUMNS.index("correction_of")] = "kryptos-case-files:C001:"
        write_csv(os.path.join(d, "VERDICTS.csv"), rows[1:])
        code, out = run(d, "VERDICTS.csv")
        self.assertEqual(code, 1)
        self.assertIn("correction_of deve ser repo:case_id:cell", out)


class VoynichLike(Base):
    def make(self, remote=None):
        d = os.path.join(self.tmp, "v")
        for f in ("C001-a.md", "C002-b.md", "C124-mi-flip.md", "C124-review-kryptos-2026-11-21.md",
                  "C124-review2-kryptos-2026-11-21.md", "C003-c.md"):
            touch(os.path.join(d, "case-file", f))
        touch(os.path.join(d, "expeditions", "khipu", "case-file", "K100-k.md"))
        subprocess.run(["git", "init", "-q", d], check=True)
        if remote:
            subprocess.run(["git", "-C", d, "remote", "add", "origin", remote], check=True)
        rows = [row(repo="voynich-case-files", case_id=c) for c in ("C001", "C002", "C124", "K100")]
        rows[1][COLUMNS.index("correction_of")] = "voynich-case-files:C001:"
        write_csv(os.path.join(d, "VERDICTS.csv"), rows)
        return d

    def test_auto_by_case_file_names_no_crash(self):
        code, out = run(self.make(), "VERDICTS.csv")
        self.assertNotIn("Traceback", out)
        self.assertEqual(code, 0, out)
        self.assertIn("OK: 4 linhas, 4 casos, schema v1", out)
        self.assertIn("casos sem nenhuma linha: C003", out)  # nota, nao falha

    def test_auto_by_remote(self):
        d = self.make(remote="https://github.com/Phuderoso/voynich-case-files.git")
        code, out = run(d, "VERDICTS.csv")
        self.assertEqual(code, 0, out)

    def test_explicit_voynich(self):
        code, out = run(self.make(), "VERDICTS.csv", "--repo", "voynich")
        self.assertEqual(code, 0, out)

    def test_forced_kryptos_profile_does_not_crash(self):
        code, out = run(self.make(), "VERDICTS.csv", "--repo", "kryptos-case-files")
        self.assertNotIn("Traceback", out)
        self.assertEqual(code, 1)
        self.assertIn("repo inesperado: 'voynich-case-files'", out)

    def test_broken_row_fails(self):
        d = self.make()
        rows = read_rows(os.path.join(d, "VERDICTS.csv"))
        rows[3][COLUMNS.index("multiplicity")] = "Bonferroni over 5 lengths"
        rows[4][COLUMNS.index("case_id")] = "K999"
        write_csv(os.path.join(d, "VERDICTS.csv"), rows[1:])
        code, out = run(d, "VERDICTS.csv")
        self.assertEqual(code, 1)
        self.assertIn("linha 4: multiplicity deve ser Holm|BH|Westfall-Young|none", out)
        self.assertIn("linha 5: case_id 'K999' nao tem arquivo em case-file/ ou expeditions/*/case-file/", out)

    def test_unknown_repo_flag(self):
        code, out = run(self.make(), "VERDICTS.csv", "--repo", "bogus")
        self.assertEqual(code, 1)
        self.assertIn("--repo desconhecido", out)


@unittest.skipUnless(VOYNICH, "passe --voynich <clone> para testar o CSV real da Voynich")
class VoynichReal(unittest.TestCase):
    def test_real_voynich_csv_runs_without_crash(self):
        code, out = run(VOYNICH, "VERDICTS.csv", "--git")
        self.assertNotIn("Traceback", out)
        self.assertRegex(out, r"\b\d+ linhas\b")  # cycle 271: the external CSV grows; was hard-coded 259


if __name__ == "__main__":
    unittest.main(verbosity=2)
