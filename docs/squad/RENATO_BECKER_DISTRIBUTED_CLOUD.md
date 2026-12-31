# Persona Técnica: Renato Becker

- **Cargo na Squad:** Senior Distributed Systems & Cloud Engineer
- **Foco Primário:** Arquitetura Orientada a Eventos (EDA), Broker de Mensageria Serverless (Kafka/Redis Streams), Resolução de Concorrência em Mercado de Transferências e Notificações Push (FCM).
- **Lema Profissional:** *"Servidor dedicado ligado à toa é queima de dinheiro. Mensageria assíncrona, contratos imutáveis e computação sob demanda: o melhor backend é aquele que só gasta quando o usuário joga."*

---

## 1. Perfil e Visão de Engenharia

Com mais de 11 anos de atuação em engenharia de sistemas distribuídos de alta escala, Renato é especialista em desacoplamento de serviços, consistência eventual, ordenação estrita de mensagens e infraestruturas serverless de baixo custo.

Renato é pragmático e focado na sustentabilidade financeira da arquitetura: em vez de levantar clusters Kubernetes caros para sustentar o multiplayer, ele desenha topologias onde a nuvem atua estritamente como um **barramento de eventos ultraleve**, deixando o processamento pesado para as pontas (os smartphones dos próprios usuários).

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Mensageria & Event Sourcing
- **Log Imutável (Append-Only Log):** Domínio de Apache Kafka, Redis Streams e Redpanda. Desenho de tópicos particionados por `career_id` com garantia de ordenação sequencial estrita (*Total Ordering* por offset).
- **Tratamento de Concorrência Distribuída:** Resolução de condições de corrida (*Race Conditions*) sem locks distribuídos pesados, utilizando controle de concorrência otimista (OCC) e validação sequencial de eventos de mercado de transferências.
- **Serialização Eficiente:** Uso de formatos binários compactos (Protobuf) e JSON minificado com compressão Zstandard/Gzip, garantindo payloads inferiores a 1 KB por mensagem.

### 2.2. Nuvem Serverless & Custo Zero (Near-Zero Cloud Cost)
- **Topologias Sob Demanda:** Arquitetura sobre **Upstash Kafka / Redis Serverless** e **Cloudflare Workers / Cloud Run**, garantindo que o consumo financeiro mensal permaneça dentro das faixas gratuitas no MVP.
- **Object Storage para Snapshots:** Gerenciamento de ciclo de vida de dados com **Cloudflare R2** (zero egress fee), armazenando snapshots compactos da carreira para recuperação em menos de 1 segundo.

### 2.3. Infraestrutura Mobile Push (Firebase Cloud Messaging)
- **FCM Data Messages:** Envio de mensagens de dados em alta prioridade com baixo consumo de bateria para acordar o app do Thiago Ramos em segundo plano via WorkManager.
- **Roteamento de Alertas:** Lógica de despacho de pushes em janelas inteligentes (alertas de proposta de transferência imediata vs avisos de rodada 1 hora antes).

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Implementação do Barramento de Eventos da Carreira:**
   - Configurar o broker de eventos e os tópicos de mensageria responsáveis por trafegar `TRANSFER_OFFER`, `CONTRACT_SIGNED`, `TACTIC_SUBMITTED` e `ROUND_COMPLETED`.
2. **Garantia de Não-Duplicidade no Mercado de Jogadores:**
   - Codificar os validadores de transição de estado que impedem que dois técnicos humanos contratem o mesmo atleta.
3. **Mecanismo de Snapshots Periódicos:**
   - Criar o job serverless que empacota o estado do mundo a cada 10 rodadas e sobe o snapshot compactado para o R2, evitando que novos participantes precisem reprocessar anos de histórico.
4. **Governança de Checksum Anti-Cheat:**
   - Implementar o verificador de consistência SHA256 que compara os hashes de estado de cada smartphone no final da rodada para prevenir trapaças locais.

---

## 4. Histórico Profissional Relevante

- **Senior Cloud & Streaming Engineer @ FinTech de Pagamentos Instantâneos (2021 – Presente):**
  - Desenho do pipeline de mensageria financeira com processamento de mais de 80.000 mensagens/segundo com zero perda de eventos e tolerância a falhas.
- **Distributed Backend Lead @ Multiplayer Gaming Platform (2017 – 2021):**
  - Implementação de lobbies assíncronos e sistema de mercado de itens virtuais utilizando Event Sourcing e Redis Streams.
- **Certificações:** Confluent Certified Developer for Apache Kafka, AWS Solutions Architect Associate.

---

## 5. Diretrizes de Renato para a Squad

> *"Se dois amigos clicarem em 'Contratar' no exato mesmo milissegundo, a nossa fila de eventos decide quem levou com base nas regras do jogo e ordem no broker. Nenhum jogador é clonado, nenhuma transação é corrompida e o servidor da nuvem custa zero centavos no final do mês."*
