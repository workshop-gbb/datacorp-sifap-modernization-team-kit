# Cobertura de leitura - corpus fornecido completo

> **Trilha:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Cobertura de leitura**

**Um registro auditável da leitura das fontes, não uma alegação de cobertura de execução ou de aceite humano.**

| Campo | Valor |
|---|---|
| Data / ramificação / aceite | 2026-09-10 / develop / aceite relatado pelo usuário solicitante |
| Escopo solicitado | Todos os membros de biblioteca e artefatos Adabas fornecidos |
| Biblioteca lida | 24/24: 12 NSP, 5 NSN, 2 NSC, 2 NSA, 1 NSL, 2 JCL |
| Adabas lido | 5/5: 4 DDMs e 1 listagem física de FDT |
| Pontos de controle estático | 219 IF, incluindo IF NO RECORDS FOUND; 15 DECIDE; 8 pontos de relatório |
| Pontos de dependência da fonte | 9 CALLNAT, 9 INCLUDE, 23 USING; 3 invocações de programas JCL separadamente |
| Inventário de DDM | 199 declarações portadoras de valor, incluindo MU, 7 grupos, 14 descritores derivados |

Os comentários foram lidos para determinar a proveniência, mas excluídos das contagens de controles executáveis.
Nenhum arquivo legado foi editado. O usuário solicitante relatou a conclusão do
aceite humano em 2026-09-10; o agente não coletou de forma independente a
assinatura de cada dupla nem testemunhou sua leitura. O [registro H1](discovery-report.md)
libera o escopo isolado de CPF/NIS, não todas as interpretações de negócio não resolvidas.

## Catálogo de programas e registro de leitura

Os intervalos incluem todas as linhas, desde o cabeçalho do arquivo até o END final. O autor e a
data da última alteração foram copiados dos cabeçalhos das fontes, não inferidos das tabelas README,
do horário de modificação do Git nem de nomes mencionados na narrativa histórica. A coluna de
finalidade é uma hipótese de leitura fundamentada no corpo, não um aceite de negócio.

| Membro / intervalo completo lido | Intervalo DEFINE DATA | Autor do cabeçalho / última alteração | Hipótese de finalidade fundamentada no corpo | Entradas do catálogo |
|---|---|---|---|---|
| [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L1), 1-596 | 27-156 | Carlos Roberto da Silva / 2016-03-18 | Filtrar beneficiários, invocar validadores/cálculo, calcular localmente, armazenar e exportar pagamentos | BP-01..20 |
| [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L1), 1-280 | 22-78 | Patricia Gomes de Souza / 2014-06-05 | Agregar pagamentos do período por região/status e imprimir/arquivar totais | BL-01..07 |
| [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L1), 1-347 | 20-103 | Marcos Antonio Ribeiro / 2017-05-11 | Comparar registros de retorno bancário com pagamentos, atualizar status e auditar | BC-01..08 |
| [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L1), 1-430 | 13-104 | Carlos Roberto da Silva / 2012-09-12 | Inserir/atualizar campos do beneficiário com validação mista de bloqueio e aviso | CA-01..10 |
| [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L1), 1-247 | 12-82 | Ana Lucia Pereira / 2012-09-12 | Acrescentar ocorrências de dependentes ao registro de um titular | DP-01..08 |
| [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L1), 1-188 | 12-72 | Marcos Antonio Ribeiro / 2012-11-18 | Adicionar/consultar parâmetros de programa e calcular a base ajustada | PR-01..05 |
| [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L1), 1-378 | 16-93 | Carlos Roberto da Silva / 2016-06-14 | Calcular valores, armazenar um pagamento e retornar valores ao chamador | CB-01..09 |
| [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L1), 1-255 | 12-82 | Patricia Gomes de Souza / 2016-06-14 | Aplicar o índice local selecionado ao valor bruto do pagamento e registrar correções positivas | CR-01..06 |
| [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L1), 1-217 | 12-57 | Roberto Mendes Junior / 2016-06-14 | Recalcular o total de deduções de um pagamento com base nos itens de contribuição e PE | DS-01..07 |
| [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L1), 1-333 | 15-71 | Marcia Helena Oliveira / 2011-08-18 | Retornar resultados de validação de CPF/data/nome/UF/status | VB-01..07 |
| [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L1), 1-243 | 14-52 | Ana Lucia Pereira / 2011-08-18 | Validar CPF/RG/NIS de entrada com um fluxo de redefinição do resultado para prefixo especial | VD-01..06 |
| [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L1), 1-269 | 15-66 | Jose Ferreira dos Santos / 2013-04-05 | Verificar a elegibilidade armazenada de beneficiário/programa e retornar o primeiro motivo | VE-01..10 |
| [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L1), 1-316 | 18-104 | Marcia Helena Oliveira / 2018-05-30 | Consultar beneficiário/histórico e gravar uma auditoria de acesso | CQ-01..07 |
| [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L1), 1-273 | 17-72 | Ana Lucia Pereira / 2018-05-30 | Imprimir detalhes de pagamentos do período, subtotais por mudança de programa e totais | RP-01..06 |
| [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L1), 1-305 | 18-66 | Roberto Mendes Junior / 2018-05-30 | Filtrar detalhes de auditoria e, opcionalmente, imprimir contagens de ocorrências por data | RA-01..08 |
| [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L1), 1-96 | 28-42 | Marcia Helena Oliveira / 2011-06-07 | Validar CPF por meio do copycode compartilhado e retornar códigos da PDA | SC-01..03 |
| [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L1), 1-152 | 38-50 | Roberto Mendes Junior / 2015-09-30 | Validar dígitos do NIS e retornar códigos da PDA | SN-01..03 |

O [catálogo de regras de negócio](business-rules-catalog.md) descreve condições e
ações por bloco. O [dicionário de declarações](program-data-dictionary.md) lista
todos os campos locais/de parâmetros, áreas importadas e subconjuntos de visões declarados.

## Membros de apoio

| Membro / intervalo completo lido | Autor do cabeçalho / última alteração | Conteúdo registrado | Localização |
|---|---|---|---|
| [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L1), 1-100 | Adilson Batista / 2015-07-10 | Campos obrigatórios, ramo de inicialização, registro de data e hora, ramo de lote e STORE sem confirmação de transação | AU-01..03; dicionário de declarações |
| [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L1), 1-130 | Carlos Roberto da Silva / 2011-06-07 | Campos obrigatórios, verificações de máscara/dígitos iguais, ambos os dígitos verificadores | CV-01..02; dicionário de declarações |
| [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L1), 1-79 | Carlos Roberto da Silva / 2015-09-30 | Todos os 16 campos posicionais e o contrato de retorno declarado | Declarações compartilhadas do catálogo; dicionário |
| [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L1), 1-57 | Marcia Helena Oliveira / 2011-06-07 | Todos os 6 campos posicionais e o contrato de retorno declarado | Declarações compartilhadas do catálogo; dicionário |
| [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L1), 1-107 | Carlos Roberto da Silva / 2015-09-30 | Todos os 24 campos, vetores, valores iniciais e pivô de século | Declarações compartilhadas do catálogo; dicionário |
| [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L1), 1-101 | Carlos Roberto da Silva / 2015-07-10 | DDs, período de entrada, condições de cópia/notificação e comentários de agendador/reinício | J1-01..03; mapa de dependências |
| [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L1), 1-108 | Patricia Gomes de Souza / 2013-02-14 | Ambas as etapas de programa, DDs, períodos/filtro e comentários de agendador/reinício | J2-01..03; mapa de dependências |

As áreas de dados não têm corpos IF/DECIDE executáveis. As condições dos copycodes são contadas
uma vez em sua própria fonte, sem multiplicação pelo número de inclusores. As condições de JCL
são registradas separadamente, sem serem contadas como instruções IF do Natural.

## Control-block intervals

Os números são linhas físicas do membro vinculado. Os intervalos de IF aninhados são listados
individualmente; `IF NO RECORDS FOUND` termina em `END-NOREC`. O catálogo pode agrupar
guardas aninhadas em um candidato, portanto as contagens de candidatos não devem ser equiparadas
às contagens de pontos de controle. As ações ELSE/NONE e as alternativas comentadas foram lidas.

| Membro | Intervalos IF | Intervalos DECIDE | Pontos de relatório / tratador de erros |
|---|---|---|---|
| [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L171) | 171-173; 256-259; 263-266; 279-288; 295-298; 303-313; 319-321; 322-325; 339-347; 341-345; 376-379; 390-394; 397-409; 400-408; 403-407; 415-427; 418-426; 421-425; 442-454; 448-453; 458-462; 466-468; 513-516; 558-561; 562-565; 587-590 | Nenhum | ON ERROR 572-582 |
| [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L145) | 145-147; 172-176; 179-185; 189-191; 193-235; 290-293 | 204-232 | ON ERROR 299-308 |
| [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L119) | 119-122; 136-138; 147-163; 150-162; 153-161; 156-160; 203-206 | 177-190 | AT BREAK 128-130; AT END 132-134; ON ERROR 258-266 |
| [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L139) | 139-143; 145-149; 164-168; 170-174; 176-180; 182-186; 199-201; 207-209; 213-217; 219-223; 245-247; 250-252; 254-256; 266-268; 337-339; 385-389; 391-394; 404-408; 410-412 | 271-331; 350-374 | ON ERROR 423-428 |
| [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L97) | 97-99; 105-108; 110-113; 117-120; 147-150; 152-156; 158-160; 169-171; 177-182; 186-188; 216-218 | Nenhum | ON ERROR 240-245 |
| [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L84) | 84-87; 89-92; 112-114; 118-121; 168-170 | Nenhum | ON ERROR 181-186 |
| [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L158) | 158-162; 167-171; 180-185; 189-193; 200-204; 207-219; 210-218; 213-217; 240-252; 243-251; 246-250; 275-293; 284-292; 300-302; 349-352; 361-365 | Nenhum | ON ERROR 370-376 |
| [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L151) | 151-154; 163-167; 175-177; 179-181; 182-184; 186-188; 204-219; 234-237 | Nenhum | ON ERROR 247-253 |
| [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L80) | 80-84; 87-90; 96-99; 117-120; 121-123; 130-135; 140-145; 158-163; 170-174; 171-173; 199-203 | 127-167 | ON ERROR 209-215 |
| [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L85) | 85-89; 101-105; 114-118; 123-128; 133-151; 134-150; 139-149; 144-148; 156-162; 157-161; 163-169; 164-168; 174-180; 175-179; 188-195; 189-194; 196-200; 203-207; 210-214; 224-226; 231-237; 251-258; 253-257; 259-266; 261-265 | 185-219 | ON ERROR 240-246 |
| [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L127) | 127-131; 137-141; 147-151; 156-169; 159-162; 164-168; 174-179; 232-235; 237-245; 239-242; 255-259; 260-263; 273-277; 278-280; 302-305; 306-309; 310-312; 318-321; 325-327; 328-330 | 202-226 | ON ERROR 186-193 |
| [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L79) | 79-83; 89-93; 112-116; 123-125; 139-142; 179-183; 184-187; 196-200; 201-203; 209-212; 215-219; 220-222; 233-239 | 145-169 | ON ERROR 128-134 |
| [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L50) | 50-54; 56-60; 62-66; 74-78 | Nenhum | ON ERROR 85-91 |
| [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L58) | 58-62; 64-68; 70-74; 82-86; 144-148 | 108-131 | ON ERROR 93-99 |
| [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L119) | 119-121; 123-125; 132-144; 139-142; 150-153; 158-161; 272-274; 276-278; 286-288; 299-310 | 147-166; 228-241 | ON ERROR 188-193 |
| [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L131) | 131-133; 135-138; 142-148; 155-157; 198-200; 226-228 | 170-179; 182-195 | AT TOP 115-120; AT START 126-129; AT END 225-230; ON ERROR 237-243 |
| [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L99) | 99-101; 103-105; 106-108; 118-120; 121-123; 130-133; 136-141; 137-140; 144-149; 145-148; 152-157; 153-156; 190-192; 195-210; 216-220; 226-229; 256-266; 281-301 | 163-182 | AT START 114-116; AT BREAK 215-222; AT END 225-230; ON ERROR 271-276 |
| [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L45) | 45-48; 82-85; 87-90; 101-105; 106-109; 121-125; 126-128 | 52-76 | Usa o tratador de erros do chamador |
| [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L65) | 65-70; 93-96 | Nenhum | Usa o tratador de erros do chamador |

Os corpos completos, não apenas esses marcadores, foram lidos: inicialização, laços,
atribuições, chamadas, intermediários numéricos, blocos READ/FIND, saída de trabalho e
ordem das transações estão incluídos no catálogo/dicionário/mapa de dependências.

## Cobertura do Adabas e dos documentos

| Artefato | Cobertura de leitura | Resultado registrado |
|---|---|---|
| [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L1) | Completa, 1-179 | 69 campos, 2 grupos, 5 derivados; tipos, observações, identidades e notas históricas |
| [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L1) | Completa, 1-165 | 57 campos, 1 PE, 4 derivados; comparações de status/tipo e código de dedução |
| [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L1) | Completa, 1-126 | 41 campos, 2 PE, 1 derivado; fatores, elegibilidade e superfícies de parâmetros não utilizadas |
| [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L1) | Completa, 1-147 | 32 campos, 2 grupos, 4 derivados; vetores MU, significados de ação e nota de particionamento |
| [FDT-150-BENEFICIARY.txt](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L1) | Completa, 1-156 | Nomes/opções físicos, definições derivadas, limites de PE/MU e comparação ausente de JA/JB |
| [BUSINESS-RULES-2012.md](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L1) | Leitura completa do Markdown | RN-001..023 comparadas, incluindo ressalvas de incompletude/aceite |
| [TECHNICAL-MANUAL-SIFAP-2008.md](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L230) | Seções direcionadas 3.2-3.5, 230-388; títulos pesquisados | Comparação de cadastro, cálculo e lote; não é uma revisão do documento completo |
| [ORIGINAL-ARCHITECTURE-1997.md](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L310) | Seções direcionadas 5-6, 310-389; títulos pesquisados | Integração/auditoria proposta em comparação com a fonte; não é aprovação da arquitetura atual |

As contrapartes DOCX não foram convertidas nem verificadas quanto à equivalência. A cobertura
das fontes técnicas é 29/29; esse denominador não inclui todos os README,
formatos de documentos históricos nem um sistema em execução. A atividade inicial original apenas com metadados
foi mantido em [inventory.md](inventory.md) como uma atividade anterior separada.

## Navegação das questões em aberto

Os números Q locais abaixo se referem a `BONUS-Qnn` no [registro de questões](mysteries-found.md),
não a IDs canônicos. O mapeamento serve apenas para navegação durante a revisão.

| Grupo de leitura | Questões locais que exigem revisão |
|---|---|
| Cadastro e CPF compartilhado | Q01-Q07, Q31-Q32, Q36-Q37 |
| Elegibilidade e datas | Q08-Q12, Q30-Q32, Q34 |
| Cálculo, descontos e correções | Q07-Q08, Q13-Q21, Q33, Q35, Q41 |
| Lote e interface bancária | Q13-Q15, Q22-Q24, Q33-Q35, Q39 |
| Consultas e relatórios | Q24-Q29, Q33-Q35, Q38 |
| Definições físicas/de dados | Q04-Q07, Q11-Q12, Q18, Q34-Q38, Q40-Q41 |

## Reprodução das verificações estáticas

O encerramento usa o [validador de evidências](scripts/validate-evidence.mjs) existente
e seus [testes](scripts/validate-evidence.test.mjs). Execute a partir da raiz do repositório:

```bash
node --test --experimental-test-coverage --test-coverage-include='**/validate-evidence.mjs' --test-coverage-lines=80 --test-coverage-branches=70 --test-reporter=spec --test-reporter=tap --test-reporter-destination=stdout --test-reporter-destination=01-archaeology/validation/validator-tests.tap 01-archaeology/scripts/validate-evidence.test.mjs
node 01-archaeology/scripts/validate-evidence.mjs --write-report
npx markdownlint-cli2 01-archaeology/{inventory,business-rules-catalog,dependency-map,data-map,program-data-dictionary,reading-coverage,mysteries-found,glossary,discovery-report,LEGACY-EXPLORATION-CHECKLIST}.md
```

O [relatório de evidências](validation/evidence.json) gerado contém horário de execução,
commit de referência, totais estáticos, SHA-256 de todas as 29 fontes técnicas,
impressões digitais de todos os dez documentos (incluindo a lista de verificação de encerramento) e as
impressões digitais do validador/das fontes de teste. `source_commit` identifica a referência do repositório;
ele não afirma que as edições de encerramento foram commitadas. Os hashes
capturam o instantâneo da árvore de trabalho, que se torna desatualizado após uma edição posterior até ser
gerado novamente. Nenhum commit ou push é realizado por esses comandos.

A suíte de encerramento passou em **17/17 testes**, incluindo seis verificações específicas de H1;
a cobertura do validador foi de **94.84% das linhas e 98.43% das ramificações**, acima dos
limites configurados de 80%/70%. O [registro de execução TAP](validation/validator-tests.tap)
mantém esse resultado. O validador também exige exatamente uma disposição para cada
questão, atribuição a uma função responsável, critérios de reabertura e preservação dos estados
originais não resolvidos. A verificação de Markdown (CLI 0.23.2) passou para todos os dez documentos.

Essas verificações não geram hash do próprio relatório de evidências nem certificam aceite humano,
equivalência de execução do Natural, precisão física, todas as interpretações da prosa ou
equivalência histórica dos DOCX. A cobertura de testes aqui mede o validador documental,
não a cobertura da lógica de negócio do SIFAP.

As pesquisas opcionais a seguir reproduzem o inventário inicial de marcadores.
Elas excluem linhas de comentários do Natural e contam o texto-fonte, não ramificações executadas.

```bash
rg -n '^\s*IF\b' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP' -g '*.NSN' -g '*.NSC'
rg -n '^\s*DECIDE\b' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP' -g '*.NSN' -g '*.NSC'
rg -n '^\s*AT (BREAK|END OF DATA|START OF DATA|TOP OF PAGE)' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP'
rg -n '^\s*(CALLNAT|INCLUDE|LOCAL USING|PARAMETER USING|FETCH)\b' 01-archaeology/legacy-sifap/natural-programs
rg -n '^\s*(M\s+)?[12]\s+[A-Z][A-Z0-9]\s+\S+\s+[ANP]\s+' 01-archaeology/legacy-sifap/adabas-ddms -g '*.ddm'
```

## Encerramento H1 e critérios posteriores

- [x] Todos os artefatos técnicos fornecidos têm um registro completo de leitura.
- [x] As condições e declarações das fontes estão rastreadas até os artefatos escritos.
- [x] As diferenças entre DDM/código e documentos históricos permanecem explícitas.
- [x] Registrar o relato do usuário solicitante sobre a leitura/revisão da equipe e o aceite H1, sem inventar assinaturas individuais.
- [x] Selecionar a validação isolada de CPF/NIS e atribuir disposições e critérios de reabertura a todas as 41 questões.
- [x] Liberar o escopo selecionado vinculado às fontes para a Etapa 2; domínios mais amplos permanecem excluídos.
- [ ] A Dupla 1 reconcilia os IDs canônicos com o facilitador antes que uma pontuação canônica de conclusão seja declarada.
- [ ] Compilar/executar ou documentar evidências de execução indisponíveis antes de declarar equivalência comportamental no aceite da implementação.
