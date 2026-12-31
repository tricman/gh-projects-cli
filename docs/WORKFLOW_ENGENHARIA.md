# Governança de Workflow e Engenharia — Lean Engineering Flow (Brasuka Manager)

**Status:** Aprovado  
**Classificação:** Governança e Arquitetura de Processos  
**Contexto:** Brasuka Manager (Android Nativo, Kotlin, MVI, Clean Architecture, Monorepo Gradle, Room, Event Sourcing)  
**Diretriz Central:** Automação, *Docs-as-Code*, *Schema-First*, *Zero-Waste*, Paridade de Ambientes e SDET Mindset  

---

## 1. Visão Geral do Ciclo de Vida

O modelo adota uma abordagem **Lean & Asynchronous-First**, eliminando handoffs manuais, comitês burocráticos e documentações duplicadas. Toda a governança é exercida diretamente no repositório através do Git, Markdown, Schemas de Contrato e GitHub Actions.

```mermaid
flowchart TD
    subgraph E1["Etapa 1: Discovery, Design & Especificação Funcional"]
        I1["Insumos: Dores dos Key Users & Regras do Futebol BR"] --> P1_1["1.1 Discovery & Ideação (Murilo, Bruno & Key Users)"]
        P1_1 --> O1_1["Saída: GitHub Projects #5 (Issues & Sub-issues)"]
        O1_1 --> P1_2["1.2 Executable Compose Design, UX/UI, Haptics & Tokens (Thiago & Marina)"]
        P1_2 --> O1_2["Saídas: DS_*.md + Executable Compose + design/tokens/tokens.json"]
        O1_2 --> P1_3["1.3 Especificação Funcional, UML 2.5 & BDD (Henrique)"]
        P1_3 --> O1_3["Saída: docs/functional-specs/EF_*.md"]
    end

    subgraph E2["Etapa 2: Arquitetura, Desenho de Solução, Contratos & Ambientes"]
        O1_2 & O1_3 --> P2_1["2.1 SAD da Funcionalidade / HLD (Marcus Silveira)"]
        P2_1 --> O2_1["Saída: docs/architecture/features/SAD_*.md"]
        O2_1 --> P2_2["2.2 Especificação Técnica & Contratos / LLD (Dr. Rodrigo, Eduardo & Renato)"]
        P2_2 --> O2_2["Saídas: docs/technical-specs/ET_*.md<br>packages/contracts/ + DED Room"]
        O2_2 --> P2_3["2.3 Paridade de Ambientes & Infraestrutura (Renato, Daniela & Eduardo)"]
        P2_3 --> O2_3["Saídas: deploy/local/ + deploy/cloud/ + .github/workflows/"]
    end

    subgraph E3["Etapa 3: Construção & Automação de Qualidade (SDET Mindset)"]
        O2_3 --> P3["Codificação no Monorepo (apps/ & packages/) + Suíte de Determinismo"]
        P3 --> O3["Saída: PR para develop com CI Validado (detekt/ktlint/determinismo)"]
    end

    subgraph E4["Etapa 4: Entrega Contínua, Release & Observabilidade"]
        O3 --> P4["Merge via Squash, Build AAB/APK & Trilha de Teste Interno"]
        P4 --> O4["Saída: App Operacional + docs/diario/ + docs/DIARIO_DE_BORDO.md Atualizado"]
    end
```

---

## 2. Detalhamento das Etapas: Entradas, Personas e Saídas

### 📋 Etapa 1: Discovery, Design e Especificação Funcional

**Objetivo:** Transformar oportunidades de produto e regras do futebol brasileiro em jornadas de usuário no smartphone, protótipos táteis em Jetpack Compose, Design Tokens e requisitos funcionais estritamente modelados em UML 2.5 e BDD.

#### 1.1 Discovery & Ideação de Produto
* **Entradas:** Dores de produto, arquétipos em [setup/personas/key-users.md](file:///c:/Development/Workspace/megachecker-v3/setup/personas/key-users.md) e regras da CBF/Estaduais.
* **Personas:** `Camila "Sena" Monteiro (Domínio/Loterias Caixa)`, `Murilo Barbosa (Domínio/Futebol BR)`, `Bruno Alencar (Growth)`, `Key Users (Lucas, Diguinho, Thiago Bolão, Enzo)`, `Marcus Silveira (Arquiteto)`, `Leo Prado (Antigravity/Tooling)` e `Felipe Rodrigues (Tech/Sponsor)`.
* **Rito:** Cerimônia de Discovery ([docs/architecture/cerimonia_step01_discovery.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step01_discovery.md)).
* **Saída:** Épicos como Issues e User Stories como Sub-Issues cadastradas e priorizadas diretamente no **GitHub Projects #5 (MegaChecker v3)** — eliminando controle de backlog em arquivos locais.

#### 1.2 Design, UX/UI & Prototipação Executável em Jetpack Compose
* **Diretriz:** Zero-Waste (*Design once, execute forward* — UI nativa real, infraestrutura deferida/fake conforme [Issue #31](https://github.com/tricman/brasuka-manager/issues/31)).
* **Entradas:** User Story priorizada no **GitHub Projects #5**, arquétipos em [setup/personas/key-users.md](file:///c:/Development/Workspace/megachecker-v3/setup/personas/key-users.md), tokens em [design/tokens/tokens.json](file:///c:/Development/Workspace/megachecker-v3/design/tokens/tokens.json) e template [setup/templates/template_DS.md](file:///c:/Development/Workspace/megachecker-v3/setup/templates/template_DS.md).
* **Personas:** `Thiago Ramos (Staff Android Engineer)`, `Marina "Pixel" Drummond (Lead Game Imagineer)`, `Leo Prado (Antigravity/Tooling)`, `Murilo Barbosa (Domínio)` e `Key Users (Enzo, Diguinho)`.
* **Rito:** Cerimônia de Design ([docs/architecture/cerimonia_step02_design.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step02_design.md)).
* **Atividades:**
  1. Construção do **Executable Compose Design** com State Hoisting puro (`Screen.kt`), desacoplado de infraestrutura de produção.
  2. Modelagem estrita de contratos imutáveis: `UiState` (matriz dos 4 estados obrigatórios: `Empty`, `Loading/Skeleton`, `Success`, `Error/Offline`) e `UiAction`.
  3. Composição de fixtures determinísticas e matriz de Compose Previews (`@Preview` e `@DesignPreview` multipreview).
  4. Validação da *Thumb Zone* inferior e alvos de toque $\ge 48\text{dp}$.
  5. Contrato de *Game Feel*, motion e haptics nativos (`HapticFeedbackConstants`) validados no hardware via **Device Gate**.
  6. Extração e padronização contínua de Design Tokens em JSON (`design/tokens/tokens.json`).
  7. Geração de baseline visual seletivo (*Screenshot Testing*) para componentes de alto risco de regressão.
* **Saídas (Outputs):**
  * **Especificação de Design Enxuta (DS):** `design/prototypes/[feature]/DS_[Feature]_v1.x.md`.
  * **Executable Compose Design:** `Screen.kt`, `UiState.kt`, `UiAction.kt`, fixtures determinísticas e matriz de Previews.
  * **Design Tokens Atualizados:** [design/tokens/tokens.json](file:///c:/Development/Workspace/megachecker-v3/design/tokens/tokens.json).
  * **Handoff Direto para Etapa 1.3:** Semântica e identificadores estáveis (`testTag`) para BDD sem dependência de protótipo HTML descartável.

#### 1.3 Especificação Funcional & Modelagem Conceitual (UML 2.5 & BDD)
* **Entradas:** User Story aprovada, Especificação de Design (DS) e template [setup/templates/template_EF.md](file:///c:/Development/Workspace/megachecker-v3/setup/templates/template_EF.md).
* **Personas:** `Henrique "Spec" Fontes (Lead Requirements Engineer)`, `Camila "Sena" Monteiro (Domínio/Loterias Caixa)`, `Murilo Barbosa (Domínio)`, `Dra. Vanessa Guimarães (Legal/LGPD)`, `Felipe Brandão (SDET)`, `Leo Prado (Antigravity)` e `Marcus Silveira (Arquiteto)`.
* **Rito:** Cerimônia de Especificação Funcional ([docs/architecture/cerimonia_step03_especificacao_funcional.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step03_especificacao_funcional.md)).
* **Atividades:**
  1. Modelagem conceitual em UML 2.5 (Atores, Casos de Uso com Fluxos Principal, Alternativo e Exceção).
  2. Enumeração formal de Regras de Negócio atômicas e numeradas (`RN-XXX`) e mensagens padronizadas (`MSG-XXX`).
  3. Redação de Critérios de Aceite em sintaxe **BDD / Gherkin (*Given-When-Then*)**.
  4. Validação de compliance jurídico (direitos de imagem/nome de atletas, Lei Geral do Esporte e consentimento multiplayer LGPD).
  5. Estruturação da Matriz de Rastreabilidade bidirecional (`RF -> RN -> UC -> CA -> CT`).
* **Saída (Output):**
  * **Especificação Funcional Oficial:** `docs/functional-specs/EF_Brasuka_[Modulo]_[Funcionalidade]_v1.x.md`.

---

### 🏛️ Etapa 2: Arquitetura, Desenho de Solução, Contratos & Ambientes (*HLD, LLD & Setup*)

**Objetivo:** Transformar a especificação funcional em desenho de solução (*High-Level Design*), seguido pela especificação técnica detalhada (*Low-Level Design*), contratos formais de eventos/IA, modelagem física do Room/SQLite e garantia de paridade de ambientes (Dev, CI/CD e Cloud) antes de qualquer linha de código de negócio.

#### 2.1 Desenho de Solução & SAD da Funcionalidade (*High-Level Design - HLD*)
* **Entradas (Inputs):**
  * Especificação Funcional aprovada em `docs/functional-specs/`.
  * Documento Global de Arquitetura [docs/ARQUITETURA_MVP.md](file:///c:/Development/Workspace/megachecker-v3/docs/ARQUITETURA_MVP.md).
  * Template oficial [setup/templates/template_SAD_feature.md](file:///c:/Development/Workspace/megachecker-v3/setup/templates/template_SAD_feature.md).
* **Personas Envolvidas:** `Marcus Silveira (Principal Architect)`, `Renato Becker (Cloud)`, `Dr. Rodrigo Matos (Engine)`, `Thiago Ramos (Android)`, `Daniela Nogueira (AppSec)` e `Leo Prado (Antigravity)`.
* **Rito:** Cerimônia de Desenho de Solução ([docs/architecture/cerimonia_step04_desenho_arquitetura.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step04_desenho_arquitetura.md)).
* **Atividades Principais:**
  1. Avaliação de impacto no orçamento de I/O, memória (< 150 MB RAM) e vCPU (Auditoria Zero-Waste).
  2. Modelagem C4 Model (Mapeamento dos módulos do Monorepo envolvidos).
  3. Padrões de resiliência offline-first, idempotência de eventos e análise de superfície de ataque.
  4. Deliberação sobre necessidade de abertura de ADRs em `docs/architecture/adrs/`.
* **Saída (Output):**
  * **SAD da Funcionalidade (HLD):** `docs/architecture/features/SAD_[Feature]_v1.x.md`.

#### 2.2 Especificação Técnica & Contratos Formais (*Low-Level Design - LLD & Schema-First*)
* **Entradas (Inputs):**
  * SAD da Funcionalidade homologado.
  * Templates [setup/templates/template_ET.md](file:///c:/Development/Workspace/megachecker-v3/setup/templates/template_ET.md) e [setup/templates/template_DED.md](file:///c:/Development/Workspace/megachecker-v3/setup/templates/template_DED.md).
* **Personas Envolvidas:** `Thiago Ramos (Android)`, `Dr. Rodrigo Matos (Engine)`, `Eduardo Castro (Data)`, `Renato Becker (Cloud)`, `Clarice Antunes (AI/LLM)`, `Daniela Nogueira (AppSec)`, `Felipe Brandão (SDET)` e `Leo Prado (Antigravity)`.
* **Rito:** Cerimônia de Especificação Técnica ([docs/architecture/cerimonia_step05_especificacao_tecnica.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step05_especificacao_tecnica.md)).
* **Atividades Principais:**
  1. **Diagrama de Sequência White-Box:** Mapeamento minucioso de coroutines, threads e DAOs.
  2. **Modelagem Matemática & Vetorial:** Fórmulas de movimentação, probabilidades, xG e determinismo com semente fixa na JVM pura (Dr. Rodrigo).
  3. **Modelagem Física de Dados (DED):** Entidades Room, índices SQLite, chaves e plano de migração (Eduardo Castro).
  4. **Contratos Formais Schema-First:** Schemas de eventos em `packages/contracts/events/` e schemas de IA em `packages/contracts/ai/`.
  5. **Hardening & Estratégia de Testes:** Sanitização de inputs, assinatura anti-tampering e matriz de automação SDET.
* **Saídas (Outputs):**
  * **Especificação Técnica (ET):** `docs/technical-specs/ET_[Feature]_v1.x.md`.
  * **Dicionário & Estrutura de Dados (DED):** `docs/database/DED_[Feature]_v1.x.md`.
  * **Contratos Formais:** Schemas JSON em `packages/contracts/`.

#### 2.3 Setup de Infraestrutura, Paridade de Ambientes & Cloud Provisioning
* **Entradas (Inputs):**
  * Contratos em `packages/contracts/`, DED em `docs/database/` e requisitos de nuvem da ET.
* **Personas Envolvidas:** `Renato Becker (Cloud)`, `Daniela Nogueira (AppSec)`, `Eduardo Castro (Data)`, `Felipe Brandão (SDET)`, `Marcus Silveira (Arquiteto)` e `Leo Prado (Antigravity)`.
* **Rito:** Cerimônia de Paridade de Ambientes e Infraestrutura ([docs/architecture/cerimonia_step06_infraestrutura_ambientes.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step06_infraestrutura_ambientes.md)).
* **Atividades Principais:**
  1. **Ambiente Local (Dev):** Configuração de mocks em memória (Fake Gemini LLM Engine e Broker Local) e scripts de seed em `tools/database-seed` para rodar o app 100% offline em desenvolvimento.
  2. **Ambiente de CI/CD:** Configuração dos workflows do GitHub Actions (`.github/workflows/ci.yml`), runners com cache do Gradle e gestão de segredos protegidos (GitHub Secrets).
  3. **Ambiente de Produção (Cloud Serverless):** Provisionamento dos tópicos Upstash Kafka, projeto Firebase (FCM) e credenciais Vertex AI (Gemini Flash) com travas de orçamento ($0 / Free-Tier).
  4. **Google Play Console:** Configuração da Trilha de Teste Interno (*Internal Testing Track*).
* **Saídas (Outputs):**
  * **Infraestrutura Local Funcional:** Configurações e mocks em `deploy/local/` e ferramentas em `tools/`.
  * **Manifests de Nuvem:** Configurações de provisionamento serverless em `deploy/cloud/`.
  * **Esteira de CI Automatizada:** Workflow `.github/workflows/ci.yml`.

---

### 💻 Etapa 3: Construção e Automação de Qualidade (*Build & Auto-QA*)

**Objetivo:** Implementar o código nativo Android e as regras de domínio no Monorepo com Clean Architecture/MVI e cobertura integral de testes automatizados.

* **Entradas (Inputs):**
  * Especificação Técnica (ET) em `docs/technical-specs/`.
  * DED do Room em `docs/database/`.
  * Contratos em `packages/contracts/`.
  * Ambiente local de desenvolvimento e mocks funcionais via `deploy/local/`.
  * **Caderno de Testes da Tríplice Coroa (CT)** em `docs/test-specs/CT_[Feature]_v1.x.md` (Design, Funcional e Técnico).
* **Personas Envolvidas:** `Thiago Ramos (Android)`, `Felipe Brandão (Staff SDET)`, `Marina Drummond (Imagineer/Design)`, `Henrique Fontes (Requisitos/BDD)`, `Dr. Rodrigo Matos (Engine)`, `Eduardo Castro (Data)` e `Leo Prado (Antigravity)`.
* **Rito:** Cerimônia de Construção e Automação de Qualidade ([docs/architecture/cerimonia_step07_construcao_qualidade.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step07_construcao_qualidade.md)).
* **Atividades Principais:**
  1. Criação de branch a partir de `develop` (`feat/[modulo]-[descricao]`).
  2. Implementação em Kotlin nos módulos do Monorepo (`apps/mobile-android`, `packages/engine-core`, `packages/domain-rules`, `packages/data-local`).
  3. Escrita de testes unitários para regras de negócio e testes de determinismo com sementes fixas para o motor de partida.
  4. Validação local com `.\gradlew.bat test` e `.\gradlew.bat ktlintCheck detekt`.
  5. Atualização obrigatória do **Diário de Bordo Modular** em `docs/diario/` com o registro da sessão ativa (`diario-AAAA-MM-DD-EPXX-[slug].md`) e apontamento na tabela do **Índice Mestre** ([docs/DIARIO_DE_BORDO.md](file:///c:/Development/Workspace/megachecker-v3/docs/DIARIO_DE_BORDO.md)) antes de realizar o commit.
  6. Abertura de Pull Request (PR) com checklist de governança sob demanda explícita do Sponsor, incluindo a **atualização obrigatória do README.md** para refletir o status atual do repositório.
* **Saídas (Outputs):**
  * **Código-fonte Versionado:** Nos módulos correspondentes do Monorepo.
  * **Diário de Bordo Atualizado:** Novo arquivo em `docs/diario/` e linha indexada em [docs/DIARIO_DE_BORDO.md](file:///c:/Development/Workspace/megachecker-v3/docs/DIARIO_DE_BORDO.md) versionados no commit.
  * **Suíte de Testes Automatizados:** Testes unitários e de integração integrados aos módulos.
  * **Pull Request:** PR para `develop` com checks verdes no CI e template de governança preenchido.

---

### 🚀 Etapa 4: Entrega Contínua, Release e Observabilidade

**Objetivo:** Integrar à linha principal, gerar builds estáveis (AAB/APK), distribuir para testadores internos e manter a rastreabilidade histórica.

* **Entradas (Inputs):**
  * PR aprovado com 100% de sucesso nos Quality Gates e Security Gates do CI.
* **Personas Envolvidas:** `Marcus Silveira (Tech Lead)`, `Felipe Brandão (SDET)`, `Daniela Nogueira (AppSec)` e `Leo Prado (Antigravity)`.
* **Rito:** Cerimônia de Entrega Contínua, Release e Observabilidade ([docs/architecture/cerimonia_step08_entrega_continua.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step08_entrega_continua.md)).
* **Atividades Principais:**
  1. Merge via *Squash and Merge* na branch `develop`.
  2. Acionamento de pipeline automatizado para geração de build de release (AAB assinado).
  3. Publicação automatizada na Trilha de Teste Interno do Google Play Console.
  4. Registro obrigatório no **Diário de Bordo Modular** (`docs/diario/`) e no Índice Mestre ([docs/DIARIO_DE_BORDO.md](file:///c:/Development/Workspace/megachecker-v3/docs/DIARIO_DE_BORDO.md)).
* **Saídas (Outputs):**
  * **Artefato de Build:** AAB/APK validado e distribuído aos testadores.
  * **Registro Histórico Atualizado:** `docs/diario/` e [docs/DIARIO_DE_BORDO.md](file:///c:/Development/Workspace/megachecker-v3/docs/DIARIO_DE_BORDO.md).

---

## 3. Matriz de Entradas e Saídas por Etapa

| Etapa | Rito Documentado | Principais Entradas (Inputs) | Principais Saídas (Outputs) | Destino no Repositório |
| :--- | :--- | :--- | :--- | :--- |
| **1.1 Discovery & Ideação** | [cerimonia_step01_discovery.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step01_discovery.md) | Regras futebol BR, ideias, Key Users | Issues de Épicos e Sub-issues no GitHub Projects | `GitHub Projects #5 (MegaChecker v3)` |
| **1.2 Design, UX/UI & Prototipação Executável** | [cerimonia_step02_design.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step02_design.md) | User Stories no GitHub Projects #5, Key Users, Tokens, Template DS | Especificação de Design (DS), Executable Compose Design, Tokens JSON | `design/prototypes/`, `apps/mobile-android/`, `design/tokens/` |
| **1.3 Especificação Funcional** | [cerimonia_step03_especificacao_funcional.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step03_especificacao_funcional.md) | User Stories no GitHub Projects #5, DS, Tokens, Template EF | Especificação Funcional (UML 2.5 & BDD) | `docs/functional-specs/` |
| **2.1 Desenho de Solução (HLD)** | [cerimonia_step04_desenho_arquitetura.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step04_desenho_arquitetura.md) | EF aprovada, SAD Global | SAD da Funcionalidade (HLD) | `docs/architecture/features/` |
| **2.2 Especificação Técnica (LLD)**| [cerimonia_step05_especificacao_tecnica.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step05_especificacao_tecnica.md) | SAD da Funcionalidade, SAD Global | ET, DED Room, Schemas de Eventos/IA | `docs/technical-specs/`, `docs/database/`, `packages/contracts/` |
| **2.3 Infraestrutura & Ambientes**| [cerimonia_step06_infraestrutura_ambientes.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step06_infraestrutura_ambientes.md) | Contratos, DED, Requisitos de Nuvem | Mocks locais, CI/CD Actions, Cloud Setup | `deploy/local/`, `deploy/cloud/`, `.github/` |
| **3. Construção & Auto-QA** | [cerimonia_step07_construcao_qualidade.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step07_construcao_qualidade.md) | ET, DED, Contratos, Mocks, Caderno de Testes (CT) | Código Kotlin no Monorepo, Suíte Tríplice Coroa, PR | `apps/`, `packages/`, `docs/test-specs/` |
| **4. Release & Observabilidade** | [cerimonia_step08_entrega_continua.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step08_entrega_continua.md) | PR aprovado com CI verde | Build AAB (Play Console), Diário de Bordo | `deploy/cloud/`, `docs/diario/`, `docs/DIARIO_DE_BORDO.md` |

---

## 4. Portões de Passagem (*Quality Gates*)

### 🚦 Definition of Ready (DoR) — Pronto para Codificar
Uma história/funcionalidade só pode iniciar a codificação (Etapa 3) quando:
1. O **Executable Compose Design** e a **Especificação de Design (DS)** estiverem aprovados com State Hoisting, matriz dos 4 estados (`Empty`, `Loading`, `Success`, `Error/Offline`), alvos de toque $\ge 48\text{dp}$, Thumb Zone e tokens semânticos homologados.
2. A **Especificação Funcional (EF)** possuir critérios BDD (*Given-When-Then*) claros, casos de uso UML 2.5 e catálogo `RN-XXX`.
3. A validação de conformidade legal/LGPD estiver aprovada na EF pela Dra. Vanessa Guimarães.
4. A **Especificação Técnica (ET)** e o **SAD** estiverem detalhados e homologados por Marcus e Dr. Rodrigo.
5. Os schemas de contrato (Eventos e/ou IA) estiverem versionados em `packages/contracts/`.
6. A modelagem física Room/SQLite e DED estiverem aprovadas com plano de migração.
7. A paridade de ambiente local (Etapa 2.3) estiver funcional (mocks em memória de IA/broker e seeder de banco local operacionais).
8. O **Caderno de Testes da Tríplice Coroa (CT)** estiver formalizado em `docs/test-specs/CT_[Feature]_v1.x.md`, mapeando exaustivamente os cenários dos 3 eixos (Design, Funcional e Técnico).

### 🏁 Definition of Done (DoD) — Pronto para Merge
Um Pull Request só pode ser aceito e integrado quando:
1. 100% dos testes unitários e de integração passarem no CI.
2. 100% dos testes de determinismo matemático do motor passarem (zero desvio entre execuções).
3. Linters (*ktlint*, *detekt*) e verificações de segurança SAST passarem sem warnings.
4. Código respeitar rigorosamente os contratos de `packages/contracts/` e a modelagem do DED.
5. A sessão de desenvolvimento estiver documentada em arquivo dedicado em `docs/diario/diario-AAAA-MM-DD-*.md` e devidamente indexada no **Índice Mestre** ([docs/DIARIO_DE_BORDO.md](file:///c:/Development/Workspace/megachecker-v3/docs/DIARIO_DE_BORDO.md)).
6. O [README.md](file:///c:/Development/Workspace/megachecker-v3/README.md) do projeto estiver atualizado com a visão atual de módulos, links e governança.
7. Aprovação de Code Review por pelo menos 1 membro da squad técnica.
