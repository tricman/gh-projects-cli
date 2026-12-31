# Manual de Operações: `gh-projects-cli`

- **Versão:** v1.1.0
- **Classificação:** Guia Operacional & Uso
- **Responsáveis:** Marcus V. Silveira (Arquitetura) & Leo Prado (Tooling)
- **Status:** Ativo
- **Data:** Dezembro de 2026

---

## 1. Visão Geral
Guia oficial de operação do `gh-projects-cli` (`v0.3.0`) para desenvolvedores, Tech Leads, scripts de CI/CD e agentes de IA.

---

## 2. Instalação e Configuração
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```
- **Variáveis de Ambiente:**
  - `GITHUB_TOKEN`: PAT do GitHub (obrigatório caso `gh auth token` não esteja disponível).
  - `GH_OWNER`, `GH_REPO`, `GH_PROJECT`: opcionais para omitir `--owner`, `--repo` e `--project`.

---

## 3. Catálogo de Comandos e Fluxos Operacionais
| Comando | Finalidade | Exemplo de Uso |
| :--- | :--- | :--- |
| `issue create` | Cria issue (ou sub-issue com `--parent`) | `python -m scripts.gh_projects issue create --owner tricman --repo r --title "feat"` |
| `issue close` | Fecha uma issue existente | `python -m scripts.gh_projects issue close --owner tricman --repo r --issue 36` |
| `issue link` / `unlink` | Vincula/desvincula sub-issue existente | `python -m scripts.gh_projects issue link --owner tricman --repo r --parent 1 --issue 2` |
| `issue get` / `list` | Consulta issue única ou lista | `python -m scripts.gh_projects issue list --owner tricman --repo r` |
| `comment create/update/delete` | CRUD de comentários (`delete` exige `--confirm`) | `python -m scripts.gh_projects comment delete --owner tricman --repo r --issue 1 --comment-id 9 --confirm` |
| `project create/update/delete` | CRUD de Project v2 (`delete` exige `--confirm`) | `python -m scripts.gh_projects project create --owner tricman --title "Board"` |
| `project get` / `list` | Consulta projeto/colunas ou lista projetos | `python -m scripts.gh_projects project get --owner tricman --project 6` |
| `project column create/update/delete` | CRUD de colunas Status (`delete` exige `--confirm`) | `python -m scripts.gh_projects project column create --owner tricman --project 6 --name "QA"` |
| `project draft` / `link` / `move` | Cria draft, vincula issue e move coluna | `python -m scripts.gh_projects project move --owner tricman --repo r --project 6 --issue 36 --status "Done"` |
| `project reorder` | Reordena posição vertical de card na mesma coluna `Status` (`--after-id` opcional para topo) | `python -m scripts.gh_projects project reorder --owner tricman --project 6 --item-id PVTI_1 --after-id PVTI_2` |
| `pr create` / `get` / `list` | Cria e consulta Pull Requests | `python -m scripts.gh_projects pr create --owner tricman --repo r --title "PR" --head feat/x` |

---

## 4. Contratos de Saída e Exit Codes
- **`0`:** Sucesso (`{"ok": true, "command": "...", "data": ...}` em `stdout`).
- **`1`:** Erro de execução, validação ou ausência de `--confirm` (`{"ok": false, ...}` em `stdout`).
- **`2`:** Erro de autenticação (`AuthError` em `stdout`).
- **`3`:** Erro de API externa / recurso não encontrado (`CliError` em `stdout`).

---

## 5. Boas Práticas de Segurança
- Nunca expor tokens em logs, commits ou argumentos de linha de comando.
- Utilizar `--confirm` em operações destrutivas (`comment delete`, `project delete`, `project column delete`).
