# Runbook Operacional: [Nome do Serviço / CLI]

- **Versão:** v1.0.0
- **Classificação:** Documentação Operacional & Contingência
- **Responsáveis:** [Nome / Papel]
- **Status:** Ativo
- **Data:** [Mês/AAAA]

---

## 1. Propósito e Escopo
[Descrever o escopo operacional, ambiente alvo e criticidade do sistema/CLI.]

---

## 2. Pré-requisitos e Acessos
- **Credenciais / Variáveis:** [Ex.: `GITHUB_TOKEN` com escopos mínimos]
- **Ferramentas:** [Ex.: Python >= 3.11, `.venv`, `gh`]

---

## 3. Procedimentos de Diagnóstico Rápido
| Sintoma / Código de Erro | Causa Provável | Ação Imediata |
| :--- | :--- | :--- |
| `[Erro / Exit Code]` | `[Causa]` | `[Comando ou passo corretivo]` |

---

## 4. Contingência e Rollback
1. **Mitigação Imediata:** [Passos para conter impacto]
2. **Rollback de Versão:** [Ex.: `git checkout vX.Y.Z` / reinstalação da versão anterior]
3. **Verificação Pós-Rollback:** [Comandos de smoke test]

---

## 5. Escalonamento
- **Nível 1:** [Responsável / Canal]
- **Nível 2:** [Arquiteto / Maintainer]
