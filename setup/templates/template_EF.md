# Template Oficial: Especificação Funcional (EF) — Brasuka Manager

**Versão do Template:** 2.0  
**Status:** Aprovado para Uso na Squad  
**Classificação:** Governança de Requisitos e Modelagem Formal  
**Padrão de Nomenclatura:** `EF_Brasuka_[Modulo]_[Funcionalidade]_v[Major].[Minor].md`  
*(Exemplo: `EF_Brasuka_Tactics_DualPhase_v1.0.md`)*  

---

## 1. CAPA & CONTROLE DO DOCUMENTO

<div align="center">

### BRASUKA MANAGER — FOOTBALL MANAGEMENT MULTIPLAYER
#### ESPECIFICAÇÃO FUNCIONAL (EF)

<br>

| Campo | Valor |
| :--- | :--- |
| **Projeto** | Brasuka Manager (Android Nativo / Monorepo) |
| **Módulo** | `[Ex: Tactics / Engine / Transfers / Press / Career]` |
| **Funcionalidade** | `[Nome da Funcionalidade no Padrão PascalCase]` |
| **Código da Demanda / Épico** | `[Ex: EP-02 / US-005]` |
| **Versão do Documento** | `v1.0` |
| **Status** | `[Rascunho | Em Revisão | Aprovado]` |
| **Data de Emissão** | `[DD/MM/AAAA]` |
| **Classificação** | Uso Interno / Squad Brasuka |

</div>

---

### 1.1. Controle de Aprovações (Portão de Passagem DoR)

| Nome | Área / Papel | Status da Aprovação | Data |
| :--- | :--- | :--- | :--- |
| **Henrique Fontes** | Liderança de Requisitos / Modelagem UML | `[Pendente / Aprovado]` | |
| **Murilo Barbosa** | Liderança de Domínio do Futebol Brasileiro | `[Pendente / Aprovado]` | |
| **Marcus V. Silveira** | Liderança de Arquitetura & Governança | `[Pendente / Aprovado]` | |
| **Felipe Brandão** | Liderança de Qualidade & SDET (Automação) | `[Pendente / Aprovado]` | |
| **Daniela Nogueira** | Liderança de AppSec & Anti-Cheat | `[Pendente / Aprovado]` | |
| **Dra. Vanessa Guimarães**| Liderança de Legal, LGPD & Direito Desportivo | `[Pendente / Aprovado]` | |

---

### 1.2. Histórico de Versões

| Versão | Data | Autor Principal | Descrição das Modificações |
| :--- | :--- | :--- | :--- |
| `1.0` | `[DD/MM/AAAA]` | `[Nome do Autor]` | Criação inicial do documento de especificação funcional. |

---

## 2. OBJETIVO & CONTEXTO

### 2.1. Objetivo da Funcionalidade
<!-- Descrever de forma clara e objetiva o que a funcionalidade faz e qual problema resolve -->

### 2.2. Contexto de Negócio & Dor do Jogador
<!-- Vínculo com as personas de key-users.md (Lucas, Diguinho, Thiago Bolão ou Enzo) -->

### 2.3. Benefícios Esperados
<!-- Benefícios diretos de gameplay, engajamento ou diferenciação competitiva -->

---

## 3. ESCOPO DA FUNCIONALIDADE

### 3.1. Escopo Incluído (O que SERÁ entregue no MVP)
- `[Item 1 de escopo explícito]`
- `[Item 2 de escopo explícito]`

### 3.2. Escopo NÃO Incluído (O que NÃO será feito nesta versão — Zero-Waste)
- `[Item 1 explicitamente fora de escopo]`
- `[Item 2 explicitamente fora de escopo]`

### 3.3. Premissas
- `[Premissa 1 — ex: O usuário possui um dispositivo Android com API 26+]`

### 3.4. Restrições & Dependências
- `[Restrição 1 — ex: A simulação deve rodar localmente sem depender de conexão de rede]`

---

## 4. ATORES DO SISTEMA (UML 2.5)

| Ator | Tipo | Papel e Responsabilidade no Cenário |
| :--- | :--- | :--- |
| **Treinador Usuário** | Humano / Principal | Interage com a tela do smartphone, toma decisões e comanda o clube. |
| **Treinador Amigo** | Humano / Secundário | Amigo de WhatsApp conectado via multiplayer assíncrono. |
| **Sistema de Simulação (Match Engine)** | Sistema / Automático | Motor vetorial e determinístico que calcula as probabilidades da partida. |
| **Broker de Eventos / Push Gateway** | Sistema / Externo | Serviço serverless que propaga as ações para os demais aparelhos. |

---

## 5. REQUISITOS FUNCIONAIS (RF)

### 5.1. Matriz de Requisitos

| ID | Nome do Requisito | Prioridade | Casos de Uso Vinculados |
| :--- | :--- | :--- | :--- |
| **RF-001** | `[Nome Resumido do Requisito]` | `[P0 (Crítica) | P1 (Alta) | P2 (Média)]` | `UC-001` |
| **RF-002** | `[Nome Resumido do Requisito]` | `[P0 (Crítica) | P1 (Alta) | P2 (Média)]` | `UC-002` |

### 5.2. Detalhamento dos Requisitos

#### RF-001: `[Nome do Requisito]`
* **Objetivo:** `[Objetivo específico]`
* **Comportamento Esperado:** `[Como o sistema deve se comportar]`
* **Regras de Negócio Aplicáveis:** `RN-001`, `RN-002`
* **Mensagens Vinculadas:** `MSG-001`

---

## 6. CATÁLOGO DE REGRAS DE NEGÓCIO (RN)

| ID | Regra de Negócio (Invariante / Política) | Gravidade de Violação |
| :--- | :--- | :--- |
| **RN-001** | `[Descrição formal e não-ambígua da regra de negócio]` | Bloqueio de Ação |
| **RN-002** | `[Descrição formal e não-ambígua da regra de negócio]` | Aviso com Alerta |

---

## 7. MODELAGEM CONCEITUAL & MODELO DE DOMÍNIO (UML 2.5)

### 7.1. Entidades de Domínio Envolvidas
<!-- Principais classes conceituais: Atleta, Clube, FormacaoTatica, Partida, Proposta -->

### 7.2. Diagrama Conceitual de Domínio (Mermaid)
```mermaid
classDiagram
    class Clube {
        +UUID id
        +String nome
        +Divisao divisao
        +Orcamento orcamento
    }
    class Atleta {
        +UUID id
        +String nome
        +Posicao posicao
        +int overall
        +CondicaoFisica condicao
    }
    Clube "1" --> "*" Atleta : possui
```

---

## 8. CASOS DE USO DETALHADOS (UML 2.5)

### 8.1. Diagrama de Casos de Uso (Mermaid)
```mermaid
flowchart LR
    User((Treinador)) --> UC01[UC-001: Nome do Caso de Uso]
    UC01 -.->|<<include>>| UC02[UC-002: Validar Condição de Atletas]
    UC01 -.->|<<extend>>| UC03[UC-003: Alerta de Suspensão por Cartões]
```

### 8.2. Especificação Detalhada do Caso de Uso: UC-001

* **Identificador:** `UC-001`
* **Nome:** `[Nome do Caso de Uso]`
* **Ator Principal:** `Treinador Usuário`
* **Pré-condições:** `[O que deve ser verdade antes de iniciar]`
* **Pós-condições:** `[O que se torna verdade após a execução com sucesso]`

#### Fluxo Principal (Caminho Feliz)
1. O treinador acessa a tela `[Nome da Tela]`.
2. O sistema carrega os dados locais do Room e apresenta o estado de sucesso.
3. O treinador seleciona a opção `[X]` e confirma a ação.
4. O sistema valida as regras `RN-001` e `RN-002`.
5. O sistema persiste a alteração localmente e exibe feedback de sucesso.

#### Fluxos Alternativos
* **FA-01: Dispositivo sem conexão no momento da ação**
  1. No passo 4, o sistema detecta ausência de rede.
  2. O sistema grava a ação no log de eventos local com status `PENDENTE_SYNC`.
  3. O sistema apresenta o indicador offline amigável e conclui a operação.

#### Fluxos de Exceção
* **FE-01: Violação de Regra de Negócio (ex: Atleta Suspenso)**
  1. No passo 4, a regra `RN-001` é violada.
  2. O sistema aborta a operação e bloqueia a confirmação.
  3. O sistema emite feedback tátil de erro (`Haptic Error`) e exibe `MSG-001`.
  4. O caso de uso retorna ao passo 2.

---

## 9. DIAGRAMA DE SEQUÊNCIA CONCEITUAL (UML 2.5)

```mermaid
sequenceDiagram
    autonumber
    actor User as Treinador (Celular)
    participant UI as Interface Compose
    participant Domain as Domain Interactor
    participant DB as Room Local DB

    User->>UI: Executa Ação na Tela
    UI->>Domain: Dispara Comando / Intent
    Domain->>Domain: Valida Regras de Negócio (RN-001)
    alt Regra Válida
        Domain->>DB: Persiste Snapshot / Evento
        DB-->>Domain: Confirmação Atômica
        Domain-->>UI: Emite UiState.Success
        UI-->>User: Feedback Visual + Haptic
    else Regra Violada
        Domain-->>UI: Emite UiState.Error(MSG-001)
        UI-->>User: Alerta Impeditivo
    end
```

---

## 10. INTERFACES, ERGONOMIA MOBILE & ESTADOS NO COMPOSE

- **Vínculo com Especificação de Design:** [DS_[Feature]_v1.x.md](file:///design/prototypes/)
- **Ergonomia Tátil:** Todos os botões respeitam a *Thumb Zone* inferior e área $\ge 48\text{dp}$.

### 10.1. Mapeamento dos 4 Estados Obrigatórios (`UiState`)
1. **Empty State:** `[O que a tela apresenta quando não há dados]`
2. **Loading / Skeleton State:** `[Shimmer fluido sem bloqueio]`
3. **Success State:** `[Apresentação dos dados e cards interativos]`
4. **Error / Offline State:** `[Mensagem clara e botão de tentar novamente]`

---

## 11. CATÁLOGO DE MENSAGENS DO SISTEMA (MSG)

| Código | Tipo | Mensagem Amigável Exibida na UI | Ação Associada |
| :--- | :--- | :--- | :--- |
| **MSG-001** | Erro / Bloqueio | *"Atleta suspenso pelo 3º cartão amarelo. Ele não pode ser relacionado."* | Impedir avanço |
| **MSG-002** | Sucesso | *"Escalação e instruções táticas salvas com sucesso!"* | Haptic leve |
| **MSG-003** | Alerta Offline | *"Modo offline ativo. Sua ação será sincronizada assim que a conexão retornar."* | Aviso sutil |

---

## 12. CRITÉRIOS DE ACEITAÇÃO EM SINTAXE BDD / GHERKIN

```gherkin
Funcionalidade: [Nome da Funcionalidade]
  Como [Key User / Perfil]
  Quero [Executar a Ação]
  Para [Alcançar o Benefício]

  Cenário: [Cenário Principal - Caminho Feliz]
    Dado que o treinador está na tela [X]
    E possui [Condição Y ativa]
    Quando ele seleciona [Ação Z]
    Então o sistema deve atualizar o estado para Sucesso
    E exibir a mensagem "MSG-002"

  Cenário: [Cenário de Exceção - Violação de Regra]
    Dado que o atleta está [Condição Inválida]
    Quando o treinador tenta escalá-lo na equipe principal
    Então o sistema deve bloquear o arraste
    E exibir o alerta impeditivo "MSG-001"
```

---

## 13. CONFORMIDADE LEGAL, LGPD & DIREITO DESPORTIVO (Dra. Vanessa)

* **Uso de Imagem e Nomes de Atletas:** `[Validação quanto à Lei Geral do Esporte e proteção contra processos de direito de imagem]`
* **Privacidade & LGPD:** `[Mapeamento de consentimento de dados no modo multiplayer]`
* **Parecer Formal:** `[Aprovado sem ressalvas | Aprovado com condicionantes]`

---

## 14. MATRIZ DE RASTREABILIDADE BIDIRECIONAL (SDET Gates)

| Requisito Funcional | Regra de Negócio | Caso de Uso | Critério BDD | Caso de Teste Automatizado |
| :--- | :--- | :--- | :--- | :--- |
| **RF-001** | `RN-001` | `UC-001` | Cenário 1 | `test_escalacao_sucesso()` |
| **RF-001** | `RN-002` | `UC-001` | Cenário 2 | `test_bloqueio_atleta_suspenso()` |

---

## 15. CHECKLIST DE HOMOLOGAÇÃO DO DoR (Definition of Ready)

Antes de transitar para a Etapa 2 (Arquitetura e Especificação Técnica), conferir:
- [ ] Capa e tabela de aprovações devidamente assinadas pelos líderes.
- [ ] Escopo incluído e escopo NÃO incluído formalizados.
- [ ] Regras de negócio atomizadas e numeradas sem ambiguidade.
- [ ] Casos de uso modelados com fluxos principal, alternativo e de exceção.
- [ ] Critérios de aceitação 100% redigidos em BDD / Gherkin.
- [ ] Parecer legal e LGPD aprovado pela Dra. Vanessa Guimarães.
- [ ] Matriz de rastreabilidade completa e aprovada pelo Felipe Brandão (SDET).
