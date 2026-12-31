# gh-projects-cli

CLI Python **stdlib-only** (zero dependências externas de runtime) para automação determinística de **GitHub Issues**, **Sub-issues**, **Pull Requests** e **GitHub Projects v2**, com foco em pipelines de CI/CD e orquestração por agentes de IA.

- **Versão atual:** `0.3.0`
- **Requisitos:** Python `>= 3.11`

---

## Principais Recursos

- **GitHub Projects v2:**
  - Criação, atualização, listagem, consulta e exclusão de projetos (`project create`, `update`, `list`, `get`, `delete`).
  - Gestão de colunas `Status` (`project column create`, `update`, `delete`).
  - Criação de rascunhos (`project draft`), vinculação e movimentação de issues entre colunas (`project link`, `move`).
  - **Reordenação vertical de cards** dentro da mesma coluna `Status` (`project reorder` com `--after-id` opcional para posicionar no topo ou após outro card).
- **Issues & Sub-issues:**
  - Criação, atualização, fechamento, consulta e listagem (`issue create`, `update`, `close`, `get`, `list`).
  - Vínculo e desvínculo hierárquico entre issue pai e sub-issue (`issue link`, `unlink`).
- **Pull Requests & Comentários:**
  - Criação, consulta e listagem de PRs (`pr create`, `get`, `list`).
  - CRUD completo de comentários (`comment create`, `update`, `delete`, `list`).
- **Contrato Estruturado & Segurança:**
  - Saída determinística em JSON (`--json`) em `stdout` e diagnósticos em `stderr`.
  - Autenticação via `GITHUB_TOKEN` (ou `GH_TOKEN`) / `gh auth token`, com sanitização de tokens em logs.

---

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Variáveis de Ambiente
- `GITHUB_TOKEN` (ou `GH_TOKEN`): Personal Access Token com escopos `repo` e `project` (opcional se `gh auth token` estiver ativo).
- `GH_OWNER`, `GH_REPO`, `GH_PROJECT`: opcionais para omitir `--owner`, `--repo` e `--project` nos comandos.

---

## Exemplos de Uso

```powershell
# Listar projetos
gh-projects project list --owner tricman

# Mover issue entre colunas
gh-projects project move --owner tricman --repo meu-repo --project 6 --issue 36 --status "Done"

# Reordenar card para o topo da coluna atual
gh-projects project reorder --owner tricman --project 6 --item-id PVTI_1

# Reordenar card após outro card na mesma coluna Status
gh-projects project reorder --owner tricman --project 6 --item-id PVTI_1 --after-id PVTI_2

# Vincular sub-issue
gh-projects issue link --owner tricman --repo meu-repo --parent 10 --issue 11
```

*(Também executável via `python -m scripts.gh_projects ...`.)*

---

## Testes

```powershell
.\.venv\Scripts\python.exe -m pytest -v tests/gh_projects/
```

---

## Documentação Adicional

- [Especificação Funcional](docs/functional-specs/EF_CLI_GhProjects_v1.0.0.md)
- [Desenho de Solução (SAD)](docs/architecture/SAD_EP06_CliGithubProjects_v1.0.md)
- [Especificação Técnica](docs/technical-specs/ET_CLI_GhProjects_v1.0.0.md)
- [Manual de Operações](docs/operations/MANUAL_OPERACOES_GhProjectsCLI.md)
- [Runbook Operacional](docs/operations/RUNBOOK_GhProjectsCLI.md)
