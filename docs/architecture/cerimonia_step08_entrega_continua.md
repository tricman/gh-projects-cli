# Rito Oficial: Cerimônia de Entrega Contínua & Release (Etapa 4)

- **Versão:** v2.1.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 4 Empacotamento, Versionamento & Release
- **Facilitadores:** Release Manager / DevOps Lead
- **Apoio em Tooling:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Empacotar, versionar (**SemVer**) e publicar novas versões do `gh-projects-cli` de forma determinística, reproduzível e segura.

---

## 2. Entradas (Inputs Obrigatórios)
1. **Branch principal (`main`) verde no CI (`ruff`, `mypy`, `pytest`).**
2. **Changelog / Notas de Release atualizadas.**

---

## 3. Etapas do Rito de Release

1. **Versionamento SemVer (`MAJOR.MINOR.PATCH`):** Atualizar versão em `pyproject.toml` e validar `--version` no CLI.
2. **Build de Distribuição:** Gerar artefatos padrão Python (`wheel` e `sdist`):
   ```powershell
   python -m build
   ```
3. **Validação de Instalação Limpa:** Testar instalação do `.whl` em ambiente virtual isolado e executar smoke test (`gh-projects --help`, `gh-projects --version`).
4. **Publicação:** Criar tag Git (`vX.Y.Z`), publicar **GitHub Release** com os artefatos e, quando configurado, publicar no PyPI/repositório interno.
5. **Documentação Operacional (Runbook & Manual de Operações):** Criar ou atualizar o **Runbook** ([template_runbook.md](../../setup/templates/template_runbook.md)) e o **Manual de Operações** ([template_manual_operacoes.md](../../setup/templates/template_manual_operacoes.md)) em `docs/operations/`.

---

## 4. Definition of Done (DoD) da Release

- [ ] Versão SemVer atualizada em `pyproject.toml`.
- [ ] Artefatos `wheel` e `sdist` gerados e validados em `.venv` limpo.
- [ ] Tag `vX.Y.Z` e GitHub Release publicados.
- [ ] **Runbook** e **Manual de Operações** criados/atualizados em `docs/operations/` com a versão da release.
- [ ] Registro de release consolidado no diário do projeto.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **MCP & CLI:** `github` MCP para criação de releases e conferência de tags.
