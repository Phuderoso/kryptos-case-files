#!/usr/bin/env python3
"""Gera VERDICTS.csv (schema v1) a partir dos arquivos de caso, do git log e dos PREREG publicados.

Regra de ouro: campo que o arquivo de caso nao declara fica VAZIO. Nada e inventado.
Uso (na raiz do repo):  python3 tools/verdicts_build.py > VERDICTS.csv
Os campos auto-extraidos estao descritos em VERDICTS.md (secao 'Como foi extraido').
"""
import csv, glob, os, re, subprocess, sys
from datetime import datetime, timezone

REPO = "kryptos-case-files"
COLUMNS = ["repo", "case_id", "cycle", "idea_id", "family", "cell", "layout", "label", "plants_hit",
           "plants_total", "nulls_hit", "nulls_total", "statistic", "value", "p_rank", "seeds", "code_sha256",
           "prereg_commit", "result_commit", "date_utc", "correction_of", "notes",
           "alpha", "multiplicity", "power", "informative_frac"]
# vocabulario: casa + o combinado com voynich-case-files (schema v1). Mais longos primeiro.
VOCAB = ["INSUFFICIENT-DISCRIMINATION-FRONTEIRA", "NO-SIGNAL-FRONTEIRA", "INSUFFICIENT-DISCRIMINATION",
         "STRUCTURAL MULTIPLICITY", "NO DRIFT DETECTED", "NO-DISCRIMINATION", "STAT-DISFAVOURED", "NOT REPLICATED",
         "NOT TESTABLE", "NOT UNUSUAL", "HALF-BOUNDARY", "PROVISIONAL", "DISCRIMINATING", "EXACT-EXCL", "NO-SIGNAL",
         "LOW-POWER", "UNRESOLVED", "REPLICATED", "CONFIRMED", "FRONTEIRA", "EXCLUDED", "VERIFIED", "SHARED",
         "COSTLY", "DRIFT"]
VOCAB_RE = re.compile(r"(?<![A-Za-z-])(" + "|".join(re.escape(v) for v in VOCAB) + r")(?![A-Za-z-])")
ADD_RE = re.compile(r"^#{2,3}\s+.*\b(addend|errat|correction|cycle \d+ addendum)", re.I)
# Adendos que corrigem/reclassificam algo publicado (curado a mao a partir da leitura dos adendos; ver CORRECTIONS.md).
# (caso que contem o adendo, trecho do titulo da secao, caso corrigido)
CORR_TARGET = [
    ("153", "A correction first", "152"), ("157", "Errata to case 156", "156"), ("187", "Erratum", "187"),
    ("189", "Errata to case 187", "187"), ("192", "look-elsewhere correction", "192"),
    ("193", "Addendum (cycle 207", "193"), ("193", "Addendum 2", "193"), ("193", "Addendum 3", "193"),
    ("195", "Addendum 3", "195"), ("195", "Addendum 4", "195"), ("196", "Errata of this cycle", "196"),
    ("212", "Addendum (cycle 227", "212"), ("215", "Addendum (cycle 244", "215"),
    ("217", "bank W", "217"), ("218", "Addendum (cycle 244", "218"), ("219", "Addendum (cycle 234", "219"),
    ("219", "Addendum (cycle 237", "219"), ("220", "Addendum (cycle 237", "220"), ("221", "Addendum (cycle 239", "221"),
    ("228", "Addendum (cycle 244", "228"), ("229", "Addendum (cycle 244", "229"), ("232", "Addendum (cycle 247", "232"),
    ("210", "Addendum (cycle 225", "210"),
    ("242", "Addendum (cycle 261", "242"),
    ("213", "Addendum (cycle 249", "213"),
    ("219", "Addendum (cycle 249", "219"),
    ("220", "Addendum (cycle 249", "220"),
    ("222", "Addendum (cycle 249", "222"),
    ("223", "Addendum (cycle 249", "223"),
    ("224", "Addendum (cycle 249", "224"),
    ("238", "Addendum (cycle 255", "238"),
    ("238", "Addendum (cycle 262", "238"),
    ("219", "Addendum (cycle 265", "219"),
    ("220", "Addendum (cycle 265", "220"),
    ("228", "Addendum (cycle 267", "228"),
    ("251", "Addendum (cycle 267", "251"),
    ("202", "Addendum (cycle 267b", "202"),
    ("203", "Addendum (cycle 267b", "203"),
    ("212", "Addendum (cycle 267b", "212"),
    ("240", "Addendum (cycle 267b", "240"),
    ("241", "Addendum (cycle 267b", "241"),
]
HOUSE_PATH = re.compile(r"(?:/hom[e]/bo[x]|/workspac[e])[^\s,;)`]*")


# Preenchimento manual (casos 225-234): cada valor abaixo esta DECLARADO no arquivo de caso citado em 'fonte'.
# (case_id, prefixo da cell, label ou None) -> campos
MANUAL = [
    ("225", "headline", None, dict(plants_hit="20", plants_total="20", seeds="209710-209716"), "caso 225: 'gate P 20/20', semente 209710, 6 nulos 209711-209716"),
    ("226", "headline", None, dict(plants_hit="20", plants_total="20"), "caso 226: 'Plants 20/20'"),
    ("227", "headline", None, dict(plants_hit="10", plants_total="10", nulls_hit="0", nulls_total="24"), "caso 227: 'gate P 10/10', '0/24 fresh nulls'"),
    ("228", "headline", None, dict(plants_hit="20", plants_total="20", nulls_hit="0", nulls_total="12"), "caso 228: 'plants 20/20', 12 nulos 0 hits"),
    ("229", "headline", "EXACT-EXCL", dict(plants_hit="10", plants_total="10", nulls_hit="0", nulls_total="12"), "caso 229: gate E 10/10; 12 nulos 0 cada"),
    ("229", "headline", "NO-SIGNAL", dict(plants_hit="9", plants_total="10", statistic="Hmax", value="-5.2598", p_rank="0.692"), "caso 229: gate H 9/10; Hmax -5.2598; rank p 0.692 (z -0.52 no notes)"),
    ("230", "headline", None, dict(seeds="209783-209806"), "caso 230: 'Seeds 209783-209806'"),
    ("231", "headline", None, dict(plants_hit="10", plants_total="10"), "caso 231: 'Gate S-P 10/10'"),
    ("232", "Serpentine 14", None, dict(plants_hit="10", plants_total="10", nulls_hit="0", nulls_total="12", seeds="209809-209810"), "caso 232: plants 10/10 (209809), nulls 12 (209810)"),
    ("232", "Two-cube Trifid English search", None, dict(plants_hit="1", plants_total="23", seeds="209811"), "caso 232: 'plants 1/23 (209811)'"),
    ("233", "Two-cube Trifid English search, cell 7:o0", None, dict(plants_hit="0", plants_total="10", seeds="209817-209818",
          correction_of="kryptos-case-files:232:Two-cube Trifid English search, cell 7:o0"), "caso 233: 0/10 plantas (209817, SA 209818); NOT TESTABLE substitui NO-SIGNAL do caso 232"),
    ("233", "keys218 values", None, dict(plants_hit="40", plants_total="40", seeds="209821"), "caso 233: controle 40/40 (209821)"),
    ("234", "headline", None, dict(plants_hit="20", plants_total="20"), "caso 234: 'Gate P: 20/20' (209822)"),
    ("236", "headline", None, dict(plants_hit="20", plants_total="20", nulls_hit="0", nulls_total="6", seeds="209828-209835"), "caso 236: 'Gate P (seed 209828): 20 / 20'; seis nulos 209829-209834, 0 hits; smoke 209835"),
    ("237", "headline", None, dict(plants_hit="20", plants_total="20", nulls_hit="0", nulls_total="6", seeds="209836-209843"), "caso 237: 'Gate P (seed 209837): 20 / 20'; gate E 20 / 20; seis nulos 209838-209843, 0 hits; smoke 209836"),
    ("238", "headline", None, dict(plants_hit="10", plants_total="10", nulls_hit="98", nulls_total="100000", statistic="T1 (max -log10 binomial tail, F1)", value="6.2021", p_rank="0.00099", seeds="209844-209849"), "caso 238: gate P 10/10 positivos (0/10 negativos sinalizados); N1 100.000 embaralhados, 98 com T1 >= K4, p_fw 0.00099; N2 p_fw 0.0018; LOO <= 0.0037; N3 post hoc 209849"),
    ("239", "headline", None, dict(plants_hit="20", plants_total="20", nulls_hit="1118", nulls_total="5000", statistic="T (max -log10 binomial tail over Quagmire I-IV cells)", value="7.3309", p_rank="0.224", seeds="209850-209855"), "caso 239: gate P 20/20, gate E (um erro) 10/10; N1 5.000 embaralhados, 1.118 com T >= K4, p_fw 0.224; N2 p_fw 0.228; nenhuma celula com h >= 23 (max 8/14/17/19 em w 0-3); calibracao 14/200"),
    ("240", "headline", None, dict(plants_hit="20", plants_total="20", nulls_total="120000", nulls_hit="2975", statistic="T1 of case 238 (max -log10 binomial tail over letter sets x w 0-3) vs cipher-generated null", value="6.2021", p_rank="0.0248", seeds="209856-209860"), "caso 240: gate RT 20/20 (209856); 6 estratos primarios x 20.000 (209857), 2.975 com T1 >= K4, p agregado 0.0248; por estrato 0.058/0.0029/0.029/0.032/0.0145/0.0119; rotulo congelado STRATUM-DEPENDENT (fora do vocabulario, label vazio); dado a carga p 0.32-0.65"),
    ("241", "headline", "REPLICATED", dict(plants_hit="24", plants_total="24", nulls_total="120000", nulls_hit="3056", statistic="T1 of case 238 vs cipher-generated null (R3 fresh-seed replicate of case 240, period 5-10)", value="6.2021", p_rank="0.0255", seeds="209861-209869"), "caso 241: gate RT 24/24 (209861); R3 6 estratos x 20.000 (209862), 3.056 com T1 >= K4, p agregado 0.0255, S1 0.0607 -> STRATUM-DEPENDENT de novo; R1 PERIOD-DEPENDENT (1-4 pooled 0.133; 11-16 0.0053; 17-26 0.0030)"),
    ("241", "headline", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="24", plants_total="24", statistic="T1 leave-one-seat-out (R2), 24 drops, 12,000 null replicates per drop", seeds="209866-209868"), "caso 241: R2 rotulo congelado INSUFFICIENT-DISCRIMINATION (portao NEG 0.0809 > 0.08, mal dimensionado); descritivo: p agregado 0.009-0.038 nos 24 drops, S1 cruza 0.05 em 12/24"),
    ("242", "headline", "EXACT-EXCL", dict(plants_hit="18", plants_total="18", nulls_hit="0", nulls_total="20", statistic="max near-seat load over 330,131 frames (identity + bank + inverses), AZ w 2", value="14", seeds="209870-209871"), "caso 242: gate A plantas 18/18 (6 com um erro, 209870); K4 max 7/11/14/17 em w 0-3 = nulos embaralhados (20, 209871; nenhum nulo abaixo do K4 em AZ w 2) -> EXACT-EXCL de chaves quase-identidade com <= 16/12/9/6 excecoes nos assentos"),
    ("242", "headline", "NO-SIGNAL", dict(plants_hit="18", plants_total="18", nulls_hit="20", nulls_total="20", statistic="max near-seat load over 330,131 frames, AZ w 2", value="14", p_rank="1.000", seeds="209870-209871"), "caso 242: lado estatistico da parte A; K4 max 14 vs nulos 14-15 (AZ w 2), p 0.52-1.0 nas 8 celulas"),
    ("242", "headline", "INSUFFICIENT-DISCRIMINATION", dict(statistic="sparse-key forward log-likelihood ratio on the 73 non-crib letters (w 2, q 0.2-0.9, AZ/KA)", seeds="209872-209875"), "caso 242: parte B 10/10 celulas; poder 0.155-0.985 (>= 0.8 so em q >= 0.7, excluido pelos cribs), p N0 0.12-0.72; N1 0.029-0.045 em 3 celulas (misto, descritivo)"),
    ("240", "Addendum (cycle 256", None, dict(), "adendo do ciclo 256 (caso 241): rotulo replica; leitura 'cifra de chave curta explica' vale so para periodo <= 10; sem mudanca de rotulo"),
    ("243", "headline", "REPLICATED", dict(plants_hit="24", plants_total="24", nulls_total="30000", nulls_hit="733", statistic="T1 of case 238 vs cipher-generated null (full 24-seat set, period 5-10, fresh seeds); leave-one-seat-out x 24 beside it", value="6.2021", p_rank="0.0245", seeds="209879-209883"), "caso 243: conjunto inteiro, 6 estratos x 5.000 (209879, dois blocos), p agregado 0.0245, S1 0.0564 (CP95 0.050-0.063) -> STRATUM-DEPENDENT pela terceira vez; portoes RT 24/24, G1, P+, NEG-D 31<=49, NEG-F 27<=43 PASS. Leave-one-seat-out: rotulo congelado SEAT-ROBUST (fora do vocabulario): p agregado 0.0096-0.0368 nos 24 drops; por drop 18 STRATUM-DEPENDENT / 6 SURVIVES-CIPHER-NULL; max_influence_unit=seat 64; max_influence=0.0245->0.0096 (fator 0.39); label_without_it=SURVIVES-CIPHER-NULL; sem EDGE (dois blocos), massa de empate <= 0.0024"),
    ("241", "Addendum (cycle 258", None, dict(), "adendo do ciclo 258 (caso 243): R2 refeito com portao NEG por drop, SEAT-ROBUST; rotulo congelado do R2 mantido"),
    ("244", "headline", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="18", plants_total="40", nulls_total="1000", nulls_hit="96", statistic="Zmax over the 10 cells of case 242 B (sparse-key log-likelihood on the 73 non-crib letters, z vs 2,000 shuffles of K4's own letters), family-calibrated on 1,000 pseudo-K4", value="1.937", p_rank="0.0969", seeds="209884-209891"), "caso 244: A1 p_fw 0.0969 (minp 0.095), poder q 0.9 9/20 AZ e 9/20 KA (0.45), q 0.5 3/20 e 2/20; NEG 21/500 <= 37, RC (recontagem caso 242) e RT 6/6 PASS. A2 nulo cifrado (360 textos inteiros S1-S6, periodo 5-10): p agregado 0.1025 -> CIPHER-NULL-EXPLAINS (fora do vocabulario). Parte B (I-481, Voynich K105): 14 linhas de nulos dos casos 238-243, razao do denominador 1.000 -> LOAD-MATCHED (fora do vocabulario); K104 caso 242 A massa de empate ate 0.80, p(>) >= 0.19, sem EDGE; max_influence_unit=bloco 74-96; max_influence=3.02 nats"),
    ("245", "headline", "EXACT-EXCL", dict(plants_hit="12", plants_total="12", nulls_total="20", nulls_hit="9", statistic="periodic (+) near-identity crib-seat load: max over 330,131 frames (identity + bank + inverses) per cell, 832 cells (AZ/KA x V/B x PT/carved x p 1-26 x w 0-3); family T = mean leave-one-out z vs 20 shuffled K4", value="0.001", p_rank="0.476", seeds="209892-209895"), "caso 245: EXACT-EXCL de e <= 23 - M excecoes por celula (p <= 7: >= 10/4/3/1 excecoes necessarias em w 0/1/2/3; p 1: 16/10/8/5); limite vazio a partir de p 22/16/12/8 -> INSUFFICIENT-DISCRIMINATION nessas celulas (K4 M=24 em 322, maximo nulo 24 em 386); estatistica NO-SIGNAL (T p 0.476, Zmax 4.20 p 0.333); direto vs 10.000 embaralhamentos min-p 0.0078, familia 0.537; E melhor decifrado -6.81/quadgrama (nulos -6.87..-6.61, p 0.62); recontagem 832/832; plantas 12/12 (6 com um erro)"),
    ("248", "headline", "EXACT-EXCL", dict(plants_hit="12", plants_total="12", nulls_hit="11", nulls_total="40", statistic="periodic (+) near-identity crib-seat load with two different keyed alphabets (Quagmire I / II / IV, 12 pairs from AZ / KA / PA / AB): max over 330,131 frames per cell, 4,992 cells (x V/B x PT/carved x p 1-26 x w 0-3); family T = mean leave-one-out z vs 40 shuffled K4 on a 10% frame subset", value="0.021", p_rank="0.293", seeds="209908-209912"), "case 248: EXACT-EXCL of e <= 23 - M exceptions per cell (weakest cell at p 7: e <= 7/2/0/0 at w 0/1/2/3; p 1: 14/9/6/4); recount 4992/4992, regression to case 245 832/832"),
    ("248", "headline", "INSUFFICIENT-DISCRIMINATION", dict(statistic="periodic (+) near-identity crib-seat load with two different keyed alphabets (Quagmire I / II / IV, 12 pairs from AZ / KA / PA / AB): max over 330,131 frames per cell, 4,992 cells (x V/B x PT/carved x p 1-26 x w 0-3); family T = mean leave-one-out z vs 40 shuffled K4 on a 10% frame subset", seeds="209908-209912"), "case 248: bound empty (M = 24, also for shuffles) from p 21 / 16 / 11 / 7 at w 0 / 1 / 2 / 3 (in all 48 cells from p 26 / 24 / 16 / 13); 1,909 of 4,992 cells have M = 24"),
    ("248", "headline", "NO-SIGNAL", dict(statistic="periodic (+) near-identity crib-seat load with two different keyed alphabets (Quagmire I / II / IV, 12 pairs from AZ / KA / PA / AB): max over 330,131 frames per cell, 4,992 cells (x V/B x PT/carved x p 1-26 x w 0-3); family T = mean leave-one-out z vs 40 shuffled K4 on a 10% frame subset", value="0.021", p_rank="0.220", seeds="209908-209912"), "case 248: family T p 0.293, Zmax 5.45 p 0.220 (41 texts, 3,695 informative cells); direct vs 10,000 shuffles min-p 0.0012, family p 0.455; best decrypt -6.67 per quadgram (shuffles -6.78..-6.43)"),
    ("249", "headline", "EXACT-EXCL", dict(plants_hit="10", plants_total="10", nulls_hit="0", nulls_total="24", statistic="Part E: strict / one-error survivors over 18 spaced texts, every offset (space-keeping running keys (word space = cell 26 or 0) through Z3^3 / Z27, forms V/R/B, case 228 scopes)", value="0", seeds="209913-209937"), "case 249: gate E 10/10 (209937); K4 0 strict / 0 one-error; 24 nulls 0 each"),
    ("249", "headline", "NO-SIGNAL", dict(plants_hit="10", plants_total="10", nulls_hit="4", nulls_total="24", statistic="Part H27: Hmax = max mean log10 27-symbol quadgram of the 24 implied key symbols (space-keeping running keys (word space = cell 26 or 0) through Z3^3 / Z27, forms V/R/B, case 228 scopes)", value="-5.3287", p_rank="0.20", seeds="209913-209937"), "case 249: gate H 10/10, margin +0.816 over the null max -5.1393; K4 rank p 0.20 (z +0.69)"),
    ("246", "headline", "NOT TESTABLE", dict(statistic="S4 oracle sparse-key log-likelihood ratio on the 73 non-crib letters (true key law + quadgram chain, exact forward); ceiling = power on 1,000 model-matched FFBS plants per cell at N0 95th pct", seeds="209896-209901"), "caso 246: teto Neyman-Pearson 0.170/0.296/0.537 (AZ) e 0.202/0.419/0.708 (KA) em q 0.2/0.33/0.5 -> NOT TESTABLE (6 celulas, limite superior Wilson < 0.8); limite sem modelo: nenhum teste chega a 0.8 abaixo de q ~0.12; teto relativo a modelo de ordem 3 (I-498); portoes G1/G2/G3/G5 PASS; S3 do K4 reproduz o caso 242"),
    ("246", "headline", "INSUFFICIENT-DISCRIMINATION", dict(statistic="S4 oracle sparse-key log-likelihood ratio on the 73 non-crib letters (true key law + quadgram chain, exact forward); ceiling = power on 1,000 model-matched FFBS plants per cell at N0 95th pct", seeds="209896-209901"), "caso 246: q 0.7 teto 0.869/0.953 mas ingles real (500 janelas K1-K3) 0.608/0.758 -> INSUFFICIENT-DISCRIMINATION (2 celulas)"),
    ("246", "headline", "NO-SIGNAL", dict(statistic="S4 oracle sparse-key log-likelihood ratio on the 73 non-crib letters (true key law + quadgram chain, exact forward); ceiling = power on 1,000 model-matched FFBS plants per cell at N0 95th pct", seeds="209896-209901"), "caso 246: q 0.9 poder no ingles real 0.886/0.968; K4 S4 p N0 0.552/0.231, p N1 (2.000 embaralhamentos, 209897) 0.322/0.221 -> NO-SIGNAL (2 celulas), num q que a carga dos cribs ja exclui; efeito de ordem do caso 242 some sob S4 (I-499)"),
    ("242", "Addendum (cycle 259", None, dict(), "adendo do ciclo 259 (caso 244): efeito de ordem da parte B com uma correcao nas 10 celulas p 0.097, poder 0.45 -> INSUFFICIENT-DISCRIMINATION; nulo cifrado p 0.10; rotulo congelado da parte B mantido; K104 parte A sem EDGE"),
    ("240", "Addendum (cycle 259", None, dict(), "adendo do ciclo 259 (caso 244): nulos LOAD-MATCHED (24 assentos); denominadores do p dado a carga: S1 1390, S2 31 (15/31, CP95 0.30-0.67), S3 483, S4 570, S5 451, S6 419; sem mudanca de rotulo"),
    ("247", "headline", "CONFIRMED", dict(statistic="exact P(T1 >= K4) of case 238's statistic under case 240's cipher strata (ex262.c: DP over key residue classes / full enumeration) vs Monte Carlo, 13 cells, CP99", value="0.057713", seeds="209902-209907"), "caso 247: 13/13 AGREE; S1 estrato inteiro exato 0.057713 vs MC 1162/20000; S2 p5 0.001319; S3 p5 0.055948, p6 0.024604; S4-S6 tres palavras-chave p5 0.0055-0.0609"),
    ("247", "headline", "VERIFIED", dict(nulls_total="120000", nulls_hit="120000", statistic="independent C rescoring of case 240's stored null (null255.npz)", seeds="209857"), "caso 247: portao R, 120.000 replicados reproduzidos (max |dT| 9.2e-7, cargas identicas, contagens no valor do K4 iguais)"),
    ("247", "Case 238 binomial cell", None, dict(plants_hit="20", plants_total="20", nulls_hit="16198", nulls_total="20000", statistic="size of case 238's nominal tests under the post-filter null (K4's 24 offsets permuted, load kept)", value="0.810", p_rank="0.0339", seeds="209904-209906", correction_of="kryptos-case-files:238:*"), "caso 247: G-SIZE FAIL; F0 binomial 2.98e-6 -> hipergeometrica 3.70e-4, tamanho exato 0.527; familia T1 >= 3.92 tamanho 0.810; p da familia 0.0339 (assentos trocaveis) vs 0.18-0.37 nos estratos cifrados (post hoc) -> descritivo; controles 20/20 e 0/20"),
    ("238", "Addendum (cycle 262", None, dict(), "adendo do ciclo 262 (caso 247): caudas binomiais exatas so para deslocamentos iid; sob o nulo pos-filtro (carga 11 mantida) KRYPTOS 3.7e-4, tamanho 0.53 / 0.81, p da familia 0.034; sem mudanca de rotulo"),
    ("240", "Addendum (cycle 262", None, dict(), "adendo do ciclo 262 (caso 247): contagens exatas concordam (13/13); S1 exato 0.057713; p dado carga exatamente 11: 0.18-0.37; sem mudanca de rotulo"),
    ("250", "headline", "VERIFIED", dict(plants_hit="80", plants_total="80", statistic="independent value rebuild (val265.py) of keys236 (case 222) and keys239 (case 225) vs the frozen bins, per-row digests", value="15602", seeds="209939-209940"), "caso 250: keys236 8792/8792 e keys239 6810/6810 identicos (sha256 da reconstrucao = publicado); controles 40/40 x2; numeracao ELEMZ CONSISTENT (regra da cadeia deixa 4 cadeias, a tabela e uma)"),
    ("250", "keys234 multiplied (220)", None, dict(plants_hit="40", plants_total="40", statistic="independent value rebuild (val265.py) of keys234 vs the frozen bin, per-row digests", value="18340", seeds="209938", correction_of="kryptos-case-files:220:*"), "caso 250: VERIFIED-EXCEPT-KNOWN; 18340/20860 identicos, 800 S18-TRUNCATION (janela corrigida ja testada 800/800), 1720 K2-SEVEN-SEVEN (W2 750, W4 970; janelas corrigidas nao testadas, I-521); 0 inexplicados"),
    ("250", "keys233 word-length rows (219)", None, dict(plants_hit="40", plants_total="40", statistic="independent value rebuild (val265.py) of the keys233 word-length rows vs the frozen bin, per-row digests", value="308", seeds="209938", correction_of="kryptos-case-files:219:*"), "caso 250: VERIFIED-EXCEPT-KNOWN; 308/652 identicos, 344 K2-SEVEN-SEVEN (W2 150, W4 194; janelas corrigidas nao testadas, I-521); W1/W3 identicos"),
    ("251", "headline", "EXACT-EXCL", dict(plants_hit="24", plants_total="24", statistic="direct crib census, Gromark base 10 with both alphabets arbitrary: K4 feasible primers at L 2 (strict and one-error) and L 3 (strict); crib graph compiled to cycle / injectivity constraints (gm266.c)", value="0", seeds="209942-209948"), "case 251: K4 0 / 0 / 0; nulls with fits 2/6, 6/6, 4/6; census plants 24/24 (16 direct, 4 one-error, 4 behind frames); gate T PASS (case 63 regression 40/40 + K4 3/39/412/3834, Python recount 0 mismatches, replay 3350/3350)"),
    ("251", "headline", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="8", plants_total="16", nulls_hit="0", nulls_total="935", statistic="English step: max mean ln quadgram over K4's annealed feasible primers, direct L 6-7 (R 2 x 4M), T* -4.60; census L 3 one-error to L 8 and 12 frame cells K4 inside the null range", value="-4.9340", seeds="209942-209950"), "case 251: gate S 8/16 FAIL (post hoc deep R 8 x 16M 15/16); gate F 0/935 (+25 unpackable null primers); L 7 run on 1987/3834 primers (budget, checkpoint)"),
    ("251", "L 6", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="4", plants_total="8", nulls_hit="0", nulls_total="348", statistic="max mean ln quadgram over K4's 412 feasible L 6 primers (hard-constrained annealing R 2 x 4M), T* -4.60", value="-4.9401", seeds="209942-209950"), "case 251: K4 412/412, best primer 659991, gibberish; null pool median -5.5826, max -5.0916"),
    ("251", "L 7", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="4", plants_total="8", nulls_hit="0", nulls_total="587", statistic="max mean ln quadgram over K4's L 7 feasible primers annealed (1,987 of 3,834; R 2 x 4M), T* -4.60", value="-4.9340", seeds="209942-209950"), "case 251: partial (budget); best primer 2477360, gibberish; null pool median -5.5640, max -5.1546"),
    ("251", "bank / ", "INSUFFICIENT-DISCRIMINATION", dict(statistic="K4 fits behind every 20th bank frame (L 2 strict / one-error, L 3 strict) vs 6 shuffles", seeds="209943-209948"), "case 251: K4 inside the null range in all 6 bank cells"),
    ("251", "all.bin / ", "INSUFFICIENT-DISCRIMINATION", dict(statistic="K4 fits behind every 20th K3-law decimation / route frame (L 2 strict / one-error, L 3 strict) vs 6 shuffles", seeds="209943-209948"), "case 251: K4 inside the null range in all 6 all.bin cells"),
    ("252", "headline", "EXACT-EXCL", dict(plants_hit="26", plants_total="26", nulls_hit="0", nulls_total="20", statistic="fold-partner key census (I-422): K4 strict and one-wrong crib fits over 4,471,584 configurations (4 grids, 6 paths, 98 null slots, H/V/HV folds, key sources S1 partner plaintext / S2 partner ciphertext / S3a / S3b, V/B/VB, 8 alphabet triples, d)", value="0", seeds="209951-209972"), "case 252: K4 0 strict / 0 one-wrong (best 8 of 24 crib letters; nulls 7-9); S1 infeasible crib-free in all 493,584 configurations, S1 and S2 have 0/624 bijective tables; plants 26/26 (20 strict, 6 one-wrong), nulls 0/20, Python recount 0 mismatches in 9,000; K4 totals seen twice in smoke before the PREREG (declared)"),
    ("252", "headline", "NO-SIGNAL", dict(plants_hit="10", plants_total="10", nulls_hit="14", nulls_total="20", statistic="max mean ln quadgram over the 3,978,000 determined decryptions of K4 (T* -4.60)", value="-6.9545", p_rank="0.7143", seeds="209951-209972"), "case 252: nulls_hit = nulls at or above K4 (14/20); null max -6.6442; plants = the ten strict S3 plants whose best-quadgram configuration is a hit (-4.07 to -4.54, all above T*); max crib matches K4 8 vs nulls 7-9 (p 0.571); top K4 texts are degenerate S2 mirrors"),
    ("253", "headline", "EXACT-EXCL", dict(plants_hit="24", plants_total="24", nulls_hit="0", nulls_total="6", statistic="gn217 model Q crib hits (>= 23 of 24) over the 2,064 corrected K2 word-length windows (I-521: W2 / W4, a in {1,3,5,7,9,11}, c in {0,1}), direct 86,731^2 / bank / all.bin 144^2 themed, one wrong crib letter tolerated", value="0", seeds="209973-209979"), "case 253: K4 0 exact / 0 one-wrong in direct, bank and all.bin; plants 24/24 (12 one-wrong; 8 per scope), check237 0 mismatches; nulls 0/6 (bank / all.bin at row stride 10)"),
    ("253", "headline", "NO-SIGNAL", dict(plants_hit="6", plants_total="6", nulls_hit="6", nulls_total="6", statistic="Part Q: max mean log10 quadgram over 128,397,312 direct decrypts (themed144 x themed144 x 2,064 windows x 3 forms), T* -4.60", value="-6.8373", p_rank="1.0", seeds="209973-209978,209980"), "case 253: nulls_hit = nulls at or above K4 (6/6; null max -6.7658); plants = quadgram plants with the planted text as top-1 (-4.578 to -4.220); K4 best crib agreement 9 vs nulls 9-10"),
    ("254", "headline", "EXACT-EXCL", dict(plants_hit="2000", plants_total="2000", nulls_hit="20", nulls_total="20", statistic="alphabet-free b-matching bound for PNI2 (I-508): K4's relaxed crib load M over 330,131 frames at p 1 w 0 (M 18, e <= 5 excluded) and p 2 w 0 (M 23, e = 0 excluded), any two permutation alphabets, either sign and order", value="18", seeds="209981-209983,209986"), "case 254: only 2 of 104 (p, w) cells bite; nulls_hit = shuffles with maximum below 24 in those two cells (20/20, null range 17-18 and 22-23, K4 ties the top); plants = random-permutation alphabet plants relaxed >= true >= 24-e (relaxed = true in 776); MILP recount 40/40; dominance over case 248 keyword pairs 40,320/40,320"),
    ("254", "headline", "INSUFFICIENT-DISCRIMINATION", dict(plants_hit="2000", plants_total="2000", nulls_hit="0", nulls_total="20", statistic="same bound, cells p >= 3 at w 0 and every p at w >= 1: relaxed load 24 for K4 and shuffles; bite probability CI 0.00-0.17 (n 20)", value="24", seeds="209983"), "case 254: 102 of 104 (p, w) cells empty; first p with M = 24 is 3 / 1 / 1 / 1 for w 0 / 1 / 2 / 3; nothing excluded there"),
    ("254", "headline", "NO-SIGNAL", dict(nulls_hit="1089", nulls_total="10000", statistic="K4 vs 10,000 shuffles on the identity frame, 208 (order, p, w) cells, family min-p (1 + #>=)/10,001", value="0.0275", p_rank="0.1090", seeds="209982"), "case 254: nulls_hit = shuffles whose own min-p <= K4's (1089 of 10,000; family p (1 + 1089)/10,001 = 0.109); part E not applicable (no alphabet, no decryption)"),
    ("219", "Addendum (cycle 265", None, dict(), "adendo do ciclo 265 (caso 250): K2 de keys233.py com SEVEN SEVEN por SEVENTY SEVEN; 344 janelas W2/W4 testaram fluxo com um termo errado; afirmacao sobre o ritmo do K2 retirada ate I-521; W1/W3 e sequencias inalterados"),
    ("220", "Addendum (cycle 265", None, dict(), "adendo do ciclo 265 (caso 250): mesmo erro do K2 em 1720 janelas multiplicadas W2/W4; S18 reparo do caso 223 completo linha a linha; afirmacao sobre o ritmo do K2 retirada ate I-521"),
    ("188", "headline", "LOW-POWER", dict(correction_of="kryptos-case-files:187:*"),
     "caso 188 (ciclo 201): retira STAT-DISFAVOURED de P 8, 13, 23 no caso 187 para LOW-POWER (model-sensitive); q_rev 0.090/0.081/0.096"),
    ("215", "V geo a bank p 19", None, dict(correction_of="kryptos-case-files:213:V / geo a"),
     "caso 215 Part B: V geo a bank p 19 reclassificado de NO-SIGNAL (caso 213) para INSUFFICIENT-DISCRIMINATION"),
    ("215", "V geo a bank p 20", None, dict(correction_of="kryptos-case-files:213:V / geo a"),
     "caso 215 Part B: V geo a bank p 20 reclassificado de NO-SIGNAL (caso 213) para INSUFFICIENT-DISCRIMINATION"),
]


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout.strip()


def clean(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*`]", "", s).strip()


def labels_in(text):
    out = []
    for m in VOCAB_RE.finditer(text):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def first_add_commit(path):
    r = sh("git", "log", "--diff-filter=A", "--format=%h|%aI", "--", path).split("\n")
    r = [x for x in r if x]
    if not r:
        return "", ""
    h, d = r[-1].split("|")
    dt = datetime.fromisoformat(d).astimezone(timezone.utc)
    return h, dt.strftime("%Y-%m-%d")


def seeds_of(text):
    for line in text.split("\n"):
        if re.match(r"^\W*Seeds?\b", line):
            seg = re.split(r"Next free|next free", line)[0]
            toks = re.findall(r"\d{5,6}(?:\s*[–-]\s*\d{5,6})?", seg)
            toks = [re.sub(r"\s*[–-]\s*", "-", t) for t in toks]
            if toks:
                return ",".join(toks)
    return ""


def num(s):
    s = clean(s).replace(",", "").replace("\u2212", "-")
    return s if re.fullmatch(r"-?\d+(\.\d+)?", s) else ""


def split_row(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]


def main():
    rows = []
    prereg = {}
    for p in glob.glob("tools/cycle*/PREREG*.md"):
        m = re.search(r"PREREG(\d+)\.md$", p)
        if m:
            prereg[int(m.group(1))] = first_add_commit(p)[0]
    files = sorted(glob.glob("case-file/*.md"),
                   key=lambda f: (int(re.match(r"(\d+)", os.path.basename(f)).group(1)), f))
    seen = {}
    for f in files:
        b = os.path.basename(f)
        n = int(re.match(r"(\d+)", b).group(1))
        seen.setdefault(n, []).append(f)
    for f in files:
        b = os.path.basename(f)
        n = int(re.match(r"(\d+)", b).group(1))
        cid = str(n)
        dup = ""
        if len(seen[n]) > 1:
            cid = str(n) + "abcdefg"[seen[n].index(f)]
            dup = "numero de caso duplicado no repo (ver VERDICTS.md); arquivo de %s: %s" % (cid, b)
        text = open(f, encoding="utf-8").read()
        lines = text.split("\n")
        title = lines[0].lstrip("# ").strip()
        m = re.search(r"\(([^()]*?)cycles? (\d+)(?:\s*[–-]\s*(\d+))?", title)
        cycle = ""
        if m:
            cycle = m.group(2) + ("-" + m.group(3) if m.group(3) else "")
        else:
            pm = re.search(r"PREREG(\d+)", text)
            if pm:
                cycle = pm.group(1)
        fam = re.sub(r"^(Case file|Case File|Case)\s+\d+\s*[—:-]*\s*|^\d+\s*[—:-]\s*", "", title)
        fam = re.sub(r"\s*\((?:[^()]*?)cycles? \d+[^()]*\)\s*$", "", fam).strip()
        # bloco de cabecalho: antes do primeiro '## '
        hdr_end = next((i for i, l in enumerate(lines) if i > 0 and l.startswith("## ")), len(lines))
        hdr = lines[1:hdr_end]
        hdr_text = "\n".join(hdr)
        ideas = []
        for seg in re.findall(r"(?:^|\W)(?:Items?|Ideas?)\W+((?:[^.\n]|\.(?=\d))*)", hdr_text):
            for i in re.findall(r"\bI-\d{3}\b", seg.split("Also logged")[0]):
                if i not in ideas:
                    ideas.append(i)
        # frase de veredito: paragrafo que comeca com **Verdict / **Status / **Veredito
        verdict = ""
        for i, l in enumerate(hdr):
            if re.match(r"^\W*\**(Verdict|Status|Veredito|Result)\b", l, re.I):
                para = [l]
                for l2 in hdr[i + 1:]:
                    if not l2.strip():
                        break
                    para.append(l2)
                verdict = clean(" ".join(para))
                break
        head_labels = labels_in(verdict) if verdict else []
        if not head_labels:
            head_labels = labels_in(hdr_text)
            if head_labels and not verdict:
                verdict = clean(" ".join(x for x in hdr if x.strip()))[:400]
        rh, dt = first_add_commit(f)
        pc = prereg.get(int(cycle.split("-")[0])) if cycle else ""
        pc = pc or ""
        cyc0 = cycle.split("-")[0] if cycle else ""
        hashes = ""
        if cyc0:
            for pat in ("HASHES%s.txt", "SHA256SUMS"):
                pth = "tools/cycle%s/" % cyc0 + (pat % cyc0 if "%" in pat else pat)
                if os.path.exists(pth):
                    hashes = pth
                    break
        seeds = seeds_of(text)
        alpha = ""  # nao extraido automaticamente (ambiguo: alfa pre-registrado vs. barra citada)

        def base(**kw):
            r = dict.fromkeys(COLUMNS, "")
            r.update(repo=REPO, case_id=cid, cycle=cycle, idea_id=";".join(ideas), family=fam,
                     seeds=seeds, prereg_commit=pc, result_commit=rh, date_utc=dt, alpha=alpha)
            r.update(kw)
            return r

        notes_extra = "; ".join(x for x in [dup, ("hashes: " + hashes) if hashes else ""] if x)
        # linha(s) de manchete
        if head_labels:
            for lab in head_labels:
                rows.append(base(cell="headline", label=lab, notes="; ".join(x for x in ["veredito: " + verdict[:400], notes_extra] if x)))
        else:
            rows.append(base(cell="headline", notes="; ".join(x for x in [("veredito: " + verdict[:400]) if verdict else "sem rotulo da casa na manchete", notes_extra] if x)))
        # secoes, tabelas, adendos
        sec = ""
        sec_cycle = cycle
        sec_date = dt
        in_add = False
        i = 0
        while i < len(lines):
            l = lines[i]
            if l.startswith("## ") or l.startswith("### "):
                sec = clean(l.lstrip("# "))
                in_add = bool(ADD_RE.match(l)) or bool(re.match(r"^#{2,3}\s+(Part [A-Z] — .*addendum)", l, re.I))
                sec_cycle = cycle
                sec_date = dt
                if in_add:
                    cm = re.search(r"cycles? (\d+)", l)
                    dm = re.search(r"(20\d\d-\d\d-\d\d)", l)
                    sec_cycle = cm.group(1) if cm else ""
                    sec_date = dm.group(1) if dm else ""
                    body = []
                    for l2 in lines[i + 1:]:
                        if l2.startswith("## ") or l2.startswith("### "):
                            break
                        body.append(l2)
                    btxt = clean(" ".join(x for x in body if x.strip() and not x.startswith("|")))
                    labs = labels_in(sec + " " + btxt[:500])
                    corr = next(("kryptos-case-files:%s:*" % t for c_, h_, t in CORR_TARGET if c_ == cid and h_ in sec), "")
                    rows.append(base(cell="addendum: " + sec[:80], cycle=sec_cycle, date_utc=sec_date or "",
                                     label=labs[0] if len(labs) == 1 else "",
                                     correction_of=corr, plants_hit="", plants_total="", nulls_hit="",
                                     nulls_total="", seeds="", result_commit=rh,
                                     notes="; ".join(x for x in ["adendo: " + btxt[:300],
                                                     ("rotulos citados: " + ",".join(labs)) if len(labs) > 1 else ""] if x)))
            if l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
                H = split_row(l)
                lab_idx = [k for k, h in enumerate(H) if re.search(r"label|verdict|status", h, re.I)]
                j = i + 2
                trs = []
                while j < len(lines) and lines[j].startswith("|"):
                    trs.append(lines[j])
                    j += 1
                if lab_idx:
                    li = lab_idx[-1]
                    hl = [clean(h).lower() for h in H]
                    data_start = next((k for k, h in enumerate(hl) if re.match(r"k4\b|.*(fits|hits|configs|entries|routes|cells|nulls|full-power|power|z_|null)", h)), 1)
                    data_start = max(1, data_start)
                    scope_cols = [k for k in range(data_start) if hl[k] == "scope"]
                    cell_cols = [k for k in range(data_start) if k not in scope_cols]
                    k4 = next((k for k, h in enumerate(hl) if h.startswith("k4")), None)
                    for r in trs:
                        C = split_row(r)
                        if len(C) != len(H):
                            continue
                        labs = labels_in(C[li])
                        cellname = " / ".join(clean(C[k]) for k in cell_cols if clean(C[k]))[:120]
                        stat = clean(H[k4]) if k4 is not None and num(C[k4]) else ""
                        val = num(C[k4]) if k4 is not None else ""
                        rows.append(base(cell=cellname, layout=" / ".join(clean(C[k]) for k in scope_cols)[:80],
                                         label=labs[0] if labs else "", cycle=sec_cycle if in_add else cycle,
                                         date_utc=(sec_date if in_add else dt) or "",
                                         plants_hit="", plants_total="", nulls_hit="", nulls_total="", seeds="",
                                         statistic=stat, value=val,
                                         notes="; ".join(x for x in ["secao: " + sec[:80],
                                                         "linha: " + " | ".join(clean(c) for c in C)[:300],
                                                         ("rotulos na celula: " + ",".join(labs)) if len(labs) > 1 else "",
                                                         ("rotulo nao-casa: " + clean(C[li])[:60]) if not labs else ""] if x)))
                i = j
                continue
            i += 1
    # caso 12: correcao da propria pista (secao 1, 'Correction (fact vs. inference)')
    rows.append(dict.fromkeys(COLUMNS, "") | dict(
        repo=REPO, case_id="12", cycle="13", family="Strips, periodic keys, and a correction to my own lead",
        cell="addendum: 1. Audit first: the 'strips' lead was over-read in cycle 12",
        correction_of="kryptos-case-files:10:*",
        result_commit=first_add_commit("case-file/12-strips-and-periodic-keys.md")[0],
        date_utc=first_add_commit("case-file/12-strips-and-periodic-keys.md")[1],
        notes="adendo: 'the strips were a 1990 disclosure device for the plaintext, not a documented step of the encryption' (caso 12, secao 1); corrige a pista do ciclo 12; alvo: hipotese S6 do caso 10 e a leitura de 'scrambled plain text' do ciclo 2"))
    rows.append(dict.fromkeys(COLUMNS, "") | dict(
        repo=REPO, case_id="101", cycle="109", family="closing the open cases of cycle 105",
        cell="addendum: Correction to cycle 105 (control generator)",
        correction_of="kryptos-case-files:97:*",
        result_commit=first_add_commit("case-file/101-cycle105-open-cases.md")[0],
        date_utc=first_add_commit("case-file/101-cycle105-open-cases.md")[1],
        notes="adendo no corpo do caso 101 (ciclo 109): o gerador de controles do ciclo 105 (caso 97) so cifrava Vigenere; as conclusoes do 105 seguem de pe; lacuna do CORRECTIONS.md apontada pela mesa da Voynich na revisao em 4404e21"))
    rows.append(dict.fromkeys(COLUMNS, "") | dict(
        repo=REPO, case_id="187", cycle="201", family="serial dependence rhythm panel",
        cell="addendum: Update (cycle 201, case 188): STAT-DISFAVOURED withdrawn",
        label="LOW-POWER",
        correction_of="kryptos-case-files:187:*",
        result_commit=first_add_commit("case-file/188-robustness-of-sat-open-period-disfavouring.md")[0],
        date_utc=first_add_commit("case-file/188-robustness-of-sat-open-period-disfavouring.md")[1],
        notes="atualizacao no cabecalho do caso 187 e veredito do caso 188: P 8, 13, 23 passam a LOW-POWER (model-sensitive), q_rev 0.090/0.081/0.096; lacuna do indice apontada pela mesa da Voynich na revisao de CORRECTIONS.md em 4404e21"))
    for r in rows:
        r["notes"] = HOUSE_PATH.sub("[caminho local omitido]", r["notes"])
        for cid_, pref, lab, flds, src in MANUAL:
            if r["case_id"] == cid_ and r["cell"].startswith(pref) and (lab is None or r["label"] == lab):
                r.update(flds)
                r["notes"] = (r["notes"] + "; " if r["notes"] else "") + "preenchido a mao: " + src
    w = csv.DictWriter(sys.stdout, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow(r)


if __name__ == "__main__":
    main()
