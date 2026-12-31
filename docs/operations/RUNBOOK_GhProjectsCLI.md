# Runbook Operacional: `gh-projects-cli`

- **Versão:** v1.1.0
- **Classificação:** Documentação Operacional & Contingência
- **Responsáveis:** Marcus V. Silveira (Arquitetura) & Release Manager
- **Status:** Ativo
- **Data:** Dezembro de 2026

---

## 1. Propósito e Escopo
Procedimentos operacionais de diagnóstico rápido, contingência e rollback para o `gh-projects-cli` (`v0.3.0`), utilizado na automação de GitHub Issues, Pull Requests e GitHub Projects v2.

---

## 2. Pré-requisitos e Acessos
- **Credenciais / Variáveis:** `GITHUB_TOKEN` (PAT com escopos `repo` e `project`) ou sessão autenticada no `gh` CLI (`gh auth token`).
- **Ferramentas:** Python `>= 3.11`, `.venv` configurado.

---

## 3. Procedimentos de Diagnóstico Rápido
| Sintoma / Código de Erro | Causa Provável | Ação Imediata |
| :--- | :--- | :--- |
| `401 Unauthorized` (Exit `2`) | `GITHUB_TOKEN` ausente, expirado ou inválido | Definir `GITHUB_TOKEN` no ambiente ou executar `gh auth login`. |
| `403 Forbidden` (Exit `3`) | Token sem escopo `project` ou `repo` | Atualizar escopos do PAT no GitHub. |
| `422 Validation Failed` | Issue já fechada em cascata ou parâmetro inválido | Verificar estado atual com `issue get` / `project get`. |
| `429 Too Many Requests` | Rate limit da API REST/GraphQL | Aguardar janela de reset e reduzir frequência de chamadas. |
| `UnicodeEncodeError` (Windows) | Console PowerShell em `cp1252` | Configurar `$env:PYTHONIOENCODING="utf-8"`. |
| `CliError` (Exit `1`) em `project reorder` | `--issue` e `--item-id` ausentes/simultâneos, colunas `Status` distintas, `itemId == afterId`, ou item/`--after-id` inexistente | Informar exatamente um entre `--issue` ou `--item-id` e garantir que ambos os cards estejam na mesma coluna `Status`. |

---

## 4. Contingência e Rollback
1. **Mitigação Imediata:** Interromper scripts/pipelines que estejam disparando mutações em lote.
2. **Rollback de Versão:** Reverter para a tag/versão anterior estável (`v0.1.0`) no repositório ou reinstalar o pacote anterior no `.venv`.
3. **Verificação Pós-Rollback:**
   ```powershell
   .\.venv\Scripts\python.exe -m scripts.gh_projects --help
   .\.venv\Scripts\python.exe -m pytest -v tests/gh_projects/
   ```

---

## 5. Escalonamento
- **Nível 1:** Operador / Dev responsável pela execução do CLI.
- **Nível 2:** Principal Architect / Maintainer do repositório.
