# Desenho de Solução & SAD da Feature: CLI Python para GitHub Projects (EP-06)

- **Versão:** 1.3.1
- **Data:** 2026-12-30
- **Épico / Issues:** [#61](https://github.com/tricman/megachecker-v3/issues/61) | Sub-issues: [#62](https://github.com/tricman/megachecker-v3/issues/62), [#63](https://github.com/tricman/megachecker-v3/issues/63), [#64](https://github.com/tricman/megachecker-v3/issues/64)
- **Facilitador:** Marcus V. Silveira (Principal Software Architect)
- **Revisores Técnicos:** Renato Becker, Daniela Nogueira, Leo Prado, Henrique Fontes, Consultor Independente
- **Input Canônico:** [EF_CLI_GhProjects_v1.0.0.md](../functional-specs/EF_CLI_GhProjects_v1.0.0.md) (`v1.2.2`)
- **Status:** Aprovado (Quality Gate Etapa 2.1 — Pós-Auditoria `/boost`)

## Histórico de Versões

| Versão | Data | Descrição |
| :--- | :--- | :--- |
| `1.0.0` | 2026-12-24 | Versão inicial com C4 Model e transporte via `gh api`. |
| `1.1.0` | 2026-12-24 | Adoção de HTTP/HTTPS direto com `GITHUB_TOKEN` (PAT) como transporte principal e `gh auth token` como fallback. |
| `1.2.0` | 2026-12-24 | Saneamento `/boost`: remoção de menções residuais a `gh api` na Seção 3.2, headers/timeouts/rate limit, `repositoryOwner`, `sub_issue_id`, pré-validação Kanban, AppSec/TLS/Fine-grained PAT e Deliberação de ADR. |
| `1.3.0` | 2026-12-30 | Incorporação arquitetural de `project reorder` (`RN-007`, `CA-017`..`CA-021`): mutação `updateProjectV2ItemPosition`, pré-validação de mesma coluna `Status`, resolução de `--issue` sem `addProjectV2ItemById` e validação XOR em runtime. |

---

## 1. Propósito e Orçamento Zero-Waste

Definir a arquitetura de alto nível (*High-Level Design*) da CLI Python *stateless* para automação do GitHub Projects, 100% agnóstica de repositório e utilizável por qualquer projeto no **Google Antigravity**.

- **Escopo no Repositório:** Isolada em `scripts/gh_projects/`, em conformidade com [ARQUITETURA_GERAL.md](../ARQUITETURA_GERAL.md) (100% biblioteca padrão Python em runtime).

| Recurso / Métrica | Orçamento Zero-Waste | Estratégia |
| :--- | :--- | :--- |
| **RAM / Memória** | `< 20 MB` | Execução efêmera *stateless* sem daemon |
| **Payload de Rede** | `< 60 KB` | Projeção mínima de campos + limite de entrada `<= 60 KB` |
| **Custo de Nuvem** | `$0` | APIs nativas do GitHub sem infraestrutura intermediária |
| **Persistência Local** | `0 B` | Zero banco local ou cache em disco |

---

## 2. Diagrama de Arquitetura (C4 Model — Containers)

```mermaid
flowchart LR
    Agent["Agente Antigravity / Engenheiro"] -->|"CLI Args + UTF-8 stdin/file"| CLI["CLI Python (scripts/gh_projects/)"]
    CLI -->|"JSON stdout + Exit Codes (0..3)"| Agent
    CLI -->|"HTTP/HTTPS direto (urllib.*) + GITHUB_TOKEN (PAT)"| GHREST["GitHub REST API (api.github.com)"]
    CLI -->|"HTTP/HTTPS direto + GraphQL + GITHUB_TOKEN (PAT)"| GHGQL["GitHub GraphQL API (api.github.com/graphql)"]
    CLI -.->|"Fallback opcional: gh auth token (shell=False)"| GHCLI["GitHub CLI (gh)"]
```

---

## 3. Decisões Arquiteturais e Contratos de Integração

### 3.1. Transporte Principal (HTTP Direto + PAT) & Encoding (Windows/PowerShell)
- **Transporte Principal:** Requisições **HTTP/HTTPS diretas** (`https://api.github.com` REST e `https://api.github.com/graphql`) autenticadas via `GITHUB_TOKEN` (PAT clássico com escopos `repo`/`project` ou Fine-grained PAT com `Issues: Read and write` e `Projects: Read and write`), eliminando dependência obrigatória do binário `gh`.
- **Fallback Opcional:** Caso `GITHUB_TOKEN` não esteja definido, a CLI obtém o token via `gh auth token` (`subprocess.run(["gh", "auth", "token"], shell=False, timeout=5, capture_output=True, text=True)`), mapeando `FileNotFoundError` ou falha de sessão para `exit code 2`.
- **Encoding & Limite:** Payloads JSON são serializados nativamente em UTF-8 pela CLI Python (lendo texto via argumento, arquivo ou `stdin`), validando tamanho máximo (`<= 60 KB`) e `UnicodeDecodeError` explicitamente (`RN-001`).

### 3.2. Segregação REST vs. GraphQL (Endpoints HTTP Diretos)
- **Headers Obrigatórios:** `Accept: application/vnd.github+json`, `X-GitHub-Api-Version: 2022-11-28`, `User-Agent: antigravity-gh-projects-cli/1.2`.
- **REST (`https://api.github.com/repos/{owner}/{repo}/...`):** Criação/atualização de Issues (`UC-01`), vínculo de Sub-issues (`POST .../issues/{parent}/sub_issues` enviando `sub_issue_id` numérico interno retornado pelo `POST /issues`), CRUD de Comentários (`UC-02`) e Pull Requests (`UC-04`).
- **GraphQL (`POST https://api.github.com/graphql`):** Obrigatório para mutações no GitHub Projects v2 (`addProjectV2DraftIssue`, `addProjectV2ItemById`, `updateProjectV2ItemFieldValue`, `updateProjectV2ItemPosition` — `UC-03`), com paginação por cursor (`pageInfo { hasNextPage endCursor }`) e projeção mínima de campos.
- **Resolução Polimórfica de Owner:** Uso de `repositoryOwner(login: $owner)` com *inline fragments* (`... on User` / `... on Organization`) em uma única query GraphQL.

### 3.3. Resiliência, Pré-Validação e Rate Limit (`UC-01`, `UC-03`)
- **Mitigação de Issue Órfã (`UC-01`):** Pré-validação obrigatória de `--parent` (`GET /repos/{owner}/{repo}/issues/{parent}`) antes de criar a issue filha. Se a criação tiver sucesso e o vínculo `sub_issues` falhar, retorna `exit code 3` informando o número da issue criada.
- **Pré-Validação de Coluna Kanban (`UC-03` / `RN-004`):** Consultar opções válidas do campo `Status` no Project antes de executar `updateProjectV2ItemFieldValue`; se a coluna não existir, abortar antes da mutação (`exit code 1`) listando as colunas válidas (`CA-006`).
- **Pré-Validação de Reordenação Vertical (`project reorder` / `RN-007`):** Na camada CLI (`cli.py`), validar em runtime (`CliError(1)` em JSON, sem `required=True` nem `add_mutually_exclusive_group`) que exatamente um entre `--issue` ou `--item-id` foi informado (rejeitando tanto a omissão quanto o envio simultâneo — `CA-019`) e a obrigatoriedade condicional de `--repo`/`GH_REPO` quando `--issue` for informado (`CA-020`). Na camada de integração (`projects.py`), resolver `item_id` sem chamar `addProjectV2ItemById` e pré-validar que o item alvo e `--after-id` (quando informado) existem no projeto, pertencem à mesma coluna `Status` e são distintos (`itemId != afterId`) antes de executar `updateProjectV2ItemPosition`; se `--after-id` for omitido, posicionar o card no topo da coluna (`CA-018`).
- **Timeouts & Rate Limit:** Timeout HTTP padrão (`15s`–`30s`); tratamento explícito de `403`/`429` (`Retry-After`, `X-RateLimit-Reset`) mapeado para `exit code 3`, sem *retry* automático em `POST` não-idempotente.

### 3.4. AppSec, Sanitização e Saída Estruturada (`RN-005`, `RN-006`)
- **TLS & Redirects:** Validação estrita de certificados TLS (`verify=True` obrigatório) e bloqueio de encaminhamento do header `Authorization` em redirecionamentos externos (`SafeRedirectHandler`).
- **Sanitização Global:** Mascaramento de `GITHUB_TOKEN`, token do fallback `gh`, padrões conhecidos (`ghp_`, `github_pat_`, `gho_`, `ghs_`) e headers `Authorization` em **todas as saídas** (`stdout`, `stderr`, logs e *tracebacks* via `sys.excepthook`).
- **Salvaguarda Destrutiva:** Exclusão de comentários (`UC-02` / `RN-003`), projetos e colunas (`UC-03` / `RN-003`) abortada **antes** da chamada `DELETE` (`exit code 1`) se faltar `--confirm`.
- **Saída Machine-Readable:** `stdout` emite JSON estruturado por padrão, com *exit codes*: `0` (sucesso), `1` (erro de validação/uso), `2` (erro de permissão/escopo — orientando `gh auth refresh -s project` ou revisão de permissões do `GITHUB_TOKEN` conforme `CA-007`), `3` (erro de API/rate limit).

---

## 4. Deliberação de ADR
- **Decisão:** Dispensada a abertura de nova ADR, pois a CLI é uma ferramenta isolada em `scripts/gh_projects/` e segue integralmente os guardrails de [ARQUITETURA_GERAL.md](../ARQUITETURA_GERAL.md).

---

## 5. Handoff Oficial para Etapa 2.2 (LLD / ET)
Liberado para elaboração da **Especificação Técnica Detalhada (LLD/ET)**, definindo módulos Python em `scripts/gh_projects/`, cliente HTTP direto com `GITHUB_TOKEN` (e fallback `gh auth token`), assinaturas de subcomandos, queries GraphQL exatas e suíte de testes unitários com mocks HTTP.
