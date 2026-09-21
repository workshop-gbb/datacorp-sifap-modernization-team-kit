# Inventário do legado - [Nome da equipe]

> **Trilha:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Inventário**

**Primeiro artefato da Etapa 1: orientação estrutural, não uma análise de programa.**

| Campo | Valor |
|---|---|
| Público | Dupla responsável pelo inventário inicial |
| Data | 2026-09-10 (UTC) |
| Dupla responsável | [A ser preenchido pela equipe] |
| Etapa | Etapa 1 - Arqueologia, passo 1 |
| Diretório inspecionado | [01-archaeology/legacy-sifap/](legacy-sifap/) |
| Evidência | Nomes de arquivos e diretórios, extensões, localização e tamanhos dos arquivos em bytes |
| Status da medição | Verificada novamente em relação aos metadados do sistema de arquivos em 2026-09-10 (UTC) |
| Pré-requisito | Nenhuma leitura de arquivo individual antes do início, conforme presumido a partir do prompt; a confirmação explícita da equipe não foi coletada nesta execução |

> [!NOTE]
> Esta é a primeira análise e será revisada durante a leitura subsequente dos arquivos.
> Durante este início, nenhum conteúdo de arquivo legado foi aberto, incluindo documentação,
> programas, DDMs ou JCL. Nenhum arquivo legado foi modificado. Portanto, as evidências citam caminhos e
> metadados, não linhas de código-fonte. As finalidades prováveis e as prioridades de leitura são
> hipóteses, não comportamentos ou dependências confirmados.

## Estrutura de diretórios

```text
01-archaeology/legacy-sifap/
|-- adabas-ddms/
|-- legacy-docs/
`-- natural-programs/
```

**Contagem de diretórios: 4 incluindo a raiz, ou 3 subdiretórios.**
Não há diretórios mais profundos nem links simbólicos na árvore inspecionada.

| Diretório | Arquivos regulares diretos |
|---|---:|
| [legacy-sifap/](legacy-sifap/) | 2 |
| [adabas-ddms/](legacy-sifap/adabas-ddms/) | 6 |
| [legacy-docs/](legacy-sifap/legacy-docs/) | 7 |
| [natural-programs/](legacy-sifap/natural-programs/) | 25 |
| **Total** | **40** |

Todas as 40 entradas contadas abaixo são arquivos regulares. Duas estão diretamente sob a raiz;
38 têm exatamente um diretório intermediário. A profundidade não distingue um item
atípico único.

## Contagens de arquivos por tipo

A grafia e as letras maiúsculas e minúsculas das extensões foram preservadas. As finalidades prováveis abaixo refletem
apenas convenções gerais de formatos de arquivo; os conteúdos não foram verificados.

| Extensão | Contagem | Finalidade provável |
|---|---:|---|
| `.NSA` | 2 | Área de dados de parâmetros (PDA) do Natural |
| `.NSC` | 2 | Copycode do Natural |
| `.NSL` | 1 | Área de dados local (LDA) do Natural |
| `.NSN` | 5 | Código-fonte de subprograma Natural |
| `.NSP` | 12 | Código-fonte de programa Natural; a extensão, por si só, não distingue processamento em lote de processamento on-line |
| `.ddm` | 4 | Módulo de Definição de Dados que descreve uma visão do Adabas |
| `.docx` | 3 | Documentação em formato Word |
| `.jcl` | 2 | Linguagem de Controle de Jobs, comumente usada para execução em lote |
| `.md` | 8 | Documentação Markdown |
| `.txt` | 1 | Arquivo de texto simples; seu formato específico não foi verificado |
| **Total** | **40** | **10 extensões distintas** |

Nenhum arquivo `.cpy`, `.map`, `.NSM` ou `.NSD` foi encontrado. Essas contagens zero descrevem
apenas nomes de arquivos, não se as capacidades correspondentes existem no sistema.

Os 25 arquivos em `natural-programs/` incluem **22 membros de código-fonte/dados/copycode
Natural, 2 arquivos JCL e 1 arquivo Markdown**. Portanto, os 24 arquivos que não são de documentação
nesse diretório não devem ser todos descritos como programas Natural.

## Padrões de nomenclatura

Regra de agrupamento: para cada arquivo regular em toda a árvore, considerar seu nome-base,
remover sua extensão final, parar no primeiro `-`, `_` ou dígito e manter os
três primeiros caracteres do segmento inicial restante. Por exemplo,
`BATCHCON.NSP` torna-se `BAT` e `BUSINESS-RULES-2012.docx` torna-se `BUS`.
Nenhum conteúdo é usado, e cada arquivo pertence a exatamente um grupo.

A seguir estão **todos os 12 grupos com pelo menos dois arquivos**:

| Prefixo | Contagem | Hipótese |
|---|---:|---|
| `BAT` | 3 | Todos os nomes começam com `BATCH`; possíveis programas de entrada de processamento em lote, não pontos de entrada confirmados |
| `BUS` | 2 | Mesmo nome-base `BUSINESS-RULES-2012` em `.md` e `.docx`; equivalência e autoridade não verificadas |
| `CAD` | 3 | Desconhecido - investigar na próxima etapa |
| `CAL` | 3 | Desconhecido - investigar na próxima etapa |
| `ORI` | 2 | Mesmo nome-base `ORIGINAL-ARCHITECTURE-1997` em `.md` e `.docx`; equivalência e autoridade não verificadas |
| `PDA` | 2 | Prefixo convencional de área de dados de parâmetros, consistente com ambas as extensões `.NSA` |
| `REA` | 4 | Nomes `README.md` repetidos sugerem pontos de entrada da documentação em diferentes níveis de diretório |
| `REL` | 2 | Desconhecido - investigar na próxima etapa |
| `SIF` | 2 | Desconhecido - investigar na próxima etapa; ambos os arquivos têm a extensão `.jcl` |
| `SUB` | 2 | Prefixo convencional de subprograma, consistente com ambas as extensões `.NSN`; os chamadores são desconhecidos |
| `TEC` | 2 | Mesmo nome-base `TECHNICAL-MANUAL-SIFAP-2008` em `.md` e `.docx`; equivalência e autoridade não verificadas |
| `VAL` | 3 | Desconhecido - investigar na próxima etapa |

Esses grupos representam 30 arquivos. Os dez prefixos que aparecem uma única vez são `AUD`, `BEN`,
`CCA`, `CCV`, `CON`, `FDT`, `HOW`, `LDA`, `PAY` e `SOC`, um arquivo cada.
Isso totaliza 40 arquivos sem grupos sobrepostos.

Nenhum nome usa os prefixos literais `BN-`, `PG-` ou `PS-`. A ausência deles não
determina se existem papéis de processamento em lote, on-line ou de subprograma. Da mesma forma, prefixos
opacos como `CAD`, `CAL`, `REL` e `VAL` não devem ser expandidos para finalidades de negócio
sem que os arquivos sejam lidos posteriormente.

## Itens incomuns (três principais)

Estes são candidatos a investigação estrutural, não defeitos nem
mistérios de negócio confirmados. A seleção usa o maior tamanho global de arquivo, o maior
comprimento global de nome de arquivo e uma extensão única no diretório de dados.

| # | Caminho do arquivo, relativo à raiz inspecionada | Distinção observada | Investigação sugerida, em uma sessão de leitura posterior |
|---|---|---|---|
| 1 | [legacy-docs/ORIGINAL-ARCHITECTURE-1997.md](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md) | Maior arquivo de toda a árvore: **30,041 bytes**. Ele tem um correspondente `.docx` com o mesmo nome-base. | Verificar se os dois formatos descrevem o mesmo material e estabelecer sua procedência e autoridade; não presumir que qualquer um deles esteja atualizado. |
| 2 | [legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.docx](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.docx) | Nome de arquivo mais longo: **32 caracteres incluindo a extensão**; **27,362 bytes**. | Investigar a convenção de nomenclatura/versionamento com data e comparar com o arquivo Markdown de mesmo nome-base. Este é um documento, portanto os limites de nomes de membros Natural não se aplicam. |
| 3 | [adabas-ddms/FDT-150-BENEFICIARY.txt](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt) | O único arquivo `.txt`: **6,961 bytes**, ao lado de quatro arquivos `.ddm`. | Determinar o formato real do texto e se ele está relacionado a algum DDM. `FDT` sugere uma listagem de definição de campos, mas o número e o nome não comprovam um mapeamento de número de arquivo. |

## Ordem de leitura proposta

Esta é uma ordem provisória para leitura **futura**. Nenhuma etapa abaixo foi executada
como parte deste início.

1. **Identificar possíveis pontos de entrada de processamento em lote.** Começar com
   [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl) e
   [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl) para determinar quais
   membros eles realmente referenciam. Os nomes
   [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP),
   [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP) e
   [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP) os tornam candidatos,
   não alvos comprovados de qualquer um dos jobs. A numeração dos jobs não comprova a ordem de
   execução. Adiar a lógica detalhada dos programas até a análise de dados abaixo.
2. **Ler as definições de dados antes do código detalhado.** Revisar todos os quatro arquivos DDM:
   [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm),
   [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm),
   [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm) e
   [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm). Esta listagem alfabética
   é um critério de desempate neutro, não uma ordem de dependência. Incluir o incomum
   [arquivo de texto](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt) para determinar sua
   relação, se houver, com essas definições.
3. **Investigar possíveis membros compartilhados e relações entre nomes.** As extensões `.NSA`,
   `.NSL` e `.NSC` sugerem declarações ou código de suporte.
   [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA) compartilha `CALC` com
   os nomes de arquivo `CALC*`; [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA)
   compartilha `VAL` com os nomes `VAL*` e `SUBVAL*`. Tratar isso apenas como indicações de
   navegação. Ler as declarações e chamadas reais antes de registrar uma aresta.
4. **Reordenar os programas usando dependências verificadas.** Prosseguir pelos
   membros de processamento em lote confirmados e pelos grupos restantes `CAD*`, `CAL*`, `CONS*`, `REL*`,
   `SUB*` e `VAL*`. Usar
   [/map-dependencies](../.github/prompts/stage-archaeologist-map-dependencies.prompt.md)
   para rastrear referências reais e, em seguida, priorizar membros conectados.
   **O programa com mais conexões não pode ser identificado a partir de nomes de arquivos ou tamanhos.**
   Nenhuma correspondência de nome de arquivo aqui estabelece uma dependência `CALLNAT`, `INCLUDE` ou de área
   de dados.
5. **Ler a documentação como contexto, não como prova de comportamento.** Os guias na raiz,
   os READMEs dos diretórios e os documentos pareados em
   [legacy-docs/](legacy-sifap/legacy-docs/) podem apoiar a leitura subsequente.
   Conciliar quaisquer alegações com o comportamento observado no código-fonte. Usar
   [/extract-business-rules](../.github/prompts/stage-archaeologist-extract-business-rules.prompt.md)
   para a investigação posterior, programa por programa.

A equipe deve revisar essa ordem depois que os pontos de entrada e as dependências tiverem sido
rastreados. Este inventário não seleciona limites de modernização nem conclui a
descoberta da Etapa 1.

## Reprodução das medições

Execute estes comandos a partir da raiz do repositório com o GNU `find`. Eles enumeram
apenas metadados; nenhum deles abre o conteúdo de arquivos legados.

```bash
# Directory tree and total, including the inspected root.
find 01-archaeology/legacy-sifap -type d -print | LC_ALL=C sort
find 01-archaeology/legacy-sifap -type d -printf '.\n' | wc -l

# Total regular files and case-sensitive extension counts.
find 01-archaeology/legacy-sifap -type f -printf '.\n' | wc -l
find 01-archaeology/legacy-sifap -type f -printf '%f\n' |
  awk '{n=split($0,a,"."); e=(n>1 ? "." a[n] : "[none]"); c[e]++}
       END {for(e in c) print e, c[e]}' | LC_ALL=C sort

# Direct file counts and depth relative to the inspected root.
find 01-archaeology/legacy-sifap -type f -printf '%h\n' |
  LC_ALL=C sort | uniq -c
find 01-archaeology/legacy-sifap -type f -printf '%P\n' |
  awk -F/ '{c[NF-1]++} END {for(d in c) print d, c[d]}' | sort -n

# All prefix groups, including singletons.
find 01-archaeology/legacy-sifap -type f -printf '%f\n' |
  awk '{sub(/\.[^.]*$/, ""); split($0,a,/[-_0-9]/);
        p=substr(a[1],1,3); c[p]++}
       END {for(p in c) print p, c[p]}' | LC_ALL=C sort

# File sizes and filename lengths, ranked independently.
find 01-archaeology/legacy-sifap -type f -printf '%s\t%P\n' |
  LC_ALL=C sort -k1,1nr
find 01-archaeology/legacy-sifap -type f -printf '%f\t%P\n' |
  awk -F '\t' '{print length($1), $2}' | LC_ALL=C sort -k1,1nr

# A blank result confirms that the inspected tree contains no symlinks.
find 01-archaeology/legacy-sifap -type l -print
```

## Checklist de conclusão do início

- [x] Todos os diretórios são mostrados, com a inclusão da raiz declarada explicitamente.
- [x] Os totais de arquivos e extensões são conciliados e podem ser reproduzidos com `find`.
- [x] Pelo menos três padrões de nomenclatura são contados; 12 grupos repetidos são listados.
- [x] Exatamente três itens incomuns têm caminhos, evidências medidas e ações de acompanhamento.
- [x] A ordem de leitura proposta é justificada e explicitamente provisória.
- [x] Nenhum conteúdo de arquivo legado foi aberto ou modificado durante este início.

## Leitura subsequente do código-fonte

Em 2026-09-10, uma análise separada do código-fonte abrangeu todos os 24 arquivos da biblioteca e
os quatro DDMs, além do FDT. O início acima, baseado apenas em metadados, permanece como uma visão
inicial, não como evidência do comportamento dos programas ou da aprovação humana.

Consulte [reading-coverage.md](reading-coverage.md) para o registro completo por arquivo,
[business-rules-catalog.md](business-rules-catalog.md) para os candidatos em nível de bloco,
[program-data-dictionary.md](program-data-dictionary.md) para as declarações e
[data-map.md](data-map.md) para os campos do Adabas e as questões entre fontes.
[discovery-report.md](discovery-report.md) consolida o pacote e as
decisões restantes de H1.

### Continue lendo

| Anterior | Próximo |
|---|---|
| [Guia da Etapa 1](GUIDE.md)<br/><sub>Cronograma passo a passo.</sub> | [Catálogo de regras de negócio](business-rules-catalog.md)<br/><sub>Passo 2 - extrair regras após a leitura.</sub> |

<sub>[Voltar ao índice do kit](../README.md)</sub>
