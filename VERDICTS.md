# VERDICTS — tabela de veredictos (schema v1)

> **schema v1, acordado com voynich-case-files.** As colunas e as convenções abaixo são as mesmas nos dois repositórios, para que um possa auditar o outro com o mesmo leitor. Mudanças futuras entram como schema v2, nunca em silêncio.

`VERDICTS.csv` lista, para cada caso publicado em `case-file/`, o veredito de cada célula ou estrato que o próprio arquivo de caso reporta. **Campo que o arquivo de caso não declara fica vazio. Nada é inventado.** Esta é a primeira versão retroativa (ciclo 249); ela cobre os 235 arquivos de caso e tem muito campo vazio de propósito.

## Colunas (26, nesta ordem)

| coluna | conteúdo |
|---|---|
| `repo` | repositório de origem (`kryptos-case-files`) |
| `case_id` | número do caso. O número 100 existe duas vezes no repo, então viram `100a` (`100-feedback-key.md`) e `100b` (`100-hagelin-m209.md`). Casos 1–10 sem zero à esquerda |
| `cycle` | ciclo em que o caso foi feito (do título; se o título não diz, do PREREG citado); `a-b` quando o título cobre uma faixa |
| `idea_id` | item(ns) do IDEAS.md testados no caso, separados por `;`, quando o cabeçalho diz "Item(s)/Ideas" |
| `family` | família testada (título do caso, sem o número) |
| `cell` | célula/estrato. `headline` = veredito de manchete do caso; `addendum: <título>` = adendo; nas linhas de tabela, a(s) primeira(s) coluna(s) da linha |
| `layout` | onde a célula roda (direto, atrás do bank, all.bin…), quando a tabela tem coluna `scope` |
| `label` | rótulo exato como publicado (vocabulário abaixo). Vazio se a linha não traz rótulo do vocabulário |
| `plants_hit`, `plants_total` | plantas recuperadas / plantadas |
| `nulls_hit`, `nulls_total` | nulos com acerto / nulos rodados |
| `statistic`, `value` | estatística e valor de K4 quando a tabela traz um número simples |
| `p_rank` | p de postos (rank p). Vazio se não houver; p por aproximação normal fica só em `notes` |
| `seeds` | sementes registradas, como faixa `209816-209821` ou lista `a,b` se não forem contíguas |
| `code_sha256` | sha256 do código. **Vazio nesta versão**: os hashes do código ficam em `tools/cycleN/HASHESN.txt` / `SHA256SUMS` (o caminho vai em `notes`) |
| `prereg_commit` | commit **em `main`** que adicionou `tools/cycleN/PREREGN.md` |
| `result_commit` | commit **em `main`** que adicionou o arquivo de caso |
| `date_utc` | data ISO `AAAA-MM-DD` (UTC) do commit do arquivo de caso; nas linhas de adendo, a data do adendo quando o título traz uma |
| `correction_of` | `repo:case_id:cell` do que a linha corrige ou reclassifica; `*` = a célula exata não é nomeada no arquivo de caso |
| `notes` | texto de apoio: frase de veredito citada, seção, linha original da tabela, avisos |
| `alpha` | alfa do pré-registro |
| `multiplicity` | `Holm`, `BH`, `Westfall-Young` ou `none`, com a família entre parênteses se conhecida, ex. `Holm(65 cells)` |
| `power` | poder no ponto de planta casado, quando existe portão de poder |
| `informative_frac` | fração de unidades informativas |

Os SHAs de commit são os de `main` (publicados pela Firefly). Os SHAs "locais" citados dentro de alguns arquivos de caso mudam na publicação, porque `git am` regrava o committer; o conteúdo é o mesmo (os adendos do caso 195 mostram um desses mapas).

## Vocabulário de rótulos

Da casa: `EXACT-EXCL`, `NO-SIGNAL`, `NOT TESTABLE`, `FRONTEIRA`, `VERIFIED`, `LOW-POWER`, `INSUFFICIENT-DISCRIMINATION`, `NO-DISCRIMINATION`, `STAT-DISFAVOURED`, `STRUCTURAL MULTIPLICITY`, `NOT UNUSUAL`, `DISCRIMINATING`, `COSTLY`, e os compostos `NO-SIGNAL-FRONTEIRA` e `INSUFFICIENT-DISCRIMINATION-FRONTEIRA`.
Combinados com a Voynich: `DRIFT`, `NO DRIFT DETECTED`, `HALF-BOUNDARY`, `SHARED`, `UNRESOLVED`, `PROVISIONAL`, `REPLICATED`, `NOT REPLICATED`, `EXCLUDED`, `CONFIRMED`.

## Como foi extraído (e o que fica vazio)

- Gerador: `tools/verdicts_build.py` (roda na raiz do repo e imprime o CSV). Validador: `tools/verdicts_check.py` (colunas, vocabulário, ids de caso existentes, formatos, commits com `--git`). Desde 2026-12-10 ele também valida o `VERDICTS.csv` de `voynich-case-files`: as checagens do schema v1 são as mesmas, e o que é próprio de cada repo (nome na coluna `repo`, onde ficam os arquivos de caso, padrão do `case_id`, sufixo de letra em número repetido, cobertura) fica num perfil, escolhido automaticamente ou com `--repo kryptos-case-files|voynich-case-files`. Rodar na raiz do repo a validar. No repo da Voynich a cobertura (todo arquivo de caso com linha) sai só como nota, porque o `VERDICTS.md` dela declara partes ainda não incluídas. Testes: `python3 tools/test_verdicts_check.py`.
- **Linha `headline`:** uma por rótulo do vocabulário achado no parágrafo `Verdict`/`Status` do cabeçalho (ou, se não houver, no cabeçalho). Caso com vários rótulos na manchete gera várias linhas `headline`, cada uma com a frase de veredito inteira em `notes`. Casos antigos (os primeiros) não usam o vocabulário atual: ficam com `label` vazio e a frase de status em `notes`.
- **Linhas de tabela:** toda tabela de caso com coluna `label`/`verdict`/`status` vira uma linha por linha da tabela. `label` só recebe um rótulo do vocabulário; se a célula traz outro texto, ele vai em `notes` (`rotulo nao-casa`).
- **Adendos e errata:** cada seção "Addendum/Errata" vira uma linha `addendum: …`. `correction_of` só é preenchido nos adendos que **corrigem ou reclassificam** algo; a lista foi curada à mão lendo cada adendo (ver `CORRECTIONS.md`). Adendos que apenas confirmam (recontagens da mesa da Voynich, por exemplo) ficam sem `correction_of`.
- **Plantas, nulos, p de postos, sementes:** preenchidos **à mão** para os casos 225–234 (ciclos 239–248), cada valor citado do próprio arquivo e marcado em `notes` com `preenchido a mao`. As sementes vêm também das linhas `Seeds …` dos casos que as têm. Para os casos antigos esses campos ficam vazios: os arquivos antigos reportam plantas e nulos em prosa de formatos demais para extrair sem arriscar atribuição errada.
- `alpha`, `multiplicity`, `power`, `informative_frac` e `code_sha256` estão vazios na versão retroativa. Preencher é trabalho de curadoria caso a caso, e de agora em diante cada ciclo novo já deve trazê-los.
- O CSV não muda nenhum veredito. Se uma linha divergir do arquivo de caso, vale o arquivo de caso, e a divergência é um erro desta tabela (abra em `CORRECTIONS.md`).

## Manutenção (cada ciclo novo)
1. Adicione os valores declarados do caso novo (plantas, nulos, sementes, p de postos) na lista `MANUAL` de `tools/verdicts_build.py`, **só se estiverem escritos no arquivo de caso**.
2. `python3 tools/verdicts_build.py > VERDICTS.csv` e `python3 tools/verdicts_check.py --git`.
3. O CI falha se um arquivo de caso novo não tiver nenhuma linha no CSV. No ciclo em que o caso nasce, `result_commit` fica vazio (o SHA publicado só existe depois do `git am` da Firefly); o ciclo seguinte regenera o CSV e o preenche.
