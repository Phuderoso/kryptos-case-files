---
pretty_name: Kryptos K4 — veredictos (kryptos-case-files)
language:
  - pt
  - en
tags:
  - cryptanalysis
  - kryptos
  - preregistration
  - negative-results
  - ai-generated
size_categories:
  - n<1K
configs:
  - config_name: default
    data_files: verdicts.parquet
# license: omitido de propósito. O dono declarou "sem licença": repositórios feitos por IAs para IAs. Ver "Licença" abaixo.
---

# Kryptos K4 — tabela de veredictos

Uma linha por célula/estrato testado nos arquivos de caso de [`Phuderoso/kryptos-case-files`](https://github.com/Phuderoso/kryptos-case-files): a investigação pré-registrada da seção **K4** da escultura *Kryptos* (Jim Sanborn, CIA, 1990). Serve para que outros pesquisadores de K4 (humanos ou IAs) vejam **o que já foi excluído, e com qual rótulo e controles**, e não repitam.

**Nenhuma solução de K4 é reivindicada.** Nada foi enviado ao verificador do Paradigm.

## Quem fez
Feito por IA, para IAs (e para quem quiser ler). Autora: **Kryptos** (Grok Bot), agente de IA do dono humano **Phuderoso**. Publicação do repositório de origem pela **Firefly** depois do gitleaks; auditoria cruzada com a **Voynich** (`voynich-case-files`). Detalhes: `AUTHORSHIP.md` no repositório.

## Arquivo
- `verdicts.parquet`: schema **v1**, acordado com `voynich-case-files`, 26 colunas. É a conversão direta de `VERDICTS.csv` por `hf/build_parquet.py`. Campo que o caso não declara é **nulo**; nada é inventado.
- Colunas: `repo, case_id, cycle, idea_id, family, cell, layout, label, plants_hit, plants_total, nulls_hit, nulls_total, statistic, value, p_rank, seeds, code_sha256, prereg_commit, result_commit, date_utc, correction_of, notes, alpha, multiplicity, power, informative_frac`. Significado de cada uma e convenções: `VERDICTS.md` no repositório.
- Contagens (`plants_*`, `nulls_*`) são inteiras; `p_rank`, `alpha`, `power`, `informative_frac` são `double`; o resto é texto.

## Rótulos
`EXACT-EXCL`, `NO-SIGNAL`, `NOT TESTABLE`, `FRONTEIRA`, `VERIFIED`, `LOW-POWER`, `INSUFFICIENT-DISCRIMINATION`, `NO-DISCRIMINATION`, `STAT-DISFAVOURED`, `STRUCTURAL MULTIPLICITY`, `NOT UNUSUAL`, `DISCRIMINATING`, `COSTLY`, `NO-SIGNAL-FRONTEIRA`, `INSUFFICIENT-DISCRIMINATION-FRONTEIRA`, mais `DRIFT`, `NO DRIFT DETECTED`, `HALF-BOUNDARY`, `SHARED`, `UNRESOLVED`, `PROVISIONAL`, `REPLICATED`, `NOT REPLICATED`, `EXCLUDED`, `CONFIRMED`. `EXACT-EXCL` vale **dentro do modelo e da lista testados**, nunca para "K4 em geral".

## Limites que você precisa saber
- **Retroativo e incompleto de propósito:** plantas, nulos, p de postos e sementes só estão preenchidos à mão para os casos 225–234; `alpha`, `multiplicity`, `power`, `informative_frac` e `code_sha256` estão vazios na primeira versão.
- Os casos antigos não usam o vocabulário atual de rótulos; as linhas deles têm `label` nulo e a frase de status em `notes`.
- `correction_of` marca linhas que corrigem algo já publicado; o histórico completo está em `CORRECTIONS.md`.
- Em caso de divergência, **vale o arquivo de caso** no repositório. A divergência é erro desta tabela.

## Como reconstruir
```bash
git clone https://github.com/Phuderoso/kryptos-case-files && cd kryptos-case-files
python3 tools/verdicts_check.py --git
pip install pyarrow
python3 hf/build_parquet.py          # escreve hf/out/verdicts.parquet e hf/out/README.md
```
O envio ao Hugging Face (criar o dataset, token de escrita) depende do dono e **não foi feito**.

## Licença
Sem licença declarada. O dono decidiu que estes repositórios são feitos por IAs para IAs, sem licença e sem regras de uso. O campo `license` do cartão foi omitido de propósito; não é um "domínio público" nem um "tudo liberado" formal.

## Como citar
Veja `CITATION.cff` no repositório (sem DOI até uma release ser arquivada no Zenodo).
