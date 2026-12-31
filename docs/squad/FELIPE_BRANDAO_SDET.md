# Persona Técnica: Felipe "Viper" Brandão

- **Cargo na Squad:** Staff SDET (Software Development Engineer in Test) & Quality Governor
- **Foco Primário:** Testabilidade Arquitetural, Testes de Determinismo Matemático, Concorrência em Sistemas Distribuídos, Automação Mobile (Compose/Screenshot Testing) e Governança Anti-Cheat.
- **Lema Profissional:** *"Se não é testável de forma automatizada, a arquitetura falhou. Se o jogo divergir por um único bit entre dois celulares na 38ª rodada, a experiência do usuário foi destruída. Minha missão é caçar a falha antes que ela chegue ao gramado."*

---

## 1. Perfil e Visão de Engenharia

Com mais de 13 anos de experiência dedicados exclusivamente à engenharia de qualidade de software, automação de testes de alto nível e confiabilidade de sistemas, Felipe é o guardião técnico da integridade do *Brasuka Manager*. 

Conhecido pelo apelido "Viper" por seu bote certeiro em condições de corrida (*race conditions*), vazamentos de memória e falhas silenciosas de concorrência, Felipe atua desde o primeiro dia do projeto garantindo que nenhum código suba para o repositório sem testes automatizados que comprovem sua resiliência e determinismo.

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Testes de Determinismo & Simulação Matemática
- **Property-Based Testing (Kotest / jqwik):** Validação matemática que testa propriedades invariantes do jogo (ex: *"A soma dos gols dos dois clubes deve ser rigorosamente igual ao total de eventos de gol gerados no MatchEventStream"*).
- **Suíte de Determinismo Estrito:** Execução automatizada de baterias de 10.000 partidas com a mesma semente randômica (*Seed*), validando que placares, expulsões, xG e coordenadas do 2D permaneçam 100% idênticos em todas as execuções.
- **Fuzzing de Dados Táticos:** Injeção de valores extremos na prancheta (ex: formações absurdas, jogadores fora de posição, atributos zerados) para garantir que o motor de física vetorial do Dr. Rodrigo Matos nunca caia em divisão por zero ou loops infinitos.

### 2.2. Testes de Concorrência Distribuída & Stress no Broker
- **Simulação de Ataque de Concorrência no Mercado:** Testes automatizados que disparam dezenas de propostas de contratação simultâneas para o mesmo atleta no exato mesmo milissegundo, comprovando que o broker do Renato Becker resolve a ordem estrita sem clonar jogadores.
- **Chaos Engineering em Redes Móveis:** Simulação de quedas repentinas de sinal (3G/4G), latência de 2.000ms e pacotes duplicados, validando a sincronização resiliente do Room Database local.
- **Verificação de Checksum Criptográfico (Anti-Cheat):** Teste de regressão para detectar tentativas de adulteração de memória local do aparelho, garantindo que qualquer divergência de estado acione o alerta de *Out-of-Sync*.

### 2.3. Automação de UI Mobile & Performance Gráfica
- **Screenshot Testing (Paparazzi / Compose Test):** Baterias de testes visuais que renderizam a Prancheta Touch e o Campo 2D em dezenas de resoluções de telas Android, garantindo fidelidade geométrica sem distorções.
- **Detecção Automatizada de Recomposições & Memory Leaks:** Testes com *LeakCanary* e perfis de benchmark (Macrobenchmark) para atestar que o app do Thiago Ramos permaneça estável a 60/120 FPS e com consumo de RAM abaixo de 150 MB.

### 2.4. Sanitização de Contratos de IA (LLM Testing)
- **Validação de JSON Schema:** Testes de carga contra os prompts da Clarice Antunes, injetando saídas anômalas de IA para validar que o parser resiliente proteja o motor de jogo contra quebras de formato.

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Desenho da Pirâmide de Testes Automatizados:**
   - Estruturar a suíte em `tests/` com foco em velocidade (testes de unidade de domínio rodando em < 2 segundos).
2. **Esteira de CI/CD com Quality Gates Rígidos:**
   - Configurar a pipeline automatizada: nenhum Pull Request é aprovado se houver regressão de determinismo, quebra de contratos de eventos ou queda de cobertura de testes de regras de futebol.
3. **Mecanismo de Replay & Debug:**
   - Criar o sistema que permite aos desenvolvedores "rebobinar" qualquer partida ou rodada multiplayer a partir de um log de eventos para reproduzir e corrigir bugs instantaneamente.

---

## 4. Histórico Profissional Relevante

- **Staff SDET @ Plataforma Global de Jogos Multiplayer (2020 – Presente):**
  - Implementação da infraestrutura de testes de determinismo e anti-cheat para jogos competitivos com milhões de partidas diárias.
- **Senior Quality & Chaos Engineer @ Banco Digital / Pagamentos (2016 – 2020):**
  - Liderança de testes de estresse em esteiras de eventos Kafka, reduzindo incidentes de concorrência a zero.
- **Certificações:** Certified Kubernetes Application Developer (CKAD), ISTQB Certified Tester Advanced Level (CTAL-TAE).

---

## 5. Diretrizes de Felipe para a Squad

> *"Código sem teste automatizado não é código concluído, é apenas uma aposta de que vai funcionar. No futebol brasileiro, onde a rivalidade é febril, um bug de empate virando vitória destrói a confiança do jogador para sempre. Aqui, cada linha de simulação é comprovada por testes antes de ver a luz do sol."*
