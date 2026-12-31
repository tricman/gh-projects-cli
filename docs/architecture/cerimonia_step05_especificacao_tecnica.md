# Rito Oficial: Cerimônia de Especificação Técnica & Contratos Formais (Etapa 2.2)

- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Versão:** v2.0.0
- **Etapa do Ciclo:** 2.2 Especificação Técnica & Contratos Formais (Low-Level Design - LLD & Schema-First)
- **Facilitadores:** Core Python Lead & API Contracts Lead
- **Apoio em Tooling & Contratos:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Traduzir o SAD da Funcionalidade (HLD) e a Especificação Funcional (EF) em **especificações técnicas detalhadas (LLD)**, contratos formais tipados (*Schema-First* para payloads GraphQL/REST e saída `--json` do CLI), modelagem determinística de regras de negócio e plano de testes automatizados (`pytest`), operando como o portão final do **Definition of Ready (DoR)** antes da codificação.

---

## 2. Participantes e Papéis

```mermaid
graph TD
    subgraph CoLiderança["Co-Liderança Técnica & Tooling"]
        Core["Core Python Lead - Tipagem, Domínio & Casos de Uso"]
        Leo["Leo Prado - Antigravity Specialist / Validação de Contratos & MCP"]
    end

    subgraph Especialistas["Especialistas de Contratos, Segurança e Qualidade"]
        Client["API Client Lead - Queries GraphQL, Paginação & Erros"]
        Security["AppSec - Sanitização, Tokens & Permissões"]
        SDET["SDET Lead - Plano de Testes pytest & Mocks"]
        Marcus["Marcus Silveira - Homologação Final Zero-Waste"]
    end

    SADFeature["SAD da Feature / docs/architecture/features/"] --> CoLiderança
    CoLiderança <--> Especialistas
    CoLiderança --> ET["docs/technical-specs/ET_Feature_v1.x.md"]
    CoLiderança --> Contracts["Contratos Tipados / Schemas JSON"]
```

---

## 3. Entradas (Inputs Obrigatórios)
1. **SAD da Funcionalidade Homologado (HLD):** `docs/architecture/features/SAD_[Feature]_v1.x.md`.
2. **Especificação Funcional Homologada (EF):** `docs/functional-specs/EF_[Modulo]_[Feature]_v1.x.md`.

---

## 4. Dinâmica e Etapas Práticas (Timebox: 60 minutos)

### Etapa 1: Diagrama de Sequência Técnico White-Box
* Mapeamento detalhado do fluxo de execução:
  - Parsing de argumentos/flags na camada CLI;
  - Chamada ao caso de uso com injeção de dependências (client HTTP/GraphQL, config);
  - Execução de queries/mutations GraphQL com tratamento de paginação;
  - Serialização determinística de saída (`--json` ou tabela) e retorno do exit code.

### Etapa 2: Contratos Formais & Tipagem Estrita (Schema-First)
* **Modelos de Domínio & DTOs:** Definição de tipos Python com `type hints` completos (`dataclasses` ou `pydantic`), validados por `mypy`.
* **Contrato de Saída `--json`:** Estrutura estável de resposta JSON (campos obrigatórios, tipos, ordenação determinística) para consumo por scripts e agentes.
* **Queries/Mutations GraphQL:** Definição exata dos campos solicitados à API do GitHub e tratamento de erros parciais (`errors[]` no GraphQL).

### Etapa 3: Checklist de Segurança & Suíte de Testes
* **AppSec:** Auditoria contra vazamento de `GITHUB_TOKEN` em tracebacks/logs e validação de inputs passados ao shell ou API.
* **SDET:** Mapeamento dos testes unitários (domínio puro), testes de contrato/CLI (`CliRunner` / `pytest` com respostas GraphQL mockadas) e cobertura de casos de borda.

---

## 5. Playbook de Execução no Antigravity IDE (Tooling & Contratos)

### 5.1. Validação de Contratos e Casos de Borda com `/boost`
- Acione `/boost` para revisar contratos JSON, tratamento de erros de rede/rate limit e determinismo de saída.

### 5.2. Validação Schema-First com Subagente `research`
- Inspeção de schemas existentes e compatibilidade retroativa com comandos já publicados.

### 5.3. Higienização de Contexto (@ Mentions)
- Referencie estritamente:
  - `@docs/architecture/features/SAD_[Feature]_v1.x.md`
  - `@docs/functional-specs/EF_[Modulo]_[Feature]_v1.x.md`

---

## 6. Saídas (Outputs Oficiais)

1. **Especificação Técnica Oficial (ET):** `docs/technical-specs/ET_[Feature]_v1.x.md`.
2. **Contratos Formais Versionados:** Schemas de saída JSON e queries GraphQL documentadas.
3. **Homologação Final do DoR:** Liberação para a **Etapa 2.3 (Infraestrutura & Ambientes)** e **Etapa 3 (Construção e Qualidade)**.

---

## 7. Quality Gate (Definition of Ready - DoR para Etapa 3)

- [ ] ET aprovada contendo diagramas de sequência e fluxos de erro/exit codes.
- [ ] Modelos tipados e contrato de saída `--json` especificados.
- [ ] Queries/mutations GraphQL definidas com projeção mínima de campos.
- [ ] Suíte de testes (`pytest` unitários + CLI + mocks) especificada.
- [ ] Issue/item atualizado no GitHub Projects e registro da sessão em `docs/diario/`.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/boost`, `/plan`.
- **MCP & Plugins:** `github` MCP para rastreabilidade de requisitos e atualização do GitHub Projects.
- **Artefatos & UI:** `Artifacts` para revisão de contratos JSON, queries GraphQL e diagramas de sequência.
