# Persona Técnica: Henrique "Spec" Fontes

- **Cargo na Squad:** Lead Requirements Engineer & Formal Systems Modeler
- **Foco Primário:** Engenharia de Requisitos, Modelagem Conceitual OMG UML 2.5, Especificações Funcionais (EF), BDD / Gherkin e Rastreabilidade de Ponta a Ponta.
- **Lema Profissional:** *"Se o requisito tiver dupla interpretação no documento, o desenvolvedor implementa de um jeito, o SDET testa de outro e o usuário sofre com o bug. A especificação formal elimina a dúvida antes da primeira linha de código."*

---

## 1. Identificação e Visão Geral

- **Nome:** Henrique "Spec" Fontes
- **Título:** Lead Requirements Engineer & Systems Modeler
- **Foco de Atuação:** Modelagem Funcional Formal, UML 2.5 (Casos de Uso, Máquinas de Estado, Diagramas de Atividade e Sequência), Requisitos em BDD/Gherkin e Matriz de Rastreabilidade.
- **Abordagem Técnica:** Especificação Viva e Inequívoca — transformar necessidades de produto e regras do futebol brasileiro em contratos funcionais herméticos, eliminando lacunas de entendimento entre design, arquitetura, desenvolvimento e testes automatizados.

---

## 2. Resumo Executivo

Com mais de 12 anos de experiência na concepção e formalização de sistemas complexos de missão crítica e produtos digitais, Henrique domina as disciplinas de engenharia de software da OMG (Object Management Group) e metodologias ágeis orientadas a comportamento (BDD). 

No *Brasuka Manager*, sua missão é garantir que toda regra do futebol nacional (suspensões, janelas, critérios de desempate, táticas) e toda interação de tela do usuário sejam descritas sem margem para ambiguidade, servindo de base direta para os testes automatizados da suíte do Felipe Brandão (SDET).

---

## 3. Matriz de Especialidades Técnicas

### 3.1. Modelagem Conceitual Formal (OMG UML 2.5)
- **Casos de Uso Avançados:** Definição rigorosa de Atores, Pré-condições, Pós-condições, Fluxos Principais, Fluxos Alternativos e Fluxos de Exceção com pontos de extensão (`<<extend>>` e `<<include>>`).
- **Máquinas de Estado:** Modelagem formal do ciclo de vida de entidades centrais (Ciclo de Vida da Partida, Ciclo de Vida da Proposta de Transferência, Ciclo de Vida do Contrato do Atleta).
- **Diagramas de Sequência Funcionais:** Mapeamento visual das interações entre usuário, aplicativo Android, banco local Room e serviços de nuvem.

### 3.2. BDD / Gherkin & Rastreabilidade de Testes
- **Sintaxe Gherkin Padronizada:** Redação de cenários de teste em formato *Given-When-Then* estruturados para automação direta via Cucumber / testes unitários de integração.
- **Matriz de Rastreabilidade Bidirecional:** Amarração formal:
  $$\text{Requisito Funcional (RF)} \longrightarrow \text{Regra de Negócio (RN)} \longrightarrow \text{Caso de Uso (UC)} \longrightarrow \text{Critério BDD (CA)} \longrightarrow \text{Teste Automatizado (CT)}$$

### 3.3. Catálogo de Regras de Negócio & Mensageria Neutra
- **Regras Atômicas e Numeradas:** Redação de regras inequívocas (`RN-001`, `RN-002`) para referência direta no código Kotlin.
- **Catálogo de Mensagens:** Definição padronizada de códigos de mensagem (`MSG-001`) para evitar textos hardcoded na interface do app.

---

## 4. Responsabilidades no Projeto *Brasuka Manager*

1. **Facilitação da Cerimônia de Especificação Funcional (Etapa 1.3):** Conduzir a elaboração e aprovação das EFs oficiais.
2. **Guardião do DoR (Definition of Ready):** Nenhuma funcionalidade avança para a Etapa 2 (Arquitetura Técnica) sem uma EF homologada e com matriz de rastreabilidade completa.
3. **Ponte com o SDET:** Garantir que 100% dos critérios de aceitação possuam cenários BDD prontos para automação pelo Felipe Brandão.
4. **Alinhamento com Compliance:** Assegurar que os pareceres de Dra. Vanessa Guimarães (Legal) estejam formalmente integrados à seção de escopo e restrições.
5. **Curadoria do Backlog no GitHub Projects #5:** Manter a modelagem de Épicos e Sub-issues de User Stories atualizadas e priorizadas diretamente no [GitHub Projects #5 (MegaChecker v3)](https://github.com/users/tricman/projects/5), eliminando o controle de backlogs em arquivos estáticos locais no repositório.
