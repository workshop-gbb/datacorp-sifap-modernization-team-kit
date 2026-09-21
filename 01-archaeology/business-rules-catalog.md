# Candidatas a regras de negócio - legado SIFAP

> **Trilha:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Candidatas a regras de negócio**

**Um registro de leitura do código-fonte para revisão da equipe, não uma especificação aprovada.**

| Campo | Valor |
|---|---|
| Aceite | Aceite do H1 pelo usuário solicitante registrado em 2026-09-10; consulte o relatório de descoberta |
| Data | 2026-09-10 |
| Escopo | Todos os 24 arquivos da biblioteca, todos os 4 DDMs e a listagem FDT |
| Progresso | Todos os 24 arquivos da biblioteca e os 5 artefatos Adabas lidos; H1 aceito para CPF/NIS isolados, não como aprovação irrestrita dos significados das regras |
| Método | Leitura das declarações e dos corpos executáveis; distinção entre código, comentários, documentação e decisões humanas |

> [!IMPORTANT]
> `Inferred` significa que o comportamento foi observado no código-fonte, mas seu
> significado de negócio pretendido não foi aprovado. `Mystery` significa que uma
> questão permanece em aberto. A corroboração documental não encerra um mistério nem
> substitui a validação humana. As entradas EARS abaixo são apenas candidatas a padrões:
> nenhum requisito EARS formal, REQ-ID, critério de aceite ou aprovação da Etapa 2 é
> criado aqui. As evidências usam números físicos das linhas do código-fonte. Cada linha
> inicial vinculada é seguida pelo intervalo completo revisado. As fontes permanecem inalteradas.

Inventário completo de declarações: [dicionário de dados dos programas](program-data-dictionary.md).
Cobertura por arquivo e por bloco: [cobertura da leitura](reading-coverage.md).
Questões e responsáveis humanos propostos: [mistérios encontrados](mysteries-found.md).

As decisões do H1 sobre a seleção de fontes e o aceite do usuário solicitante estão no
[relatório de descoberta](discovery-report.md#4-escopo-aprovado). A primeira funcionalidade
aceita usa apenas SC-01..03, CV-01..02, SN-01..03 e o contrato PDAVALID.
Estas classificações de leitura são preservadas: escolher essa linha de base não resolve
comportamentos incompatíveis dos chamadores nem aprova as hipóteses restantes.

## BATCHPGT.NSP

Leitura desde a declaração até o `END` final. As declarações estão em
[BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L27), linhas 27-156.
A entrada é `#PERIOD (N6)`; os registros de saída são `#REC-EXTRACT (A240)` e
`#LOG-ERR (A120)`. As views são `BENEFIC`, `PAYMENT`, `SOCPROG` e `AUDIT`.
Os valores usam decimais compactados, exceto o intermediário `#AMT-TEMP (N11)`;
as tabelas de fatores usam `N3.4`. As áreas importadas são `PDAVALID`, `PDACALC`, `LDASIFAP`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| BP-01 | Quando o período informado for zero, usar o ano/mês atual; caso contrário, separar o período fornecido em ano e mês. Não há verificação do intervalo do mês neste ponto. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L158), 158-176 | Inferida |
| BP-02 | Ler os beneficiários em ordem de CPF. Ignorar CPFs adjacentes repetidos e qualquer status diferente de `A`; o CPF anterior é atribuído antes da verificação do status. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L249), 249-266 | Inferida; não comprova unicidade no banco de dados |
| BP-03 | Chamar `SUBVALCP`; um retorno diferente de zero grava uma rejeição, incrementa os contadores de erros/rejeições e ignora o beneficiário. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L273), 273-288 | Inferida |
| BP-04 | Se algum pagamento corresponder ao superdescritor CPF-período, ignorar a geração, sem filtrar o status do pagamento existente. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L292), 292-298 | Inferida |
| BP-05 | A ausência de dados do programa cria uma rejeição e o marcador `X`; esse marcador faz o registro ser ignorado. Um status de programa diferente de `A` incrementa os ignorados e pula o registro. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L301), 301-325 | Inferida |
| BP-06 | Um ano de nascimento menor que 100 é expandido usando `#L-CENTURY-WINDOW`: abaixo da janela, soma 2000; caso contrário, 1900. A idade é o ano do período menos o ano de nascimento, sem considerar o aniversário. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L328), 328-348 | Inferida; a constante importada exige verificação cruzada |
| BP-07 | Um retorno diferente de zero de `VALELEG` faz o registro ser ignorado. `CALCBENF` é chamado em seguida, mas os cálculos posteriores usam variáveis locais de valor; seu código de retorno não é verificado aqui. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L356), 356-435 | Mistério <!-- mystery: Qual caminho de cálculo deve controlar os valores gerados? --> |
| BP-08 | As regiões 1-25 selecionam a tabela local de fatores; todos os demais valores selecionam 1.0000, embora a tabela tenha 27 entradas. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L192), 192-219; [ramificação](legacy-sifap/natural-programs/BATCHPGT.NSP#L390), 390-394 | Inferida |
| BP-09 | O fator familiar é 1 para zero dependentes; até 2, é `1 + count * .05`; até 4, `1.10 + (count-2)*.03`; caso contrário, `1.16 + (count-4)*.02`. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L397), 397-409 | Inferida |
| BP-10 | O primeiro teto de renda correspondente seleciona os fatores 1/.85/.70/.55/.40 em 300/600/1000/1500/9999.99. O auxiliar não faz atribuição quando todos os tetos são excedidos. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L222), 222-231; [auxiliar](legacy-sifap/natural-programs/BATCHPGT.NSP#L585), 585-592 | Mistério <!-- mystery: Qual fator deve ser usado quando nenhuma faixa de renda corresponde? --> |
| BP-11 | Os fatores de idade são 1.15 a partir de 65 anos; 1.10 a partir de 60; 1.05 abaixo de 18; caso contrário, 1. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L415), 415-427 | Inferida |
| BP-12 | Multiplicar os fatores base, regional, familiar, de renda e de idade e, em seguida, `1 + adjustment`; passar os valores pelo intermediário inteiro nas etapas mostradas. | Ubiquitous | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L430), 430-439 | Inferida; o comportamento exato da atribuição numérica exige caracterização em tempo de execução |
| BP-13 | Em dezembro, definir o tipo como `D` e somar o produto da base, do fator regional e do fator de idade; para o tipo de programa `A`, somar também um bônus de 15% do benefício calculado. Os outros meses mantêm o tipo `N` e bônus zero. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L437), 437-454 | Inferida |
| BP-14 | Descontar 3% somente quando o valor bruto for estritamente maior que 500. Nenhuma chamada a `CALCDSCT` aparece neste corpo. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L457), 457-462 | Inferida; uma referência no cabeçalho não é uma aresta de chamada |
| BP-15 | O valor líquido é o bruto menos os descontos; um líquido negativo é substituído por zero antes da etapa do intermediário inteiro. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L465), 465-470 | Inferida |
| BP-16 | Incrementar o maior número de pagamento existente e a sequência do lote; armazenar o status `G` e confirmar cada pagamento antes de gravar o registro bancário de trabalho de 240 caracteres. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L240), 240-242; [armazenamento](legacy-sifap/natural-programs/BATCHPGT.NSP#L472), 472-502 | Mistério <!-- mystery: Como os pagamentos confirmados são reconciliados com uma falha posterior na gravação do arquivo de trabalho? --> |
| BP-17 | A cada 1000 registros gerados, gravar o progresso incluindo o último CPF. Os caminhos de rejeição e erro também imprimem valores de CPF. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L509), 509-516; [rejeição](legacy-sifap/natural-programs/BATCHPGT.NSP#L279), 279-288 | Inferida; é necessária uma revisão de saída sensível, sem reproduzir valores aqui |
| BP-18 | Após o laço, solicitar uma auditoria `BT` para `PGTO` e confirmar, depois fechar ambos os arquivos de trabalho. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L539), 539-549 | Inferida; corpo de auditoria fornecido por `CCAUDIT` |
| BP-19 | Retornar 8 se nenhum pagamento foi gerado; caso contrário, retornar 4 se ocorreu alguma rejeição, senão 0. A verificação de zero registros gerados precede a verificação de rejeição. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L558), 558-566 | Inferida; RC 8 sozinho não comprova processamento anterior bem-sucedido |
| BP-20 | Em caso de erro Natural, registrar o contexto, desfazer a transação atual, fechar os arquivos de trabalho e retornar 12. Pagamentos confirmados anteriormente estão fora dessa transação atual. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L572), 572-582 | Inferida; comportamento em tempo de execução não executado |

## VALELEG.NSN

Declarações: [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L15),
15-66. A área `PDACALC` de 16 campos é a interface; `BENEFIC` e `SOCPROG`
são lidos. O array local de motivos é `A60/1:10`; apenas o primeiro motivo é retornado.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| VE-01 | Beneficiário ausente retorna 2001; programa ausente retorna 2003; programa inativo retorna 2004, todos com retorno antecipado. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L84), 84-118 | Inferida |
| VE-02 | A busca do beneficiário sobrescreve idade, renda, dependentes, região e status fornecidos. A idade usa o ano-calendário atual, diferentemente do cálculo em lote baseado no período. | Event-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L68), 68-97 | Mistério <!-- mystery: Qual data de referência e convenção de século a elegibilidade deve usar durante o reprocessamento? --> |
| VE-03 | A região 99 retorna sucesso depois da verificação do status do programa, mas antes das verificações de status do beneficiário, idade, renda e documentação. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L114), 114-128 | Mistério <!-- mystery: O que autoriza o caminho de sucesso antecipado da região 99 e para quais verificações? --> |
| VE-04 | O status `S`, `C`/`D` ou `I` acrescenta um motivo de rejeição. A ramificação externa diferente de `A` não tem rejeição final para um status não reconhecido. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L133), 133-151 | Inferida; o status desconhecido precisa de um exemplo de limite |
| VE-05 | Idades mínima/máxima positivas ativam rejeição estrita abaixo/acima; zero desativa o respectivo limite. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L156), 156-169 | Inferida |
| VE-06 | Um `MAX-PERCAP-INCOME` positivo é comparado diretamente com a renda familiar; excedê-lo acrescenta um motivo de rejeição. Não ocorre divisão por pessoa neste ponto. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174), 174-180 | Mistério <!-- mystery: O teto configurado é por família ou por pessoa? --> |
| VE-07 | O tipo `A` rejeita renda acima de 600 sem dependente e, de forma independente, rejeita documentação diferente de `S`; `P` rejeita idade abaixo de 60; `T` rejeita idades fora de 16-65; outros tipos são rejeitados. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L185), 185-219 | Inferida |
| VE-08 | Um código de elegibilidade não vazio chama um auxiliar: o primeiro caractere `R` exige NIS diferente de zero; o segundo caractere `D` exige pelo menos um dependente. Ele não chama a validação de documentos. | Optional | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L224), 224-226; [auxiliar](legacy-sifap/natural-programs/VALELEG.NSN#L249), 249-267 | Mistério <!-- mystery: Qual é a gramática compatível do código de elegibilidade e a referência ao campo da view fora de FIND é válida no ambiente de execução pretendido? --> |
| VE-09 | Elegível retorna 0 e mensagem em branco; caso contrário, retorna 2010 e o primeiro motivo acumulado, não a lista completa de motivos. | Event-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L231), 231-237 | Inferida |
| VE-10 | Erros Natural definem 9999 com o contexto de erro/linha/programa e retornam ao chamador. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L240), 240-246 | Inferida |

## CALCBENF.NSN

Declarações: [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L16),
16-93. `PDACALC` fornece a interface; o CPF local é numérico `N11`, convertido
de volta para `A11` na busca. Os fatores são `N3.4`, os valores monetários `P9.2` e o intermediário `N11`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| CB-01 | Reinicializar valores/código/mensagem retornados; mês inválido retorna 2020. Beneficiário/programa ausente retorna 2001/2003, e status do beneficiário diferente de `A` retorna 2002. | Unwanted behavior | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L148), 148-197 | Inferida; o campo de status do programa é declarado, mas não é verificado aqui |
| CB-02 | O beneficiário armazenado fornece programa, data de nascimento, dependentes, região e renda, em vez de depender de todos os campos de contexto fornecidos. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L165), 165-197 | Inferida |
| CB-03 | As regiões 1-25 usam a tabela local; outros valores usam 1. As ramificações do fator familiar correspondem a BP-09, incluindo uma ramificação final sem limite para a quantidade de dependentes. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L99), 99-125; [ramificações](legacy-sifap/natural-programs/CALCBENF.NSN#L200), 200-219 | Inferida |
| CB-04 | Selecionar o primeiro teto de renda 300/600/1000/1500/9999.99 com os fatores 1/.85/.70/.55/.40. A ausência de correspondência não tem atribuição alternativa explícita. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L128), 128-137; [auxiliar](legacy-sifap/natural-programs/CALCBENF.NSN#L347), 347-354 | Mistério <!-- mystery: Qual resultado é pretendido acima do teto final de renda? --> |
| CB-05 | A idade é o ano do período menos o ano de nascimento armazenado; os fatores são 1.15 a partir de 65 anos, 1.10 a partir de 60, 1.05 abaixo de 18, senão 1. O exemplo da janela de século logo acima está comentado. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L225), 225-252 | Inferida; não tratar instruções IF comentadas como executadas |
| CB-06 | Multiplicar a base pelos fatores regional/familiar/renda/idade e por `1 + adjustment`, depois usar o intermediário `N11`. Em dezembro, somar o produto da base, do fator regional e do fator de idade, mais 15% do benefício para o tipo `A`; outros tipos definem o bônus como zero. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L258), 258-293 | Mistério <!-- mystery: O comentário sobre o décimo terceiro pagamento menciona meses ativos, mas a fórmula executável usa o fator de idade; qual intenção é válida? --> |
| CB-07 | O `CALC-DISC` interno desconta 3% somente acima de 500, não o algoritmo completo e independente de descontos. O líquido tem piso zero. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L296), 296-306; [auxiliar](legacy-sifap/natural-programs/CALCBENF.NSN#L358), 358-366 | Inferida; `PERFORM CALC-DISC` não é `CALLNAT CALCDSCT` |
| CB-08 | Armazenar e confirmar um registro `PAYMENT` antes de retornar os valores calculados. O bloco de atribuição mostrado não atribui `NUM-PAYMENT`, embora ele exista na view. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L309), 309-328 | Mistério <!-- mystery: Como identificadores, gravações duplicadas e propriedade da transação são tratados quando BATCHPGT também armazena um pagamento? --> |
| CB-09 | Em caso de erro Natural, imprimir o contexto do erro, desfazer a transação atual e terminar com 12, em vez de retornar um erro de PDA. | Unwanted behavior | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L370), 370-376 | Inferida; comparar com VE-10 antes de presumir um contrato de erro comum |

## CALCDSCT.NSP

Declarações: [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L12),
12-57. Este é um programa interativo, não um chamado de `PDACALC`. A view de
pagamento inclui `GRP-DISC (1:8)`; um tipo de três caracteres é movido para um `A1` local.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| DS-01 | Informar CPF e número do pagamento; aceitar um pagamento encontrado somente se o CPF corresponder. Pagamento ausente/divergente ou beneficiário ausente encerra a rotina. | Unwanted behavior | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L71), 71-99 | Inferida |
| DS-02 | A contribuição inicial usa o primeiro teto bruto 500/1000/2000/9999.99 com as alíquotas .03/.05/.07/.09. Se nenhum teto corresponder, este auxiliar não acrescenta valor. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L61), 61-69; [auxiliar](legacy-sifap/natural-programs/CALCDSCT.NSP#L197), 197-205 | Inferida |
| DS-03 | Percorrer as ocorrências de descontos existentes. Ignorar se uma data final diferente de zero for anterior a hoje ou se a data inicial for posterior a hoje; os extremos são inclusivos. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L113), 113-125 | Inferida; usa hoje, não o período do pagamento |
| DS-04 | Os tipos `J`, `P`, `A` usam um valor fixo positivo; caso contrário, bruto * percentual / 100. O tipo `I` sempre usa percentual; `S` usa 1%; `NONE` não acrescenta nada. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L127), 127-167 | Inferida; todas as ramificações DECIDE foram preservadas |
| DS-05 | Após cada ocorrência diferente de `J`, limitar o total acumulado a 30% do bruto se ele exceder esse valor. `J` ignora essa verificação somente em sua própria iteração. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L106), 106-110; [limite](legacy-sifap/natural-programs/CALCDSCT.NSP#L169), 169-174 | Mistério <!-- mystery: Descontos não judiciais posteriores devem limitar valores judiciais anteriores, tornando o resultado dependente da ordem? --> |
| DS-06 | Converter o total pelo intermediário inteiro, atualizar apenas `AMT-DISC-TOTAL` e confirmar. Este bloco não recalcula o líquido nem grava auditoria. | Event-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L179), 179-194 | Inferida; a reconciliação dos totais precisa de revisão |
| DS-07 | Erro Natural imprime o contexto, desfaz a transação atual e termina com 12. | Unwanted behavior | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L209), 209-215 | Inferida |

## CALCCORR.NSP

Declarações: [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L12),
12-82. As entradas são CPF `N11` e períodos inicial/final `N6`; a tabela de índices tem
10 posições de ano por 12 meses (`N3.6`), com um acumulador `N5.6`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| CR-01 | Rejeitar período inicial maior que o final; validar CPF por `SUBVALCP` e parar em caso de retorno diferente de zero. Não ocorre validação separada do intervalo do mês. | Unwanted behavior | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L145), 145-168 | Inferida |
| CR-02 | Ler por CPF, parar quando o CPF mudar, ignorar períodos anteriores ao início, parar acima do fim e ignorar registros já corrigidos (`S`). | State-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L174), 174-188 | Mistério <!-- mystery: A ordenação por CPF justifica parar no primeiro período acima do fim solicitado? --> |
| CR-03 | Carregar índices de 2010-2012. Para cada pagamento, iniciar com fator 1 e aplicar uma vez o índice do ano/mês desse pagamento; não há laço que avance até o período final solicitado. | Event-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L86), 86-128; [auxiliar](legacy-sifap/natural-programs/CALCCORR.NSP#L229), 229-239 | Mistério <!-- mystery: Pretende-se usar um fator de um único mês e o que cobre os anos ausentes da tabela? --> |
| CR-04 | Somente um valor positivo de corrigido menos original dispara a atualização do valor/data/indicador de correção; bruto e líquido não são alterados. Diferenças não positivas deixam o registro sem marcação. | State-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L190), 190-219 | Inferida |
| CR-05 | Confirmar alterações do pagamento antes de chamar `WRITE-AUDIT`; nenhuma confirmação explícita sucede essa chamada de auditoria na mesma iteração do laço ou após o laço. | Event-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L204), 204-226 | Mistério <!-- mystery: O que confirma o registro final de auditoria e garante atomicidade com a correção? --> |
| CR-06 | Os blocos IF históricos de ajuste monetário são apenas comentários. Erro Natural desfaz a transação atual e termina com 12. | Unwanted behavior | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L130), 130-143; [erro](legacy-sifap/natural-programs/CALCCORR.NSP#L247), 247-253 | Inferida; fórmulas comentadas não são regras ativas |

## BATCHCON.NSP

Declarações: [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L20),
20-103. A entrada é um registro de trabalho de 240 caracteres; o número do documento é lido como `A10`
e convertido para `N15`. Os centavos retornados usam `N15`, e os valores/diferença usam `P9.2`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| BC-01 | Informar período/rótulo do arquivo; ler o arquivo de trabalho 1 e processar somente o tipo de registro `3`. Extrair CPF em 44/11, valor em 120/15, data em 140/8, retorno em 231/2 e documento em 74/10; converter o valor de centavos. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L120), 120-166 | Inferida; o rótulo do arquivo é impresso, não usado para vincular o arquivo de trabalho |
| BC-02 | Localizar pelo número do pagamento e, em seguida, exigir igualdade de CPF e período; caso contrário, contar como não encontrado, registrar e ignorar. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L169), 169-185 | Inferida |
| BC-03 | Tornar absoluta a diferença de valor. Valores estritamente maiores que .01 são divergências e recebem auditoria de divergência; diferenças até .01 seguem o caminho reconciliado. | State-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L188), 188-203 | Inferida |
| BC-04 | O retorno `00` define status `P`, data de crédito, literal de banco 1 e retorno bancário; `01` define `D`; `02` define `E`. Cada ramificação reconhecida atualiza e confirma. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-227 | Mistério <!-- mystery: Por que a identidade bancária analisada é ignorada em favor de um valor fixo de banco? --> |
| BC-05 | Um código bancário desconhecido apenas gera registro, depois de o contador de reconciliados ter sido incrementado; a auditoria de reconciliação ainda ocorre. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L201), 201-235 | Mistério <!-- mystery: Códigos de retorno desconhecidos devem contar como reconciliados e permitir RC 0? --> |
| BC-06 | A auditoria de reconciliação armazena a ação `CO`; a auditoria de divergência armazena `DV` e valores antes/depois. Ambas usam atribuições diretas à view e confirmam independentemente das atualizações de pagamento. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L311), 311-343 | Mistério <!-- mystery: Como os registros diretos de auditoria se alinham aos campos de CCAUDIT e ao significado da ação CO? --> |
| BC-07 | Uma auditoria `BT` final herda a sequência de auditoria direta e depois confirma. Retornar 4 somente se houver divergências ou registros não encontrados; caso contrário, 0. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L275), 275-294 | Inferida |
| BC-08 | Erro Natural registra o contexto, desfaz a transação atual, fecha o arquivo de trabalho 1 e termina com 12. A alternativa do Banco Real está comentada. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L239), 239-257; [erro](legacy-sifap/natural-programs/BATCHCON.NSP#L299), 299-308 | Inferida; nenhum caminho ativo para um segundo banco foi estabelecido |

## BATCHREL.NSP

Declarações: [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L22),
22-78. Os arrays de região/status têm cinco posições; os totais brutos usam `P13.2` e
`P15.2`, o intermediário de arredondamento usa `N15` e as linhas de arquivamento, `A132`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| BL-01 | Período zero termina com 12. Ler por período a partir do valor solicitado e parar quando ele mudar. | Unwanted behavior | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L118), 118-138 | Inferida |
| BL-02 | O período `AT BREAK OF` e `AT END OF DATA` emitem mensagens de contagem acumulada; são ganchos de relatório, não predicados adicionais de seleção. | Event-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L128), 128-134 | Inferida |
| BL-03 | Resolver a região do beneficiário, usando zero como padrão antes da busca. Os códigos 1-5/6-10/11-15/16-20 são mapeados para os grupos 1/2/3/4; todos os demais valores são mapeados para o grupo 5. | State-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L141), 141-163 | Mistério <!-- mystery: Beneficiários ausentes e a região 99 devem ser incluídos nos totais do Centro-Oeste? --> |
| BL-04 | Os totais brutos regionais/gerais usam um intermediário que recebe `gross + .005`, seguido de conversão para inteiro; os totais por status usam diretamente o bruto armazenado. Descontos/líquidos são somados diretamente. | Ubiquitous | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L165), 165-198 | Mistério <!-- mystery: Quais totais são reconciliados após a atribuição intermediária de duas casas decimais e qual arredondamento é pretendido? --> |
| BL-05 | O status `G/P/C/D/E` é mapeado para os cinco grupos do relatório; `NONE` é mapeado para gerado. | State-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L177), 177-192 | Inferida; valores desconhecidos não formam um grupo separado |
| BL-06 | Nenhum pagamento selecionado retorna 4. Caso contrário, imprimir resumos por região/status/geral, gravar registros de trabalho `REG`, `STS`, `TOT`, fechar o arquivo e retornar 0. | Event-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L203), 203-253 | Inferida; o cabeçalho é impresso uma vez pela chamada explícita ao auxiliar |
| BL-07 | Erro Natural gera registro, desfaz a transação atual, fecha o arquivo de saída e retorna 12. O programa não contém mutação do banco de dados. | Unwanted behavior | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L258), 258-280 | Inferida |

## CADBENEF.NSP

Declarações: [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L13),
13-104. A tela aceita CPF/programa/região numéricos e depois formata chaves alfanuméricas.
O endereço local é `A80`, mas a rua da view é `A60`; as mensagens de validação são `A60/1:10`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| CA-01 | Aceitar somente as operações `I` e `A`; rejeitar CPF zero, nome em branco, data de nascimento zero e sexo diferente de `M/F`. Falhas definem um erro e saem do laço externo; a mensagem é impressa depois. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L139), 139-186; [saída](legacy-sifap/natural-programs/CADBENEF.NSP#L337), 337-339 | Inferida; nenhuma operação de exclusão aparece no DECIDE executável |
| CA-02 | Executar a validação interna de CPF e `SUBVALCP`, mas condicionar o salvamento ao `#CPF-VALID` interno, não ao código de retorno corporativo. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L152), 152-168 | Mistério <!-- mystery: Qual implementação de CPF é autoritativa quando os resultados divergem? --> |
| CA-03 | Um retorno diferente de zero de `SUBVALNI` produz um aviso sem definir o indicador que bloqueia o salvamento. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L193), 193-201 | Inferida |
| CA-04 | Buscar o CPF formatado; adicionar um beneficiário existente ou atualizar um ausente define erro e sai. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L205), 205-223 | Inferida |
| CA-05 | Calcular a idade subtraindo o ano de nascimento do ano atual. Na inclusão, inicializar o status `A`; para idade estritamente maior que 75, atribuir `S`. O texto sobre a janela de século está comentado. | State-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L225), 225-256 | Mistério <!-- mystery: O que valida a suspensão automática e o status gravado nas atualizações aos 75 anos ou menos? --> |
| CA-06 | Chamar `VALBENEF`; o resultado `I` apenas grava um aviso. Ele não bloqueia o armazenamento. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L263), 263-268 | Inferida |
| CA-07 | Inserir identidade, contato, programa, renda, quantidade de dependentes, datas, região e NIS; copiar o endereço local mais largo para o campo de rua; adicionar uma auditoria `IN` e confirmar em conjunto. | Event-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L271), 271-304 | Mistério <!-- mystery: Quais informações de endereço podem ser perdidas no limite de A80 para A60? --> |
| CA-08 | Atualizar nome, rua/cidade/UF/CEP, telefone, RG, status, renda, quantidade de dependentes e data de atualização. Data de nascimento, sexo, programa, região e NIS fornecidos na tela não são atribuídos nesta ramificação de atualização. Adicionar auditoria `AL` e confirmar. | Event-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L305), 305-331 | Inferida; o padrão de DECIDE imprime operação inválida |
| CA-09 | A rotina interna de CPF mapeia os caracteres `0`-`9`, rejeita `NONE`, calcula dois dígitos verificadores com somas ponderadas e uma expressão aritmética de resto; divergências definem o valor como inválido. Não há rejeição de dígitos iguais neste corpo. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L344), 344-413 | Mistério <!-- mystery: O resto aritmético e o MOVE de numérico para alfanumérico são equivalentes ao validador compartilhado nas entradas de limite? --> |
| CA-10 | Erro Natural imprime o contexto, desfaz a transação atual e termina com 12. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L423), 423-428 | Inferida |

## CADDEPEN.NSP

Declarações: [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L12),
12-82. A view do beneficiário tem dez ocorrências de dependentes, enquanto a proteção
da inclusão usa um limite diferente. A tela também aceita campos de documento e sexo.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| DP-01 | Titular ausente interrompe o processamento; status do titular `C` ou `D` impede inclusões. Outros status não são bloqueados por esta proteção. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L95), 95-113 | Inferida |
| DP-02 | Antes de cada inclusão, parar quando a quantidade atual for maior que 5; incrementar depois, antes de escolher a ocorrência de destino. Uma quantidade atual de 5 passa por essa proteção. | State-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L117), 117-120; [incremento](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-194 | Mistério <!-- mystery: O limite de negócio pretendido é cinco, seis ou as dez ocorrências declaradas? --> |
| DP-03 | Nome em branco ou parentesco fora de `FI/CO/IR/OU` define erro e repete a entrada. Nenhuma validação executável da data de nascimento ou do sexo aparece aqui. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L145), 145-160 | Inferida |
| DP-04 | Falha na validação compartilhada de CPF apenas atribui uma mensagem; não define `#ERR` nem imprime essa mensagem neste ponto. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L167), 167-171 | Inferida; o comentário indica modo de aviso, e o efeito executável é registrado separadamente |
| DP-05 | Um CPF de dependente diferente de zero que corresponda entre a quantidade armazenada define erro e repete a entrada; CPF zero ignora este predicado de duplicidade. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L174), 174-188 | Inferida |
| DP-06 | Gravar nome, data de nascimento, parentesco, CPF e quantidade; nenhuma atribuição a documento/sexo/status/deficiência do dependente ocorre no bloco ativo de armazenamento. Adicionar auditoria `AL` e confirmar. | Event-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-213 | Mistério <!-- mystery: Quais atributos capturados ou declarados do dependente devem persistir e ser inicializados? --> |
| DP-07 | Continuar somente quando a resposta for exatamente `S`; qualquer outro valor encerra. | Event-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L215), 215-225 | Inferida |
| DP-08 | Incluir `CCVALCPF` e `CCAUDIT`; em caso de erro, desfazer a transação atual e terminar com 12. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L230), 230-247 | Inferida |

## CADPROG.NSP

Declarações: [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L12),
12-72. A entrada numérica `N4` do programa é formatada como `A4`; a base/renda máxima
local usa `P9.2`, os campos armazenados da view usam `P7.2`; o fator K é `N5.6`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| PR-01 | Aceitar `I` ou `C`; rejeitar outras operações. `C` chama o auxiliar de consulta e sai antes da entrada de inclusão. | Event-driven | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L79), 79-92 | Inferida |
| PR-02 | A inclusão busca o código formatado do programa e rejeita um registro existente; o bloco sem registro limpa o indicador de encontrado. | Unwanted behavior | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L110), 110-121 | Inferida |
| PR-03 | Calcular K como `1 + adjustment * .347215`, armazenar a base multiplicada por K, manter o fator de ajuste e atribuir o status `A`. Nenhuma outra proteção de tipo/data/idade/renda aparece antes do armazenamento. | Ubiquitous | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124), 124-139 | Mistério <!-- mystery: Qual é a proveniência de .347215 e sua relação com o ajuste de cálculo posterior? --> |
| PR-04 | Adicionar auditoria `IN` do programa com CPF afetado em branco e confirmá-la com o cadastro. A consulta exibe campos ou imprime não encontrado a partir de `*NUMBER`. | Event-driven | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L140), 140-171 | Inferida |
| PR-05 | Erro Natural desfaz a transação atual e termina com 12. | Unwanted behavior | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L181), 181-186 | Inferida |

## CCVALCPF.NSC

O chamador declara os onze campos de trabalho obrigatórios; a lista comentada de campos está em
[CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L19), 19-30.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| CV-01 | Rejeitar um CPF que não corresponda à máscara de onze dígitos ou ao padrão do DECIDE de dígitos; rejeitar dígitos todos iguais após o laço de comparação. | Unwanted behavior | [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L39), 39-90 | Inferida; todos os valores de dígito e NONE foram lidos |
| CV-02 | Calcular o primeiro/segundo dígito usando pesos 10..2 e 11..2 com `DIVIDE ... REMAINDER`; resto abaixo de 2 é mapeado para zero, caso contrário, 11 menos o resto. Qualquer divergência invalida. | Unwanted behavior | [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L92), 92-130 | Inferida; sem acesso a DDM ou transação |

## VALBENEF.NSN

Declarações: [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15),
15-71. Dez parâmetros explícitos incluem um array de saída com dez mensagens. Uma view `BENEFIC`
é declarada, mas nunca acessada; CEP é aceito, mas não validado no corpo.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| VB-01 | Inicializar resultado `V` e contagem de erros zero; cada falha no auxiliar de CPF/data/nome adiciona sua mensagem e define o resultado `I`. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L116), 116-151 | Inferida |
| VB-02 | Validar UF na tabela de 27 entradas somente quando não estiver em branco. Aceitar status somente em `A/S/C/I/D`; caso contrário, acrescentar um erro. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L156), 156-179 | Inferida; UF em branco é permitida por esta proteção |
| VB-03 | O DECIDE de dígitos do CPF aceita `0`-`9` e rejeita `NONE`. Dígitos iguais são rejeitados, exceto na ramificação aninhada de prefixo zero, que retorna sucesso para o caso de todos os zeros antes do cálculo do dígito verificador. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L196), 196-245 | Mistério <!-- mystery: A exceção de todos os zeros ainda é autorizada, considerando que SUBVALCP rejeita zero como ausente? --> |
| VB-04 | Duas somas ponderadas usam expressões aritméticas de resto; resto abaixo de 2 produz zero, caso contrário, 11 menos o resto; qualquer divergência do dígito verificador invalida. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L247), 247-281 | Inferida; comparar a semântica numérica com CCVALCPF por caracterização |
| VB-05 | Rejeitar ano fora de 1900..ano atual, mês fora de 1..12 e dia fora da tabela fixa de meses. Fevereiro sempre tem 29; não há comparação de ano bissexto nem da data futura completa. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L102), 102-114; [auxiliar de data](legacy-sifap/natural-programs/VALBENEF.NSN#L284), 284-313 | Mistério <!-- mystery: Quais regras de validade de data são pretendidas para fevereiro não bissexto e datas futuras no ano atual? --> |
| VB-06 | Rejeitar nome em branco; caso contrário, considerá-lo válido quando o primeiro espaço estiver em posição maior que 1. O campo de largura fixa não é aparado antes deste teste. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L316), 316-331 | Mistério <!-- mystery: O preenchimento permite que um nome de uma só palavra satisfaça o teste de nome/sobrenome? --> |
| VB-07 | Em caso de erro Natural, acrescentar o contexto do erro, definir o resultado `I` e retornar pelos parâmetros; não ocorre gravação no banco de dados. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L186), 186-193 | Inferida |

## VALDOCS.NSP

Declarações: [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L14),
14-52. As entradas numéricas CPF/NIS são `N11`; RG/CTPS `A15`, título de eleitor `A12`,
mensagens `A60/1:5`, prefixos especiais `A3/1:8`. A view declarada não é acessada.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| VD-01 | Falhas de CPF e RG acrescentam erros e marcam como inválido; depois, executar o auxiliar de documento especial antes da validação do NIS. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L78), 78-98 | Inferida |
| VD-02 | O CPF interno rejeita zero, caracteres de dígitos inválidos e qualquer dígito verificador divergente. Resto abaixo de 2 é mapeado para zero; a alternativa é mapeada para 11 menos o resto. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L137), 137-204 | Inferida; este auxiliar não exclui dígitos iguais |
| VD-03 | Rejeitar RG em branco; o comprimento é a posição anterior ao primeiro espaço, ou 15 se não houver espaço; rejeitar comprimento abaixo de 5. Não aparece validação de UF emissora/dígito verificador. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L207), 207-223 | Inferida |
| VD-04 | Os prefixos `000/001/002/010/011/099/100/999` marcam como especial, definem CPF válido/resultado `V` e zeram a contagem de erros, incluindo erros anteriores de RG. | Optional | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L58), 58-65; [auxiliar](legacy-sifap/natural-programs/VALDOCS.NSP#L228), 228-241 | Mistério <!-- mystery: Quais isenções podem zerar erros anteriores de documentos e quem é responsável pela lista de prefixos? --> |
| VD-05 | Falha em `SUBVALNI` acrescenta um novo erro após a reinicialização e define como inválido. A saída imprime a contagem final de erros e, opcionalmente, um aviso de documento especial. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L106), 106-125 | Inferida; o tratamento de prefixo especial não ignora esta verificação posterior do NIS |
| VD-06 | Título de eleitor/CTPS são informados, mas não verificados; nenhuma atribuição persiste `IND-DOCS-OK`. Erro Natural marca como inválido e termina com 12. | Event-driven | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L67), 67-134 | Mistério <!-- mystery: Qual processo persiste a aprovação da documentação e valida os identificadores complementares? --> |

## SUBVALCP.NSN

Declarações: [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28),
28-42, mais `PDAVALID`. O parâmetro NIS não utilizado ainda pertence ao contrato posicional.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
| SC-01 | Reinicializar saídas e indicador especial `N`; rejeitar tipo diferente de `C` com 1004, CPF em branco/todos os zeros com 1002 e CPF não numérico com 1005, nessa ordem. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L44), 44-66 | Inferida |
| SC-02 | Falha no `CCVALCPF` compartilhado retorna 1001; sucesso retorna 0/mensagem em branco. Nenhuma ramificação retorna o código 1003 separado do cabeçalho da PDA. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L71), 71-82; [inclusão](legacy-sifap/natural-programs/SUBVALCP.NSN#L94), 94 | Inferida; cabeçalho e implementação devem ser diferenciados |
| SC-03 | Erro Natural retorna 9999 e contexto na mensagem, sem entrada, saída de tela ou acesso ao banco de dados. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L85), 85-91 | Inferida |

## SUBVALNI.NSN

Declarações: [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38),
38-50, mais `PDAVALID`. Os dígitos são `N1/1:11`; os dez pesos são `N1`;
soma/quociente são `N5`, resto/índice `N2`, dígito verificador `N1`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| SN-01 | Reinicializar saídas/indicador especial; rejeitar tipo diferente de `N` com 1004, NIS em branco/todos os zeros com 1010 e entrada não numérica com 1012. | Unwanted behavior | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L52), 52-74 | Inferida |
| SN-02 | Extrair dígitos pelo DECIDE `0`-`9` (`NONE` atribui zero após a proteção anterior da máscara). Usar pesos 3,2,9,8,7,6,5,4,3,2; resto abaixo de 2 produz zero, caso contrário, 11 menos o resto. | Ubiquitous | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L102), 102-150 | Inferida |
| SN-03 | Um décimo primeiro dígito divergente retorna 1011; caso contrário, retornar 0 com mensagem em branco. Erro Natural retorna 9999/contexto. | Unwanted behavior | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L79), 79-99 | Inferida; sem acesso ao banco de dados ou interação com tela |

## CONSBENF.NSP

Declarações: [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L18),
18-104. Os valores de busca são `N11`, CPF armazenado `A11`, máscara `A14`; arrays
de histórico com doze posições são declarados, mas o laço do histórico imprime diretamente da view.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| CQ-01 | PF3 sai; tipo de busca em branco usa `C` como padrão. A busca por CPF chama `SUBVALCP` e usa REINPUT em caso de falha. | Event-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L113), 113-144 | Inferida |
| CQ-02 | DECIDE `C/N` localiza por CPF/NIS, respectivamente, e usa REINPUT em caso de ausência; outros tipos de busca usam REINPUT como inválidos. A busca por NIS não chama `SUBVALNI`. | Unwanted behavior | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L147), 147-166 | Inferida |
| CQ-03 | A exibição ocorre dentro do FIND do beneficiário, monta um endereço e mapeia `A/S/C/I/D` para rótulos de status; caso contrário, `UNKNOWN`. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L199), 199-262 | Inferida; nenhum membro MAP é referenciado pela entrada executável |
| CQ-04 | Ler pagamentos por CPF; parar quando o CPF mudar ou a contagem ultrapassar 12. Nenhuma ordem decrescente de período é especificada. Histórico zero imprime uma mensagem de ausência de pagamentos. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L264), 264-290 | Mistério <!-- mystery: O que estabelece que estes são os doze pagamentos mais recentes, e não os primeiros doze retornados pela ordem de CPF? --> |
| CQ-05 | CPF numérico abaixo de 10000000000 expõe as três primeiras posições e mascara o restante; caso contrário, as posições 7-11 permanecem visíveis. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L298), 298-311 | Mistério <!-- mystery: Qual política de mascaramento de CPF é autorizada nas consultas e relatórios? --> |
| CQ-06 | Após uma busca bem-sucedida, gravar uma auditoria `CO`/`BENF` e confirmar usando o CPF atribuído pelo auxiliar de exibição. Este caminho de consulta não é somente leitura no banco de dados. | Event-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L168), 168-181; [inclusão](legacy-sifap/natural-programs/CONSBENF.NSP#L314), 314 | Mistério <!-- mystery: Como esta auditoria de consulta se reconcilia com o comentário de CCAUDIT que exclui CO? --> |
| CQ-07 | Erro Natural grava o contexto e executa `ESCAPE ROUTINE`, sem desfazer explicitamente nem terminar neste tratador. | Unwanted behavior | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L188), 188-193 | Inferida; a semântica de recuperação exige validação em tempo de execução |

## RELPGT.NSP

Declarações: [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L17),
17-72. Os períodos são `N6`; filtro numérico de programa zero significa todos; totais `P13.2`;
nome de exibição `A30` recebe parte do `A60` armazenado; a impressora usa 66 linhas por 132 colunas.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| RP-01 | Ler o intervalo de períodos inicial/final; parar acima do fim. Filtro de programa diferente de zero exclui códigos `A4` formatados que não correspondem; zero não filtra. | State-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L96), 96-138 | Inferida; não aparece proteção de validade do intervalo de entrada |
| RP-02 | Quando o programa mudar e o programa anterior não estiver em branco, imprimir/reinicializar um subtotal. O READ externo ordena por período, não por programa. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L123), 123-149 | Mistério <!-- mystery: Os subtotais por programa estão completos quando o mesmo programa ocorre em registros não contíguos ordenados por período? --> |
| RP-03 | Beneficiário ausente deixa nome de exibição/UF em branco. O nome presente é limitado a 30 caracteres; o mascaramento do CPF oculta somente os três primeiros dígitos. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L152), 152-167 | Inferida; comparar a exposição com CQ-05 |
| RP-04 | Mapear os tipos `N/D/T` para normal/décimo terceiro/terceiro, senão outro; os status `G/P/C/D/E` para seus rótulos, senão outro. | State-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170), 170-195 | Inferida |
| RP-05 | Na linha 61 ou posterior, iniciar uma nova página; o gancho do topo da página imprime colunas. O início dos dados reinicializa os totais; o fim dos dados imprime um último subtotal não vazio e os totais gerais. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L115), 115-129; [paginação](legacy-sifap/natural-programs/RELPGT.NSP#L198), 198-230; [auxiliares](legacy-sifap/natural-programs/RELPGT.NSP#L246), 246-271 | Inferida; o subtotal soma 3 ao contador manual de linhas |
| RP-06 | Erro Natural imprime na impressora lógica 1, desfaz a transação atual e termina com 12. O corpo não contém mutação do banco de dados. | Unwanted behavior | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L237), 237-243 | Inferida |

## RELAUDIT.NSP

Declarações: [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L18),
18-66. Os limites de data são `N8`; os filtros opcionais são ação `A2`, usuário `A8`,
entidade `A4`; tipo de saída `A1`, texto de hora `A8`, contadores `N8`.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| RA-01 | Saída em branco usa `T` como padrão; data inicial zero usa 19970101 como padrão, data final zero usa hoje. O READ ordenado por data também ignora abaixo do início e para acima do fim. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L90), 90-123 | Inferida; saída não reconhecida não é rejeitada |
| RA-02 | Sempre excluir a ação `EX` antes dos filtros opcionais, incrementando o contador filtrado mesmo que a própria ação solicitada seja `EX`. | Unwanted behavior | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L125), 125-141 | Mistério <!-- mystery: Quem autorizou a omissão de eventos de exclusão no relatório de auditoria? --> |
| RA-03 | Filtros não vazios de ação, usuário e entidade exigem igualdade exata; cada divergência incrementa filtrados e ignora o registro. | Optional | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L136), 136-157 | Inferida |
| RA-04 | Contar/exibir `IN` inclusão, `AL` alteração, `CO` reconciliação, `CN` consulta, `DV` divergência, senão outro. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L160), 160-182 | Mistério <!-- mystery: Por que o gravador de consultas e o relatório usam significados diferentes de ação para CO/CN? --> |
| RA-05 | Na linha 61 ou posterior, imprimir um cabeçalho. `T` grava detalhes na tela sem descrição; todos os outros valores de saída usam a impressora com descrição. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L184), 184-211; [cabeçalho](legacy-sifap/natural-programs/RELAUDIT.NSP#L279), 279-303 | Inferida |
| RA-06 | O início dos dados reinicializa as contagens de seleção/dia. A quebra do dia reinicializa a contagem diária e imprime um subtotal somente para valores diferentes de `T`; o fim dos dados imprime o total selecionado somente para valores diferentes de `T`. | Event-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L114), 114-116; [ganchos](legacy-sifap/natural-programs/RELAUDIT.NSP#L213), 213-230 | Inferida |
| RA-07 | Saída diferente de `T` também executa um HISTOGRAM do intervalo de datas sem filtros de ação/usuário/entidade nem exclusão de deleções. | Optional | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L256), 256-266 | Mistério <!-- mystery: As contagens do histograma devem representar todos os eventos armazenados ou a população filtrada do relatório? --> |
| RA-08 | Erro Natural imprime o contexto e termina com 12. Este relatório não realiza mutação do banco de dados. | Unwanted behavior | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L271), 271-276 | Inferida |

## SIFAPJ01.jcl e SIFAPJ02.jcl

Os JCLs não têm `DEFINE DATA` Natural. Suas entradas/saídas são alocações DD,
comandos no fluxo e condições de etapas. As instruções de agendamento abaixo são comentários,
não evidências de uma configuração ativa do Control-M.

| ID | Comportamento operacional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| J1-01 | STEP010 executa `NATBATCH` com DBID 57/FNR 150; comandos no fluxo fazem logon em `SIFAPPRD`, chamam `BATCHPGT` e fornecem o período literal 202601. As saídas de trabalho têm comprimentos 240 e 120. | Event-driven | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L46), 46-74 | Inferida; não comprova o vínculo implantado entre banco de dados e arquivo |
| J1-02 | STEP020 tem `COND=(4,LT,STEP010)`, ignorando a cópia quando 4 é menor que o código de retorno normal anterior. STEP030 usa `COND=(5,GT,STEP010)` e `IEFBR14`. | Unwanted behavior | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L76), 76-93 | Mistério <!-- mystery: O que realmente envia uma notificação de falha e como RC 8 deve ser tratado pelo fluxo operacional? --> |
| J1-03 | Os comentários descrevem execução às 22:00 do primeiro dia útil, janela de quatro horas, sucessor somente com RC 0 e reinício no mesmo período. | Event-driven | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L13), 13-33 | Inferida somente dos comentários; a segurança do reinício permanece em aberto devido a CB-08/BP-16 |
| J2-01 | STEP010 chama `BATCHREL` com 202601; STEP020 chama `RELPGT` com início/fim 202601 e filtro 0000, usando a mesma comparação de RC da etapa de cópia. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L49), 49-101 | Inferida; literais não são uma substituição implementada pelo agendador |
| J2-02 | Alocar registros de impressora com 133 caracteres e linhas de trabalho de arquivamento com 132. Um segundo DD de impressora é alocado para a etapa de detalhes, mas o corpo RELPGT lido usa apenas a impressora 1. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56), 56-64; [DDs de detalhes](legacy-sifap/natural-programs/SIFAPJ02.jcl#L84), 84-90 | Inferida; nenhum relatório separado da impressora 2 foi inferido |
| J2-03 | Os comentários descrevem execução às 06:00 do segundo dia útil após RC 0 de `SIFAPJ01` e reexecução somente leitura. Os corpos dos dois programas corroboram a ausência de gravações no banco de dados, não a ausência de arquivos de saída repetidos. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L13), 13-36 | Inferida dos comentários e do código-fonte; agendamento em tempo de execução não inspecionado |

## Declarações compartilhadas revisadas

| Membro | Declaração observada | Evidência | Limite |
|---|---|---|---|
| PDACALC.NSA | Área posicional com 16 campos: CPF, programa, período, região, renda, dependentes, idade, status, base, bruto, descontos, bônus, líquido, tipo de pagamento, código de retorno e mensagem. As chaves são alfanuméricas, exceto o período; os campos de valor são `P9.2`. | [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L49), 49-79 | As descrições dos códigos de retorno no cabeçalho são um contrato declarado, não evidência de que cada chamado implemente todos os códigos. |
| PDAVALID.NSA | Seis campos em ordem: tipo `A1`, CPF `A11`, NIS `A11`, retorno `N4`, mensagem `A60`, indicador especial `A1`. | [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43), 43-57 | `USING` importa declarações; um chamador ainda precisa passar todos os campos na mesma ordem. |
| LDASIFAP.NSL | Fatores regionais/UFs, tabelas de renda e contribuição, UFs válidas, dias dos meses, campos de data/trabalho e um pivô de século inicializado em 50. | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L32), 32-107 | Sem ramificações executáveis. Fevereiro é inicializado com 29; importar esta área não comprova que um consumidor use suas tabelas. |

## CCAUDIT.NSC

Este copycode não declara um `DEFINE DATA` independente: os campos obrigatórios são fornecidos
por cada módulo que o inclui. Os exemplos do cabeçalho nas linhas 20-43 não são declarações executáveis.

| ID | Comportamento condicional observado | Padrão EARS candidato | Origem e intervalo | Classificação / observação da revisão |
|---|---|---|---|---|
| AU-01 | Se a semente da auditoria for zero, ler o maior número de auditoria; incrementá-lo para o novo registro. Reinicializar a view e preencher data, hora, timestamp composto, ação, módulo, entidade e usuário. | Event-driven | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-90 | Inferida; uma semente de máximo mais um não é evidência de controle de concorrência |
| AU-02 | Somente a ação `BT` adiciona `*INIT-USER` como nome do lote e status `S`. Armazenar o registro de auditoria; nenhuma confirmação ou tratador de erro está incluído. | Event-driven | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L92), 92-100 | Inferida; o chamador é responsável pela transação/tratamento de erros |
| AU-03 | O corpo não filtra `CO` nem preenche `COD-PROFILE`; o cabeçalho descreve ambas as omissões. | Optional | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L45), 45-58; [corpo](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-100 | Mistério <!-- mystery: Quais chamadores aplicam exclusões de auditoria e fornecem o contexto ausente do perfil do ator? --> |

## Verificação cruzada da documentação histórica

O documento de 2012 se identifica explicitamente como incompleto e tecnicamente não validado:
[BUSINESS-RULES-2012.md](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L26),
26-64. Portanto, as correspondências abaixo corroboram uma afirmação ou intenção,
e não promovem automaticamente uma candidata a regra de negócio aprovada.
Todas as candidatas a regra mantêm o status `Inferred` ou `Mystery` nesta passagem.
As versões em Markdown foram usadas; a equivalência com os três arquivos DOCX
não foi verificada. Números RN históricos não são REQ-IDs modernos.

| Seção / regra de origem | Comparação com o corpus lido | Referências das candidatas |
|---|---|---|
| 2012 seção 1.1, RN-001 | A validação de CPF existe, mas uma falha do NIS no cadastro apenas alerta; os nomes históricos das rotinas não são os membros fornecidos. | CA-02/03, SC-01/02, SN-01/03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L72), 72 |
| 2012 seção 1.1, RN-002 | O documento limita a rejeição por duplicidade aos registros ativos; o código-fonte do cadastro rejeita qualquer CPF existente. | CA-04; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L74), 74 |
| 2012 seção 1.1, RN-003/006/007 | O vínculo com programa ativo, a idade mínima de cadastro de 16 anos e os dados bancários obrigatórios não são todos aplicados pelo corpo de cadastro fornecido. A ausência aqui não comprova ausência em todos os processos externos. | CA-01/05/07; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L76), 76-93 |
| 2012 RN-004; 2008 seção 3.2.2 | Os documentos indicam três dependentes e reconhecem uma possível mudança; o código testa a quantidade atual `>5`, e o DDM tem dez posições. Nenhum limite é escolhido como autoritativo. | DP-02, DM-02 no [mapa de dados](data-map.md); [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L78), 78-82; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L254), 254-270 |
| 2012 RN-005 | Uma tabela 01-27 e o valor especial 99 são corroborados em LDASIFAP, mas entram em conflito com as descrições de macrorregião nos DDMs. | BP-08, CB-03, BL-03, VE-03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L84), 84-89 |
| 2012 seção 1.2, RN-010 | O cadastro emite auditoria, mas não pela rotina histórica nomeada nem com dados completos de antes/depois no nível dos campos. | CA-07/08, AU-01/03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L101), 101 |
| 2012 seção 1.3; 2008 seção 3.2.1 | Os fluxos históricos de exclusão e alteração de CPF não estão presentes no DECIDE fornecido de CADBENEF. Eles não devem ser inventados apenas com base na documentação. | CA-01/08; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L99), 99-107; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L230), 230-248 |
| 2012 seção 2.1, RN-013/014 | A fórmula aditiva difere dos fatores multiplicativos do código-fonte. A intenção de truncamento é corroborada, mas o comportamento exato de atribuição compactada/numérica e o arredondamento dos relatórios ainda não foram executados. | BP-12, CB-06, BL-04; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L115), 115-136 |
| 2012 seção 2.2, RN-017/018 | O primeiro teto superior correspondente é corroborado; dez faixas configuradas e a entrada por pessoa não são: o código usa cinco faixas fixas e renda familiar. | BP-10, CB-04, VE-06; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L140), 140-142 |
| 2012 seção 2.3; 2008 seção 3.3.2 | A descrição anual de janeiro/CALCIDX não corresponde ao membro interativo de correção com índices locais de 2010-2012. | CR-01/03; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L146), 146-148; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L309), 309-322 |
| 2012 seção 3, RN-021/022/023 | O conceito de 30% é corroborado, mas não o comportamento descrito de rejeitar tudo, os códigos numéricos de tipo ou a prioridade ordenada. O código-fonte limita o total acumulado após ocorrências diferentes de J na ordem armazenada. | DS-02/05, DM-09; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L152), 152-174 |
| 2012 seção 4.2 | O status ativo é uma verificação observada, mas a região 99 retorna antes. As verificações bancárias, de múltiplos programas, de atualidade de 24 meses e de auditoria bloqueadora descritas aqui não ocorrem no corpo fornecido de VALELEG. | VE-03/08; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L186), 186-205 |
| 2012 seção 5.1; 2008 seção 3.5.1 | A chamada CALCBENF e os comentários de agendamento no primeiro dia útil correspondem; a ordenação por nome, a chamada CALCDSCT e o status P armazenado não correspondem ao corpo (ordem de CPF, nenhuma chamada desse tipo, G). | BP-02/07/14/16, J1-03; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L208), 208-228; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L330), 330-365 |
| 2012 seção 5.2 | Contadores de erro/saída de trabalho existem, mas nenhuma condição MAX-ERROS=100/ABEND U4038 aparece em BATCHPGT; os caminhos de retorno e término variam conforme o chamado. | BP-19/20, CB-09, VE-10; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L230), 230-237 |
| 2008 seção 3.5.2 | A descrição do relatório de 132 colunas corresponde às declarações de impressora/arquivo de trabalho de BATCHREL. O arredondamento detalhado e os mapeamentos de status não são fornecidos por essa seção. | BL-04/06, J2-02; [documento](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L367), 367-375 |
| 1997 seções 5.1/5.2 | O layout SIAFI proposto difere dos deslocamentos de retorno bancário de BATCHCON; o próprio documento afirma que esse layout não foi implementado como proposto. | BC-01; [documento](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L310), 310-353 |
| 1997 seção 6.2 | A intenção histórica de auditoria antes/depois difere dos gravadores parciais escalares/copycode; a observação descreve um arquivo de auditoria separado posterior. | AU-01/03, BC-06; [documento](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L371), 371-389 |

O [mapa de dados](data-map.md) contém a comparação completa de DDM/FDT, incluindo
12 questões entre fontes. O [mapa de dependências](dependency-map.md) preserva todas as
evidências executáveis de chamada/importação/acesso. A revisão humana é obrigatória antes de escrever
EARS formais na Etapa 2.

## Critérios de conclusão

- [x] Todos os 24 arquivos da biblioteca e os 5 artefatos Adabas têm uma leitura registrada.
- [x] Todas as condicionais do código-fonte têm uma candidata ou uma observação explícita apenas técnica.
- [x] Declarações importadas, contratos de chamada e diferenças de DDM foram verificados estaticamente de forma cruzada.
- [x] Questões em aberto estão vinculadas ao registro de validação humana.
- [x] O aceite do pacote de leitura e do escopo H1 selecionado pelo usuário solicitante está registrado separadamente das classificações das regras do código-fonte.
- [ ] Resolver outras interpretações de negócio somente quando seus critérios de reabertura forem atendidos; a execução de ferramentas não fornece essa aprovação.

### Continue a leitura

| Anterior | Próximo |
|---|---|
| [Inventário](inventory.md) | [Mapa de dependências](dependency-map.md) |

<sub>[Voltar ao índice do kit](../README.md)</sub>
