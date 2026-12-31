# Rito Oficial: Cerimônia de Aceite, Code Review & PR (Etapa 5)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 5 Aceite Técnico, Code Review & Merge
- **Facilitadores:** Marcus V. Silveira (Principal Architect) & Tech Lead
- **Apoio em Tooling:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Validar o Pull Request contra os critérios da Especificação Funcional (BDD), contratos de CLI (`--json`, exit codes), qualidade de código e governança antes do merge na branch de destino.

---

## 2. Checklist de Aceite do Pull Request

- [ ] **Escopo & Rastreabilidade:** PR vinculado à Issue/item correspondente no **GitHub Projects**.
- [ ] **Quality Gates Verdes:** `ruff`, `mypy` e `pytest` passando no CI sem skips ou relaxamento de asserções.
- [ ] **Contrato CLI:** Comandos, flags, `--help`, `--json` e exit codes fiéis ao DS/EF.
- [ ] **Segurança:** Nenhum token, credencial ou dado sensível exposto em código, testes ou logs.
- [ ] **Documentação:** `README.md` / docs atualizados caso haja novos comandos ou flags.
- [ ] **Diário de Bordo:** Sessão registrada em `docs/diario/` (quando configurado no `GIT_WORKFLOW.md`).

---

## 3. Fluxo de Merge

1. Aprovação formal no PR após resolução de todos os comentários.
2. Merge via estratégia definida em `docs/GIT_WORKFLOW.md` (ex.: Squash & Merge).
3. Atualização automática ou manual do status do card no **GitHub Projects** para *Done*.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **MCP & CLI:** `github` MCP para revisar diff de PRs, comentários e atualizar status no GitHub Projects.
