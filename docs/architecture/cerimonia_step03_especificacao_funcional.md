# Rito Oficial: Cerimônia de Especificação Funcional (Etapa 1.3)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 1.3 Especificação Funcional & Modelagem Formal
- **Facilitador:** Requirements / Spec Lead
- **Apoio em Tooling & Rastreabilidade:** Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Transformar os insumos da Cerimônia de Discovery (User Story) e da Cerimônia de Design de CLI (DS) em uma **Especificação Funcional Oficial (EF)** blindada, utilizando modelagem formal (UML 2.5 / Mermaid), catálogo numerado de regras de negócio (`RN-XXX`), critérios BDD em Gherkin e requisitos de segurança/privacidade, servindo de portão obrigatório de entrada para o *Definition of Ready (DoR)*, potencializado pelo **Google Antigravity**.

---

## 2. Participantes e Papéis

```mermaid
graph TD
    subgraph Liderança["Liderança do Rito & Tooling"]
        Spec["Requirements Lead - Modelagem & BDD"]
        Leo["Leo Prado - Antigravity Specialist / Matriz de Rastreabilidade"]
    end

    subgraph Fontes["Fontes de Domínio & Governança"]
        Product["Product Lead - Regras de Negócio & GitHub Projects"]
        Security["AppSec - Escopos de Token, Dados Sensíveis & Logs"]
        Marcus["Marcus Silveira - Arquitetura & Viabilidade Zero-Waste"]
        SDET["SDET Lead - Rastreabilidade de Testes"]
    end

    DesignSpec["DS de CLI (Comandos, Flags, Exit Codes)"] --> Liderança
    UserStory["User Story (GitHub Projects)"] --> Liderança
    Liderança <--> Fontes
    Liderança --> EF["docs/functional-specs/EF_Modulo_Feature_v1.x.md"]
```

---

## 3. Entradas (Inputs Obrigatórios)
1. **User Story Homologada no Discovery:** Registrada no **GitHub Projects** via MCP `github`.
2. **Especificação de Design de CLI (DS) Homologada:** Comandos, subcomandos, flags, saída humana/JSON e exit codes.
3. **Documento de Arquitetura Geral (quando existir):** `docs/ARQUITETURA_GERAL.md`.

---

## 4. Dinâmica e Etapas do Rito (Timebox: 60 minutos)

### Etapa 1: Definição Estrita de Escopo (Incluído vs. NÃO Incluído)
* Delimitação exata da entrega, barrando qualquer *feature creep* que aumente a complexidade acidental no MVP.

### Etapa 2: Modelagem Conceitual & Casos de Uso
* Mapeamento dos Casos de Uso (`UC-001`), Atores (usuário humano, script/CI, agente IA), Pré-condições, Pós-condições, Fluxo Principal, Fluxos Alternativos (ex.: `--json`, `--dry-run`) e Fluxos de Exceção (ex.: token expirado, rate limit, item não encontrado).

### Etapa 3: Formalização do Catálogo de Regras de Negócio (`RN-XXX`)
* Toda regra é declarada com identificador atômico e imutável para rastreabilidade no código e testes.

### Etapa 4: Redação de Critérios de Aceitação em BDD / Gherkin
* Estruturação dos cenários no padrão *Given-When-Then*, garantindo que todo critério de aceitação possua um teste automatizado correspondente (`pytest`) na Matriz de Rastreabilidade.

### Etapa 5: Validação de Segurança & Privacidade
* Avaliação de impacto de tokens (`GITHUB_TOKEN`), sanitização de logs/erros e ausência de vazamento de credenciais em `stdout`/`stderr`.

---

## 5. Execução Acelerada via Antigravity IDE (Tooling & Modelagem)

### 5.1. Renderização e Validação de Diagramas UML/Mermaid
- O Antigravity renderiza dinamicamente diagramas Mermaid embutidos (Casos de Uso, Sequência e State Machines), permitindo validação visual imediata de fluxos de comando e tratamento de erros.

### 5.2. Amarrações de Rastreabilidade Automatizadas
- Mapeamento estrito entre subcomandos/flags definidos no Design de CLI, cenários BDD da EF e futuros testes automatizados em `pytest`.

### 5.3. Elicitação de Casos de Borda via Slash Commands
- **Comando `/boost` ou `/grill-me`:** Submete a modelagem inicial a uma auditoria de casos de borda (ex.: paginação parcial no GraphQL, permissões insuficientes, timeout de rede, encoding de terminal Windows/Linux).
- **Higienização de Contexto:** Referencie estritamente:
  - `@docs/architecture/cerimonia_step02_design.md`
  - `@design/[feature]/DS_[Feature]_v1.x.md`
  - Backlog no **GitHub Projects** via MCP `github`

---

## 6. Saídas (Outputs Oficiais)

1. **Documento Oficial de Especificação Funcional:**
   - Salvo em `docs/functional-specs/EF_[Modulo]_[Funcionalidade]_v1.x.md`.
2. **Matriz de Rastreabilidade Inicial:**
   - Mapeamento `RF -> RN -> UC -> CA (BDD)`.
3. **Handoff Oficial para a Etapa 2.1:**
   - Passagem para Marcus Silveira iniciar o **SAD da Funcionalidade (High-Level Design - HLD)**.

---

## 7. Quality Gate (Definition of Ready - DoR para Etapa 2.1)

- [ ] Escopo estritamente delimitado com seções "O que está incluído" e "O que NÃO está incluído".
- [ ] Diagrama de Casos de Uso / Fluxo em Mermaid validado sem ambiguidades.
- [ ] Regras de Negócio (`RN-XXX`) atômicas, numeradas e não-conflitantes.
- [ ] Todos os Critérios de Aceitação redigidos em formato BDD (*Given-When-Then*).
- [ ] Requisitos de segurança (não exposição de tokens/segredos) validados.
- [ ] Registro da sessão e atualização da matriz de rastreabilidade no diário do projeto.

---

## 8. Definition of Done (DoD) da Cerimônia

1. O documento `EF_[Modulo]_[Funcionalidade]_v1.x.md` está publicado com escopo, casos de uso, `RN-XXX` e cenários BDD completos.
2. Todos os cenários BDD estão vinculados aos comandos, flags e exit codes definidos na Etapa 1.2.
3. O registro da sessão e a matriz de rastreabilidade foram atualizados.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/grill-me` (resolução de ambiguidades em `RN-XXX` e critérios BDD), `/compact` (antes da consolidação final).
- **MCP & Plugins:** `github` MCP (refinamento de User Stories, critérios de aceite e vínculos de sub-issues).
- **Artefatos & UI:** `Artifacts` para revisão de especificação funcional e `update_steps` para controle de progresso.
