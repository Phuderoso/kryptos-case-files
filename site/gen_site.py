#!/usr/bin/env python3
"""Pre-render do site Quarto. Gera (tudo fica fora do git, ver .gitignore):
  site/cases/NNN-nome.qmd  um stub por arquivo de caso: so front matter + {{< include >}} do .md original (nao reescreve)
  site/cases/index.qmd     indice de casos (ciclo, familia, rotulos de manchete) a partir de VERDICTS.csv
  site/verdicts.qmd        indice de veredictos lendo VERDICTS.csv (contagens por rotulo + tabela completa)
  site/VERDICTS.csv        copia para download
Roda com cwd = site/ (o Quarto chama como pre-render). Somente biblioteca padrao."""
import csv, glob, html, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(HERE)
GH = "https://github.com/Phuderoso/kryptos-case-files/blob/main/"
os.makedirs("cases", exist_ok=True)
for f in glob.glob("cases/*.qmd"):
    os.remove(f)

rows = list(csv.DictReader(open(os.path.join(ROOT, "VERDICTS.csv"), encoding="utf-8")))
files = sorted(glob.glob(os.path.join(ROOT, "case-file", "*.md")),
               key=lambda f: (int(re.match(r"(\d+)", os.path.basename(f)).group(1)), f))
by_num = {}
for f in files:
    by_num.setdefault(int(re.match(r"(\d+)", os.path.basename(f)).group(1)), []).append(f)


def case_id(f):
    n = int(re.match(r"(\d+)", os.path.basename(f)).group(1))
    return str(n) if len(by_num[n]) == 1 else str(n) + "abcdefg"[by_num[n].index(f)]


head = {}
for r in rows:
    if r["cell"] == "headline":
        head.setdefault(r["case_id"], {"cycle": r["cycle"], "family": r["family"], "labels": []})
        if r["label"] and r["label"] not in head[r["case_id"]]["labels"]:
            head[r["case_id"]]["labels"].append(r["label"])

idx = ["---", "pagetitle: Casos", "title: Casos", "---", "",
       "Um arquivo por caso, **exatamente como publicado** em `case-file/` (a página inclui o `.md` original sem reescrever; "
       "só os links relativos são ajustados). Rótulos de manchete vêm de [VERDICTS.csv](../verdicts.qmd).", "",
       "| caso | ciclo | família | rótulos de manchete |", "|---|---|---|---|"]
for f in files:
    cid = case_id(f)
    stem = os.path.basename(f)[:-3]
    include = "../../case-file/" + os.path.basename(f)
    with open("cases/%s.qmd" % stem, "w", encoding="utf-8") as o:
        o.write("---\npagetitle: \"Caso %s\"\nformat:\n  html:\n    toc: true\n---\n\n" % cid)
        o.write("*Fonte: [`case-file/%s`](%s%s). Texto incluído sem alterações.*\n\n" % (os.path.basename(f), GH + "case-file/", os.path.basename(f)))
        o.write("{{< include %s >}}\n" % include)
    h = head.get(cid, {})
    idx.append("| [%s](%s.qmd) | %s | %s | %s |" % (cid, stem, h.get("cycle", ""), (h.get("family", "") or "").replace("|", "/"),
                                                    ", ".join("`%s`" % l for l in h.get("labels", []))))
open("cases/index.qmd", "w", encoding="utf-8").write("\n".join(idx) + "\n")

# verdicts.qmd
shutil.copyfile(os.path.join(ROOT, "VERDICTS.csv"), "VERDICTS.csv")
cnt = {}
for r in rows:
    cnt[r["label"] or "(sem rótulo da casa)"] = cnt.get(r["label"] or "(sem rótulo da casa)", 0) + 1
v = ["---", "pagetitle: Veredictos", "title: Veredictos", "---", "",
     "**schema v1, acordado com voynich-case-files.** %d linhas, 26 colunas. Campo que o caso não declara fica vazio; nada é inventado. "
     "Descrição das colunas e de como foi extraído: [VERDICTS.md](%sVERDICTS.md). Baixar: [VERDICTS.csv](VERDICTS.csv)." % (len(rows), GH), "",
     "## Contagem por rótulo", "", "| rótulo | linhas |", "|---|---|"]
for k, n in sorted(cnt.items(), key=lambda kv: -kv[1]):
    v.append("| `%s` | %d |" % (k, n))
v += ["", "## Tabela completa", "", "Colunas principais; as demais (sementes, commits, `notes`…) estão no CSV.", "",
      '<div style="overflow-x:auto">', "", "| caso | ciclo | cell | label | plantas | nulos | correção de | prereg | resultado | data |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    pl = ("%s/%s" % (r["plants_hit"], r["plants_total"])) if r["plants_total"] else ""
    nu = ("%s/%s" % (r["nulls_hit"], r["nulls_total"])) if r["nulls_total"] else ""
    cell = r["cell"].replace("|", "/").replace("\n", " ")[:80]
    v.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        r["case_id"], r["cycle"], cell, ("`%s`" % r["label"]) if r["label"] else "", pl, nu,
        r["correction_of"].replace("kryptos-case-files:", "") if r["correction_of"] else "",
        r["prereg_commit"], r["result_commit"], r["date_utc"]))
v += ["", "</div>"]
open("verdicts.qmd", "w", encoding="utf-8").write("\n".join(v) + "\n")
print("gen_site: %d casos, %d linhas de veredicto" % (len(files), len(rows)))
