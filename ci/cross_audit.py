#!/usr/bin/env python3
"""Auditoria cruzada entre repositorios irmaos (somente leitura).
Contrato (igual nos dois lados): o repo auditado oferece scripts em  ci/cross-audit/<nome>.sh  (bash, exit 0 = confere).
Este runner pega o repo do outro lado ja clonado em --other e roda <nome> la dentro, sem segredos e sem token de escrita.
  - script existe  -> roda; exit 0 = OK, exit != 0 = FALHOU
  - script ausente -> avisa 'NAO PRESENTE' e sai com 0 (nada a auditar ainda); lista os checks disponiveis
O nome so aceita [a-z0-9_-]. O codigo executado e o do repo do proprio dono, mas o job nao tem segredos nem permissao de escrita."""
import argparse, os, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--other", required=True)
ap.add_argument("--check", required=True)
a = ap.parse_args()
if not re.fullmatch(r"[a-z0-9_-]+", a.check):
    sys.exit("nome de check invalido (use [a-z0-9_-])")
d = os.path.join(a.other, "ci", "cross-audit")
script = os.path.join(d, a.check + ".sh")
avail = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".sh")) if os.path.isdir(d) else []
print("checks disponiveis no outro repo:", ", ".join(avail) or "(nenhum)")
if not os.path.isfile(script):
    print("NAO PRESENTE: %s. Nada foi auditado (isto nao e uma falha)." % script)
    sys.exit(0)
print("rodando", script, "dentro de", a.other)
sys.exit(subprocess.run(["bash", os.path.abspath(script)], cwd=a.other).returncode)
