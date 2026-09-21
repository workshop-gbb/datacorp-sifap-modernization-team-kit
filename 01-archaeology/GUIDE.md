# Estágio 1: Arqueologia digital (90 min)

> **Trilha:** [Kit do Time](../README.md) › [Estágio 1](README.md) › **GUIDE**

**Um cronograma de 90 minutos para ler os programas Natural atribuídos, registrar evidências rastreáveis e definir o escopo do protótipo.**

| Campo | Valor |
|---|---|
| **Público-alvo** | Todas as cinco duplas |
| **Pré-requisitos** | Ler [`README.md`](README.md) e acessar o diretório `legacy-sifap/` |
| **Tempo estimado** | 90 min (11:00–12:00 + 13:30–14:00) |
| **Estágio** | Estágio 1: Arqueologia |
| **Resultado esperado** | Catálogo de regras candidatas, relatório de descoberta e handoff H1 concluído |

> [!IMPORTANT]
> **Gate obrigatório.** Antes de escrever requisitos EARS no Estágio 2, cada dupla deve ler os programas Natural atribuídos a ela e ter evidências de cada comportamento selecionado. Cada requisito formal posterior precisa de um `source_legacy:` válido ou de um marcador `[GREENFIELD]` justificado. O gate não é uma meta quantitativa.

---

## Objetivo

Leia os programas Natural atribuídos, registre evidências rastreáveis e escolha um escopo pequeno que possa se tornar uma feature. O objetivo não é explicar todo o SIFAP, o Sistema de Fiscalização e Administração de Pagamentos, produzir documentação enciclopédica nem resolver questões em aberto.

---

## Cronograma cronometrado

| Horário | Atividade | Resultado mínimo |
|---|---|---|
| 11:00–11:10 | Abra os três programas atribuídos à dupla e combine quem lerá cada um. | Cobertura dos programas e nome de cada pessoa responsável pela leitura. |
| 11:10–11:40 | Leitura guiada: entradas, saídas, chamadas e decisões de domínio. | Anotações com caminhos e intervalos de linhas. |
| 11:40–12:00 | Registre regras candidatas e questões sem inferir comportamentos ausentes. | Evidências no catálogo e itens em aberto explícitos. |
| 13:30–13:45 | Consolide apenas as evidências que sustentam o escopo do protótipo. | Catálogo e relatório de descoberta atualizados. |
| 13:45–13:55 | O PO prioriza **uma feature fina**; o time descarta ou adia o restante. | Decisão de escopo para o Estágio 2. |
| 13:55–14:00 | Realize o handoff H1 com a Dupla 2. | Fontes, escopo e questões transferidos em uma conversa ao vivo. |

---

## Quem lê o quê

Cada dupla lê os três programas abaixo. A leitura pode se concentrar nas decisões de domínio. Não tente traduzir todos os comandos Natural neste estágio.

| Dupla | Programas |
|---|---|
| 1 · Visão | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` |
| 2 · Arquitetura | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` |
| 3 · Implementação | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP` |
| 4 · Qualidade | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` |
| 5 · Operações | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` |

A Dupla 4 também revisa os DDMs exigidos pela feature selecionada. Mapear todos os campos ou propor o esquema completo não é obrigatório neste estágio.

---

## O que registrar

Use os [templates](templates/) como apoio. Para cada regra candidata dentro do escopo, registre pelo menos:

- uma descrição breve do comportamento observado;
- o caminho do arquivo `.NSN` ou `.ddm` e, quando possível, o intervalo de linhas;
- a questão que ainda impede uma conclusão, sem transformá-la em requisito;
- o impacto da regra na feature priorizada.

O arquivo `business-rules-catalog.md` é a entrada da especificação formal. Use o [template do catálogo](templates/business-rules-catalog.template.md) se o arquivo ainda não existir. Você pode enriquecer o glossário, o mapa de dependências e o registro de questões em aberto quando eles ajudarem a definir o escopo, mas metas numéricas não bloqueiam o handoff.

> [!IMPORTANT]
> **Exceção: as questões em aberto têm um denominador fixo.** O SIFAP contém **20 questões em aberto canônicas**, **quatro por dupla**. Esta é a única meta numérica do Estágio 1 porque, sem ela, cada dupla relatou uma quantidade diferente depois de ler o mesmo material. Encontre os IDs da sua dupla em [`mysteries-checklist.md`](mysteries-checklist.md) e registre-os em [`mysteries-found.md`](mysteries-found.md). Descobertas fora da lista são bônus e não alteram o denominador.

---

## Handoff H1

Em cinco minutos, a Dupla 1 entrega o seguinte à Dupla 2:

1. a feature fina selecionada e o que permanece fora do escopo;
2. as regras que podem se tornar requisitos, com caminhos do legado;
3. as questões em aberto que **não podem** se tornar requisitos EARS;
4. referências a DDMs e dependências somente quando afetarem a feature.

A Dupla 2 confirma que recebeu evidências suficientes para iniciar `specs/<NNN>-<feature>/spec.md`. Caso contrário, o time reduz o escopo em vez de inventar uma fonte.

---

## Definição de pronto

- [ ] Cada dupla leu os três programas atribuídos a ela.
- [ ] O comportamento selecionado tem evidência em um arquivo `.NSN` ou `.ddm`, ou está explicitamente separado como proposta greenfield.
- [ ] O catálogo identifica a fonte de cada regra candidata.
- [ ] O relatório de descoberta registra o escopo e as questões relevantes.
- [ ] O handoff H1 ocorreu antes das 14:00.

---

## Referências

- [Checklist de exploração do legado](LEGACY-EXPLORATION-CHECKLIST.md): verificação do gate e critérios por dupla.
- [Guia do Estágio 2](../02-modern-spec/GUIDE.md): o próximo passo após o handoff H1.
- [Como ler Natural](legacy-sifap/HOW-TO-READ-NATURAL.md): tutorial de sintaxe para pessoas não desenvolvedoras.

---

### Continue lendo

| Anterior | Próximo |
|---|---|
| [README do Estágio 1](README.md)<br/><sub>Visão geral do estágio.</sub> | [Checklist de exploração do legado](LEGACY-EXPLORATION-CHECKLIST.md)<br/><sub>Gate obrigatório antes do Estágio 2.</sub> |

<sub>[Voltar ao índice do Kit do Time](../README.md)</sub>
