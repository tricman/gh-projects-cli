# Diretriz de Governança Git: Fluxo de Trabalho & Release (Git Workflow)

- **Versão:** v1.0.0
- **Responsável:** Marcus V. Silveira (Principal Software Architect)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Filosofia e Princípios

Para garantir agilidade no desenvolvimento do `gh-projects-cli` sem comprometer a estabilidade dos contratos CLI e da suíte de testes, adotamos o modelo **GitFlow Adaptado para CLI Python**.

### Nossos 5 Mandamentos de Git:
1. **`main` é Sagrada:** Representa código 100% testado, seguro e pronto para release (`wheel`/`sdist`). Push direto é terminantemente proibido.
2. **Branches de Curta Duração (*Short-Lived*):** Nenhuma branch de funcionalidade (`feat/*`) deve viver mais de 3 dias sem integração com `develop`.
3. **Histórico Linear e Limpo:** Commits intermediários ruidosos ("wip", "arrumando linter") são condensados via **Squash and Merge**.
4. **Sem CI Verde, Sem Merge:** Nenhum código entra em `develop` ou `main` sem que `ruff`, `mypy` e `pytest` passem com 100% de sucesso.
5. **Diário de Bordo Modular & Índice Mestre:** Antes de realizar qualquer commit, registrar a sessão ativa em `docs/diario/diario-AAAA-MM-DD-[slug].md` e indexá-la no índice mestre do diário (quando configurado no projeto).

---

## 2. Estrutura e Nomenclatura de Branches

```mermaid
gitGraph
   commit id: "v0.1.0-alpha" tag: "v0.1.0"
   branch develop
   checkout develop
   commit id: "setup: core"
   branch feat/projects-move-item
   checkout feat/projects-move-item
   commit id: "feat(projects): move item mutation"
   commit id: "test(projects): mock graphql move"
   checkout develop
   merge feat/projects-move-item id: "PR #12: feat(projects)"
   branch release/v0.2.0
   checkout release/v0.2.0
   commit id: "chore: bump version to 0.2.0"
   checkout main
   merge release/v0.2.0 id: "Release v0.2.0" tag: "v0.2.0"
   checkout develop
   merge release/v0.2.0 id: "sync back release"
```

| Tipo de Branch | Padrão de Nome | Origem | Destino do Merge | Descrição |
| :--- | :--- | :--- | :--- | :--- |
| **Produção** | `main` | N/A | N/A | Código estável e releases publicadas. |
| **Integração** | `develop` | `main` | `main` (via release) | Linha de desenvolvimento ativo. |
| **Funcionalidade** | `feat/<modulo>-<descricao>` | `develop` | `develop` (via PR) | Novos comandos, flags ou integrações. |
| **Correção de Bug** | `fix/<modulo>-<descricao>` | `develop` | `develop` (via PR) | Correções de bugs em desenvolvimento. |
| **Preparação de Release** | `release/v<X.Y.Z>` | `develop` | `main` e `develop` | Congelamento para build `wheel`/`sdist` e smoke tests. |
| **Correção Emergencial** | `hotfix/v<X.Y.Z>` | `main` | `main` e `develop` | Correção crítica de produção. |

---

## 3. Padrão de Commits (*Conventional Commits*)

Todo commit deve seguir a especificação de *Conventional Commits*:

$$\text{tipo(escopo opcional): descrição curta no imperativo}$$

### Tipos Permitidos:
- **`feat`:** Nova funcionalidade no CLI (ex.: `feat(projects): add create-draft subcommand`).
- **`fix`:** Correção de bug (ex.: `fix(http): sanitize token in redirect errors`).
- **`perf`:** Melhoria de performance ou redução de chamadas GraphQL.
- **`test`:** Adição ou correção de testes (`pytest`).
- **`sec`:** Melhorias de segurança e sanitização de credenciais.
- **`refactor`:** Refatoração sem alteração de comportamento externo.
- **`chore`:** Atualizações de `pyproject.toml`, dependências ou CI.
- **`docs`:** Alterações exclusivamente na documentação.

---

## 4. Regras de Proteção de Branch (*Branch Protection Rules*)

1. **Bloqueio de Push Direto:** Todo código entra em `main` e `develop` exclusivamente por **Pull Request (PR)**.
2. **Abertura de PR Sob Demanda:** Agentes só abrem PR mediante solicitação explícita do responsável.
3. **Aprovação e Merge:** Aprovação e merge em `develop` e `main` são exclusivos do mantenedor do repositório.
4. **Quality Gates do CI Obrigatórios:**
   - `ruff check .` e `ruff format --check .` sem warnings;
   - `mypy src` (ou `scripts/gh_projects`) sem erros de tipagem;
   - `pytest -v` 100% verde;
   - Nenhum token ou segredo exposto em código ou logs.
5. **Política de Merge:** **Squash and Merge**.

---

## 5. Estratégia de Versionamento Semântico (*SemVer*)

- **MAJOR (`X.0.0`):** Mudança incompatível em comandos, flags, exit codes ou contrato `--json`.
- **MINOR (`0.X.0`):** Novos comandos, subcomandos ou flags retrocompatíveis.
- **PATCH (`0.0.X`):** Correções de bugs e melhorias internas sem alteração de contrato.
