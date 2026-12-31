# Especificação Funcional: `gh-projects-cli`

- **Versão:** v1.2.2
- **Classificação:** Especificação Funcional Oficial (EF)
- **Status:** Ativo
- **Data:** Dezembro de 2026
- **Arquitetura de Referência:** [docs/ARQUITETURA_GERAL.md](../ARQUITETURA_GERAL.md) (`v1.0.1`)

---

## 1. Escopo

### O que está incluído
- Automação via CLI (`python -m scripts.gh_projects`) para:
  - **Issues (`UC-01`):** `issue create`, `issue update`, `issue close`, `issue link`, `issue unlink`, `issue get`, `issue list` (REST/GraphQL).
  - **Comentários (`UC-02`):** `comment create`, `comment update`, `comment delete` (REST API).
  - **GitHub Projects v2 (`UC-03`):** `project create`, `project update`, `project delete`, `project get`, `project list`, `project draft`, `project link`, `project move`, `project reorder` e `project column {create, update, delete}` (GraphQL API).
  - **Pull Requests (`UC-04`):** `pr create`, `pr get`, `pr list` (REST/GraphQL).
- Autenticação via `resolve_token()`, sanitização de segredos e saída JSON determinística em `stdout`.

### O que NÃO está incluído
- Interface gráfica / TUI interativa.
- Criação de repositórios, merge automático de PRs ou administração de usuários/organizações.

---

## 2. Diagrama de Casos de Uso

```mermaid
flowchart LR
    Actor["Desenvolvedor / Agente / CI"]
    Actor --> UC01["UC-01: Gerenciar Issues (create, update, close, link, unlink, get, list)"]
    Actor --> UC02["UC-02: Gerenciar Comentários (create, update, delete)"]
    Actor --> UC03["UC-03: Gerenciar Projects v2 & Colunas (CRUD, draft, link, move, reorder)"]
    Actor --> UC04["UC-04: Gerenciar Pull Requests (create, get, list)"]
```

---

## 3. Catálogo de Comandos e Flags

| Grupo | Subcomando | Flags Obrigatórias | Flags Opcionais |
| :--- | :--- | :--- | :--- |
| `issue` | `create` | `--title` | `--owner`, `--repo`, `--body`, `--body-file`, `--parent`, `--labels` |
| `issue` | `update` | `--issue` | `--owner`, `--repo`, `--title`, `--body`, `--body-file`, `--state` (`open`/`closed`), `--labels` |
| `issue` | `close` *(Planejado)* | `--issue` | `--owner`, `--repo` |
| `issue` | `link` *(Planejado)* | `--parent`, `--issue` | `--owner`, `--repo` |
| `issue` | `unlink` *(Planejado)* | `--issue` | `--owner`, `--repo` |
| `issue` | `get` *(Planejado)* | `--issue` | `--owner`, `--repo` |
| `issue` | `list` *(Planejado)* | — | `--owner`, `--repo`, `--state` |
| `comment` | `create` | `--issue` | `--owner`, `--repo`, `--body`, `--body-file` |
| `comment` | `update` | `--issue`, `--comment-id` | `--owner`, `--repo`, `--body`, `--body-file` |
| `comment` | `delete` | `--issue`, `--comment-id` | `--owner`, `--repo`, `--confirm` |
| `project` | `create` *(Planejado)* | `--title` | `--owner` |
| `project` | `update` *(Planejado)* | — | `--owner`, `--project`, `--title` |
| `project` | `delete` *(Planejado)* | — | `--owner`, `--project`, `--confirm` |
| `project` | `get` *(Planejado)* | — | `--owner`, `--project` |
| `project` | `list` *(Planejado)* | — | `--owner` |
| `project` | `draft` | `--title` | `--owner`, `--project`, `--body`, `--body-file` |
| `project` | `link` | `--issue` | `--owner`, `--repo`, `--project` |
| `project` | `move` | `--issue`, `--status` | `--owner`, `--repo`, `--project` |
| `project` | `reorder` *(Planejado)* | `--issue` \| `--item-id` | `--owner`, `--repo`, `--project`, `--after-id` |
| `project column` | `create` *(Planejado)* | `--name` | `--owner`, `--project` |
| `project column` | `update` *(Planejado)* | `--column`, `--name` | `--owner`, `--project` |
| `project column` | `delete` *(Planejado)* | `--column` | `--owner`, `--project`, `--confirm` |
| `pr` | `create` *(Planejado)* | `--title`, `--head` | `--owner`, `--repo`, `--base`, `--body`, `--body-file` |
| `pr` | `get` *(Planejado)* | `--pr` | `--owner`, `--repo` |
| `pr` | `list` *(Planejado)* | — | `--owner`, `--repo`, `--state` |

---

## 4. Regras de Negócio (`RN-XXX`)

- **RN-001 (Parâmetros & Leitura de Body):** Parâmetros de contexto (`--owner`, `--repo`, `--project`) podem ser supridos por flags ou variáveis de ambiente; `--body-file` permite leitura limitada de arquivo quando `--body` não é informado inline.
- **RN-002 (Hierarquia de Issues):** `issue create --parent` pré-valida a existência da issue pai antes da criação; `issue update` preserva a hierarquia existente; `issue link` e `issue unlink` gerenciam vínculos entre issues já existentes.
- **RN-003 (Guarda de Exclusão):** Operações destrutivas (`comment delete`, `project delete`, `project column delete`) exigem confirmação explícita via `--confirm` para efetivar a remoção.
- **RN-004 (Resolução em Projects v2):** `project move` resolve o `item_id` da issue no projeto e valida a existência da coluna/status de destino antes da mutação GraphQL.
- **RN-005 (Contrato de Saída & Erros):** Respostas de sucesso e erros tratados (`AuthError` com exit code `2`; `CliError` com `exc.code`) são emitidos em `stdout` como JSON (`_emit`). Tracebacks não tratados vão para `stderr` via `install_excepthook()`.
- **RN-006 (Sanitização & Redirects):** Tokens resolvidos por `resolve_token()` são mascarados em mensagens de erro (`sanitize_text`) e protegidos contra vazamento em redirecionamentos HTTP (`SafeRedirectHandler`).
- **RN-007 (Reordenação Vertical em Projects v2):** `project reorder` valida em runtime (preservando saída JSON e `CliError(1)`) que exatamente um entre `--issue` ou `--item-id` foi informado (rejeitando se ambos forem omitidos ou informados simultaneamente). Quando `--issue` é usado, exige `--repo`/`GH_REPO` e resolve `item_id` no projeto sem chamar `addProjectV2ItemById` (retorna `CliError` se não vinculada). Pré-valida que o card alvo e `--after-id` (quando informado) existem no projeto, pertencem à mesma coluna `Status` e são distintos (`itemId != afterId`), retornando `CliError(1)` caso contrário. Executa `updateProjectV2ItemPosition`; se `--after-id` for omitido, posiciona no topo da coluna.

---

## 5. Critérios de Aceitação (BDD) & Matriz de Rastreabilidade

| Caso de Uso | Regra(s) | Cenário (BDD) | Teste Automatizado (`tests/gh_projects/test_cli_gh_projects.py`) |
| :--- | :--- | :--- | :--- |
| `UC-01` | `RN-002` | **Dado** `--parent` válido, **Quando** `issue create`, **Então** pré-valida pai e cria sub-issue. | `test_ca001_create_sub_issue_with_parent_prevalidation` |
| `UC-01` | `RN-002` | **Dado** `--parent` inexistente, **Quando** `issue create`, **Então** falha antes de criar. | `test_ca002_create_sub_issue_parent_not_found` |
| `UC-01` | `RN-002` | **Dado** issue existente, **Quando** `issue update`, **Então** atualiza preservando hierarquia. | `test_ca003_update_issue_preserves_hierarchy` |
| `UC-03` | `RN-004` | **Dado** projeto válido, **Quando** `project draft`, **Então** cria draft item no Project v2. | `test_ca004_create_project_draft` |
| `UC-03` | `RN-004` | **Dado** issue vinculada, **Quando** `project move`, **Então** resolve `item_id` e move coluna. | `test_ca005_project_move_resolves_item_id` |
| `UC-03` | `RN-004` | **Dado** `--status` inválido, **Quando** `project move`, **Então** retorna `CliError`. | `test_ca006_project_move_invalid_column` |
| `UC-03` | `RN-005` | **Dado** erro `403` ou GraphQL, **Quando** executa comando, **Então** desambigua erro em JSON. | `test_ca007_and_403_disambiguation_and_graphql_errors` |
| `UC-02` | `RN-003` | **Dado** comentário, **Quando** CRUD e `delete` sem/com `--confirm`, **Então** aplica guarda. | `test_ca008_ca009_comment_crud_and_confirm_guard` |
| `UC-01..03` | `RN-006` | **Dado** token em erro/redirect, **Quando** ocorre falha, **Então** mascara segredo. | `test_ca010_sanitizer_and_redirect_handler` |
| `UC-01..03` | `RN-001` | **Dado** flags ausentes / `--body-file` / fallback `gh`, **Então** aplica regras de entrada. | `test_rn001_missing_flags_and_bounded_read_and_gh_fallback` |
| `UC-03` | `RN-003` | `CA-011`: **Dado** projeto, **Quando** `project create/update/delete` (com `--confirm`), **Então** executa CRUD. | *(Planejado)* |
| `UC-03` | `RN-003` | `CA-012`: **Dado** coluna de status, **Quando** `project column create/update/delete` (com `--confirm`), **Então** executa CRUD. | *(Planejado)* |
| `UC-01` | `RN-005` | `CA-013`: **Dado** issue aberta, **Quando** `issue close`, **Então** fecha a issue e retorna JSON. | *(Planejado)* |
| `UC-04` | `RN-005` | `CA-014`: **Dado** branch head/base válida, **Quando** `pr create`, **Então** cria PR e retorna JSON. | *(Planejado)* |
| `UC-01` | `RN-002` | `CA-015`: **Dado** duas issues existentes, **Quando** `issue link/unlink`, **Então** vincula/desvincula sub-issue. | *(Planejado)* |
| `UC-01,03,04` | `RN-005` | `CA-016`: **Dado** projeto/issue/PR, **Quando** `get`/`list`, **Então** retorna dados em JSON. | *(Planejado)* |
| `UC-03` | `RN-007` | `CA-017`: **Dado** `--item-id` e `--after-id` na mesma coluna, **Quando** `project reorder` sem `--repo`, **Então** executa `updateProjectV2ItemPosition` após `--after-id`. | *(Planejado)* |
| `UC-03` | `RN-007` | `CA-018`: **Dado** `--issue` + `--repo` vinculados ao projeto e `--after-id` omitido, **Quando** `project reorder`, **Então** posiciona o card no topo da coluna. | *(Planejado)* |
| `UC-03` | `RN-007` | `CA-019`: **Dado** `--issue` e `--item-id` ambos omitidos ou ambos informados, **Quando** `project reorder`, **Então** retorna `CliError(1)` em JSON. | *(Planejado)* |
| `UC-03` | `RN-007` | `CA-020`: **Dado** `--issue` sem `--repo`/`GH_REPO` ou issue não vinculada ao projeto, **Quando** `project reorder`, **Então** retorna `CliError` sem `addProjectV2ItemById`. | *(Planejado)* |
| `UC-03` | `RN-007` | `CA-021`: **Dado** `--after-id` de outra coluna, inexistente ou igual ao item alvo, **Quando** `project reorder`, **Então** retorna `CliError(1)` antes da mutação. | *(Planejado)* |
