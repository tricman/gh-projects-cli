# Rito Oficial: Cerimônia de Discovery & Ideação (Etapa 1.1)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 1.1 Discovery & Ideação de Produto
- **Facilitadores:** Product / Domain Lead & Engineering Lead
- **Apoio em Tooling & IA:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Garantir que toda nova funcionalidade adicionada ao backlog do `gh-projects-cli` nasça de uma dor real do usuário de linha de comando (desenvolvedores, Tech Leads, PMs e agentes de IA que automatizam GitHub Projects), respeite os princípios de ergonomia CLI (comandos previsíveis, saída legível para humanos e parseável em JSON para scripts, zero efeitos colaterais ocultos) e passe pelo filtro de viabilidade arquitetural (*Zero-Waste*), acelerado pelo **Google Antigravity**.

---

## 2. Participantes e Papéis

```mermaid
graph TD
    subgraph Squad["Squad Técnica & Produto"]
        Product["Product / Domain Lead - Visão & Priorização"]
        Marcus["Marcus Silveira - Arquiteto / Viabilidade Zero-Waste"]
        CLI["CLI / DX Specialist - Ergonomia de Comandos & Flags"]
        Security["AppSec / Compliance - Tokens, Escopos & Privacidade"]
        Leo["Leo Prado - Antigravity Specialist / Pesquisa & Contexto"]
    end

    subgraph KeyUsers["Key Users / Consumidores do CLI"]
        Dev["Desenvolvedor - Fluxo diário no terminal"]
        Automation["Agente / CI-CD - Automação via JSON & Exit Codes"]
        TechLead["Tech Lead / PM - Triagem e relatórios de backlog"]
    end

    KeyUsers -->|Dores e Fluxos Reais| Product
    Product -->|Proposta de Valor| Squad
    Marcus & CLI & Security & Leo -->|Filtro de Viabilidade & DX| Backlog["Backlog do Projeto<br>(GitHub Projects via MCP / CLI)"]
```

---

## 3. Entradas (Inputs Obrigatórios)
1. **Backlog Canônico (GitHub Projects):** Ideias, épicos e solicitações consultadas via `github` MCP ou pelo próprio CLI.
2. **Personas e Casos de Uso:** Perfis de uso interativo (terminal humano) e não-interativo (scripts/CI/agentes).
3. **Referências da API do GitHub:** Limitações de GraphQL/REST, rate limits e escopos de token (`project`, `repo`, `read:org`).

---

## 4. Dinâmica da Cerimônia (Timebox: 45 minutos)

### Bloco 1: Apresentação da Dor / Oportunidade (15 min)
* Apresentação da hipótese de produto sob a perspectiva dos usuários de terminal e pipelines de automação.

### Bloco 2: O Crivo de Ergonomia CLI & Automação (15 min)
A proposta é testada contra os perfis de uso:
1. *O comando é intuitivo e segue a convenção `<recurso> <ação>` com flags previsíveis?*
2. *Funciona de forma não-interativa (`--json`, `--yes`, exit codes determinísticos) para scripts e agentes?*
3. *O usuário consegue completar a tarefa sem precisar consultar documentação externa graças ao `--help`?*
4. *A proposta evita complexidade acidental e dependências pesadas?*

### Bloco 3: Avaliação de Viabilidade Técnica & Filtro Zero-Waste (15 min)
* **Marcus Silveira:** Avalia o impacto na arquitetura (chamadas de API/GraphQL, latência, paginação, caching e manutenção). Ideias que exijam infraestrutura desnecessária no MVP são reduzidas ou cortadas.
* **CLI / DX Specialist:** Valida consistência com a árvore de comandos existente e contratos de saída (`stdout`/`stderr`).
* **AppSec / Compliance:** Avalia riscos de exposição de tokens (`GITHUB_TOKEN`), escopos mínimos e sanitização de logs.
* **Leo Prado:** Estrutura o refinamento técnico inicial, dependências no projeto Python e histórico no Antigravity.

---

## 5. Execução Acelerada via Antigravity IDE (Tooling & Subagentes)

### 5.1. Elicitação Interativa com Slash Commands
- **Comando `/grill-me`:** Alinha requisitos e trade-offs através de perguntas e respostas cirúrgicas sobre premissas de CLI, flags e critérios de descarte.
- **Comando `/plan`:** Gera a estrutura inicial do Épico ou Feature antes de registrar formalmente no backlog.

### 5.2. Benchmarking com Subagente `research`
- Quando necessário conferir especificações da GitHub GraphQL API, convenções de CLIs modernos (ex.: `gh`, `uv`, `ruff`) ou bibliotecas Python, acione o subagente `research` em sandbox read-only.

### 5.3. Higienização de Contexto e At-Mentions Cirúrgicos
- **At-Mentions Recomendadas no Discovery:**
  - `@docs/ARQUITETURA_GERAL.md` (quando existir)
  - `@pyproject.toml`
  - Backlog no **GitHub Projects** via MCP `github`
- Previne que código de implementação ou detalhes de infraestrutura poluam esta etapa inicial de produto.

---

## 6. Saídas (Outputs Oficiais)

1. **User Stories no Backlog (GitHub Projects):** Inclusão formal via MCP `github` como Sub-issues vinculadas ao respectivo Épico no formato BDD:
   $$\text{Como [Perfil de Usuário / Agente], Quero [Comando / Ação no CLI], Para [Benefício Real]}$$
2. **Classificação de Prioridade:**
   - **P0:** Essencial para o MVP / Core Loop.
   - **P1:** Importante para a experiência completa.
   - **P2:** Desejável / Pós-MVP.
3. **Registro de Descarte:** Ideias que não passaram no filtro são documentadas na issue com justificativa técnica/produto para evitar retrabalho futuro.
4. **Briefing Funcional Refinado (DoR para Design):** Consolidação das regras de negócio, casos de borda e *fora de escopo* em **Artifact** (`RequestFeedback: true`) e registro na Issue antes de avançar para a Etapa 1.2.
5. **Gatilho de Transição:** Handoff formal para a **Etapa 1.2 (Cerimônia de Design de CLI & UX)**.

---

## 7. Quality Gate (Definition of Ready - DoR para Etapa 1.2)

- [ ] Issue do Épico e Sub-issues de User Story cadastradas no **GitHub Projects** com identificador formal (`US-XXX`) e critérios BDD claros.
- [ ] Mapeamento explícito do perfil primário beneficiado (humano interativo vs. automação/CI).
- [ ] Briefing Funcional Refinado aprovado (regras de negócio, casos de borda e fora de escopo).
- [ ] Validação preliminar Zero-Waste de chamadas de API e dependências aprovada por Marcus Silveira.
- [ ] Registro da sessão em `docs/diario/` e apontamento no índice do diário (quando configurado).

---

## 8. Definition of Done (DoD) da Cerimônia

1. Todas as hipóteses discutidas possuem decisão registrada (aprovada para backlog ou descartada com justificativa).
2. Os itens aprovados estão criados/atualizados no **GitHub Projects** com prioridade (`P0`/`P1`/`P2`) e formato BDD.
3. Os riscos de segurança/rate limit e viabilidade Zero-Waste estão explicitados antes do handoff para a Etapa 1.2.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/grill-me`, `/boost`, `/compact`.
- **Subagentes:** `research` (varredura read-only de documentação e APIs do GitHub).
- **MCP & CLI:** `github` MCP (consulta e criação de Épicos/User Stories no GitHub Projects).
- **Artefatos & UI:** `update_steps` para rastreio das etapas da cerimônia.
