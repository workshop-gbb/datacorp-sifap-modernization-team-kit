# Glossário do legado SIFAP

> **Caminho:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Glossário**

**Vocabulário respaldado por fontes para discutir o corpus sem pressupor um único significado de negócio.**

Data: 2026-09-10. Equipe: [A ser preenchido pela equipe].
`CONFIRMED` abaixo significa que existe uma definição técnica literal ou um rótulo de campo na
fonte citada, não que uma regra de negócio tenha sido aprovada. `HYPOTHESIS`
significa que significados concorrentes ou a intenção exigem revisão humana. Os revisores propostos
são papéis, não um registro da aprovação de uma pessoa.

## Cadastro e cálculo

| Termo | Significado / uso vinculado à fonte | Evidência | Status / revisor proposto |
|---|---|---|---|
| BENEFIC | Visão lógica de beneficiário vinculada ao DB 057/arquivo 150 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L31) | CONFIRMED |
| NUM-CPF | Identificador de beneficiário com 11 caracteres; descritor único em BENEFIC | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L40) | CONFIRMED |
| NUM-NIS | Campo NIS/PIS-PASEP com 11 dígitos; o validador recebe uma representação alfanumérica | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L52); [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L49) | CONFIRMED |
| SOCPROG | Visão de parâmetros de programa social, arquivo 151 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L20) | CONFIRMED |
| COD-PROGRAM | Chave de programa com quatro caracteres que vincula o contexto armazenado do beneficiário à consulta do programa | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302) | CONFIRMED |
| GRP-DEPEND | Ocorrências de dependentes incorporadas ao registro do titular | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L87) | CONFIRMED |
| QTY-DEPEND | A DDM chama isso de contagem ativa; o cadastro a incrementa sem inicializar todos os campos de estado dos dependentes | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L81); [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191) | HYPOTHESIS / responsável por benefícios |
| RELATION | Código de parentesco com conjuntos de valores diferentes na DDM e no cadastro | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L91); [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L152) | HYPOTHESIS / responsável por benefícios |
| AMT-FAMILY-INCOME | Renda familiar declarada usada no cálculo e na elegibilidade | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L78); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L92) | CONFIRMED |
| MAX-PERCAP-INCOME | Limite por pessoa da DDM, comparado à renda familiar em VALELEG | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L56); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174) | HYPOTHESIS / responsável pelo programa |
| IND-DOCS-OK | Indicador S/N de documentação lido pela elegibilidade; o gravador não foi estabelecido no fluxo de validação fornecido | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L83); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L96) | HYPOTHESIS / responsável pelo cadastro |
| COD-ELIGIBILITY | Código de elegibilidade com cinco caracteres; o auxiliar testa `R` na primeira posição e `D` na segunda | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L249) | HYPOTHESIS / responsável pelo programa |
| COD-REGION | Código de região cujas interpretações na DDM e na tabela de cálculo são diferentes | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L66); [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L34) | HYPOTHESIS / responsável por benefícios |
| Região 99 | Valor que causa sucesso antecipado na elegibilidade, com autorização ainda desconhecida | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L123) | HYPOTHESIS / responsáveis por benefícios e controle |
| AMT-BASE-INDIVIDUAL | Valor-base individual do programa | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L41) | CONFIRMED |
| FACTOR-K | O campo armazenado e o fator local calculado separadamente não são automaticamente o mesmo parâmetro de negócio | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L47); [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124) | HYPOTHESIS / responsável pelo programa |
| FACTOR-ADJUST | Fator usado no cadastro do programa e novamente no cálculo do benefício | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124); [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L262) | HYPOTHESIS / responsável pelo cálculo |
| AMT-GROSS | Valor bruto armazenado; a definição dos componentes de dezembro incluídos está no corpo do cálculo | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L43); [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L275) | CONFIRMED |
| AMT-DISC-TOTAL | Total de deduções armazenado, distinto dos valores de dedução detalhados e repetidos | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L45) | CONFIRMED |
| AMT-NET | Valor bruto calculado menos as deduções, limitado ao mínimo de zero no cálculo | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L299) | CONFIRMED |
| AMT-BONUS | Bônus armazenado; o caminho do tipo A em dezembro acrescenta 15% do benefício | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L284) | CONFIRMED |
| Décimo terceiro pagamento | Componente de dezembro cujo comentário e cuja fórmula executada divergem | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L271) | HYPOTHESIS / responsável por benefícios |
| IPCA-YEAR | Matriz de índices mensais codificada diretamente; as atribuições fornecidas abrangem 2010-2012 | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L86) | CONFIRMED |
| IND-CORR | Campo S/N usado para ignorar pagamentos já corrigidos | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L186) | CONFIRMED |

## Operações de pagamento e auditoria

| Termo | Significado / uso vinculado à fonte | Evidência | Status / revisor proposto |
|---|---|---|---|
| YEAR-MONTH-REF | Período de referência de seis dígitos YYYYMM | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L38) | CONFIRMED |
| NUM-BATCH / SEQ-BATCH | Identificador do lote de remessa e sequência dentro do lote | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L89) | CONFIRMED |
| SUPER-CPF-PERIOD | Descritor composto por CPF e período, usado pela verificação de existência da geração | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L127); [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L294) | CONFIRMED |
| STAT-PAYMENT | Código de status do pagamento; os rótulos divergem entre a DDM, o gravador bancário e os relatórios | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L60); [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204) | HYPOTHESIS / responsável por pagamentos |
| TYPE-PAYMENT | Código do tipo de pagamento; o uso de N/D/T no programa difere das observações N/R/A/C da DDM | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170); [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L79) | HYPOTHESIS / responsável por pagamentos |
| CNAB 240 | Nome usado para o registro de tamanho fixo do retorno bancário lido por BATCHCON; o contrato externo completo não foi fornecido | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L131) | HYPOTHESIS / responsável pela integração bancária |
| COD-BANK-RETURN | Resposta bancária de dois caracteres usada pelo DECIDE da conciliação | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204) | CONFIRMED |
| COD-ACTION | Ação de auditoria cuja interpretação de CO/CN difere entre os gravadores e o relatório | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L39); [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L163) | HYPOTHESIS / responsável pela auditoria |
| COD-PROFILE | Perfil de ator declarado, não preenchido pelo copycode comum de auditoria | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L76); [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L50) | CONFIRMED |
| ID-CORRELATION | Identificador declarado de operação composta; nenhum produtor foi estabelecido neste corpus | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L93) | CONFIRMED |
| CMSYNIN | Entrada de comandos Natural no fluxo dos JCLs | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L65) | CONFIRMED |
| CMWKF01 / CMWKF02 | Nomes DD de arquivos de trabalho vinculados ao job; os papéis variam conforme o job/programa | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L53) | CONFIRMED |
| CMPRT01 | Nome lógico de impressora/DD usado pelos programas de relatório | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56) | CONFIRMED |
| RC | Código de retorno usado pelo TERMINATE do Natural e pelas condições de etapa do JCL; saída vazia e erro não são intercambiáveis | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L558) | CONFIRMED |

## Mecanismos do Natural e do Adabas

| Termo | Significado / uso vinculado à fonte | Evidência | Status |
|---|---|---|---|
| PDA | Área de dados de parâmetros posicionais importada pelo chamador/chamado | [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L18) | CONFIRMED |
| LDA | Declarações locais e valores iniciais importados para um membro | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L14) | CONFIRMED |
| DDM | Visão lógica do Natural com nomes longos de campos e descritores de acesso | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L150) | CONFIRMED |
| FDT | Tabela física de definição de campos identificada por nomes curtos de campos | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L8) | CONFIRMED |
| DBID / FNR | Números do banco de dados e do arquivo na vinculação da visão | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L32) | CONFIRMED |
| ISN | Número interno de registro do Adabas; os valores listados de capacidade/reutilização são históricos, não uma chave de negócio externa estável | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L149); [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L115) | CONFIRMED |
| MU | Campo de valores múltiplos, como números de telefone adicionais | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L101) | CONFIRMED |
| PE | Grupo periódico cujos campos filhos se repetem juntos, como dependentes | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L87) | CONFIRMED |
| NU | Opção física de supressão de nulos; valores vazios podem estar ausentes do índice | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L148) | CONFIRMED |
| UQ | Opção física de descritor único, distinta do formato U | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L97) | CONFIRMED |
| HYPEREXIT 03 | Mecanismo personalizado nomeado de descritor derivado sem implementação fornecida | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L152) | CONFIRMED |
| CALLNAT | Invocação de subprograma externo do Natural com parâmetros posicionais | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L369) | CONFIRMED |
| INCLUDE | Inserção de copycode em tempo de compilação, não uma chamada externa em tempo de execução | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L94) | CONFIRMED |
| PERFORM | Invocação de uma sub-rotina interna ou incluída | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L72) | CONFIRMED |
| AT BREAK / AT END OF DATA | Gatilhos de relatório para quebra de controle e fim dos dados | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L128) | CONFIRMED |
| HISTOGRAM | Contagens de ocorrências de valores de descritor, usadas separadamente da filtragem detalhada | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L260) | CONFIRMED |
| END TRANSACTION | Ponto explícito de commit no código-fonte | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L320) | CONFIRMED |
| BACKOUT TRANSACTION | Reversão da transação atual; não é reversão de commits anteriores | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L578) | CONFIRMED |
| CENTURY-WINDOW | Pivô inicializado em 50 para expandir anos históricos com dois dígitos; os consumidores diferem | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L88) | CONFIRMED |

## Lista de verificação da revisão

- [x] Mais de 30 termos estão registrados com referências às fontes.
- [x] As definições literais são diferenciadas dos significados de negócio contestados.
- [ ] Revisores humanos validam as entradas de hipótese antes de escolher nomes modernos para o domínio.

Relacionado: [Mapa de dados](data-map.md), [candidatos a regras](business-rules-catalog.md),
[questões em aberto](mysteries-found.md), [relatório de descoberta](discovery-report.md).
