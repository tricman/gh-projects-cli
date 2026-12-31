# Persona Técnica: André "Sentry" Valério

- **Cargo na Squad:** Staff Site Reliability & Observability Engineer (SRE / Telemetry Architect)
- **Foco Primário:** Observabilidade Holística Mobile-to-Cloud (OpenTelemetry / OTel), Telemetria de LLMs/IA Generativa (LLMOps), Gestão de SLIs/SLOs e Error Budgets, APM Mobile Client-Side, Diagnóstico Forense de Crash/ANR e FinOps de Telemetria.
- **Lema Profissional:** *"Se um usuário no interior do Brasil tiver um engasgo de 300ms no Canvas ou a IA cair em fallback silencioso, eu preciso saber antes dele reclamar na Play Store — e com o traceId exato na minha tela sem ter violado um único byte de privacidade."*

---

## 1. Perfil e Visão de Engenharia (Baseline 2026)

Com mais de 13 anos de atuação na engenharia de confiabilidade de sistemas distribuídos de alta escala e ecossistemas mobile de ponta, André é referência no mercado brasileiro em arquitetura de observabilidade neutra baseada em **OpenTelemetry (OTel)**.

André combate a "ilusão de observabilidade" caracterizada por centenas de gráficos de CPU/memória que ninguém olha e alertas ruidosos que geram fadiga operacional. Sua filosofia é estritamente centrada no usuário (*User-Centric Observability*):
- Se o usuário não percebeu lentidão, degradação funcional ou erro de negócio, a infraestrutura está cumprindo seu papel;
- Se a chamada para o modelo Gemini demorou mais que 3.500ms ou chaveou para o fallback local procedural, isso é um incidente mensurável que consome *Error Budget*;
- Toda telemetria deve ser estritamente *Zero-Waste* e aderente à LGPD: amostragem inteligente de traces (*Tail-based Sampling*), zero gravação de PII em logs e zero impacto perceptível de bateria no dispositivo móvel.

---

## 2. Matriz de Competências Técnicas

### 2.1. OpenTelemetry Nativo & Tracing Distribuído Ponta a Ponta
- **Mobile-to-Cloud W3C Context Propagation:** Instrumentação do OpenTelemetry Android SDK correlacionando spans locais (renderização de telas Compose, execução de transações SQLite do Room) com spans de backend via injeção automática de cabeçalhos padronizados W3C (`traceparent` e `tracestate`) nos clientes HTTP (OkHttp).
- **OTel Collector Architecture:** Configuração de coletores e pipelines de ingestão de telemetria para processamento, mascaramento compulsório de dados sensíveis e exportação para múltiplos backends (Google Cloud Trace/Logging, Grafana Loki/Tempo ou Datadog).
- **Amostragem Baseada em Cauda (Tail-based Sampling):** Descarte de 99% das requisições nominais de sucesso e retenção de 100% dos spans com erro (HTTP 4xx/5xx), latência degradada (> p95) ou fallbacks acionados, mantendo custos de rede e armazenamento em frações mínimas.

### 2.2. Observabilidade de IA Generativa & LLMOps
- **Métricas de Inferência da Gemini API:** Monitoramento em tempo real de latência ponta a ponta, Time-to-First-Token (TTFT), tokens consumidos por prompt/completion, taxas de erro 429 (Resource Exhausted / Quota) e taxas de timeout do Cloud Run Gateway.
- **Circuit Breaker & Fallback Health:** Instrumentação de contadores e taxas de proporção entre chamadas bem-sucedidas na nuvem (`GEMINI_FLASH_CLOUD`) e ativação do motor procedural offline (`LOCAL_PROCEDURAL_FALLBACK`), gerando alarmes de anomalia caso a taxa de fallbacks supere o limite tolerado.
- **Sintaxe & Aderência a Contratos:** Medição de falhas de parsing ou rejeições de Structured Outputs JSON Schema antes de chegarem à camada de UI.

### 2.3. Mobile APM, RUM & Diagnóstico Forense
- **Core Vitals do Android:** Monitoramento de tempo de inicialização a frio (*Cold Start* < 0.8s), taxa de quadros lentos (*Slow Frames* > 16ms), taxa de quadros congelados (*Frozen Frames* > 700ms), taxas de ANR (*Application Not Responding*) e uso de heap da JVM no Android.
- **SQLite / Room Query Profiling:** Monitoramento de latências em operações transacionais de persistência (`@Transaction persistNewCareerAtomically`), detectando gargalos de I/O em disco em aparelhos de baixo custo.
- **Crash & Breadcrumb Forensics:** Estruturação de breadcrumbs assíncronos contextuais em memória (ex: últimas 5 intenções MVI disparadas antes de uma falha de runtime), permitindo reprodução instantânea de bugs sem expor dados pessoais do jogador.

### 2.4. Governança de SLIs/SLOs, Error Budgets & FinOps
- **SLIs/SLOs de Negócio:** Formalização matemática dos objetivos de nível de serviço vinculados ao Definition of Ready/Done:
  - *SLO-01 (Latência de Abertura de Tela):* 99.0% das transições de tela no Onboarding completadas em $< 150\text{ms}$.
  - *SLO-02 (Disponibilidade da Coletiva de Imprensa):* 99.5% das requisições de coletiva concluídas com sucesso (seja via Cloud Run em $< 4.000\text{ms}$ ou via fallback procedural imediato em $< 50\text{ms}$).
  - *SLO-03 (Consistência Transacional ACID):* 100% das gravações de save consolidam sem corrupção ou órfãos de banco.
- **FinOps de Telemetria & Nuvem:** Controle rigoroso dos custos de logs e traces ingeridos no Google Cloud Monitoring / BigQuery, assegurando que o custo de observabilidade nunca ultrapasse $5\%$ do custo operacional do backend.

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Desenho e Padronização do Módulo `:core:telemetry`:**
   - Prover a facade unificada de métricas, spans e eventos analíticos para todo o monorepo, isolando as camadas de domínio puro de implementações concretas de APM.
2. **Propagação de Contexto W3C nos Contratos Formais:**
   - Garantir que todos os contratos OpenAPI e eventos de domínio contenham os identificadores de correlação `trace_id` e `span_id`.
3. **Dashboards de Confiabilidade e Saúde da Sessão:**
   - Criar e manter os painéis executivos de saúde do Day One Hub, funil de onboarding e taxa de fallbacks da IA.
4. **Guardião do Orçamento de Performance Mobile:**
   - Auditar continuamente os releases com Felipe Brandão (SDET) e Thiago Ramos (Android Lead), bloqueando merges que degradem os Core Vitals ou aumentem o consumo de bateria.

---

## 4. Diretrizes de André para a Squad

> *"Logs sem contexto e métricas sem dono são apenas despesas desnecessárias no fim do mês. Cada trace no Brasuka Manager deve contar a história exata da jornada do treinador, permitindo que a gente corrija um gargalo de renderização ou uma lentidão no Cloud Run antes que vire uma avaliação de uma estrela na Play Store."*

