# Relatório de descoberta - Estágio 1

> **Trilha:** [Kit da equipe](../README.md) > [Estágio 1](README.md) > **Relatório de descoberta**

**Pacote de evidências do H1 aceito para a funcionalidade isolada de validação de CPF/NIS.**

| Campo | Valor |
|---|---|
| Data / edição | 2026-09-10 / Documentação em inglês em develop |
| Fonte da aceitação | Usuário solicitante nesta conversa do Copilot; nenhum nome individual de participante foi fornecido |
| Escopo da leitura | Todos os 24 arquivos da biblioteca, quatro DDMs e a listagem FDT |
| Funcionalidade selecionada | Validação isolada de CPF/NIS usando o contrato existente do validador compartilhado |
| Commit de referência | 5801b1cb712f3c2a909a63060cfa3d55bbea72c3 |
| Status do H1 | Aceito para a especificação da funcionalidade selecionada no Estágio 2; aceitação relatada pelo usuário solicitante em 2026-09-10 |

## 1. Resumo executivo

Todos os 24 membros fornecidos da biblioteca e os cinco artefatos Adabas foram
lidos do cabeçalho ao fim, abrangendo os fluxos de cadastro, validação, cálculo,
processamento em lote, consulta e relatórios no corpus do SIFAP. O catálogo
resultante preserva as condições e os efeitos colaterais do código-fonte, em vez
de presumir que os nomes dos programas ou as descrições históricas estejam
corretos. O mapa de dados registra todos os campos DDM e compara as
definições lógicas com o FDT físico e o código que os consome. Os documentos
históricos corroboram algumas afirmações, mas também contêm lacunas e
contradições explícitas; portanto, nenhuma hipótese não resolvida foi promovida
a regra aprovada. O código legado, o laboratório compartilhado e a
infraestrutura implantada não foram modificados.

## 2. Cobertura das evidências

| Superfície | Cobertura medida | Artefato de evidência |
|---|---|---|
| Biblioteca | 24/24 arquivos; 17 corpos de programas/subprogramas, 5 auxiliares de código-fonte/dados, 2 JCLs | [reading-coverage.md](reading-coverage.md) |
| Fluxo de controle | 219 IF, 15 DECIDE, 8 pontos de relatório; comentários excluídos | [reading-coverage.md](reading-coverage.md) |
| Dados | 4/4 DDMs + 1/1 FDT; 199 campos que contêm valores, 7 grupos, 14 descritores derivados | [data-map.md](data-map.md) |
| Dependências | 9 CALLNAT, 9 INCLUDE, 23 USING, além de 3 invocações JCL | [dependency-map.md](dependency-map.md) |
| Declarações | Variáveis locais, interfaces, arrays importados, subconjuntos de views e campos exigidos por copycodes | [program-data-dictionary.md](program-data-dictionary.md) |

A coluna EARS do catálogo contém apenas padrões candidatos. Os requisitos
formais, REQ-IDs, critérios de aceitação e a arquitetura moderna pertencem ao
Estágio 2 após o H1.

## 3. Perguntas para a transferência

As evidências completas, as hipóteses não confirmadas e os status originais das
perguntas estão em [mysteries-found.md](mysteries-found.md). Sua tabela de
disposições do H1 abrange todas as 41 perguntas: uma decisão delimitada de
seleção de fontes e 40 adiamentos aceitos, cada um com um papel responsável e
um gatilho de reabertura. Nenhuma delas foi falsamente encerrada como uma
questão histórica de negócio. Estes domínios permanecem fora da primeira
funcionalidade:

| Decisão necessária | Referências às perguntas locais | Impacto potencial |
|---|---|---|
| Responsabilidade por cálculo/armazenamento e comportamento de reinício | Q13-Q21 | Identificadores de pagamento, gravações duplicadas, saída transmitida e consistência de auditoria |
| Regras pretendidas de cadastro/documentação/elegibilidade | Q01-Q12, Q30-Q32 | Diferenças de aceitação, mudanças de status, exceções e perda de dados |
| Vocabulários bancário, de pagamento e de auditoria | Q22-Q24, Q35, Q39 | Interpretação incorreta do ciclo de vida e dos resultados operacionais |
| Ordenação, máscaras e populações dos relatórios | Q25-Q29, Q33-Q34 | Totais/histórico enganosos ou divulgação inconsistente de dados |
| Modelo físico completo/de responsabilidade pelos dados | Q36-Q38, Q40-Q41 | Campos/partições não mapeados, comportamento derivado e representação numérica |

A lista de verificação canônica fornece intervalos de IDs por dupla, não um
mapeamento individual. As chaves BONUS-Q locais não substituem as 20 questões
canônicas nem certificam uma pontuação. A Dupla 1 é responsável pela
reconciliação com o facilitador antes que qualquer pontuação canônica seja
relatada. Esse mapeamento administrativo não substitui a rastreabilidade até o
código-fonte.

## 4. Escopo aprovado

O usuário solicitante delegou as decisões restantes de escopo e relatou sua
aceitação. A primeira funcionalidade é a **validação isolada de CPF/NIS**, não a
modernização completa de cadastro, elegibilidade ou pagamento. Ela possui um
contrato pequeno, vinculado ao código-fonte e sem dependência de banco de dados
ou cadastro externo.

| Decisão | Limite aceito | Evidência / acompanhamento |
|---|---|---|
| H1-D01 | Selecionar SUBVALCP, CCVALCPF, SUBVALNI e PDAVALID como a referência de comportamento somente para esta funcionalidade. | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28), [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L39), [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38), [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43). Entradas SC, CV e SN do catálogo. |
| H1-D02 | Preservar a precedência dos erros selecionados, identificadores com zero à esquerda, o código de sucesso 0 e o indicador especial N. Para CPF, uma falha do validador compartilhado retorna 1001, e não o código de cabeçalho não utilizado 1003. Não adicionar ao NIS a regra de dígitos iguais do CPF. | [Ramificações do CPF](legacy-sifap/natural-programs/SUBVALCP.NSN#L44), [ramificações do NIS](legacy-sifap/natural-programs/SUBVALNI.NSN#L52). Tipo incorreto, valor ausente, conteúdo não numérico e falha no dígito verificador permanecem distintos. |
| H1-D03 | Manter os identificadores como texto e preservar o contrato de parâmetro A11. Nenhuma remoção silenciosa de espaços, preenchimento, remoção de pontuação ou conversão numérica com perda é aprovada para uma nova interface. | [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L47). O Estágio 2 deve explicitar o tratamento de limites/comprimento e justificar qualquer comportamento de adaptador que não esteja presente no código-fonte selecionado. |
| H1-D04 | Não substituir os chamadores existentes nem normalizar os comportamentos conflitantes de CADBENEF, VALBENEF e VALDOCS. Dígitos verificadores válidos não estabelecem identidade, cadastro NIS ativo, aprovação de documento ou elegibilidade. | BONUS-Q01, Q10, Q12, Q30 e Q31 no [registro de disposições](mysteries-found.md#h1-dispositions). |
| H1-D05 | Excluir gravações/migração do Adabas, valores monetários, datas, cadastro de dependentes, arquivos bancários, persistência de auditoria, painéis, implantação e operações no laboratório ativo. Não registrar CPF/NIS brutos nem reproduzi-los em diagnósticos. | Todos os itens adiados permanecem bloqueados antes da expansão do escopo; as regras fixas de privacidade do repositório continuam aplicáveis. Nenhuma nova integração de produção é autorizada pelo H1. |
| H1-D06 | Exigir testes vinculados ao código-fonte para a ordem dos erros, ambos os dígitos do CPF, pesos/restos do NIS, dígitos repetidos, zeros à esquerda, comprimento/tipo incorreto, chamadas repetidas e separação de erros de execução antes da aceitação da implementação. | A Dupla 4 / QA é responsável pelos exemplos; a Dupla 3 é responsável pela implementação. As verificações estáticas abaixo não são uma referência de execução do Natural. Qualquer mudança de comportamento pretendida retorna à Dupla 1 para aprovação. |

A Dupla 2 / Arquiteto agora pode especificar esta funcionalidade usando o fluxo
de trabalho atual do Spec-Kit do repositório. A Dupla 1 é responsável pelo
escopo e pela interpretação dos requisitos, a Dupla 4 pelas evidências de
caracterização e a Dupla 5 pelo limite documental/operacional. Essas decisões
não são EARS formais, uma seleção de arquitetura ou uma aprovação do H2.

## 5. Entregáveis

| Artefato | Status |
|---|---|
| [inventory.md](inventory.md) | Início original somente com metadados preservado; vinculado à leitura subsequente do código-fonte |
| [reading-coverage.md](reading-coverage.md) | Registro completo das fontes técnicas e dos intervalos individuais de blocos de controle |
| [business-rules-catalog.md](business-rules-catalog.md) | Pacote aceito de leitura do código-fonte; referência selecionada identificada; interpretações não resolvidas preservadas |
| [program-data-dictionary.md](program-data-dictionary.md) | Recurso completo de apoio à leitura das declarações; nenhuma alegação de compatibilidade com o compilador |
| [data-map.md](data-map.md) | Todos os campos DDM, descritores, relacionamentos e comparações com o FDT |
| [dependency-map.md](dependency-map.md) | Chamadas/importações/acessos executáveis, arquivos de trabalho e ordenação das transações |
| [mysteries-found.md](mysteries-found.md) | Todas as 41 disposições do H1 aceitas; hipóteses originais permanecem abertas com gatilhos de reabertura |
| [glossary.md](glossary.md) | Mais de 30 termos respaldados pelo código-fonte; significados contestados diferenciados |
| [validation/evidence.json](validation/evidence.json) | Resultados reproduzíveis de verificações estáticas e impressões digitais SHA-256, não um certificado de aprovação de negócio |
| [validation/validator-tests.tap](validation/validator-tests.tap) | Evidência de execução de testes e de cobertura do validador documental |

## 6. Verificação e aprovação

Em 2026-09-10, o usuário solicitante autorizou as decisões restantes de
encerramento e relatou: "foi feito o aceute de tudo". Isso registra a aceitação
relatada pelo usuário; não inventa assinaturas individuais, presença em reunião,
resultados de execução ou respostas para questões não resolvidas do legado. A
leitura/revisão pela equipe e a aceitação pelo lado receptor são registradas por
meio desse relato, e não por assinaturas coletadas de forma independente. A
transição humana exigida não é descrita como uma reunião conduzida pelo agente.
A responsabilidade segue os papéis existentes na equipe; nenhum nome pessoal
foi fornecido.

A execução de encerramento executa o validador existente e seus testes negativos.
Ela verifica intervalos de controle, formatos de variáveis declaradas, nomes e
formatos de campos DDM e links locais, além de todas as 41 disposições do
H1, responsáveis e gatilhos de reabertura. **17/17 testes passam**, com
**94.84% de cobertura de linhas e 98.43% de cobertura de ramificações do
validador**; o lint de Markdown não relata problemas nos dez documentos. As
impressões digitais das fontes identificam todas as 29 entradas técnicas; as
impressões digitais dos artefatos identificam o snapshot documental da árvore
de trabalho com base no commit registrado, não uma alegação de que as edições
de encerramento foram commitadas. Nenhum commit/push foi realizado. Os comandos
e suas limitações estão em
[reading-coverage.md](reading-coverage.md#reprodução-das-verificações-estáticas).

Nenhuma compilação Natural, teste de equivalência em tempo de execução ou
inspeção de banco de dados ativo foi realizada. O Markdown de 2012 foi lido por
completo; os documentos de 2008 e 1997 foram consultados nas seções relevantes.
A equivalência dos DOCX, as configurações implantadas e a validade jurídica das
regras históricas não são certificadas por esta aceitação.

- [x] A leitura técnica e a validação documental reproduzível estão registradas.
- [x] O relato do usuário solicitante sobre a aceitação da equipe/do receptor está registrado com data e proveniência.
- [x] A funcionalidade de CPF/NIS selecionada e todo o escopo adiado têm uma disposição aprovada.
- [x] Toda pergunta tem um papel responsável e um gatilho de reabertura; nenhuma é apresentada de forma inventada como resolvida.
- [x] Liberar a funcionalidade selecionada para o arquiteto para especificação no Estágio 2.
- [ ] Antes da aceitação da implementação, produzir testes de caracterização vinculados ao código-fonte e identificar qualquer evidência indisponível de execução do legado.

### Continue lendo

| Anterior | Próximo, dentro do escopo aceito |
|---|---|
| [Guia do Estágio 1](GUIDE.md) | [Guia do Estágio 2](../02-modern-spec/GUIDE.md) |
