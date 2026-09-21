# Mapa de dados do Adabas - evidências da fonte

> **Trilha:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Mapa de dados**

**Leitura no nível de campo de todos os quatro DDMs e da FDT física fornecida.**

| Campo | Valor |
|---|---|
| Data / equipe | 2026-09-10 / [A ser preenchido pela equipe] |
| Escopo | 4 DDMs, 1 FDT; sem inspeção do banco de dados em execução |
| Cobertura | 199 declarações de campos que contêm valores, incluindo campos MU; 7 declarações de grupos; 14 descritores derivados |
| Evidências | Linhas de campos dos DDMs e linhas da fonte física; comentários históricos não são fatos atuais de produção |
| Limite de decisão | Nenhuma decisão sobre esquema PostgreSQL, migração, restrição ou domínio de negócio é aprovada aqui |

## Convenções de leitura

`A` é alfanumérico, `N` é numérico Natural, `P` é numérico compactado. Comprimentos
decimais dos DDMs, como `9,2`, são transcritos abaixo como `9.2` para comparação
com a notação da fonte, não como precisão SQL ou alocação física de bytes verificadas
de forma independente. No armazenamento, `N` significa supressão de nulos, `F`
armazenamento fixo e `-` ausência de marcador. No descritor, `U` significa único,
`D` comum, `S` superdescritor, `H` hiperdescritor e `P` fonético. Essas letras
pertencem a colunas diferentes e não são intercambiáveis. Uma declaração `M` é um
campo de valores múltiplos; um grupo `P` é um grupo periódico. Os limites são as
declarações da visão fornecida, não um limite universal do Adabas.

## Arquivos e chaves

| DDM | DBID / FNR | Descritores únicos | Campos / grupos / derivados | Fonte |
|---|---|---|---|---|
| BENEFIC | 057 / 150 | AA cadastro, AB CPF, AM NIS, AN número do benefício | 69 / 2 / 5 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L31), 31-166 |
| SOCPROG | 057 / 151 | AA código do programa | 41 / 2 / 1 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L20), 20-116 |
| PAYMENT | 057 / 152 | AA número do pagamento | 57 / 1 / 4 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L26), 26-145 |
| AUDIT | 057 / 153 | AA número da auditoria | 32 / 2 / 4 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L23), 23-118 |

Todos os quatro especificam a sequência padrão `AA`. Outros números de arquivo
nos comentários dos programas não substituem essas vinculações. Declarações de
descritores únicos não provam que um programa atribua um identificador válido
ou imponha relacionamentos entre arquivos.

## Registros sintéticos para estes arquivos

Adicionados após a aceitação de H1 como material de referência. Isso não altera
nenhuma leitura de campo, mapeamento ou decisão registrada neste documento.

[`legacy-seed-data/`](legacy-seed-data/) contém os mesmos registros de largura
fixa carregados no Adabas do laboratório compartilhado: 500 BENEFIC, 2000 PAYMENT,
200 AUDIT e 6 SOCPROG. Os arquivos `layout-*.txt` informam a largura em bytes de
cada campo, e `generate_seed.py` reproduz os dados byte a byte. Os registros são
sintéticos; seus dígitos verificadores de CPF e NIS são válidos apenas para
exercitar os validadores legados.

Duas ressalvas se aplicam antes de qualquer carga no PostgreSQL. Campos decimais
compactados são BCD binário e não podem ser lidos como texto. Converter um
identificador em número descarta os zeros à esquerda que o limite H1-D03 aceito
exige preservar.

## BENEFIC fields

Fonte: [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L39), 39-140.
Cada linha abaixo preserva o nome curto do campo, o nome lógico, o formato e os marcadores.

| DB | Nome lógico | Formato / grupo | Armazenamento / descritor | Observação ou agrupamento da fonte |
|---|---|---|---|---|
| AA | NUM-REGISTRATION | N11 | - / U | Chave alternativa de cadastro |
| AB | NUM-CPF | A11 | - / U | CPF sem formatação |
| AC | FULL-NAME | A60 | N / - | Nome oficial |
| AD | MOTHER-NAME | A60 | N / - | A observação diz obrigatório; o armazenamento é suprimido |
| AE | FATHER-NAME | A60 | N / - | Opcional |
| AF | DT-BIRTH | N8 | - / D | YYYYMMDD |
| AG | SEX | A1 | F / - | M/F/I |
| AH | MARITAL-STAT | A1 | F / - | S/C/D/V/U |
| AI | RG-NUMBER | A15 | N / - | Documento de identidade |
| AJ | RG-AGENCY | A10 | N / - | Órgão emissor |
| AK | RG-UF | A2 | N / - | Estado emissor |
| AL | RG-DT-ISSUE | N8 | N / - | YYYYMMDD |
| AM | NUM-NIS | N11 | N / U | NIS/PIS-PASEP |
| AN | NUM-BENEFIT | N13 | N / U | Número da concessão |
| BA | GRP-ADDRESS | G, nível 1 | - / - | BB-BJ estão no nível 2 |
| BB | STREET-ADDRESS | A60 | N / - | Logradouro |
| BC | NUMBER | A10 | N / - | Número alfanumérico do endereço |
| BD | ADDRESS-COMPL | A30 | N / - | Complemento |
| BE | DISTRICT | A40 | N / - | Grupo de endereço |
| BF | CITY | A40 | N / - | Grupo de endereço |
| BG | UF | A2 | - / D | Estado |
| BH | CEP | N8 | N / - | Código postal |
| BI | COD-IBGE | N7 | N / - | Município |
| BJ | COD-REGION | A2 | - / D | A observação diz 01-05 ou 99 |
| CA | COD-PROGRAM | A4 | - / D | Referência ao programa |
| CB | DT-REGISTRATION | N8 | - / D | YYYYMMDD |
| CC | DT-START-BENEF | N8 | - / - | YYYYMMDD |
| CD | DT-END-BENEF | N8 | - / - | Zero significa sem término |
| CE | STAT-BENEFICIARY | A1 | F / D | A/S/C/I/D |
| CF | REASON-STAT | A3 | N / - | Tabela de códigos externa/interna não fornecida |
| CG | DT-LAST-STAT | N8 | N / - | YYYYMMDD |
| CH | AMT-FAMILY-INCOME | P9.2 | N / - | Renda familiar declarada |
| CI | QTY-FAMILY-MEMBERS | N2 | - / - | Quantidade de membros do domicílio |
| CJ | IND-PERCAP-INCOME | P7.2 | N / - | Renda calculada por pessoa |
| CK | QTY-DEPEND | N2 | N / - | A observação diz quantidade de ativos |
| CL | IND-DOCS-OK | A1 | F / - | S/N |
| DA | GRP-DEPEND | PE 1:10 | - / - | DB-DG são repetidos em conjunto |
| DB | CPF-DEPEND | A11 | N / - | CPF ou valor composto apenas por zeros |
| DC | NAME-DEPEND | A60 | N / - | Grupo de dependente |
| DD | DT-BIRTH-DEPEND | N8 | N / - | YYYYMMDD |
| DE | RELATION | A2 | F / - | FI/CJ/NT/TU |
| DF | STAT-DEPEND | A1 | F / - | A/I/D |
| DG | IND-DISABILITY | A1 | F / - | S/N |
| EA | PHONE-LANDLINE | A14 | N / - | Telefone formatado |
| EB | PHONE-MOBILE | A15 | N / - | Celular formatado |
| EC | EMAIL | A80 | N / - | E-mail para notificações |
| ED | NUM-PHONE | A15, MU 1:5 | N / - | Telefones adicionais |
| FA | IND-BIOMETRICS | A1 | F / - | S/N/P |
| FB | DT-COLLECT-BIO | N8 | N / - | YYYYMMDD |
| FC | COD-STATION-BIO | A6 | N / - | Posto de coleta |
| FD | DIGITAL-HASH | A64 | N / - | A observação diz não implementado |
| GA | DT-INSERT | N8 | - / D | YYYYMMDD |
| GB | HR-INSERT | N6 | - / - | HHMMSS |
| GC | USR-INSERT | A8 | N / - | Login do Natural |
| GD | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| GE | HR-LAST-UPDATE | N6 | N / - | HHMMSS |
| GF | USR-LAST-UPDATE | A8 | N / - | Login do Natural |
| GG | NUM-VERSION | N5 | - / - | A observação diz controle de concorrência |
| HA | COD-BANK | A3 | N / D | Código FEBRABAN |
| HB | COD-BRANCH | A6 | N / - | Agência |
| HC | NUM-ACCOUNT | A13 | N / - | Conta com dígito verificador |
| HD | TYPE-ACCOUNT | A1 | F / - | C/P/S |
| HE | IND-PORTABILITY | A1 | F / - | S/N |
| IA | IND-DEATH | A1 | F / D | S/N, observação sobre SISOBI |
| IB | DT-DEATH | N8 | N / - | Zero significa não informado |
| IC | COD-REASON-BLOCK | A2 | N / D | Tabela de códigos não fornecida |
| ID | IND-JUDICIAL | A1 | F / - | S/N |
| IE | NUM-CASE | A20 | N / - | Processo judicial |
| IG | COD-PAYER-AGENCY | N5 | N / D | Órgão pagador; nenhum campo IF declarado |
| JA | IND-LEGAL-REPRESENTATIVE | A1 | F / - | S/N |
| JB | CPF-REPRESENTATIVE | A11 | N / D | CPF do representante |

## PAYMENT fields

Fonte: [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L34), 34-121.

| DB | Nome lógico | Formato / grupo | Armazenamento / descritor | Observação ou agrupamento da fonte |
|---|---|---|---|---|
| AA | NUM-PAYMENT | N15 | - / U | Sequência única |
| AB | NUM-CPF | A11 | - / D | CPF do beneficiário |
| AC | NUM-REGISTRATION | N11 | N / - | Cadastro do beneficiário |
| AD | COD-PROGRAM | A4 | - / D | Programa |
| AE | YEAR-MONTH-REF | N6 | - / D | YYYYMM |
| AF | NUM-CYCLE | N6 | - / D | Ciclo de processamento |
| BA | AMT-GROSS | P9.2 | - / - | Bruto |
| BB | AMT-NET | P9.2 | - / - | Bruto menos desconto |
| BC | AMT-DISC-TOTAL | P7.2 | N / - | Total de descontos |
| BD | AMT-BONUS | P9.2 | N / - | Abono |
| CA | GRP-DISC | PE 1:8 | - / - | CB-CG são repetidos em conjunto |
| CB | TYPE-DISC | A3 | N / - | IR/JD/CS/PA/EM/TX/OU/EX |
| CC | AMT-DISC | P7.2 | N / - | Valor fixo |
| CD | PCT-DISC | P3.2 | N / - | Percentual |
| CE | NUM-CASE | A20 | N / - | Se JD |
| CF | DT-START-DISC | N8 | N / - | YYYYMMDD |
| CG | DT-END-DISC | N8 | N / - | Zero significa indefinido |
| DA | STAT-PAYMENT | A1 | F / D | P pendente, G gerado, E emitido, C confirmado, D devolvido, X cancelado, R reprocessado |
| DB | DT-GENERATION | N8 | - / D | Data de geração |
| DC | HR-GENERATION | N6 | - / - | HHMMSS |
| DD | DT-ISSUE | N8 | N / - | Enviado ao banco |
| DE | DT-CONFIRMATION | N8 | N / - | Resposta do banco |
| DF | DT-CANCELLATION | N8 | N / - | Se aplicável |
| DG | REASON-CANCELLATION | A3 | N / - | Tabela de códigos não fornecida |
| EA | COD-BANK | A3 | N / D | FEBRABAN |
| EB | COD-BRANCH | A6 | N / - | Agência |
| EC | NUM-ACCOUNT | A13 | N / - | Conta |
| ED | TYPE-ACCOUNT | A1 | F / - | C/P |
| EE | COD-OPERATION | A3 | N / - | Operação da Caixa |
| EF | DT-CREDIT | N8 | N / D | Data de crédito na conta |
| EG | TYPE-PAYMENT | A1 | F / D | N normal, R retroativo, A abono, C correção |
| FA | NUM-OB-SIAFI | A12 | N / - | Ordem bancária |
| FB | NUM-NE-SIAFI | A12 | N / - | Nota de empenho |
| FC | COD-UG-ISSUER | A6 | N / - | Unidade gestora |
| FD | COD-MANAGEMENT | A5 | N / - | Código de gestão |
| FE | STAT-INTEG-SIAFI | A1 | F / - | I/P/E |
| FF | NUM-BATCH | N8 | - / D | Lote de remessa |
| FG | SEQ-BATCH | N6 | - / - | Sequência do lote |
| GA | DT-RECONCIL | N8 | N / - | Data de conciliação |
| GB | STAT-RECONCIL | A1 | F / - | C/D/P/N |
| GC | AMT-RECONCILED | P9.2 | N / - | Valor confirmado pelo banco |
| GD | COD-BANK-RETURN | A2 | N / D | Código de retorno |
| GE | DESCR-BANK-RETURN | A40 | N / - | Descrição do retorno |
| GF | DT-RETURN | N8 | N / - | Data de retorno |
| GG | IND-REVERSAL | A1 | F / - | S/N |
| GH | NUM-PAYMENT-ORIGIN | N15 | N / D | Referência ao pagamento original |
| GI | AMT-CORR | P9.2 | N / - | Valor da correção |
| GJ | DT-CORR | N8 | N / - | Data da correção |
| GK | IND-CORR | A1 | F / - | S/N |
| HA | HASH-REMITTANCE-FILE | A64 | N / - | Texto SHA-256 |
| HB | HASH-RETURN-FILE | A64 | N / - | Texto SHA-256 |
| HC | COD-OCCURRENCE | A3, MU 1:10 | N / - | Ocorrências bancárias |
| IA | DT-INSERT | N8 | - / - | YYYYMMDD |
| IB | HR-INSERT | N6 | - / - | HHMMSS |
| IC | USR-INSERT | A8 | N / - | Login |
| ID | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| IE | HR-LAST-UPDATE | N6 | N / - | HHMMSS |
| IF | USR-LAST-UPDATE | A8 | N / - | Campo de controle |

## SOCPROG fields

Fonte: [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L28), 28-98.

| DB | Nome lógico | Formato / grupo | Armazenamento / descritor | Observação ou agrupamento da fonte |
|---|---|---|---|---|
| AA | COD-PROGRAM | A4 | - / U | Chave do programa |
| AB | NAME-PROGRAM | A60 | - / - | Nome oficial |
| AC | ACRONYM-PROGRAM | A10 | N / - | Sigla |
| AD | TYPE-PROGRAM | A1 | F / D | A/T/P |
| AE | RESPONSIBLE-AGENCY | A10 | N / - | Órgão |
| AF | CREATION-LAW | A20 | N / - | Referência à lei/ao decreto |
| AG | DT-CREATION | N8 | - / - | YYYYMMDD |
| AH | DT-CLOSURE | N8 | - / - | Zero significa ativo |
| AI | STAT-PROGRAM | A1 | F / D | A/I/E |
| BA | AMT-BASE-INDIVIDUAL | P7.2 | - / - | Base por pessoa |
| BB | AMT-BASE-FAMILY | P7.2 | - / - | Base por família |
| BC | AMT-CEILING-BENEF | P9.2 | - / - | Benefício máximo |
| BD | AMT-FLOOR-BENEF | P7.2 | - / - | Benefício mínimo |
| BE | PCT-ANNUAL-ADJUST | P3.2 | N / - | Percentual anual |
| BF | DT-LAST-ADJUST | N8 | N / - | YYYYMMDD |
| BG | FACTOR-K | P5.4 | N / - | Explicitamente não documentado nas observações |
| BH | FACTOR-ADJUST | P3.4 | N / - | Ajuste da base |
| CA | MAX-PERCAP-INCOME | P7.2 | - / - | Teto por pessoa |
| CB | AGE-MIN | N3 | - / - | Zero significa sem limite |
| CC | AGE-MAX | N3 | - / - | Zero significa sem limite |
| CD | IND-REQUIRES-CHILDREN | A1 | F / - | S/N |
| CE | QTY-MIN-CHILDREN | N2 | - / - | Condicionado a CD |
| CF | IND-REQUIRES-SCHOOL | A1 | F / - | S/N |
| CG | IND-REQUIRES-VACCINE | A1 | F / - | S/N |
| CH | IND-REQUIRES-PRENATAL | A1 | F / - | S/N |
| CI | IND-REQUIRES-BIOMETRICS | A1 | F / - | S/N |
| CJ | COD-ELIGIBILITY | A5 | N / D | Referência ao tíquete, não uma gramática completa |
| DA | GRP-CALC-BAND | PE 1:5 | - / - | DB-DF são repetidos em conjunto |
| DB | INCOME-START | P7.2 | N / - | Início da faixa |
| DC | INCOME-END | P7.2 | N / - | Fim da faixa |
| DD | FACTOR-MULTIPLIER | P3.4 | N / - | Multiplicador |
| DE | AMT-ADDITIONAL | P7.2 | N / - | Complemento fixo |
| DF | IND-ACCUM | A1 | F / - | S acumula a faixa anterior |
| EA | TYPE-DISC-APPLIC | A3, MU 1:8 | N / - | IR/JD/CS/PA/EM/TX/OU/EX |
| FA | GRP-REGIONAL-PARAM | PE 1:6 | - / - | Cinco regiões mais uma especial |
| FB | COD-REGION | A2 | N / - | 01-05 ou 99 |
| FC | FACTOR-REGIONAL | P3.4 | N / - | Multiplicador |
| FD | AMT-REG-COMPLEMENT | P7.2 | N / - | Complemento fixo |
| FE | IND-ACTIVE-REGION | A1 | F / - | S/N |
| GA | DT-INSERT | N8 | - / - | YYYYMMDD |
| GB | USR-INSERT | A8 | N / - | Campo de controle |
| GC | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| GD | USR-LAST-UPDATE | A8 | N / - | Campo de controle |

## AUDIT fields

Fonte: [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L31), 31-94.
Os grupos antes/depois contêm matrizes MU independentes, não um único grupo periódico.
O pareamento posicional e a consistência das quantidades não são garantidos por esta listagem.

| DB | Nome lógico | Formato / grupo | Armazenamento / descritor | Observação ou agrupamento da fonte |
|---|---|---|---|---|
| AA | NUM-AUDIT | N15 | - / U | Sequência única |
| AB | DT-EVENT | N8 | - / D | YYYYMMDD |
| AC | HR-EVENT | N6 | - / - | HHMMSS |
| AD | TS-EVENT | N14 | N / - | YYYYMMDDHHMMSS |
| AE | NUM-TRANSACTION | A8 | N / D | Transação CICS |
| BA | COD-ACTION | A2 | F / D | IN/AL/EX/CO/LG/LO/BT/ER/AU/RE |
| BB | COD-MODULE | A8 | N / - | Nome do membro Natural |
| BC | DESCR-ACTION | A80 | N / - | Descrição |
| CA | TYPE-ENTITY | A4 | - / D | BENF/PGTO/PROG/ADMN/SIST |
| CB | ID-ENTITY | A15 | - / D | Identificador da entidade |
| CC | NUM-CPF-AFFECTED | A11 | N / D | CPF, se aplicável |
| DA | GRP-BEFORE | G, nível 1 | - / - | DB/DC estão no nível 2 |
| DB | FIELD-UPDATED-PREV | A30, MU 1:20 | N / - | Nomes dos campos |
| DC | VALUE-PREV | A80, MU 1:20 | N / - | Valores anteriores |
| DD | GRP-AFTER | G, nível 1 | - / - | DE/DF estão no nível 2 |
| DE | FIELD-UPDATED-AFTER | A30, MU 1:20 | N / - | Nomes dos campos |
| DF | VALUE-AFTER | A80, MU 1:20 | N / - | Novos valores |
| DG | AMT-PREV | A60 | N / - | Escalar, coexiste com DC |
| DH | AMT-NEW | A60 | N / - | Escalar, coexiste com DF |
| EA | USR-EVENT | A8 | - / D | Login do Natural |
| EB | NAME-USER | A40 | N / - | Nome completo |
| EC | COD-PROFILE | A3 | N / - | ADM/OPR/CON/AUD/SUP |
| ED | COD-ASSIGNMENT | A10 | N / - | Unidade organizacional |
| EE | IP-ORIGIN | A15 | N / - | Texto do endereço de origem |
| EF | ID-SESSION | A20 | N / - | Identificador da sessão |
| EG | COD-TERMINAL | A8 | N / D | Terminal |
| EH | COD-LU | A8 | N / - | VTAM LU |
| FA | NUM-CYCLE-BATCH | N6 | N / - | Ciclo |
| FB | NUM-SEQ-BATCH | N10 | N / - | Sequência do ciclo |
| FC | NAME-JOB-BATCH | A16 | N / - | Nome do job |
| FD | STAT-BATCH | A1 | F / - | S/E/W |
| FE | DESCR-ERR-BATCH | A120 | N / - | Mensagem de erro |
| GA | ID-CORRELATION | A36 | N / - | UUID da operação composta |
| GB | NUM-SEQ-CORRELATION | N3 | N / - | Sequência dentro da operação |

## Descritores derivados

| Arquivo / DB | Nome | Formato / tipo | Composição conforme listada | Evidência |
|---|---|---|---|---|
| BENEFIC PN | PHON-NAME | A20 / fonético | AC | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L144), 144-145 |
| BENEFIC SA | YEAR-BIRTH | N4 / subdescritor | AF(1-4) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L146), 146-147 |
| BENEFIC S2 | SUPER-UF-STAT | A3 / super | BG(1-2), CE(1-1) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L148), 148-149 |
| BENEFIC S3 | SUPER-PROG-STAT | A5 / super | CA(1-4), CE(1-1) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L150), 150-151 |
| BENEFIC H1 | HYPER-BAND-ELIG | A6 / hyperexit 03 | AF, CJ | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L152), 152-153 |
| PAYMENT SA | YEAR-REF | N4 / subdescritor | AE(1-4) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L125), 125-126 |
| PAYMENT S1 | SUPER-CPF-PERIOD | A17 / super | AB(1-11), AE(1-6) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L127), 127-128 |
| PAYMENT S2 | SUPER-PROG-PERIOD-STAT | A11 / super | AD(1-4), AE(1-6), DA(1-1) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L129), 129-130 |
| PAYMENT S3 | SUPER-CYCLE-STAT | A7 / super | AF(1-6), DA(1-1) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L131), 131-132 |
| SOCPROG S2 | SUPER-TYPE-STAT | A2 / super | AD(1-1), AI(1-1) | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L102), 102-103 |
| AUDIT SA | YEAR-MONTH-EVENT | N6 / subdescritor | AB(1-6) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L98), 98-99 |
| AUDIT S1 | SUPER-DATE-ACTION | A10 / super | AB(1-8), BA(1-2) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L100), 100-101 |
| AUDIT S2 | SUPER-ENTITY-DATE | A27 / super | CA(1-4), CB(1-15), AB(1-8) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L102), 102-103 |
| AUDIT S3 | SUPER-USR-DATE | A16 / super | EA(1-8), AB(1-8) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L104), 104-105 |

Nenhum membro fornecido implementa hyperexit 03. O nome de um descritor, por si
só, não estabelece sua regra executável. S1 em PAYMENT não está marcado como
único; a verificação de existência do batch é diferente de uma garantia de
unicidade para gravadores concorrentes.

## Verificação cruzada da FDT física

Toda a [listagem da FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L1),
1-156, foi lida. Seu carimbo de data/hora é 2018-03-14, não uma medição do sistema atual.

| Superfície | Observação | Evidência / pergunta |
|---|---|---|
| Identidade do arquivo | DB 057, FNR 150; nomes físicos AA..IG em vez de nomes lógicos longos | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L4), 4-6, 13-87 |
| Formatos | O `U` físico indica numérico descompactado; `DE,UQ` indica um descritor único. `NU` e `FI` são opções de armazenamento. | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L97), 97-107 |
| Comprimentos compactados | CH tem 5 bytes físicos com a observação `9,2`; CJ tem 4 com a observação `7,2` | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L44), 44-46; confirmar precisão/escala em relação ao runtime Natural de destino antes da tradução |
| Grupos | BA é GR; DA é PE; ED é MU. Os máximos listados são DA=10 e ED=5; uma linha histórica separada de limite rígido diz 191. | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L27), 27-36; [grupos](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L55), 55-65; [limites](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L119), 119-121 |
| Definições derivadas | PN, SA, S2, S3, H1 correspondem às composições listadas nos DDMs | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L89), 89-95 |
| Linhas físicas ausentes | Os campos JA/JB de representante legal do DDM não têm linha correspondente na FDT fornecida | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L139), 139-140 versus [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L81), 81-95; qual extração é autoritativa? |
| Semântica de armazenamento | O aviso diz que valores vazios suprimidos não estão no índice; campos de negócio obrigatórios preenchidos não podem ser inferidos por indicadores de supressão | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L144), 144-154 |
| Estatísticas históricas | Contagens, capacidade de ISN e estimativas de compactação, criptografia e extração são afirmações da listagem arquivada | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L113), 113-146; sem verificação em execução nem conclusão atual de dimensionamento |

## Relacionamentos observados

| Relacionamento | Evidência | O que não está estabelecido |
|---|---|---|
| BENEFIC.COD-PROGRAM para SOCPROG.COD-PROGRAM | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302), 302-318 | Não se infere imposição de chave estrangeira pelo banco de dados nem validação do programa no momento da criação |
| PAYMENT.NUM-CPF para BENEFIC.NUM-CPF | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L154), 154-161 | Registros órfãos são possíveis na perspectiva deste leitor; a população de dados não foi inspecionada |
| PAYMENT.COD-PROGRAM proveniente de BENEFIC | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L476), 476-478 | Isso não prova propriedade histórica do programa nem imposição referencial |
| BENEFIC.GRP-DEPEND incorporado ao titular | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-203 | Não se infere arquivo separado de dependentes nem restrição de unicidade para dependente |
| Entidade/tipo de AUDIT e CPF afetado | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L82), 82-90 | Referência polimórfica, não uma FK verificada; os campos de correlação não são preenchidos aqui |
| PAYMENT.NUM-PAYMENT-ORIGIN para pagamento | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L102), 102 | Apenas significado declarado; nenhum gravador fornecido prova a vinculação da reversão |

## Perguntas entre fontes

Cada linha é uma pergunta em aberto; nenhum dos lados é escolhido silenciosamente como correto.

| ID | Pergunta e diferença observada | Evidência de código | Evidência de dados |
|---|---|---|---|
| DM-01 | Qual domínio detém os códigos de parentesco dos dependentes: código FI/CO/IR/OU ou DDM FI/CJ/NT/TU? | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L152), 152-156 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L91), 91-92 |
| DM-02 | Como conciliar dez posições de dependentes armazenadas, a guarda de adição `>5` e o rótulo de quantidade de ativos? | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L117), 117-120, 191-203 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L81), 81-94 |
| DM-03 | O sexo indefinido `I` é válido ou a entrada/validação deve permitir apenas M/F? | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L182), 182-186 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L45), 45 |
| DM-04 | Os códigos de região identificam cinco macrorregiões ou as 27 posições de tabela usadas pelos cálculos? | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L34), 34-46 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L66), 66; [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L84), 84-91 |
| DM-05 | O teto de renda é por família ou por pessoa; os campos de quantidade do domicílio/renda per capita devem participar? | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174), 174-180 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L56), 56; [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L78), 78-80 |
| DM-06 | O que conecta o K local `.347215`, o `FACTOR-K` armazenado, o ajuste armazenado, o PE regional e as faixas de cálculo? | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124), 124-139; [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L258), 258-266 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L47), 47-52, 67-91 |
| DM-07 | Quais significados de status de pagamento se aplicam: o código do banco define P como pago e E como estornado, enquanto os rótulos do DDM são diferentes? | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-227 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L60), 60-62 |
| DM-08 | Os tipos de pagamento são N/D/T ou N/R/A/C? | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170), 170-179 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L79), 79-80 |
| DM-09 | Como os códigos de desconto de três caracteres são mapeados para o processamento local de um caractere J/P/I/S/A? | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L125), 125-174 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L51), 51-56; [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L78), 78-82 |
| DM-10 | O que grava a aprovação da documentação, nome da mãe, quantidade do domicílio, biometria, campos de óbito/bloqueio, versão e perfil de auditoria quando estes excertos não o fazem? | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L271), 271-328; [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L82), 82-98 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L39), 39-140; [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L74), 74-81 |
| DM-11 | O que resolve os significados de auditoria CO/CN/DV e a exclusão de EX? | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L130), 130-182 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L39), 39-49, 134-145 |
| DM-12 | As partições históricas de auditoria 154-156 existem e pertencem aos relatórios solicitados? Apenas FNR 153 tem um DDM fornecido. | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L111), 111-123 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L142), 142-145 |

## Verificação e revisão

- [x] Ler cada DDM e a FDT até o fim, incluindo legendas e notas históricas.
- [x] Conciliar o inventário de campos com 199 declarações da fonte, 7 grupos e 14 descritores derivados.
- [x] Manter distintos os grupos comuns, grupos PE e matrizes MU.
- [x] Registrar todos os descritores do lado da fonte e os relacionamentos reais de consulta.
- [ ] Os responsáveis humanos validam cada pergunta entre fontes e a interpretação da precisão física.
- [ ] Obter evidências do runtime/compilador antes de afirmar a compatibilidade de todas as visões e atribuições.

Relacionado: [Candidatas a regras de negócio](business-rules-catalog.md),
[mapa de dependências](dependency-map.md), [perguntas em aberto](mysteries-found.md).
