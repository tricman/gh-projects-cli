# Arquitetura Geral — `gh-projects-cli`

- **Versão:** v1.1.0
- **Classificação:** Documento Mestre de Arquitetura (HLD / Guardrails)
- **Status:** Ativo (Consolidado via Engenharia Reversa)
- **Data:** Dezembro de 2026

---

## 1. Visão Geral e Princípios Arquiteturais

O `gh-projects-cli` (`scripts/gh_projects`) é um utilitário de linha de comando em **Python puro (100% biblioteca padrão em runtime)** projetado para automatizar operações em **GitHub Issues** (via REST API) e **GitHub Projects v2** (via GraphQL API).

### Princípios (*Zero-Waste*)
1. **Zero Dependências Externas em Runtime:** Utiliza exclusivamente a biblioteca padrão do Python (`argparse`, `json`, `os`, `re`, `ssl`, `subprocess`, `sys`, `traceback`, `urllib.*`), garantindo inicialização rápida e ausência de conflitos de empacotamento.
2. **Saída Estruturada para Automação:** Toda resposta de sucesso ou erro tratado (`AuthError`, `CliError`) é emitida como JSON em `stdout` (`_emit`), com exit codes determinísticos; apenas tracebacks não tratados (`install_excepthook`) vão para `stderr`.
3. **Segurança por Padrão (*Sanitization-First*):** Segredos e tokens são registrados na origem e sanitizados em mensagens de erro, redirecionamentos HTTP e tracebacks não tratados.

---

## 2. Diagrama de Componentes

```mermaid
flowchart TD
    Entry["__main__.py<br>(python -m scripts.gh_projects)"] --> CLI["cli.py<br>(argparse / _build_parser / _emit)"]
    CLI --> Auth["auth.py<br>(resolve_token / AuthError)"]
    CLI --> Issues["issues.py<br>(REST: create, update, comments)"]
    CLI --> Projects["projects.py<br>(GraphQL: _resolve_project, draft, link, move)"]
    CLI --> PRs["prs.py *(Planejado)*<br>(REST: create_pr, get_pr, list_prs)"]
    Issues --> HTTP["http_client.py<br>(GitHubHttpClient / SafeRedirectHandler / CliError)"]
    Projects --> HTTP
    PRs --> HTTP
    Auth --> San["sanitizer.py<br>(register_sensitive_value / sanitize_text / install_excepthook)"]
    CLI --> San
    HTTP --> San
```

---

## 3. Mapa de Módulos (`scripts/gh_projects/`)

| Módulo | Responsabilidade Principal | Símbolos-Chave |
| :--- | :--- | :--- |
| `__main__.py` | Entrypoint do pacote executável (`python -m scripts.gh_projects`). | `main()` |
| `cli.py` | Parsing de argumentos (`argparse`), leitura de body (`_read_body`), validação de parâmetros (`_require_param`), emissão JSON (`_emit`) e tratamento de erros. | `_build_parser`, `_emit`, `main` |
| `auth.py` | Resolução de credenciais do GitHub e registro imediato do token no sanitizador. | `AuthError`, `resolve_token` |
| `http_client.py` | Cliente HTTP/REST/GraphQL sobre `urllib.request`, bloqueio de vazamento de headers em redirects e exceção base de CLI. | `CliError`, `SafeRedirectHandler`, `GitHubHttpClient` |
| `issues.py` | Operações REST para Issues e Comentários. | `create_issue`, `update_issue`, `create_comment`, `update_comment`, `delete_comment` |
| `projects.py` | Operações GraphQL para GitHub Projects v2 (resolução de projeto, rascunhos, vínculo de issues e movimentação de itens). | `_resolve_project`, `create_draft`, `link_issue`, `move_item` |
| `prs.py` *(Planejado)* | Operações REST para Pull Requests (`create_pr`, `get_pr`, `list_prs`). | `create_pr`, `get_pr`, `list_prs` |
| `sanitizer.py` | Registro de valores sensíveis, mascaramento de texto e hook global de exceções. | `register_sensitive_value`, `sanitize_text`, `install_excepthook` |

---

## 4. Contratos de Execução, Segurança e Resiliência

### 4.1. Contratos de Entrada e Saída
- **Entrada:** Subcomandos e flags via `argparse` (`_build_parser`), com suporte a leitura de corpo de texto inline ou por arquivo (`_read_body`).
- **Saída (`stdout`):** Payload JSON serializado por `_emit(payload: dict[str, Any])`, tanto para sucesso quanto para erros tratados (`AuthError` com exit code `2` e `CliError` com `exc.code`).
- **Erros Não Tratados (`stderr`):** Exceções não capturadas são interceptadas por `install_excepthook()`, sanitizadas via `sanitize_text()` e emitidas em `stderr`.

### 4.2. Segurança
- **Redirecionamentos Seguros:** `SafeRedirectHandler` (subclasse de `urllib.request.HTTPRedirectHandler`) protege contra vazamento de credenciais em redirecionamentos HTTP.
- **Sanitização Global:** `install_excepthook()` garante que tracebacks inesperados não exponham tokens registrados via `register_sensitive_value()`.

---

## 5. Estratégia de Testes e Pontos de Atenção Evolutivos

- **Suíte Atual:** [tests/gh_projects/test_cli_gh_projects.py](file:///c:/Development/Workspaces/gh-projects-cli/tests/gh_projects/test_cli_gh_projects.py) executada via `pytest`.
- **Pontos de Atenção Evolutivos:**
  - Atualmente, `issues.py` e `projects.py` acoplam orquestração e chamadas diretas ao `GitHubHttpClient`. Caso o domínio cresça, recomenda-se extrair uma camada `domain/` pura desacoplada de transporte HTTP e `argparse`.
