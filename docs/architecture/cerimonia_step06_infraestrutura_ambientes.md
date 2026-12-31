# Rito Oficial: Cerimônia de Infraestrutura & Ambientes (Etapa 2.3)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 2.3 Infraestrutura, Dependências & Ambientes
- **Facilitadores:** DevOps / Platform Lead & Marcus V. Silveira (Principal Architect)
- **Apoio em Tooling:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Garantir que o ambiente de desenvolvimento local, as dependências Python (`pyproject.toml`, `venv`/`uv`), a gestão de segredos (`GITHUB_TOKEN`) e os pipelines de CI (GitHub Actions) estejam configurados de forma reproduzível e *Zero-Waste* antes da implementação na Etapa 3.

---

## 2. Entradas (Inputs Obrigatórios)
1. **SAD e ET da Feature Homologados.**
2. **Manifesto de Dependências:** `pyproject.toml` (e lockfile, quando aplicável).

---

## 3. Dinâmica e Checklist de Ambiente (Timebox: 30 minutos)

1. **Ambiente Python Isolado:** Verificar versão alvo do Python e criação/ativação de `.venv` (via `uv` ou `python -m venv`), proibindo instalações globais.
2. **Gestão de Dependências:** Validar que novas bibliotecas possuem justificativa técnica (*Zero-Waste*) e estão pinadas adequadamente em `pyproject.toml` (separando `dependencies` de `dev`/`test`).
3. **Autenticação & Segredos:** Confirmar que tokens (`GITHUB_TOKEN` ou `gh auth token`) são lidos exclusivamente de variáveis de ambiente ou keyring do sistema, nunca hardcoded.
4. **CI/CD (GitHub Actions):** Validar matriz de OS/Python (Linux, Windows, macOS) e execução automatizada de `ruff`, `mypy` e `pytest`.

---

## 4. Quality Gate (Definition of Ready - DoR para Etapa 3)

- [ ] Ambiente virtual `.venv` funcional e reproduzível.
- [ ] Dependências declaradas em `pyproject.toml` sem conflitos.
- [ ] Variáveis de ambiente e mocks de API configurados para testes offline.
- [ ] Pipeline de CI validado para rodar lint, typecheck e testes.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/plan` para alterações em `pyproject.toml` e workflows `.github/workflows/*.yml`.
- **MCP & CLI:** `github` MCP para verificar status de workflows e secrets necessários.
