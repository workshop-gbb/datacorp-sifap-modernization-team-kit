# Conjunto de dados sintéticos do legado

> **Trilha:** [Kit do Time](../../README.md) › [Estágio 1](../README.md) › **Conjunto de dados sintéticos do legado**

**Os registros processados pelo SIFAP legado.** Esta pasta contém os mesmos arquivos de largura fixa carregados na instância Adabas do laboratório compartilhado para comparar o comportamento legado com o sistema moderno.

| Campo | Valor |
|---|---|
| **Público-alvo** | Dupla 4 (DBA + QA); a Dupla 3 consome os dados durante a migração |
| **Pré-requisitos** | Ler os DDMs em [`legacy-sifap/adabas-ddms/`](../legacy-sifap/adabas-ddms/) |
| **Tempo estimado** | 15 min |
| **Estágio** | Estágio 1: Arqueologia; entrada para o Estágio 3 |
| **Resultado esperado** | Registros decodificados para validar o sistema moderno |

> [!IMPORTANT]
> **Dados 100% sintéticos.** Eles não contêm dados pessoais reais, CPF ou NIS atribuído a uma pessoa real nem registros de produção. Os dígitos verificadores são válidos apenas para exercitar os validadores legados.

---

## Arquivos e volumes

| Arquivo | Registros | Bytes por registro (sem a quebra de linha) | Layout de origem |
|---|---:|---:|---|
| `beneficiary.dat` | 500 | 1739 | `layout-beneficiary.txt`, arquivo 150 BENEFICIARY |
| `payment.dat` | 2000 | 855 | `layout-payment.txt`, arquivo 152 PAYMENT |
| `social-program.dat` | 6 | 361 | `layout-social-program.txt`, arquivo 151 SOCIAL-PROGRAM |
| `audit.dat` | 200 | 4995 | `layout-audit.txt`, arquivo 153 AUDIT |

---

## Regeneração

Execute a partir da raiz do repositório:

```bash
python3 01-archaeology/legacy-seed-data/generate_seed.py
```

O gerador usa apenas a biblioteca padrão do Python 3 e uma seed fixa, portanto sua saída é reproduzível byte a byte. Este README é gerado. Quem traduz deve atualizar o texto dentro de `write_readme()`, não apenas este arquivo gerado.

---

## Observações sobre o layout

Há um registro físico por linha. Os campos alfanuméricos são ASCII preenchidos com espaços à direita. Os campos numéricos descompactados são dígitos preenchidos com zeros à esquerda.

> [!WARNING]
> Os campos decimais compactados são BCD binário com a escala declarada no DDM/FDT. **Eles não podem ser lidos como texto e exigem decodificação antes de qualquer carga no PostgreSQL.** Pelo mesmo motivo, converter identificadores em números descarta os zeros à esquerda dos valores de CPF e NIS.

Os grupos periódicos e campos MU são emitidos com o número máximo de ocorrências para que os scripts ADACMP/ADALOD carreguem registros determinísticos e de largura completa. A quebra de linha não faz parte da largura do registro.

---

## Fixtures de aprendizagem

- Os dígitos verificadores de CPF e NIS usam os algoritmos de módulo 11 de [`SUBVALCP.NSN`](../legacy-sifap/natural-programs/SUBVALCP.NSN) e [`SUBVALNI.NSN`](../legacy-sifap/natural-programs/SUBVALNI.NSN).
- Alguns beneficiários têm um CPF válido iniciado por `000` para o caminho de exceção de teste governamental.
- Os valores de renda familiar atravessam as faixas de cálculo de 300, 600, 1000 e 1500.
- Os beneficiários da região `99` exercitam o ramo de elegibilidade internacional ou diplomática.
- Os dependentes cobrem situações sem dependentes, com vários dependentes, inativas e encerradas, além de um registro com o máximo de 10 ocorrências.
- Os pagamentos incluem estornos, divergências de conciliação, retornos bancários e linhas com valores bruto, de desconto e líquido deliberadamente desequilibrados para os laboratórios de relatórios.

---

### Continue lendo

| Anterior | Próximo |
|---|---|
| [Estágio 1: Arqueologia](../README.md)<br/><sub>Índice do estágio e seus artefatos.</sub> | [DDMs do Adabas](../legacy-sifap/adabas-ddms/README.md)<br/><sub>Definições de campos que descrevem estes registros.</sub> |

<sub>[Voltar ao índice do Kit do Time](../../README.md)</sub>
