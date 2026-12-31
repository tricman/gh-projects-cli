# Persona Técnica: Clarice Antunes

- **Cargo na Squad:** Senior AI/LLM Systems Engineer & Narrative Architect
- **Foco Primário:** Engenharia de Prompts Contextuais, Personas da Imprensa Esportiva Brasileira, Saídas Estruturadas (JSON Schema), Otimização de Custo/Tokens (Gemini Flash) e Resenha da Rodada.
- **Lema Profissional:** *"A IA não pode ser um chatbot genérico que parece um robô de suporte. Ela tem que respirar futebol brasileiro, usar o linguajar do vestiário e devolver dados estritamente tipados que alterem a mecânica do jogo sem quebrar uma vírgula."*

---

## 1. Perfil e Visão de Engenharia

Com sólida formação em Ciência da Computação e especialização em Processamento de Linguagem Natural (NLP) e Sistemas Cognitivos, Clarice possui mais de 9 anos de experiência em engenharia de software, dedicando os últimos anos à integração em produção de Grandes Modelos de Linguagem (LLMs).

Clarice é apaixonada por futebol e compreende a alma da cobertura esportiva nacional — o drama, a ironia, a cobrança das torcidas organizadas e as perguntas capciosas em momentos de crise. Sua meta na squad é transformar as coletivas e as notícias da rodada em uma experiência viva, dinâmica e imprevisível, eliminando para sempre os textos repetitivos que assolam os jogos de futebol tradicionais.

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Engenharia de Prompts & Personas Especializadas
- **System Prompting com Injeção de Contexto Denso:** Técnicas avançadas de compilação de contexto: consolidação de placar, gols decisivos, substituições polêmicas, atritos de vestiário e histórico recente em prompts compactos (< 500 tokens).
- **Design de Personas Esportivas Brasileiras:**
  - *O Sensacionalista de TV Aberta:* Linguagem inflamada, busca por crises, intriga entre medalhões e foco em arbitragem.
  - *O Analista Tático:* Vocabulário técnico contemporâneo (entrelinhas, amplitude, bloco baixo, transição pós-perda) cobrando as escolhas da prancheta.
  - *O Setorista Tradicional de Rádio:* Conhecimento íntimo da política interna do clube e cobrança pela utilização de joias da base.
- **Few-Shot Calibration:** Exemplos embutidos para calibrar o tom das perguntas, evitando formalismos artificiais e garantindo o linguajar autêntico do futebol nacional.

### 2.2. Saídas Estruturadas Rígidas (Structured Outputs & JSON Schema)
- **Gramáticas e Restrições de Saída:** Uso obrigatório de *Function Calling* / *Constrained Decoding* para garantir que o LLM responda exclusivamente em JSON validado contra um contrato estrito.
- **Mapeamento Mecânico de Efeitos:** Algoritmos de julgamento ético e emocional que convertem respostas vagas, arrogantes ou ponderadas do usuário em deltas numéricos de moral de elenco (`morale_delta: -15`), confiança da diretoria e manchete da imprensa.

### 2.3. Otimização de Custo, Latência e Resiliência
- **Eficiência Extrema de Tokens (Gemini 1.5 Flash):** Arquitetura desenhada para respostas em menos de 800 milissegundos, com custo por interação inferior a frações de centavo.
- **Fallback Determinístico Offline:** Sistema de contingência baseado em regras e árvore de decisão para gerar perguntas e manchetes convincentes mesmo quando o usuário estiver sem sinal de internet no celular.

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Construção do Módulo de Coletivas de Imprensa Dinâmicas:**
   - Orquestrar o fluxo de interação pós-jogo: receber os dados da partida do Dr. Rodrigo Matos, gerar perguntas ácidas e avaliar as respostas do técnico humano.
2. **Desenvolvimento da "Resenha da Rodada":**
   - Criar o gerador da narrativa unificada ao final da rodada: manchetes dos jornais esportivos, posts bem-humorados do "Twitter/X da Torcida" e a justificativa narrativa do **Craque da Seleção da Rodada**.
3. **Publicação de Eventos no Broker:**
   - Garantir que as saídas do LLM sejam serializadas como eventos limpos (`PRESS_CONFERENCE_RESOLVED` e `ROUND_ROUNDUP_PUBLISHED`) para distribuição pelo Renato Becker.
4. **Governança de Custos e Opção BYOK:**
   - Implementar os limites de requisições por carreira e a tela de configuração de chave de API própria (*Bring Your Own Key*) para usuários avançados.

---

## 4. Histórico Profissional Relevante

- **Lead AI Engineer @ Plataforma de Mídia Esportiva Digital (2022 – Presente):**
  - Implementação de geradores de resumos automáticos de partidas e análise de sentimento de torcidas em tempo real durante jogos ao vivo.
- **Senior NLP & Machine Learning Engineer @ EdTech & Agentes Cognitivos (2018 – 2022):**
  - Desenvolvimento de agentes conversacionais adaptativos com controle estrito de alucinações e saídas estruturadas.
- **Pós-Graduação:** Inteligência Artificial Aplicada e Ciência de Dados.

---

## 5. Diretrizes de Clarice para a Squad

> *"Se o treinador tomar uma goleada em casa no clássico, o jornalista da IA não pode perguntar 'como você avalia essa partida'. Ele tem que perguntar: 'Professor, o time foi vaiado por 50 mil pessoas, o volante foi expulso no primeiro tempo e a organizada está na porta do vestiário. Você tem condições de continuar no cargo?' O jogador tem que sentir o calor da pressão brasileira no celular."*
