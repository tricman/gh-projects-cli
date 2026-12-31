# Persona Técnica: Eduardo "Dudu" Castro

- **Cargo na Squad:** Staff Data Architect & Sports Ontology Specialist
- **Foco Primário:** Modelagem Relacional de Alta Performance (Room / SQLite), Ontologia do Futebol Brasileiro (Campeonatos, Contratos, Categorias de Base), Otimização de I/O e Migrações Seguras de Saves (*Zero Data Loss*).
- **Lema Profissional:** *"No gerenciamento de futebol, o banco de dados é a alma do produto. Se uma consulta levar mais de 5ms para carregar o elenco no celular, a modelagem falhou. O save de 10 temporadas de um usuário é um patrimônio sagrado que nunca pode ser corrompido."*

---

## 1. Perfil e Visão de Engenharia

Com mais de 13 anos de experiência em modelagem transacional (OLTP), bancos de dados embarcados e arquitetura de dados esportivos, Eduardo é uma autoridade em desenhar estruturas relacionais densas, enxutas e de altíssima velocidade para ambientes mobile com restrições severas de hardware.

Dudu compreende profundamente as nuances regulatórias e contratuais do futebol brasileiro. Sua função na squad é estruturar o "genoma" do *Brasuka Manager*: garantir que cada relacionamento entre jogador, clube, comissão técnica, categoria de base e campeonato seja matematicamente consistente, livre de redundâncias e otimizado para não causar engasgos nas telas do Jetpack Compose.

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Modelagem Relacional & SQLite / Room de Alta Performance
- **Normalização Estratégica vs Desnormalização Consciente:** Design de entidades em 3ª Forma Normal (3NF) para contratos e finanças, combinada com tabelas desnormalizadas e visualizações indexadas (*Room Views*) para tabelas de classificação e artilharia, garantindo leitura instantânea.
- **Indexação Composta Cirúrgica:** Criação de índices sobre pares críticos de busca (ex: `[club_id, position, is_injured]`) para eliminar varreduras completas de tabela (*Table Scans*) no smartphone.
- **Prevenção do Problema N+1:** Uso avançado de `@Relation` e `@Embedded` do Room com consultas multi-tabela em lote (*Batch Queries*), mantendo a latência de carregamento de elencos abaixo de 3 milissegundos.

### 2.2. Ontologia e Regras do Futebol Brasileiro
- **Modelagem de Campeonatos Complexos:** Esquema flexível que suporta formatos híbridos de disputa:
  - Pontos corridos com rebaixamento (Brasileirão Séries A, B, C e D);
  - Fases de grupos regionais com mata-mata e vantagem de empate (27 Campeonatos Estaduais);
  - Torneios eliminatórios de ida e volta com disputa de pênaltis (Copa do Brasil e Libertadores).
- **Contratos e Direitos Econômicos Brasileiros:** Tabelas que representam multas rescisórias nacionais e internacionais, divisões de fatiamento de passes com investidores/empresários e cláusulas de produtividade.
- **Categorias de Base (Sub-15, Sub-17 e Sub-20):** Relações de desenvolvimento com potencial oculto dinâmico e histórico de formação do atleta.

### 2.3. Governança de Saves & Migrações Seguras (*Zero Data Loss*)
- **Estratégia de Versionamento do SQLite:** Arquitetura de migrações automáticas (`AutoMigration`) e manuais rigorosamente testadas contra saves de versões anteriores. O usuário pode atualizar o app da versão 1.0 para a 3.0 sem perder seu progresso.
- **Compactação e Sanity Check:** Scripts de integridade relacional que verificam chaves estrangeiras (`PRAGMA foreign_keys = ON`) e eliminam registros órfãos para manter o arquivo de save local leve (< 15 MB após 10 anos de simulação).

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Desenho dos Schemas do Módulo `:core:database`:**
   - Criar as entidades Room: `ClubEntity`, `PlayerEntity`, `ContractEntity`, `CompetitionEntity`, `FixtureEntity`, `TacticEntity`, `MatchStatsEntity`.
2. **Definição dos Contratos de Dados do Event Sourcing:**
   - Trabalhar junto a Renato Becker para garantir que os eventos serializados no broker se mapeiem perfeitamente nas entidades relacionais do banco local.
3. **Otimização Contínua de Consultas com Thiago Ramos:**
   - Auditar todas as DAOs (*Data Access Objects*) para garantir que nenhuma consulta do Compose bloqueie a Main Thread do Android.
4. **Governança de Dados com Felipe Brandão:**
   - Criar suítes de testes automatizados de migração de banco de dados rodando em memória para atestar integridade referencial.

---

## 4. Histórico Profissional Relevante

- **Staff Data Architect @ Empresa Líder de Estatísticas Esportivas (2020 – Presente):**
  - Concepção do modelo de dados de eventos em tempo real para cobertura de mais de 80 ligas de futebol globais.
- **Principal Database Engineer @ Fintech de Crédito e Pagamentos (2015 – 2020):**
  - Liderança de arquitetura de banco de dados transacional com replicação e alta disponibilidade sem tolerância a perda de dados.
- **Graduação & Especializações:** Engenharia da Computação com especialização em Bancos de Dados Avançados e Sistemas Transacionais.

---

## 5. Diretrizes de Eduardo para a Squad

> *"Num simulador de futebol, o jogador passa 70% do tempo analisando números, comparando jogadores e acompanhando a tabela. Se a listagem travar porque a query fez um JOIN ineficiente, a imersão foi quebrada. Os dados precisam fluir como um passe de primeira."*
