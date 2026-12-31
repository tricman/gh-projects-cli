# Guia de Troubleshooting: CLI Python (`gh-projects-cli`)

- **Versão:** v2.0.0
- **Classificação:** Suporte Operacional & Diagnóstico
- **Responsáveis:** Marcus V. Silveira (Arquitetura) & Leo Prado (Antigravity / Tooling)
- **Status:** Ativo
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito

Catalogar falhas recorrentes de ambiente, autenticação, API do GitHub e terminal Windows/Linux no `gh-projects-cli`, com diagnóstico rápido e ação corretiva determinística.

---

## 2. Matriz de Diagnóstico Rápido

| Sintoma | Causa Provável | Ação Corretiva |
| :--- | :--- | :--- |
| `401 Unauthorized` / `Bad credentials` | `GITHUB_TOKEN` ausente, expirado ou inválido | Verificar variável de ambiente `GITHUB_TOKEN` ou renovar via `gh auth login`. |
| `403 Forbidden` / `Resource not accessible` | Token sem escopo `project` ou `read:org` | Gerar/atualizar token com os escopos mínimos exigidos para GitHub Projects v2. |
| `429 Too Many Requests` / Rate Limit | Excesso de chamadas GraphQL sem paginação/cache | Reduzir `per_page`, usar projeção mínima de campos e aplicar backoff exponencial. |
| `UnicodeEncodeError` no Windows | Console PowerShell usando encoding legado (`cp1252`) | Configurar `PYTHONIOENCODING=utf-8` ou usar `sys.stdout.reconfigure(encoding="utf-8")`. |
| `ModuleNotFoundError` ao rodar CLI | `.venv` não ativado ou pacote não instalado em modo editável | Ativar `.venv` e rodar `pip install -e ".[dev]"` (ou `uv sync`). |
| Quebra de scripts que consomem `--json` | Logs ou mensagens de erro vazando para `stdout` | Direcionar mensagens de progresso/erro exclusivamente para `stderr`. |

---

## 3. Coleta de Evidências para Diagnóstico

Antes de abrir issue ou acionar suporte:
1. Executar o comando com `--verbose` (garantindo que tokens não sejam impressos).
2. Registrar versão do Python (`python --version`), SO/shell e versão do CLI (`gh-projects --version`).
3. Anexar o exit code retornado (`$LASTEXITCODE` no PowerShell ou `$?` no bash).
