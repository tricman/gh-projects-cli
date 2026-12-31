# Especificação Técnica (LLD): `gh-projects-cli`

- **Versão:** v1.2.0
- **Classificação:** Especificação Técnica Oficial (ET / LLD & Contratos)
- **Status:** Ativo (Consolidado via Engenharia Reversa)
- **Data:** Dezembro de 2026
- **Referências:** [ARQUITETURA_GERAL.md](../ARQUITETURA_GERAL.md) (`v1.1.0`) | [EF_CLI_GhProjects_v1.0.0.md](../functional-specs/EF_CLI_GhProjects_v1.0.0.md) (`v1.2.2`) | [SAD_EP06_CliGithubProjects_v1.0.md](../architecture/SAD_EP06_CliGithubProjects_v1.0.md) (`v1.3.1`)

---

## 1. Diagrama de Sequência White-Box

```mermaid
sequenceDiagram
    participant User as Terminal / Script
    participant CLI as cli.py (main)
    participant Auth as auth.py (resolve_token)
    participant San as sanitizer.py
    participant Mod as issues.py / projects.py / prs.py
    participant HTTP as http_client.py (GitHubHttpClient)
    participant GH as GitHub API (REST / GraphQL)

    User->>CLI: python -m scripts.gh_projects <grupo> <acao> [flags]
    CLI->>San: install_excepthook()
    CLI->>CLI: _build_parser().parse_args(argv)
    CLI->>Auth: resolve_token()
    Auth->>San: register_sensitive_value(token)
    Auth-->>CLI: (token, is_from_env)
    CLI->>HTTP: GitHubHttpClient(token)
    CLI->>Mod: executa caso de uso
    Mod->>HTTP: request REST / graphql()
    HTTP->>GH: HTTPS Request (SafeRedirectHandler)
    GH-->>HTTP: JSON Response / HTTP Error
    HTTP-->>Mod: dict / raise CliError
    Mod-->>CLI: payload dict
    CLI->>User: _emit({"ok": true, ...}) em stdout (exit 0)
```

---

## 2. Assinaturas de Módulos e Exceções

| Módulo | Símbolos Principais | Responsabilidade Técnica |
| :--- | :--- | :--- |
| `cli.py` | `_read_body`, `_require_param`, `_build_parser`, `_emit`, `main` | Parsing `argparse`, leitura limitada de `--body-file`, captura de `AuthError`/`CliError` e emissão JSON em `stdout`. |
| `auth.py` | `AuthError`, `resolve_token() -> tuple[str, bool]` | Lê `GITHUB_TOKEN` (com fallback para `gh auth token`) e registra o token no `sanitizer`. |
| `http_client.py` | `CliError`, `SafeRedirectHandler`, `GitHubHttpClient` | Cliente HTTP sobre `urllib.request` com `ssl`, proteção de headers em redirects e conversão de falhas HTTP/GraphQL em `CliError`. |
| `issues.py` | `create_issue`, `update_issue`, `create_comment`, `update_comment`, `delete_comment`, *(Planejado)*: `close_issue`, `link_sub_issue`, `unlink_sub_issue`, `get_issue`, `list_issues` | Chamadas REST/GraphQL para CRUD de issues, comentários e vínculos de sub-issues. |
| `projects.py` | `_resolve_project`, `create_draft`, `link_issue`, `move_item`, *(Planejado)*: `create_project`, `update_project`, `delete_project`, `get_project`, `list_projects`, `create_column`, `update_column`, `delete_column`, `reorder_item` | Chamadas GraphQL para Projects v2, colunas, drafts, vínculos, movimentação e reordenação vertical. |
| `prs.py` *(Planejado)* | `create_pr`, `get_pr`, `list_prs` | Chamadas REST para criação e consulta de Pull Requests. |
| `sanitizer.py` | `register_sensitive_value`, `sanitize_text`, `install_excepthook` | Mascaramento determinístico de tokens em strings e tracebacks (`stderr`). |

### 2.1. Contrato Técnico — `project reorder` (`RN-007`) *(Planejado)*
- **Assinatura CLI (`cli.py`):** `project reorder` aceita `--issue <int>` ou `--item-id <str>`, `--after-id <str>` (opcional), além de `--owner`, `--repo` e `--project` opcionais (`GH_OWNER`, `GH_REPO`, `GH_PROJECT` via `RN-001`).
- **Validação XOR em Runtime (`cli.py`):** Não utilizar `add_mutually_exclusive_group` do `argparse`; validar em runtime que exatamente um entre `--issue` e `--item-id` foi informado, lançando `CliError(1)` em caso de violação (saída JSON estruturada).
- **Dependência Condicional de Repositório:** `--repo`/`GH_REPO` é obrigatório apenas quando `--issue` for informado; com `--item-id`, não há dependência de repositório.
- **Resolução e Pré-validações (`projects.py`):**
  1. Quando `--issue` for informado, resolver o `ProjectV2Item` já vinculado ao projeto **sem** chamar `addProjectV2ItemById`; se ausente, falhar com `CliError(1)`.
  2. Se `--after-id` for informado, validar que `itemId != afterId` e que ambos pertencem ao mesmo `ProjectV2` e à mesma coluna `Status`; caso contrário, falhar com `CliError(1)`.
- **Mutation GraphQL:** `updateProjectV2ItemPosition(input: { projectId: ID!, itemId: ID!, afterId: ID })`. Quando `--after-id` for omitido, enviar `afterId: null` para posicionar o card no topo da coluna.

---

## 3. Contratos Formais de Saída JSON (`stdout`) & Exit Codes

### 3.1. Sucesso (`exit 0`)
```json
{
  "ok": true,
  "command": "<grupo> <acao>",
  "data": {}
}
```
Exemplo de `data` para `project reorder`:
```json
{
  "project_number": 6,
  "item_id": "PVTI_...",
  "after_id": "PVTI_... | null",
  "status": "In Progress | null"
}
```

### 3.2. Erro Tratado (`AuthError` -> `exit 2` | `CliError` -> `exc.code`)
```json
{
  "ok": false,
  "command": "<grupo> <acao>",
  "error": {
    "code": "string",
    "message": "string (sanitizada)",
    "details": {}
  }
}
```

### 3.3. Exceções Não Tratadas (`stderr`)
Interceptadas por `install_excepthook()`, sanitizadas com `sanitize_text()` e impressas em `sys.stderr`.

---

## 4. Estratégia de Testes (`pytest`)

- **Suíte:** [tests/gh_projects/test_cli_gh_projects.py](file:///c:/Development/Workspaces/gh-projects-cli/tests/gh_projects/test_cli_gh_projects.py)
- **Abordagem:** Testes unitários e de integração CLI com mocks HTTP determinísticos (sem rede real), cobrindo `CA-001`..`CA-010`, `RN-001`, os cenários planejados `CA-011`..`CA-016` e `CA-017`..`CA-021` (`project reorder`: `--item-id` + `--after-id`, topo com `--after-id` omitido, `--issue` sem `addProjectV2ItemById`, erro XOR / `itemId == afterId` e erro de colunas `Status` distintas).
- **Comando de Validação:**
  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v tests/gh_projects/
  ```
