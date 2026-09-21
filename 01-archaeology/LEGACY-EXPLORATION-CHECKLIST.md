# Checklist de exploração do legado

> **Trilha:** [Kit do Time](../README.md) › [Estágio 1](README.md) › **Checklist de exploração**

**Gate obrigatório antes do Estágio 2.** Este checklist garante que cada dupla tenha lido os programas atribuídos a ela e que as regras candidatas sejam rastreáveis até o código legado.

| Campo | Valor |
|---|---|
| **Público-alvo** | Todas as duplas; preencher durante o Estágio 1 |
| **Pré-requisitos** | Acesso a `legacy-sifap/natural-programs/` e `adabas-ddms/` |
| **Tempo estimado** | Preenchido ao longo do estágio de 90 minutos |
| **Estágio** | Estágio 1: Arqueologia |
| **Resultado esperado** | Matriz de leitura completa por dupla e critérios de conclusão verificados |

> [!IMPORTANT]
> **Gate obrigatório antes do Estágio 2.** Nenhum requisito EARS é aceito sem uma referência a um programa Natural ou arquivo DDM. Requisitos greenfield (sem equivalente no legado) devem ser marcados como `[GREENFIELD]` e justificados por escrito na especificação.

> [!WARNING]
> Na edição anterior da imersão, vários times ignoraram a exploração do legado e escreveram especificações com base apenas no briefing de modernização. As especificações resultantes não preservaram as regras de negócio reais dos 29 anos de história do SIFAP como Sistema de Fiscalização e Administração de Pagamentos. Este gate é obrigatório.

---

## 1. A regra de rastreabilidade

Cada `REQ-ID` em `specs/<NNN>-<feature>/spec.md` precisa de uma linha `source_legacy:` que aponte para uma destas opções:

- um membro Natural, como um arquivo `.NSP` ou `.NSN`, em `01-archaeology/legacy-sifap/natural-programs/` (de preferência com um intervalo de linhas);
- um arquivo `.ddm` específico em `01-archaeology/legacy-sifap/adabas-ddms/`;
- `[GREENFIELD]` com uma justificativa de uma linha.

A CI rejeita PRs para `develop` quando qualquer `REQ-ID` não tem uma linha `source_legacy:`. A facilitação realiza verificações por amostragem durante o handoff H2 às 15:00.

---

## 2. Os 15 programas Natural: quem lê o quê

Cada dupla recebe três programas. Todo programa deve ter uma pessoa responsável pela leitura.

| Dupla | Programas para ler | Questões em aberto | Por quê |
|---|---|---|---|
| **1 · Visão** (PO + RE) | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` | `SIFAP-M-01` … `M-04` | Lógica de cadastro, as entidades centrais que se tornam sujeitos EARS. |
| **2 · Arquitetura** (EA + SA) | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` | `SIFAP-M-05` … `M-08` | Os fluxos batch revelam os limites dos módulos (contextos delimitados). |
| **3 · Implementação** (TL + Dev) | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP`\* | `SIFAP-M-09` … `M-12` | Os cálculos são onde o código moderno ficará, portanto o time deve reproduzi-los. |
| **4 · Qualidade** (DBA + QA) | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` | `SIFAP-M-13` … `M-16` | As validações se tornam testes, e o DBA também mapeia os campos dos DDMs. |
| **5 · Operações** (DevOps + TW) | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` | `SIFAP-M-17` … `M-20` | Os caminhos de leitura alimentam o glossário e o runbook. |

\* `CALCDSCT.NSP` é uma **leitura de apoio** para a Dupla 3: ele não contém nenhuma questão em aberto canônica. Ainda vale perguntar por que ele existe e quem o chama.

> [!IMPORTANT]
> **Há 20 questões em aberto canônicas, quatro por dupla.** Esta é a única meta numérica do Estágio 1. Os IDs e as áreas estão em [`mysteries-checklist.md`](mysteries-checklist.md); registre-os em [`mysteries-found.md`](mysteries-found.md). Descobertas fora da lista contam como bônus e **não** alteram o denominador.

### Checklist para cada programa

Para cada programa atribuído à sua dupla, registre anotações de leitura suficientes para confirmar que você o examinou:

- [ ] **Identifique o programa.** Registre nome, autoria e ano da última modificação.
- [ ] **Mapeie as entradas.** Registre quais DDMs ele lê.
- [ ] **Mapeie as saídas.** Registre em quais DDMs ele grava.
- [ ] **Registre as chamadas.** Registre outros programas chamados por meio de `CALLNAT`.
- [ ] **Catalogue as regras candidatas.** Quando o programa contiver uma regra relevante para o escopo, registre-a em `business-rules-catalog.md` com `Programa de origem` e um intervalo de linhas.

> [!WARNING]
> Uma linha sem `Programa de origem` não sustenta um requisito EARS.

---

## 3. Os quatro DDMs: mapeamento de campos

A Dupla 4 (DBA + QA) lidera. Todas as outras duplas contribuem com revisões.

| DDM | Responsável | Artefato de destino no PostgreSQL |
|---|---|---|
| `BENEFIC.ddm` | Dupla 4 | <!-- definir com base em evidências --> |
| `PAYMENT.ddm` | Dupla 4 | <!-- definir com base em evidências --> |
| `SOCPROG.ddm` | Dupla 4 | <!-- definir com base em evidências --> |
| `AUDIT.ddm` | Dupla 4 | <!-- definir com base em evidências --> |

Revise os DDMs exigidos pela feature selecionada. O mapeamento completo para PostgreSQL pertence ao planejamento e à implementação; ele não é pré-requisito para iniciar a especificação.

---

## 4. Registro de questões em aberto

Use [`mysteries-checklist.md`](mysteries-checklist.md) para registrar questões em aberto sem antecipar respostas. O registro é um catálogo de incertezas, não um gabarito nem uma fonte de regras.

Registre em `mysteries-found.md` apenas as questões que afetam o escopo. Cada entrada deve conter:

| Campo | Descrição |
|---|---|
| Questão em aberto | O texto da questão, sem uma conclusão |
| Evidência | `path:line` |
| Impacto | Efeito sobre o escopo |
| Hipótese | Marcada explicitamente como não confirmada |
| Responsável | Pessoa ou área que pode validá-la |
| Status | `open` / `awaiting human validation` / `closed after human validation` |

Uma questão só pode ser encerrada ou usada como base para uma regra após validação humana explícita sustentada pelas evidências registradas.

---

## 5. Verificação antes de iniciar o Estágio 2

Por volta das 13:50, uma pessoa da facilitação verifica o trabalho da dupla com esta matriz. Uma linha vermelha bloqueia o avanço para o Estágio 2.

| Verificação | Critério do gate |
|---|---|
| Leitura atribuída | Cada dupla confirmou que leu os três programas recebidos. |
| Catálogo de regras | Cada regra candidata dentro do escopo tem `Programa de origem` preenchido. |
| Escopo | O relatório de descoberta identifica uma feature pequena e o que foi adiado. |
| Questões em aberto | As incertezas relevantes foram registradas sem se tornarem requisitos. |

---

## 6. Formato obrigatório do Estágio 2

Escreva requisitos EARS somente em `specs/<NNN>-<feature>/spec.md`, usando o Spec-Kit. Cada `REQ-ID` precisa de um padrão EARS, critérios Given/When/Then e `source_legacy:`. Não finalize um requisito até que o time confirme a fonte ou a justificativa greenfield.

---

## 7. Registro de encerramento do H1 - 2026-09-10

A pessoa solicitante autorizou as decisões de escopo restantes e informou
"foi feito o aceute de tudo" na conversa do Copilot. Essa é a proveniência
do aceite humano registrado, não uma afirmação de que o agente testemunhou o
handoff ou obteve assinaturas individuais. O [relatório de descoberta](discovery-report.md)
é o registro oficial de escopo e aceite para este encerramento.

| Gate | Resultado do encerramento | Evidência |
|---|---|---|
| Leitura | Todos os 29 artefatos técnicos cobertos; revisão do time aceita conforme informado pela pessoa solicitante | [Registro de leitura](reading-coverage.md) |
| Origens das regras | Os comportamentos selecionados dos validadores têm referências às fontes; nenhuma hipótese não resolvida foi promovida a fato | [Catálogo de regras](business-rules-catalog.md) |
| Escopo | Validação isolada de CPF/NIS selecionada; integração com chamadores, cadastro, elegibilidade, pagamentos, relatórios, migração e operações adiados | [Escopo aprovado](discovery-report.md#4-escopo-aprovado) |
| Questões em aberto | Todas as 41 têm uma disposição, papel responsável e gate de reabertura; não se afirma que questões históricas foram resolvidas | [Registro de disposições](mysteries-found.md#h1-dispositions) |
| Verificação | Evidência estática verificada por validador/testes executáveis; fingerprints preservados | [Snapshot de evidências](validation/evidence.json) |
| Aceite de recebimento | Aceite do H1 informado pela pessoa solicitante; a liberação é apenas para a especificação da feature selecionada no Estágio 2 | [Registro de aceite](discovery-report.md#6-verificação-e-aprovação) |

A reconciliação dos IDs canônicos continua sob responsabilidade da Dupla 1 e da
facilitação antes que qualquer pontuação canônica seja informada. A caracterização
em runtime continua sendo um gate posterior; nenhum dos itens é falsamente certificado
por este encerramento. A expansão da feature aceita reativa o gate de reabertura
da questão afetada.

---

### Continue lendo

| Anterior | Próximo |
|---|---|
| [Guia do Estágio 1](GUIDE.md)<br/><sub>Cronograma cronometrado.</sub> | [Templates](templates/)<br/><sub>Modelos preenchíveis para os artefatos do estágio.</sub> |

<sub>[Voltar ao índice do Kit do Time](../README.md)</sub>
