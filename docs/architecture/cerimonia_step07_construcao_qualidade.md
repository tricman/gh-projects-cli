# Rito Oficial: Cerimônia de Construção & Qualidade (Etapa 3)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 3 Construção, Testes & Quality Gates
- **Facilitadores:** SDET Lead & Core Python Lead
- **Apoio em Tooling:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Executar a implementação incremental da feature seguindo **SDET Mindset**, **Clean Architecture** e **Zero-Waste**, garantindo que todo código produzido passe pelos portões estáticos e dinâmicos antes da abertura de Pull Request.

---

## 2. Entradas (Inputs Obrigatórios)
1. **ET e Contratos Homologados (Etapa 2.2).**
2. **Ambiente e Dependências Validados (Etapa 2.3).**

---

## 3. Portões de Qualidade (Quality Gates Obrigatórios)

Todo incremento de código deve passar localmente e no CI por:

1. **Lint & Formatação (`ruff`):**
   ```powershell
   ruff check .
   ruff format --check .
   ```
2. **Tipagem Estática (`mypy`):**
   ```powershell
   mypy src
   ```
3. **Suíte de Testes (`pytest`):**
   - **Unitários (Domínio Puro):** Sem rede, sem disco, determinísticos.
   - **CLI / Integração:** Testando argumentos, flags, `--json`, `stdout`/`stderr` e exit codes com respostas GraphQL/REST mockadas.
   ```powershell
   pytest -v
   ```

---

## 4. Diretrizes de Implementação

- **Isolamento de Camadas:** `domain/` não importa `cli/` nem clientes HTTP.
- **Logs & Saída Limpa:** Dados vão para `stdout`; erros e diagnósticos vão para `stderr`.
- **Sem Segredos em Logs:** Mascarar tokens em qualquer output de debug (`--verbose`).

---

## 5. Definition of Done (DoD) da Construção

- [ ] Código implementado conforme ET e contratos tipados.
- [ ] `ruff check`, `ruff format --check`, `mypy` e `pytest` 100% verdes.
- [ ] Cobertura dos cenários BDD (`CT_*`) garantida por testes automatizados.
- [ ] Registro de progresso atualizado no diário do projeto.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/boost` para depuração complexa, `/compact` após ciclos longos de implementação.
- **Subagentes:** `research` para inspeção de código existente sem poluir o contexto.
