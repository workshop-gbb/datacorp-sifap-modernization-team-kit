# Mapa de dependências - legado SIFAP

> **Trilha:** [Kit da equipe](../README.md) > [Etapa 1](README.md) > **Dependências**

**Arestas estáticas encontradas em todos os 24 arquivos da biblioteca, separadas por mecanismo e efeito colateral.**

| Campo | Valor |
| --- | --- |
| Data / equipe | 2026-09-10 / [A ser preenchido pela equipe] |
| Corpus | 12 NSP, 5 NSN, 2 NSC, 2 NSA, 1 NSL, 2 JCL |
| Arestas de origem | 9 CALLNAT + 9 INCLUDE + 23 USING = 41 |
| Arestas de invocação JCL | 3, separadas das 41 arestas de origem |
| Limite da verificação | Inspeção do código-fonte, não cobertura de chamadas compilada ou observada em tempo de execução |

Comentários, código desabilitado e declarações isoladamente não estabelecem chamadas
executáveis nem operações de banco de dados. As rotinas internas `PERFORM` estão documentadas no
[catálogo de regras](business-rules-catalog.md), não contabilizadas como arestas CALLNAT.

## Chamadas e pontos de entrada dos jobs

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart TD
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef alt fill:#FFFFFF,stroke:#525252,color:#171717
    J01["SIFAPJ01"]:::alt -->|"CMSYNIN STEP010"| BP["BATCHPGT"]:::step
    J02["SIFAPJ02"]:::alt -->|"CMSYNIN STEP010"| BL["BATCHREL"]:::step
    J02 -->|"CMSYNIN STEP020"| RP["RELPGT"]:::step
    BP -->|"CALLNAT"| SC["SUBVALCP"]:::step
    BP -->|"CALLNAT"| VE["VALELEG"]:::step
    BP -->|"CALLNAT; includes STORE"| CB["CALCBENF"]:::step
    CA["CADBENEF"]:::step -->|"CALLNAT"| SC
    CA -->|"CALLNAT"| SN["SUBVALNI"]:::step
    CA -->|"CALLNAT"| VB["VALBENEF"]:::step
    CR["CALCCORR"]:::step -->|"CALLNAT"| SC
    CQ["CONSBENF"]:::step -->|"CALLNAT"| SC
    VD["VALDOCS"]:::step -->|"CALLNAT"| SN
```

Este diagrama exclui deliberadamente as importações de áreas de dados e o acesso ao banco de dados;
as tabelas abaixo abrangem esses mecanismos. Ele não afirma um agendamento entre
J01 e J02: essa dependência aparece apenas nos comentários JCL deste corpus.

| Chamador | Chamado | Evidência do local da chamada |
| --- | --- | --- |
| BATCHPGT | SUBVALCP | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L276), 276-278 |
| BATCHPGT | VALELEG | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L369), 369-375 |
| BATCHPGT | CALCBENF | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L381), 381-387 |
| CADBENEF | SUBVALCP | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L161), 161-163 |
| CADBENEF | SUBVALNI | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L196), 196-198 |
| CADBENEF | VALBENEF | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L263), 263-265 |
| CALCCORR | SUBVALCP | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L160), 160-162 |
| CONSBENF | SUBVALCP | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L136), 136-138 |
| VALDOCS | SUBVALNI | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L109), 109-111 |

SUBVALCP tem quatro chamadores no código-fonte; SUBVALNI tem dois. Nenhum `CALLNAT CALCDSCT`,
`CALLNAT CALCCORR` ou `FETCH` ativo ocorre nesses arquivos. Isso não prova que
os membros interativos não sejam usados em uma implantação mais ampla.

## Arestas de copycode

`INCLUDE` insere código durante a compilação; não é uma chamada separada em tempo de execução.

| Membro que inclui | Copycode | Evidência |
| --- | --- | --- |
| BATCHCON | CCAUDIT | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L345) |
| BATCHPGT | CCAUDIT | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L594) |
| CADBENEF | CCAUDIT | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L418) |
| CADDEPEN | CCAUDIT | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L235) |
| CADPROG | CCAUDIT | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L176) |
| CALCCORR | CCAUDIT | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L243) |
| CONSBENF | CCAUDIT | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L314) |
| CADDEPEN | CCVALCPF | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L230) |
| SUBVALCP | CCVALCPF | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L94) |

Cada um dos sete membros que incluem auditoria efetivamente invoca `PERFORM WRITE-AUDIT` em
seu corpo. Essa sub-rotina lê o valor inicial da auditoria e armazena um registro em
[CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-100.
Nenhum dos copycodes controla uma transação nem possui seu próprio bloco `ON ERROR`.

## Arestas de áreas de dados

As linhas agrupadas enumeram todas as 23 importações. `LOCAL USING` é uma instância
de área de dados local; não deve ser descrita como estado mutável global compartilhado.

| Membro | LOCAL USING | PARAMETER USING | Evidência |
| --- | --- | --- | --- |
| BATCHCON | LDASIFAP | - | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L21) |
| BATCHPGT | PDAVALID, PDACALC, LDASIFAP | - | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L28), 28-30 |
| BATCHREL | LDASIFAP | - | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L23) |
| CADBENEF | PDAVALID | - | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L14) |
| CADDEPEN | LDASIFAP | - | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L13) |
| CADPROG | LDASIFAP | - | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L13) |
| CALCBENF | LDASIFAP | PDACALC | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L17), 17-18 |
| CALCCORR | PDAVALID, LDASIFAP | - | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L13), 13-14 |
| CALCDSCT | LDASIFAP | - | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L13) |
| CONSBENF | PDAVALID, LDASIFAP | - | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L19), 19-20 |
| RELAUDIT | LDASIFAP | - | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L19) |
| RELPGT | LDASIFAP | - | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L18) |
| SUBVALCP | - | PDAVALID | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L29) |
| SUBVALNI | - | PDAVALID | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L39) |
| VALBENEF | LDASIFAP | Interface explícita de 10 campos, não uma importação de PDA | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15), 15-27 |
| VALDOCS | PDAVALID | - | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L15) |
| VALELEG | LDASIFAP | PDACALC | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L16), 16-17 |

LDASIFAP tem 13 importadores, PDAVALID 7, PDACALC 3. Os membros que contêm apenas
declarações não introduzem chamadas executáveis. As interfaces posicionais contêm
6 campos em PDAVALID e 16 em PDACALC; as listas CALLNAT correspondem à ordem
declarada no código-fonte fornecido. A compatibilidade exata de tipo/tamanho em tempo de execução permanece uma
tarefa de validação pelo compilador, especialmente nos limites entre valores numéricos/alfanuméricos e arrays.

## Acesso direto a DDMs

Os vínculos e todos os campos estão no [mapa de dados](data-map.md). Várias operações
na mesma view estão agrupadas abaixo; as referências ao código-fonte identificam as instruções reais.
O acesso à auditoria por meio do código incluído está registrado separadamente acima, não inventado
como uma instrução direta em cada chamador.

| Membro | DDM | Operações | Evidência |
| --- | --- | --- | --- |
| BATCHPGT | BENEFIC | READ por CPF | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L250) |
| BATCHPGT | SOCPROG | FIND por programa | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302) |
| BATCHPGT | PAYMENT | READ maior número; FIND NUMBER por S1; STORE | [valor inicial](legacy-sifap/natural-programs/BATCHPGT.NSP#L240); [verificação](legacy-sifap/natural-programs/BATCHPGT.NSP#L294); [gravação](legacy-sifap/natural-programs/BATCHPGT.NSP#L488) |
| BATCHREL | PAYMENT | READ por período | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L125) |
| BATCHREL | BENEFIC | FIND por CPF | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L142) |
| BATCHCON | PAYMENT | FIND por número do pagamento; UPDATE para 00/01/02 | [busca](legacy-sifap/natural-programs/BATCHCON.NSP#L171); [atualizações](legacy-sifap/natural-programs/BATCHCON.NSP#L206), 206-227 |
| BATCHCON | AUDIT | READ maior número; dois auxiliares STORE diretos | [valor inicial](legacy-sifap/natural-programs/BATCHCON.NSP#L116); [auxiliares](legacy-sifap/natural-programs/BATCHCON.NSP#L311), 311-343 |
| CADBENEF | BENEFIC | FIND por CPF; STORE; UPDATE | [busca](legacy-sifap/natural-programs/CADBENEF.NSP#L206); [gravações](legacy-sifap/natural-programs/CADBENEF.NSP#L295), 295-328 |
| CADDEPEN | BENEFIC | FIND titular; inspecionar/adicionar PE; UPDATE | [titular](legacy-sifap/natural-programs/CADDEPEN.NSP#L96); [duplicidade](legacy-sifap/natural-programs/CADDEPEN.NSP#L175); [gravação](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-211 |
| CADPROG | SOCPROG | FIND; STORE; consulta FIND | [busca](legacy-sifap/natural-programs/CADPROG.NSP#L111); [armazenamento](legacy-sifap/natural-programs/CADPROG.NSP#L139); [consulta](legacy-sifap/natural-programs/CADPROG.NSP#L158) |
| CALCBENF | BENEFIC | FIND por CPF | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L166) |
| CALCBENF | SOCPROG | FIND por programa | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L188) |
| CALCBENF | PAYMENT | STORE e commit | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L319), 319-320 |
| CALCCORR | PAYMENT | READ por CPF; UPDATE da correção | [leitura](legacy-sifap/natural-programs/CALCCORR.NSP#L174); [atualização](legacy-sifap/natural-programs/CALCCORR.NSP#L208) |
| CALCDSCT | PAYMENT | FIND na seleção, processamento de PE e atualização; UPDATE do total de deduções | [seleção](legacy-sifap/natural-programs/CALCDSCT.NSP#L79); [PE](legacy-sifap/natural-programs/CALCDSCT.NSP#L113); [atualização](legacy-sifap/natural-programs/CALCDSCT.NSP#L184), 184-188 |
| CALCDSCT | BENEFIC | FIND por CPF | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L93) |
| VALELEG | BENEFIC | FIND por CPF | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L84) |
| VALELEG | SOCPROG | FIND por programa | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L100) |
| CONSBENF | BENEFIC | FIND por CPF ou NIS | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L149), 149-163 |
| CONSBENF | PAYMENT | READ por CPF | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L271) |
| RELPGT | PAYMENT | READ por intervalo de períodos | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L123), 123-124 |
| RELPGT | BENEFIC | FIND por CPF | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L154) |
| RELAUDIT | AUDIT | READ do intervalo de datas; HISTOGRAM do intervalo de datas | [leitura](legacy-sifap/natural-programs/RELAUDIT.NSP#L111); [histograma](legacy-sifap/natural-programs/RELAUDIT.NSP#L260) |
| CCAUDIT | AUDIT pela view do chamador | READ maior número; STORE | [valor inicial](legacy-sifap/natural-programs/CCAUDIT.NSC#L66); [armazenamento](legacy-sifap/natural-programs/CCAUDIT.NSC#L98) |

VALBENEF e VALDOCS declaram views de BENEFIC, mas não executam nenhuma operação DDM.
SUBVALCP, SUBVALNI e CCVALCPF não têm acesso ao banco de dados. Nenhum DELETE executável
foi encontrado. O visualizador compartilhado somente para leitura do laboratório é externo e não é CONSBENF:
CONSBENF invoca uma auditoria armazenada por meio de CCAUDIT.

## Arquivos de trabalho e JCL

| Origem | Destino / entrada | Evidência e limite |
| --- | --- | --- |
| SIFAPJ01 STEP010 | BATCHPGT, período 202601 | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L69), 69-74 |
| BATCHPGT | Trabalho 1: extrato A240; trabalho 2: rejeição A120 | [gravações](legacy-sifap/natural-programs/BATCHPGT.NSP#L284), 284, 309; [extrato](legacy-sifap/natural-programs/BATCHPGT.NSP#L491), 491-502; [DDs](legacy-sifap/natural-programs/SIFAPJ01.jcl#L53), 53-63 |
| SIFAPJ01 STEP020 | Copiar extrato para a área de transmissão quando o RC normal anterior <=4 | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L80), 80-87 |
| SIFAPJ02 STEP010 | BATCHREL, período 202601 | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L66), 66-71 |
| BATCHREL | Impressora 1, trabalho de arquivamento 1 A132 | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L208), 208-250; [DDs](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56), 56-64 |
| SIFAPJ02 STEP020 | RELPGT, 202601..202601, todos os programas | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L77), 77-101 |
| BATCHCON | Ler trabalho 1, retorno bancário A240 | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L120), 120-166; nenhum JCL fornecido o invoca |
| RELAUDIT | Tela ou impressora 1 sob demanda | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L195), 195-210; nenhum JCL fornecido o invoca |

O extrato de folha de pagamento gerado e o registro de retorno bancário recebido são interfaces
distintas; comprimentos de registro iguais não provam layouts idênticos. Os JCLs fornecidos
não contêm ferramentas de transferência bancária, definições de agendador em produção nem um cliente
SIAFI. Os campos SIAFI em um DDM não constituem uma aresta de integração executável.

## Limites de transação a revisar

| Caminho | Ordem no código-fonte | Evidência |
| --- | --- | --- |
| Cadastros | Mutação de dados, auxiliar de auditoria, commit | [CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L295), 295-326; [CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L203), 203-211; [CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L139), 139-147 |
| Geração de pagamentos | CALCBENF armazena/faz commit; o chamador posteriormente armazena/faz commit e grava o arquivo de trabalho | [chamado](legacy-sifap/natural-programs/CALCBENF.NSN#L319), 319-320; [chamador](legacy-sifap/natural-programs/BATCHPGT.NSP#L381), 381-502 |
| Correções | Atualização/commit antes da auditoria, sem commit final explícito da auditoria | [CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L204), 204-226 |
| Conciliação | Atualizações de pagamento e auxiliares diretos de auditoria fazem commit separadamente | [BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-235, 311-343 |
| Deduções | Atualização/commit do total de deduções sem auditoria nem recálculo do valor líquido | [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L184), 184-188 |
| Consulta | Auxiliar de auditoria e commit após exibição bem-sucedida | [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L168), 168-179 |

Estas são observações de ordenação. As garantias de reinício, o comportamento de bloqueio, a geração
concorrente de sequências e a recuperação de erros permanecem em aberto no
[registro de perguntas](mysteries-found.md).

## Verificações de conclusão

- [x] Todas as 41 instruções de dependência no código-fonte e os 3 locais de invocação JCL estão representados.
- [x] Os mecanismos de inclusão/importação/chamada em tempo de execução estão separados.
- [x] As views apenas declaradas não são contabilizadas como leituras de banco de dados.
- [x] Cada aresta direta de banco de dados tem uma referência ao código-fonte.
- [ ] Validar a compilação, os contratos de chamada em tempo de execução e os caminhos de erro em um ambiente autorizado.

### Continue lendo

| Anterior | Próximo |
| --- | --- |
| [Candidatas a regras de negócio](business-rules-catalog.md) | [Perguntas em aberto](mysteries-found.md) |
