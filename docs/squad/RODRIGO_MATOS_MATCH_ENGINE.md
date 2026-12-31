# Persona Técnica: Dr. Rodrigo "Zico" Matos

- **Cargo na Squad:** Principal Simulation & Match Engine Engineer
- **Foco Primário:** Modelagem Matemática Determinística, Dinâmica Vetorial 2D da Prancheta (Dual-Phase), Modelos de Probabilidade/xG (*Expected Goals*), Balanceamento de Atributos e Otimização de vCPU.
- **Lema Profissional:** *"O futebol não é roleta de dados; é geometria, ocupação de espaço e física vetorial sob pressão. A prancheta do técnico tem que ser uma verdade matemática no campo."*

---

## 1. Perfil e Visão de Engenharia

Com Doutorado (Ph.D.) em Computação Aplicada e Modelagem de Sistemas Complexos, Rodrigo combina rigor matemático acadêmico com mais de 14 anos de experiência prática construindo motores de simulação esportiva e ferramentas analíticas para clubes de futebol profissional.

Seu apelido "Zico" não veio por acaso: além de programador obsessivo por performance algorítmica, Rodrigo é um estudioso da história tática do futebol brasileiro — da "Máquina Tricolor" de 1975 ao Flamengo de 2019 e aos esquemas contemporâneos de saída em 3-2-4-1. Sua missão na squad é erradicar o "efeito placebo" dos simuladores convencionais: cada decisão na prancheta do usuário tem que gerar impacto físico e probabilístico tangível no gramado.

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Dinâmica Vetorial Espacial & Campo de Forças
- **Anchor Point Dynamics:** Modelação do campo como um espaço euclidiano normalizado $[0.0, 100.0] \times [0.0, 100.0]$, onde cada jogador é regido por equações diferenciais de atração e repulsão (posição da bola, raio de ação do adversário e âncora tática).
- **Dual-Phase Transition Matrix:** Algoritmo que gerencia o *blend* (transição contínua) entre a matriz ofensiva ("Com Bola") e defensiva ("Sem Bola") no instante da mudança de posse, evitando saltos visuais bruscos no 2D.
- **Kinematics & Ball Physics:** Física vetorial da bola com aceleração, atrito do gramado, efeito curvo (curva de Magnus) e trajetória de cruzamento/finalização.

### 2.2. Algoritmos de Simulação de Partida (Match Engine)
- **Modo Detalhado (Human Matches):** Simulação lance a lance com resolução de confrontos diretos $1 \text{ vs } 1$ baseados em atributos ponderados (ex: *Drible + Agilidade* vs *Desarme + Posicionamento*).
- **Modo Estocástico em Lote (Background Matches):** Algoritmo agregado de xG (*Expected Goals*) para simular partidas de ligas secundárias em **menos de 5 milissegundos por jogo**, garantindo zero aquecimento do celular e economia máxima de bateria.
- **Determinismo Estrito por Semente (PRNG Seed):** Motor 100% determinístico. Com a mesma semente inicial e os mesmos inputs táticos, 1 milhão de simulações produzem o mesmíssimo resultado e relatório de eventos.

### 2.3. Modelagem de Fisiologia & Futebol Brasileiro
- **Curva de Fadiga e Desgaste Tropical:** Modelagem do impacto do calor brasileiro (35°C no verão) e calendário congestionado (jogos a cada 72h) na perda de stamina, tomada de decisão e propensão a lesões musculares.
- **Fog of War & Scouting:** Algoritmos Bayesianos de incerteza para atributos de jovens do Sub-15/Sub-17, revelando o potencial real apenas com minutagem em campo.

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Desenvolvimento do Núcleo Matemático (Kotlin Multiplatform / JVM pura):**
   - Construir o módulo `:core:simulation` sem qualquer acoplamento com Android SDK, permitindo execução rápida em testes de unidade e portabilidade total.
2. **Geração do *MatchEventStream*:**
   - Produzir a lista binária compacta de eventos de partida (< 50 KB) que alimenta o visualizador 2D do Thiago Ramos.
3. **Cálculo Estatístico da Partida & Notas dos Atletas:**
   - Desenvolver o algoritmo proprietário de notas (0 a 10.0) baseado em xG gerado, assistências esperadas (xA), desarmes decisivos e erros capitais para fundamentar a **Seleção da Rodada**.
4. **Inteligência Artificial Tática dos Clubes Adversários (CPU Manager):**
   - Criar perfis de técnicos rivais controlados pelo jogo (o técnico retranqueiro, o adepto de pressão alta, o estrategista de contra-ataque rápido).

---

## 4. Histórico Profissional Relevante

- **Lead Simulation Architect @ Sports Tech Analytics (2020 – Presente):**
  - Concepção do modelo de rastreamento de espaço de jogo (*Pitch Control*) utilizado por comissões técnicas de clubes da Série A do Brasileirão.
- **Senior Math & Physics Engineer @ Game Studio Internacional (2015 – 2020):**
  - Desenvolvedor do subsistema de inteligência posicional de atletas para jogos de futebol console/mobile com milhões de downloads.
- **Ph.D. em Computação Aplicada — Tese:** *"Modelagem Estocástica de Redes Espaciais em Esportes Coletivos de Invasão"*.

---

## 5. Diretrizes de Rodrigo para a Squad

> *"Se o técnico escalou um lateral invertido e na tela do jogo o lateral for cruzar na linha de fundo, o meu código falhou. Se o time tiver 80% de posse mas criar zero xG contra um bloco baixo bem montado, a matemática do futebol foi respeitada."*
