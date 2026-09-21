# Dicionário de declarações Natural

> **Caminho:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Declarações**

**Nomes de variáveis, formatos, tamanhos e contexto de declaração de cada membro Natural fornecido.**

Data: 2026-09-10. Este é um auxílio de leitura, não uma fonte substituta nem um
esquema proposto. Cada formato inclui seu tamanho/escala declarado; `/1:n` denota
um array. `L` é lógico. Os comentários originais e o aninhamento das views
permanecem autoritativos nos intervalos `DEFINE DATA` vinculados. Quando não há
comentário específico, o campo é mantido como campo de trabalho, em vez de receber
um significado de negócio inventado.

## Conjuntos de declarações repetidas

Esses conjuntos apenas abreviam este documento: eles não acrescentam abstrações
de código nem implicam armazenamento compartilhado em tempo de execução. A seção
local de cada membro nomeia os conjuntos que ele declara.

### Audit work fields

Declarados em BATCHPGT, BATCHCON, CADBENEF, CADDEPEN, CADPROG, CALCCORR e
CONSBENF. Contrato obrigatório/comentado:
[CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L36), 36-43.

| Variável | Formato | Papel declarado |
|---|---|---|
| #AUD-ACTION | A2 | Ação de entrada |
| #AUD-ENTITY | A4 | Tipo de entidade de entrada |
| #AUD-ID | A15 | Chave da entidade de entrada |
| #AUD-CPF | A11 | CPF afetado ou em branco |
| #AUD-DESCR | A80 | Descrição de entrada |
| #AUD-SEQ | N15 | Campo de trabalho de sequência |
| #AUD-TIMN | N7 | Campo de trabalho de horário |

### Shared CPF work fields

Declarados em CADDEPEN e SUBVALCP, usados pelo corpo incluído de CCVALCPF.
Contrato obrigatório/comentado: [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L19), 19-30.

```text
A11: #CPF-STR
L: #CPF-OK, #CPF-EQUAL
N1/1:11: #CPF-DIG
N5: #CPF-SUM, #CPF-QUOT
N2: #CPF-REMAIN, #CPF-WEIGHT, #CPF-IDX
N1: #CPF-DV1, #CPF-DV2
```

Os comentários identificam campos de entrada, saída e trabalho do algoritmo; nenhum DDM é acessado.

### Inline CPF arithmetic fields

As declarações a seguir ocorrem separadamente em CADBENEF, VALBENEF e VALDOCS.
Não se presume que seus algoritmos sejam equivalentes ao CCVALCPF.

```text
N1/1:11: #DIG
N5: #SUM
N3: #REMAIN
N1: #DV1, #DV2
N2: #WEIGHT, #I
```

## Áreas de dados importadas

### PDAVALID.NSA

Fonte: [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43), 43-57.
A ordem faz parte do contrato de parâmetros.

| Variável | Formato | Comentário / direção |
|---|---|---|
| #PV-TYPE-DOC | A1 | IN, C=CPF, N=NIS/PIS/PASEP |
| #PV-CPF | A11 | IN, CPF sem máscara/preenchido à esquerda |
| #PV-NIS | A11 | IN, NIS sem máscara |
| #PV-COD-RETURN | N4 | OUT, zero significa válido |
| #PV-MSG | A60 | OUT, em branco quando válido |
| #PV-IND-SPECIAL | A1 | OUT, S=especial, N=comum |

### PDACALC.NSA

Fonte: [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L49), 49-79.
O cabeçalho lista mais retornos possíveis do que cada rotina chamada realmente implementa.

| Variável | Formato | Comentário / direção |
|---|---|---|
| #PC-CPF | A11 | IN, CPF sem máscara |
| #PC-COD-PROGRAM | A4 | IN, código do programa |
| #PC-PERIOD | N6 | IN, YYYYMM |
| #PC-COD-REGION | A2 | IN, região |
| #PC-FAMILY-INCOME | P9.2 | IN, renda declarada |
| #PC-QTY-DEPEND | N2 | IN, quantidade de dependentes ativos |
| #PC-AGE | N3 | IN, anos completos conforme o comentário; consumidores podem recalcular |
| #PC-STAT-BENEF | A1 | IN, A/S/C/I/D |
| #PC-AMT-BASE | P9.2 | IN, valor-base |
| #PC-AMT-GROSS | P9.2 | OUT, bruto |
| #PC-AMT-DISC | P9.2 | OUT, descontos |
| #PC-AMT-BONUS | P9.2 | OUT, bônus |
| #PC-AMT-NET | P9.2 | OUT; a fórmula do cabeçalho precisa ser comparada com o cálculo real |
| #PC-TYPE-PAYMENT | A1 | OUT, N/D/T conforme o comentário |
| #PC-COD-RETURN | N4 | OUT, zero significa OK |
| #PC-MSG | A60 | OUT, em branco quando OK |

### LDASIFAP.NSL

Fonte: [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L32), 32-107.
Todos os 24 campos declarados são mantidos, incluindo variáveis de trabalho e importações não utilizadas.

| Variáveis | Formato | Comentário / valor inicializado |
|---|---|---|
| #L-TAB-REGION-FACTOR | N3.4/1:27 | Fatores de região, 27 valores iniciais |
| #L-TAB-REGION-UF | A2/1:27 | Rótulos de região para UF, incluindo ZZ reservado |
| #L-INCOME-BAND | P9.2/1:5 | 300, 600, 1000, 1500, 9999.99 |
| #L-BAND-FACTOR | N3.4/1:5 | 1, .85, .70, .55, .40 |
| #L-CONTRIB-BAND | P9.2/1:4 | 500, 1000, 2000, 9999.99 |
| #L-CONTRIB-RATE | N3.2/1:4 | .03, .05, .07, .09 |
| #L-VALID-UF | A2/1:27 | 27 códigos de estado/DF |
| #L-DAYS-MONTH | N2/1:12 | Durações dos meses; fevereiro=29 |
| #L-DT-TODAY | N8 | Valor de trabalho YYYYMMDD |
| #L-YEAR, #L-PERIOD-YEAR | N4 | Valores de trabalho de data/período |
| #L-MONTH, #L-DAY, #L-PERIOD-MONTH | N2 | Valores de trabalho de data/período |
| #L-PERIOD | N6 | YYYYMM |
| #L-AA-SHORT | N2 | Ano curto histórico |
| #L-CENTURY-WINDOW | N2 | INIT 50 |
| #L-EXPANDED-YEAR | N4 | Campo de trabalho de ano expandido |
| #L-AMT-TEMP | P13.2 | Intermediário monetário conforme o comentário |
| #L-MSG | A78 | Mensagem padrão |
| #L-COD-RETURN | N4 | Campo de trabalho de retorno |
| #L-I, #L-J, #L-K | N2 | Índices gerais de trabalho |

## Declarações locais e explícitas de parâmetros

Cada variável `#` no intervalo de declaração vinculado está listada diretamente
ou em um conjunto repetido/importado nomeado acima. Os campos de view são
enumerados separadamente abaixo.

### BATCHPGT.NSP

Fonte: [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L27), 27-156.
Importa localmente todas as três áreas de dados e declara o conjunto de trabalho de auditoria.
Os comentários agrupam contadores, acumuladores monetários, campos de cálculo, tabelas
regionais/de renda, controle de lote e registros de trabalho.

```text
N8: #QTY-PROCESSED, #QTY-ERRS, #QTY-IGNORED, #QTY-GENERATED, #QTY-REJECT, #DT-TODAY, #NUM-BATCH
P13.2: #AMT-TOT-GROSS, #AMT-TOT-DISC, #AMT-TOT-NET, #AMT-TOT-BONUS
N6: #PERIOD, #SEQ-BATCH
A6: #PERIOD-A
N2: #MONTH, #NUM-DEPEND, #COD-REGION, #J
N4: #YEAR, #YEAR-BIRTH, #QTY-REMAIN
P9.2: #AMT-BASE, #AMT-BENF, #AMT-GROSS, #AMT-DISC, #AMT-NET, #AMT-BONUS, #AMT-13, #INCOME
N11: #AMT-TEMP
N3.4: #FACTOR-REGION, #FACTOR-FAMILY, #FACTOR-INCOME, #FACTOR-AGE, #FACTOR-ADJUST
N3: #AGE
A1: #TYPE-PROG, #TYPE-PAYMENT, #STAT-PROG
L: #ERR-CALC
N15: #SEQ-PAYMENT
A120: #MSG-LOG, #LOG-ERR
A11: #CPF-PREV
A17: #KEY-CPF-PERIOD
A15: #SEQ-PAYMENT-A
A9: #AMT-NET-A
N9: #QTY-QUOT
N3.4/1:27: #TAB-REGION
P9.2/1:5: #INCOME-BAND
N3.4/1:5: #BAND-FACTOR
A240: #REC-EXTRACT
```

### BATCHCON.NSP

Fonte: [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L20), 20-103.
Importa LDASIFAP e declara campos de trabalho de auditoria. Os campos CNAB são
segmentos de um registro de 240 caracteres; a entrada de nome de arquivo é um
rótulo, não uma vinculação.

```text
A240: #REC-CNAB
A3: #CNAB-BANK
A4: #CNAB-BATCH
A1: #CNAB-TYPE-REC
A11: #CNAB-CPF
A15: #CNAB-AMT, #AMT-STR
A8: #CNAB-DT-PAYMENT
A2: #CNAB-COD-RETURN, #COD-RETURN
A10: #CNAB-NUM-DOC
N6: #PERIOD, #HR-CURRENT
A6: #PERIOD-A
N8: #DT-TODAY, #QTY-READ, #QTY-RECONCILED, #QTY-DIVERGENT, #QTY-NOT-FOUND, #QTY-AUDIT, #DT-PAYMENT-WK
N7: #TIMN-AUX
A60: #FILE-RETURN, #AMT-PREV-STR, #AMT-NEW-STR
N11: #CPF-NUM
P9.2: #AMT-RETURN, #AMT-PAYMENT-SIFAP, #DIFF
N15: #AMT-CENT, #NUM-PAYMENT, #SEQ-AUDIT
L: #FOUND
A80: #MSG
N2: #I
```

### BATCHREL.NSP

Fonte: [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L22), 22-78.
Importa LDASIFAP. Arrays de cinco posições são totais por região/status; campos
locais de paginação coexistem com a formatação para impressão. Os intermediários
de arredondamento diferem em escala.

```text
N6: #PERIOD
N8: #DT-TODAY, #QTY-OVERALL
P13.2/1:5: #TOT-REGION-GROSS, #TOT-REGION-DISC, #TOT-REGION-NET, #TOT-STS-GROSS
N8/1:5: #QTY-REGION, #QTY-STS
A15/1:5: #NAME-REGION, #NAME-STS
P15.2: #TOT-OVERALL-GROSS, #TOT-OVERALL-DISC, #TOT-OVERALL-NET
N2: #IDX-REGION, #COD-REGION, #IDX-STS, #I, #LINE, #MAX-LINES
A1: #STATUS
L: #FOUND
A132: #LINE-REPORT
N4: #PAGE
P13.2: #AMT-ROUND
N15: #AMT-TEMP
```

### CADBENEF.NSP

Fonte: [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L13), 13-104.
Importa PDAVALID; declara campos de trabalho de auditoria e campos aritméticos
inline de CPF. Os campos de tela não são idênticos ao conjunto salvo durante
as atualizações.

```text
N11: #CPF, #NIS
A60: #NAME, #MSG
N8: #DT-BIRTH, #CEP, #DT-TODAY
A1: #SEX, #STATUS, #OPER, #RESULT
A80: #ADDRESS
A40: #CITY
A2: #UF
A15: #PHONE, #RG
N4: #COD-PROG, #YEAR-CURRENT, #YEAR-BIRTH
P9.2: #FAMILY-INCOME
N2: #NUM-DEPEND, #COD-REGION, #QTY-ERRS
N3: #AGE
L: #ERR, #CPF-VALID, #FOUND
A60/1:10: #MSG-ERR
A11: #CPF-STR
```

### CADDEPEN.NSP

Fonte: [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L12), 12-82.
Importa LDASIFAP e declara os conjuntos de trabalho de auditoria/CPF compartilhado.
As entradas de documento e sexo são mantidas, embora o bloco de persistência não as salve.

```text
N11: #CPF-HOLDER, #CPF-DEPEND
A11: #CPF-HOLDER-STR, #CPF-DEPEND-STR
A60: #NAME-DEPEND, #MSG
N8: #DT-BIRTH-DEPEND
A2: #RELATION
A15: #DOC-DEPEND
A1: #SEX-DEPEND, #STAT-BENEF, #COUNT
N2: #NUM-DEPEND, #IDX
L: #FOUND, #ERR
```

### CADPROG.NSP

Fonte: [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L12), 12-72.
Importa LDASIFAP e declara trabalho de auditoria. Os campos monetários locais são
mais largos que os campos de view `P7.2` correspondentes; o K local é distinto
do FACTOR-K do DDM.

```text
N4: #COD-PROG
A4: #COD-PROG-A
A60: #NAME-PROG, #MSG
A1: #TYPE, #STATUS, #OPER
P9.2: #AMT-BASE, #MAX-INCOME, #AMT-CALC
A5: #COD-ELIG
N8: #DT-START, #DT-END
N3: #AGE-MIN, #AGE-MAX
N3.4: #FACTOR-ADJUST
N5.6: #FACTOR-K
L: #FOUND
```

### CALCBENF.NSN

Fonte: [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L16), 16-93.
Importa PDACALC como parâmetros e LDASIFAP localmente. As variáveis locais incluem
valores de cálculo separados, conversão numérica de CPF e duas tabelas de fatores.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N6: #PERIOD
N2: #MONTH, #NUM-DEP, #COD-REGION, #J
N4: #YEAR, #YEAR-BIRTH
N3: #AGE
P9.2: #AMT-BASE, #AMT-BENF, #AMT-GROSS, #AMT-DISC, #AMT-NET, #AMT-BONUS, #AMT-13, #AMT-TOTAL, #INCOME
N3.4: #FACTOR-REGION, #FACTOR-FAMILY, #FACTOR-INCOME, #FACTOR-AGE, #FACTOR-ADJUST
A4: #COD-PROG
A1: #TYPE-PROG, #STATUS-BENEF, #TYPE-PAYMENT
A78: #MSG
L: #ERR
N8: #DT-TODAY, #DT-BIRTH
N3.4/1:27: #TAB-REGION
P9.2/1:5: #INCOME-BAND
N3.4/1:5: #BAND-FACTOR
```

### CALCCORR.NSP

Fonte: [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L12), 12-82.
Importa PDAVALID/LDASIFAP e declara trabalho de auditoria. A tabela bidimensional
ano/mês é separada da tabela unidimensional de IPCA declarada.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N6: #PERIOD-START, #PERIOD-END, #PERIOD-CURRENT
N8: #DT-TODAY
P9.2: #AMT-ORIG, #AMT-CORR, #AMT-DIFF
P11.2: #AMT-TOTAL-CORRECTION
N5.6: #INDEX-ACCUM
N3.6: #INDEX-MONTH
N2: #MONTH-REF, #K, #MONTH-C
N4: #YEAR-REF, #YEAR-C
N5: #QTY-REC
A60: #MSG
N3.6/1:12: #IPCA-TAB
N4/1:10: #YEAR-TAB
N3.6/1:10,1:12: #IPCA-YEAR
```

### CALCDSCT.NSP

Fonte: [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L12), 12-57.
Importa LDASIFAP. O `#TYPE-DISC (A1)` local recebe o `TYPE-DISC (A3)` mais largo da view.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N15: #NUM-PAYMENT
P9.2: #AMT-GROSS, #AMT-TOTAL-DISC, #AMT-DISC-ITEM, #AMT-MAX-DISC
P3.2: #PCT-DISC
A1: #TYPE-DISC
N2: #NUM-DISC, #INDEX, #K
N8: #DT-TODAY
L: #FOUND
N6: #PERIOD
A60: #MSG
P9.2/1:4: #BAND-CONTRIB
N3.2/1:4: #RATE-CONTRIB
```

### VALELEG.NSN

Fonte: [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L15), 15-66.
Importa PDACALC como parâmetros e LDASIFAP localmente. Os motivos são um array;
a mensagem retornada considera apenas o primeiro motivo na rejeição.

```text
A11: #CPF-STR
A4: #COD-PROG
L: #ELIGIBLE, #ELIG-OK
A60/1:10: #REASON
N2: #QTY-REASON, #NUM-DEP, #COD-REGION, #I
N3: #AGE, #AGE-MIN, #AGE-MAX
N4: #YEAR-BIRTH, #YEAR-CURRENT
P9.2: #INCOME
A5: #COD-ELIG
A1: #TYPE-PROG, #STATUS-BENEF, #DOCS-OK, #STAT-PROG
P7.2: #MAX-INCOME
A78: #MSG
```

### VALBENEF.NSN

Fonte: [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15), 15-71.
Importa LDASIFAP e declara campos aritméticos inline de CPF. Os parâmetros
explícitos, em ordem, são listados separadamente dos locais.

| Parâmetro | Formato | Direção / comentário |
|---|---|---|
| #CPF-STR | A11 | IN |
| #NAME | A60 | IN |
| #DT-BIRTH | N8 | IN |
| #SEX | A1 | IN |
| #UF | A2 | IN |
| #CEP | N8 | IN; nenhuma validação encontrada no corpo |
| #STATUS | A1 | IN |
| #RESULT | A1 | OUT V/I |
| #QTY-ERRS | N2 | OUT |
| #MSG-ERR | A60/1:10 | OUT |

```text
A11: #CPF
L: #UF-OK, #CPF-VALID, #DT-VALID, #NAME-VALID, #ALL-EQUAL, #HAS-SPACE
N4: #YEAR, #YEAR-CURRENT
N2: #MONTH, #DAY, #POS
N2/1:12: #DAYS-MONTH
A60: #NAME-TEMP
A1: #CHAR
A2/1:27: #UF-TAB
```

### VALDOCS.NSP

Fonte: [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L14), 14-52.
Importa PDAVALID e declara campos aritméticos inline de CPF. CTPS e título de
eleitor são entradas sem verificações no corpo fornecido.

```text
N11: #CPF, #NIS
A15: #RG, #CTPS
A12: #TITLE
A1: #RESULT
A60/1:5: #MSG
N2: #QTY-ERRS, #RG-LEN
L: #CPF-OK, #RG-OK, #DOC-SPECIAL-OK
A3: #PREFIX-CPF
A11: #CPF-STR
A3/1:8: #PREFIX-SPECIAL
```

### SUBVALCP.NSN and SUBVALNI.NSN

SUBVALCP importa PDAVALID como parâmetros e declara exatamente o conjunto de
trabalho de CPF compartilhado: [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28), 28-42.

SUBVALNI também importa PDAVALID; todos os locais são apresentados a seguir:
[SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38), 38-50.

```text
A11: #NIS-STR
N1/1:11: #NIS-DIG
N1/1:10: #NIS-WEIGHT  (INIT 3,2,9,8,7,6,5,4,3,2)
N5: #NIS-SUM, #NIS-QUOT
N2: #NIS-REMAIN, #NIS-IDX
N1: #NIS-DV
```

### CONSBENF.NSP

Fonte: [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L18), 18-104.
Importa PDAVALID/LDASIFAP e declara trabalho de auditoria. A fonte marca MAX-HIST
como obsoleto; os arrays de histórico ainda são mantidos neste inventário de declarações.

```text
N11: #CPF-SEARCH, #NIS-SEARCH, #CPF-NUM
A1: #TYPE-SEARCH
A11: #CPF-A11, #CPF-STR
A14: #CPF-MASK
A80: #ADDRESS
A60: #MSG
A15: #STATUS-DESCR
N3: #I, #MAX-HIST, #QTY-HIST
N6/1:12: #HIST-PERIOD
P9.2/1:12: #HIST-GROSS, #HIST-NET
A1/1:12: #HIST-STS, #HIST-TYPE
A3: #CPF-P1, #CPF-P2, #CPF-P3
A2: #CPF-P4
```

### RELPGT.NSP

Fonte: [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L17), 17-72.
Importa LDASIFAP. Os comentários separam filtros, paginação, totais e separadores de impressão.

```text
N6: #PERIOD-START, #PERIOD-END
N4: #COD-PROG-FILTER, #PAGE
A4: #COD-PROG-A4, #PROG-PREV
N8: #DT-TODAY, #QTY-REC, #QTY-SUB
N2: #LINE, #MAX-LINES
P13.2: #TOT-GROSS, #TOT-DISC, #TOT-NET, #TOT-BONUS, #SUB-GROSS, #SUB-NET
A30: #NAME-BENEF
A2: #UF-BENEF
A14: #CPF-MASK
A11: #CPF-STR
A8: #TYPE-DESCR, #STATUS-DESCR
A100: #SEP-100
A80: #SEP-DASH80, #SEP-EQUAL80
```

### RELAUDIT.NSP

Fonte: [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L18), 18-66.
Importa LDASIFAP. A saída é T=screen/I=printer conforme o comentário; os contadores
incluem rótulos separados de consulta e reconciliação cujo significado de negócio é controverso.

```text
N8: #DT-START, #DT-END, #DT-TODAY, #QTY-TOTAL, #QTY-DISPLAYED, #QTY-FILTERED, #QTY-DAY, #QTY-INSERT, #QTY-UPDATE, #QTY-QUERY, #QTY-RECONCIL, #QTY-DIVERG, #QTY-OTHERS
A2: #ACTION-FILTER
A8: #USER-FILTER, #HR-FORMAT
A4: #TABLE-FILTER
A1: #TYPE-OUTPUT
N4: #PAGE
N2: #LINE, #MAX-LINES, #I
A20: #ACTION-DESCR
A6: #HR-STR
A100: #SEP-100
A120: #SEP-120
```

## Views declaradas

O [mapa de dados Adabas](data-map.md) fornece o formato DDM exato, o tamanho,
o marcador de armazenamento e o comentário de cada campo listado. Os intervalos
de fonte abaixo identificam o subconjunto declarado e o aninhamento do programa;
estas são declarações, não arestas de acesso. Os formatos normalizados dos campos
correspondem aos campos DDM listados; formatos locais de entrada/trabalho podem
diferir, conforme mantido acima. Esta comparação não é prova de compilação.

### BENEFICIARY-V, VIEW OF BENEFIC

| Membros / evidência da declaração | Subconjunto de campos declarado | Contexto do grupo |
|---|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L32), 32-42; [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L20), 20-30 | NUM-CPF, FULL-NAME, DT-BIRTH, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, COD-REGION, UF, NUM-NIS | Declarações de view plana |
| [CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L16), 16-36 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, STREET-ADDRESS, DISTRICT, CITY, UF, CEP, PHONE-MOBILE, RG-NUMBER, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, DT-REGISTRATION, DT-LAST-UPDATE, COD-REGION, NUM-NIS | GRP-ADDRESS contém rua/bairro/cidade/UF/CEP |
| [CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L15), 15-26 | NUM-CPF, FULL-NAME, STAT-BENEFICIARY, QTY-DEPEND, NAME-DEPEND, DT-BIRTH-DEPEND, RELATION, CPF-DEPEND, STAT-DEPEND, IND-DISABILITY | GRP-DEPEND 1:10 contém os seis últimos campos |
| [BATCHREL](legacy-sifap/natural-programs/BATCHREL.NSP#L37), 37-40 | NUM-CPF, COD-REGION, UF | View plana |
| [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L30), 30-34 | NUM-CPF, FULL-NAME, STAT-BENEFICIARY, UF | View plana |
| [VALELEG](legacy-sifap/natural-programs/VALELEG.NSN#L19), 19-31 | NUM-CPF, FULL-NAME, DT-BIRTH, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, UF, COD-REGION, NUM-NIS, IND-DOCS-OK | GRP-ADDRESS contém UF/COD-REGION |
| [VALBENEF](legacy-sifap/natural-programs/VALBENEF.NSN#L30), 30-38 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, UF, CEP, STAT-BENEFICIARY | GRP-ADDRESS contém UF/CEP; sem acesso no corpo |
| [VALDOCS](legacy-sifap/natural-programs/VALDOCS.NSP#L18), 18-24 | NUM-CPF, FULL-NAME, RG-NUMBER, UF, IND-DOCS-OK | GRP-ADDRESS contém UF; sem acesso no corpo |
| [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L22), 22-40 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, STREET-ADDRESS, NUMBER, DISTRICT, CITY, UF, CEP, COD-REGION, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, NUM-NIS, DT-REGISTRATION | GRP-ADDRESS contém os campos de rua até região |
| [RELPGT](legacy-sifap/natural-programs/RELPGT.NSP#L33), 33-37 | NUM-CPF, FULL-NAME, UF | GRP-ADDRESS contém UF |

### PROGRAM-V, VIEW OF SOCPROG

| Membros / evidência da declaração | Subconjunto de campos declarado |
|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L59), 59-65 | COD-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, FACTOR-ADJUST, STAT-PROGRAM, MAX-PERCAP-INCOME |
| [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L45), 45-50 | COD-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, FACTOR-ADJUST, STAT-PROGRAM |
| [VALELEG](legacy-sifap/natural-programs/VALELEG.NSN#L33), 33-42 | COD-PROGRAM, NAME-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, COD-ELIGIBILITY, STAT-PROGRAM, MAX-PERCAP-INCOME, AGE-MIN, AGE-MAX |
| [CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L15), 15-27 | COD-PROGRAM, NAME-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, COD-ELIGIBILITY, DT-CREATION, DT-CLOSURE, STAT-PROGRAM, MAX-PERCAP-INCOME, AGE-MIN, AGE-MAX, FACTOR-ADJUST |

### PAYMENT-V, VIEW OF PAYMENT

| Membros / evidência da declaração | Subconjunto de campos declarado | Contexto do grupo |
|---|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L44), 44-57 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS, NUM-BATCH, SEQ-BATCH | View plana |
| [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L32), 32-43; [RELPGT](legacy-sifap/natural-programs/RELPGT.NSP#L20), 20-31 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS | Mesmo conjunto de campos; a ordem na fonte difere |
| [BATCHREL](legacy-sifap/natural-programs/BATCHREL.NSP#L25), 25-35 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS | Sem campo de data de geração |
| [BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L23), 23-34 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-NET, STAT-PAYMENT, DT-GENERATION, DT-CREDIT, COD-BANK, COD-BANK-RETURN | View plana |
| [CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L16), 16-27 | NUM-PAYMENT, NUM-CPF, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, AMT-CORR, DT-CORR, IND-CORR | View plana |
| [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L15), 15-28 | NUM-PAYMENT, NUM-CPF, AMT-GROSS, AMT-DISC-TOTAL, YEAR-MONTH-REF, TYPE-DISC, AMT-DISC, PCT-DISC, DT-START-DISC, DT-END-DISC, NUM-CASE | GRP-DISC 1:8 contém os seis últimos campos |
| [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L42), 42-51 | NUM-PAYMENT, NUM-CPF, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, STAT-PAYMENT, TYPE-PAYMENT, DT-GENERATION | View plana |

### AUDIT-V, VIEW OF AUDIT

Os sete chamadores do copycode de auditoria declaram este conjunto tipado comum:

```text
N15: NUM-AUDIT
N8: DT-EVENT
N6: HR-EVENT
N14: TS-EVENT
A2: COD-ACTION
A8: COD-MODULE, USR-EVENT
A80: DESCR-ACTION
A4: TYPE-ENTITY
A15: ID-ENTITY
A11: NUM-CPF-AFFECTED
A16: NAME-JOB-BATCH
A1: STAT-BATCH
```

Evidência: [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L68), 68-81;
[BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L36), 36-51;
[CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L39), 39-52;
[CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L29), 29-42;
[CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L30), 30-43;
[CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L30), 30-43;
[CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L54), 54-67.
BATCHCON declara adicionalmente `AMT-PREV` e `AMT-NEW`, ambos `A60`.

RELAUDIT tem um subconjunto diferente: `NUM-AUDIT N15`, `DT-EVENT N8`, `HR-EVENT N6`,
`USR-EVENT A8`, `COD-ACTION A2`, `TYPE-ENTITY A4`, `ID-ENTITY A15`,
`AMT-PREV A60`, `AMT-NEW A60`, `DESCR-ACTION A80`:
[RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L21), 21-31.

## Membros sem DEFINE DATA

CCAUDIT e CCVALCPF usam as declarações do membro que os inclui; seus exemplos
comentados de campos obrigatórios não são áreas de dados compiladas independentes.
Ambos os corpos foram lidos e suas condições estão cobertas no catálogo.

Os dois JCLs têm alocações DD, parâmetros de job e entradas Natural in-stream,
não variáveis Natural. `&SYSUID` aparece na configuração de notificação do JOB:
[SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L35), 35-37;
[SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L38), 38-40.
Seus tamanhos de registro e entradas estão documentados no [mapa de dependências](dependency-map.md).

## Verificações de revisão

- [x] As declarações de parâmetros, locais, importadas, de view e exigidas por copycode são diferenciadas.
- [x] Nomes, formatos e dimensões são mantidos, incluindo campos aparentemente não utilizados.
- [x] Todos os 24 membros da biblioteca têm contexto de declaração ou uma explicação explícita de não aplicável.
- [ ] Validar a compilação Natural e a representação numérica física antes da tradução.
