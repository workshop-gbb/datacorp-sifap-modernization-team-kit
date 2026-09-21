# Checklist de questões em aberto: Estágio 1

> **Trilha:** [Kit do Time](../README.md) › [Estágio 1](README.md) › **Checklist de questões em aberto**

**Rastreie as incertezas antes do Estágio 2.** Este checklist garante que cada questão em aberto seja registrada com evidências, uma hipótese marcada como não confirmada e uma pessoa responsável identificada.

| Campo | Valor |
|---|---|
| **Público-alvo** | Todas as duplas; preencher durante o Estágio 1 |
| **Pré-requisitos** | Ler os programas atribuídos |
| **Estágio** | Estágio 1: Arqueologia |
| **Resultado esperado** | Uma lista de questões sem resposta, com rastreabilidade e uma pessoa responsável |

> [!IMPORTANT]
> **Gate de rastreabilidade.** Uma questão permanece em aberto até receber validação humana explícita sustentada por evidências. Sem essa validação, ela não pode se tornar uma resposta, regra ou requisito.

---

## O denominador é 20

O SIFAP, o Sistema de Fiscalização e Administração de Pagamentos, contém **20 questões em aberto canônicas**: regras de negócio, contradições e decisões que nunca foram documentadas e existem apenas no código. São **quatro por dupla**, seguindo a progressão de **duas Óbvias + uma Média + uma Difícil**.

| Regra | Valor |
|---|---|
| Total de questões em aberto canônicas do grupo | **20** (`SIFAP-M-01` … `SIFAP-M-20`) |
| Por dupla | **4** |
| Dupla completa | 4 de 4 |
| Grupo completo | **≥16 de 20**, sem nenhuma dupla abaixo de 2 |

> [!NOTE]
> **Por que usar um número fixo.** Sem um denominador, cada dupla relatou uma quantidade diferente depois de ler exatamente o mesmo material, uma variação superior a 30 itens dependendo da granularidade da agregação e de quantos artefatos cada pessoa abriu. O denominador **não muda**: descobertas fora da lista são **bônus** reconhecidos no debrief, mas não substituem uma questão em aberto canônica ausente, e a facilitação não cria IDs canônicos durante a imersão.

Oito das 20 são **bilaterais**: elas só contam com as duas evidências (código **e** DDM, ou código **e** documento legado). A comparação das fontes é obrigatória.

### Onde procurar por dupla

Os rótulos indicam a **área** da questão em aberto, nunca a descoberta.

| Dupla | Domínio | IDs | Programas |
|---|---|---|---|
| 1 | Cadastro | `M-01` … `M-04` | `CADBENEF`, `CADDEPEN`, `CADPROG` |
| 2 | Batch | `M-05` … `M-08` | `BATCHPGT`, `BATCHREL`, `BATCHCON` |
| 3 | Cálculo | `M-09` … `M-12` | `CALCBENF`, `CALCCORR`, `CALCDSCT`\* |
| 4 | Validação | `M-13` … `M-16` | `VALBENEF`, `VALDOCS`, `VALELEG` |
| 5 | Consultas e relatórios | `M-17` … `M-20` | `CONSBENF`, `RELPGT`, `RELAUDIT` |

\* `CALCDSCT.NSP` é uma leitura de apoio para a Dupla 3. Ele não contém nenhuma questão em aberto canônica, mas vale perguntar por que ele existe.

> [!TIP]
> **Se você ficar bloqueado por mais de 40 minutos, peça uma dica à facilitação.** Uma dica não custa pontos; permanecer bloqueado tira você do exercício.

---

## Para cada questão em aberto

- [ ] A questão está registrada sem resposta ou conclusão.
- [ ] A evidência contém `path:line`.
- [ ] O impacto está registrado.
- [ ] A hipótese está marcada explicitamente como **não confirmada**.
- [ ] Uma pessoa ou área responsável está identificada.
- [ ] O status está registrado.

---

## Estrutura do registro

| Questão em aberto | Evidência (`path:line`) | Impacto | Hipótese (não confirmada) | Pessoa/área responsável | Status |
|---|---|---|---|---|---|
| <!-- preencher --> | <!-- preencher: path:line --> | <!-- preencher --> | <!-- preencher: não confirmada --> | <!-- preencher --> | <!-- preencher: open / awaiting human validation / closed after human validation --> |

---

## Placar da dupla

Preencha esta tabela com os IDs da sua dupla (por exemplo, a Dupla 2 preenche `M-05` a `M-08`).

| ID canônico | Encontrada | Registrada em `mysteries-found.md` |
|---|---|---|
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |

**Descobertas adicionais (bônus):** <!-- liste aqui; não mudam o denominador -->

---

## Métodos para encontrar questões em aberto

Nenhuma destas dicas revela uma descoberta. Todas são técnicas reutilizáveis de leitura de código legado.

1. **Leia os comentários antes do código.** Em um código com 29 anos, muitas vezes um comentário é o único lugar onde alguém tentou explicar o *porquê*. Um comentário com nome e data é especialmente valioso.
2. **Leia o cabeçalho do programa.** Linhas como `* CHANGED: yyyy-mm-dd - NAME - reason` contam a história do sistema em ordem cronológica.
3. **Compare o código com a documentação.** Quando `legacy-docs/` e o código divergem, você encontrou algo.
4. **Compare o código com o DDM.** Tipo, tamanho e domínio de valores devem coincidir entre o programa e `adabas-ddms/`, mas nem sempre coincidem.
5. **Procure literais numéricos.** Todo número sem explicação em um cálculo levanta questões: de onde veio, quem o decidiu e o que deixa de funcionar se ele mudar?
6. **Pergunte: "Quem grava neste campo?"** Escolha um campo do DDM e encontre todos os programas que gravam nele. Às vezes, a resposta é nenhum.
7. **Leia o código comentado.** Blocos desabilitados revelam o que o sistema fazia antes e por que parou.
8. **Questione `ESCAPE`, um `IF` sem `ELSE` e atribuições incondicionais.** Saídas antecipadas e regras que sempre se aplicam ocultam decisões que ninguém registrou.
9. **Faça uma verificação cruzada dos três programas da dupla.** Várias questões em aberto só aparecem quando você compara dois arquivos.

---

### Continue lendo

| Anterior | Próximo |
|---|---|
| [Guia do Estágio 1](GUIDE.md)<br/><sub>Cronograma passo a passo.</sub> | [Registro de questões em aberto](mysteries-found.md)<br/><sub>Registro detalhado com evidências e uma pessoa responsável.</sub> |

<sub>[Voltar ao índice do Kit do Time](../README.md)</sub>
