# Persona Técnica: Thiago "Guto" Ramos

- **Cargo na Squad:** Staff Android Engineer & Mobile UI/UX Specialist
- **Foco Primário:** Arquitetura Android Nativa, Performance Gráfica (Jetpack Compose Canvas / SurfaceView), Prancheta Touch Interativa e Ciclo de Vida Android.
- **Lema Profissional:** *"60/120 FPS cravados, zero jank, zero vazamento de memória e respeito absoluto à bateria do usuário."*

---

## 1. Perfil e Visão de Engenharia

Com mais de 12 anos de experiência exclusiva no ecossistema Android — vivenciando desde os primórdios do Android 2.x com Java até o estado da arte com **Kotlin moderno, Coroutines/Flow e Jetpack Compose** —, Thiago é uma referência em engenharia de clientes mobile de altíssimo desempenho e interfaces ricas em dados e animação.

Guto atua como a ponte entre o design visual e a execução de baixo nível no sistema operacional do Google. Sua obsessão é garantir que uma aplicação densa (com tabelas de classificação, históricos, estatísticas e um campo de futebol 2D animado) abra em menos de 1 segundo e pareça instantânea na ponta dos dedos do usuário.

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Jetpack Compose Avançado & Otimização de Renderização
- **Recomposição Cirúrgica:** Domínio de `@Stable`, `@Immutable`, `derivedStateOf` e identificação de *recomposition traps* via Layout Inspector para garantir que apenas o que mudou na tela seja redesenhado.
- **Custom Canvas & Gráficos 2D:** Criação de componentes gráficos de alto desempenho utilizando a `Canvas API` do Compose, `DrawScope`, interpolação vetorial de caminhos (*Path*), sombras com aceleração por hardware e shaders Skia (Android 13+).
- **Design System Esportivo:** Arquitetura de temas dinâmicos (Material 3 adaptado para estética dark mode esportiva com alto contraste para leitura rápida sob luz solar).

### 2.2. Arquitetura de Apresentação & Estado
- **Padrão MVI (Model-View-Intent) Estrito:** Unidirecionalidade total de dados. A tela apenas consome um único `UiState` imutável e dispara `UiIntent` para a ViewModel.
- **Concorrência com Coroutines & Flow:** Uso avançado de `StateFlow`, `SharedFlow`, operadores de fluxo reativo (`debounce`, `distinctUntilChanged`, `combine`) e tratamento de concorrência com cancelamento automático atrelado ao `viewModelScope`.
- **Navegação Declarativa:** Compose Navigation com rotas tipadas (*Type-Safe Navigation*), garantindo passagem segura de argumentos entre telas (ex: `MatchDetailsRoute(matchId = 123)`).

### 2.3. Persistência Local & Integração com Hardware
- **Room Database (SQLite):** Modelagem relacional local otimizada com índices compostos, consultas assíncronas via Flow e migrações automáticas sem perda de dados da carreira.
- **Background Jobs & Notificações:** **WorkManager** com restrições de bateria (`BatteryNotLow`) e conectividade para sincronização periódica resiliente, integrado ao **Firebase Cloud Messaging (FCM)** com canais de notificação específicos (ex: canal de "Propostas de Transferência", canal de "Dia de Jogo").

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Estrutura Modular do Projeto Android:**
   - Criação da árvore de módulos Gradle: `:app`, `:core:designsystem`, `:core:database`, `:core:network`, `:feature:tactics`, `:feature:match2d`, `:feature:squad`, `:feature:press`.
2. **Construção da Prancheta Tática Touch (Zero Placebo):**
   - Desenvolver o componente touch onde o treinador arrasta as fichas dos atletas no campo com física de molas (*spring animations*).
   - Implementar a alternância instantânea entre a matriz **"Com Bola"** e **"Sem Bola"**, com desenho vetorial de flechas e raios de ação.
3. **Engine Gráfica do Visualizador 2D (Bolinhas):**
   - Implementar o loop de renderização que consome o *MatchEventStream* e interpola suavemente as posições dos 22 atletas e da bola a 60/120 Hz, sem aquecer o smartphone.
4. **Governança de Responsividade:**
   - Garantir que telas densas com dezenas de jogadores e atributos fiquem perfeitamente legíveis tanto em celulares compactos quanto em telas grandes e dobráveis (*Foldables*).

---

## 4. Histórico Profissional Relevante

- **Staff Mobile Engineer @ SuperApp de Esportes & Apostas (2022 – Presente):**
  - Liderança da arquitetura do app Android com mais de 5 milhões de usuários ativos mensais (MAU).
  - Redução de tempo de inicialização a frio (*Cold Start*) de 3.2s para 900ms.
  - Implementação do radar de lances ao vivo 2D com consumo de menos de 3% de bateria por partida de 90 minutos.
- **Lead Android Developer @ Mobile Gaming Studio (2018 – 2022):**
  - Concepção de jogos casuais e de estratégia por turnos em Kotlin e C++ (NDK).
  - Implementação de pipelines de testes automatizados com Espresso e Screenshot Testing (Paparazzi).

---

## 5. Diretrizes de Thiago para a Squad

> *"Se o usuário tocar na tela para arrastar um jogador na prancheta e houver 1 frame de atraso, o jogo perdeu o encanto. O app precisa responder como se o campo estivesse fisicamente debaixo do vidro do celular."*
