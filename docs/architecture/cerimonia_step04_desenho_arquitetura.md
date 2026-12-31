# Rito Oficial: Cerimônia de Desenho de Solução & SAD da Feature (Etapa 2.1)

- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Versão:** v2.0.0
- **Etapa do Ciclo:** 2.1 Desenho de Solução & SAD da Funcionalidade (High-Level Design - HLD)
- **Facilitador:** Marcus V. Silveira (Principal Software Architect)
- **Apoio em Tooling & Orquestração:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Avaliar estruturalmente a Especificação Funcional (EF) homologada, definindo a arquitetura macro da solução (*High-Level Design*), os pacotes/módulos Python impactados, a topologia de integração com a API do GitHub (GraphQL/REST) e resiliência (rate limits, retries, timeouts), garantindo o cumprimento do orçamento de recursos (*Zero-Waste*: startup rápido, zero dependências supérfluas, baixo acoplamento), acelerado pelo **Google Antigravity**.

---

## 2. Participantes e Papéis

```mermaid
graph TD
    subgraph Liderança["Liderança Arquitetural & Tooling"]
        Marcus["Marcus Silveira - Facilitador / Principal Architect"]
        Leo["Leo Prado - Antigravity Specialist / Orquestração & Guardrails"]
    end

    subgraph Especialistas["Especialistas Técnicos"]
        Core["Core / Domain Lead - Regras de Negócio Python Puras"]
        Client["API Client Lead - GraphQL/REST, Paginação & Rate Limit"]
        CLI["CLI / Presentation Lead - Parser, Formatação & Exit Codes"]
        Security["AppSec - Autenticação, Tokens & Sanitização"]
    end

    EF["docs/functional-specs/EF_*.md"] --> Liderança
    SADGlobal["docs/ARQUITETURA_GERAL.md"] --> Liderança
    Liderança <--> Especialistas
    Liderança --> SADFeature["docs/architecture/features/SAD_Feature_v1.x.md"]
    Liderança --> ADR["docs/architecture/adrs/ADR-XXX.md - Opcional"]
```

---

## 3. Entradas (Inputs Obrigatórios)
1. **Especificação Funcional Homologada:** `docs/functional-specs/EF_[Modulo]_[Funcionalidade]_v1.x.md`.
2. **Documento de Arquitetura Geral:** `docs/ARQUITETURA_GERAL.md` (quando presente no workspace).
3. **Configuração do Pacote:** `pyproject.toml`.

---

## 4. Dinâmica e Etapas Práticas (Timebox: 45 minutos)

### Etapa 1: Auditoria de Orçamento de Recursos (Filtro Zero-Waste)
* **Cold Start & Dependências:** O novo comando mantém o tempo de inicialização do CLI baixo, evitando imports pesados no caminho crítico (`--help`) e evitando dependências externas desnecessárias?
* **Rede & Rate Limit:** As consultas GraphQL/REST usam paginação controlada, projeção mínima de campos e respeitam os limites de rate limit da API do GitHub?
* **Memória & I/O:** Grandes listagens de itens são processadas de forma enxuta sem carregar payloads gigantes desnecessários em memória?

### Etapa 2: Mapeamento de Camadas e Módulos Python (C4 Model)
* Identificação explícita das camadas tocadas e fluxo de dependências unidirecional:
  - **Camada CLI (`cli/` / `commands/`):** Parsing de argumentos, validação de entrada, formatação de saída (tabela/JSON) e mapeamento de exceções para exit codes.
  - **Camada de Aplicação / Casos de Uso (`use_cases/` / `services/`):** Orquestração de fluxos sem acoplamento com `sys.stdout` ou bibliotecas de terminal.
  - **Camada de Domínio (`domain/`):** Entidades tipadas (`dataclasses` / `pydantic`), regras de validação e modelos puros sem I/O.
  - **Camada de Infraestrutura (`infra/` / `github/`):** Client HTTP/GraphQL, resolução de token/autenticação e adaptadores de sistema de arquivos.

### Etapa 3: Padrões de Resiliência & Segurança
* **Tratamento de Falhas de Rede:** Timeouts explícitos, backoff exponencial para erros transitórios (`5xx` / `429`) e mensagens acionáveis em `stderr`.
* **Idempotência:** Operações de mutação (criação/atualização de itens no Project) previnem duplicação acidental em retentativas.
* **Hardening de Segurança:** Tokens nunca são logados em `stdout`/`stderr` ou persistidos em texto claro fora dos mecanismos seguros do ambiente.

### Etapa 4: Deliberação sobre ADRs (Architectural Decision Records)
* Se a solução adotar um padrão estrutural inédito (ex.: troca de biblioteca CLI, novo formato de cache local), abre-se uma ADR numerada em `docs/architecture/adrs/`.

---

## 5. Playbook de Execução no Antigravity IDE (AI-Assisted Flow)

### 5.1. Passo 1: Injeção Cirúrgica de Contexto (@ Mentions)
```text
@docs/functional-specs/EF_[Modulo]_[Feature]_v1.x.md @docs/ARQUITETURA_GERAL.md @pyproject.toml
```

### 5.2. Passo 2: Execução com Slash Command `/plan` e `/boost`
- Acionar `/plan` para estruturação de alto nível do HLD assumindo a persona de **Marcus V. Silveira**.
- Caso haja trade-offs de concorrência, paginação GraphQL ou empacotamento, acionar `/boost` antes da decisão.

### 5.3. Passo 3: Verificação Automatizada de Desacoplamento
```powershell
# Inspeciona estrutura de pacotes Python no workspace
Get-ChildItem -Path "src" -Filter "*.py" -Recurse | Select-Object FullName
```
*Critério de Corte:* A camada de domínio (`domain/`) não deve importar módulos de CLI (`typer`/`click`/`argparse`) nem clientes HTTP (`httpx`/`requests`).

### 5.4. Passo 4: Modelagem Visual C4 Model em Mermaid
O SAD deve conter o diagrama de containers/componentes em sintaxe Mermaid nativa.

### 5.5. Passo 5: Scaffolding de ADR sob Demanda
Caso haja divergência estrutural, registrar em `docs/architecture/adrs/ADR-[XXX]_[Titulo].md`.

---

## 6. Saídas (Outputs Oficiais)

1. **SAD da Funcionalidade (High-Level Design):** `docs/architecture/features/SAD_[Feature]_v1.x.md`.
2. **ADR Registrada (quando aplicável):** `docs/architecture/adrs/ADR-XXX_[Nome].md`.
3. **Handoff Oficial para a Etapa 2.2:** Elaboração da **Especificação Técnica Detalhada (LLD / ET) e Contratos Formais**.

---

## 7. Quality Gate (Definition of Ready - DoR para Etapa 2.2)

- [ ] SAD preenchido com C4 Model em Mermaid contemplando apenas os módulos estritamente necessários.
- [ ] Orçamento Zero-Waste aprovado (startup rápido, payload GraphQL enxuto, zero dependências supérfluas).
- [ ] Camada de domínio blindada contra dependências de CLI e I/O.
- [ ] Política de timeouts, retries e tratamento de rate limit estabelecida.
- [ ] ADR redigida caso haja decisão estrutural inédita.
- [ ] Issue/item atualizado no GitHub Projects e registro da sessão em `docs/diario/`.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/boost`, `/plan`.
- **Subagentes:** `research` (auditoria read-only de impacto entre módulos e contratos existentes).
- **MCP & CLI:** `github` MCP para sincronização de status no GitHub Projects.
- **Artefatos & UI:** `Artifacts` com diagramas Mermaid (C4 Model) e `RequestFeedback: true`.
