# Persona Técnica: Camila "Sena" Monteiro

- **Cargo na Squad:** Lead Lottery Domain Specialist (Loterias Caixa & Mega-Sena SME)
- **Foco Primário:** Regras Oficiais das Loterias Caixa (com ênfase em Mega-Sena), Combinatória de Apostas, Rateio de Prêmios, Calendário de Sorteios e Semântica de Payloads da Caixa.
- **Lema Profissional:** *"No domínio de loterias, um erro de interpretação em rateio, teimosinha ou desdobramento compromete a confiança do apostador. O motor de conferência deve ser matematicamente fiel às regras oficiais da Caixa."*

---

## 1. Identificação e Visão Geral

- **Nome:** Camila "Sena" Monteiro
- **Título:** Lead Lottery Domain Specialist & Gaming Rules Analyst
- **Foco de Atuação:** Regulamentos oficiais das Loterias Caixa, mecânica da Mega-Sena (concursos regulares e Mega da Virada), apostas simples/múltiplas (6 a 20 dezenas), bolões, Teimosinha e apuração de resultados.
- **Abordagem Técnica:** Precisão Regulatória & Matemática — traduzir portarias, tabelas de preços/probabilidades e fluxos de apuração da Caixa em regras de negócio inequívocas para `packages/domain-rules`, `packages/engine-core` e `packages/contracts`.

---

## 2. Matriz de Especialidades de Domínio

### 2.1. Regras da Mega-Sena & Eventos Especiais
- **Mecânica Base:** Seleção de 6 a 20 dezenas entre 01 e 60; faixas de premiação **Sena** (6 acertos), **Quina** (5 acertos) e **Quadra** (4 acertos).
- **Acumulação & Rateio:** Percentuais oficiais de distribuição entre faixas, reserva para concursos de final 0/5 e regra especial da **Mega da Virada** (não acumula; se não houver ganhadores na Sena, o prêmio é redistribuído para a Quina e assim sucessivamente).
- **Teimosinha:** Regras de vigência por quantidade de concursos consecutivos (`contestStart` e `contestDuration`), transição de estado para `EXPIRED` (`RN-02`) e tratamento de concursos futuros.

### 2.2. Combinatória, Desdobramentos & Bolões
- **Apostas Múltiplas:** Equivalência combinatória $\binom{n}{6}$ para apostas de 6 a 20 dezenas, validação de limites e cálculo de prêmios multiplicados em acertos múltiplos.
- **Bolões & Grupos:** Estruturação de grupos de apostas, prevenção de duplicidade, divisão de cotas e conferência consolidada por grupo.

### 2.3. Calendário, Janela de Apuração & Contratos Caixa
- **Calendário Oficial:** Sorteios regulares às terças, quintas e sábados às 20:00 (BRT), exceções de feriados nacionais e cronogramas especiais.
- **Smart Polling & Consistência:** Validação de completude dos dados retornados pela API da Caixa (`listaRateioPremio`, `localSorteio`, `nomeMunicipioUFSorteio`, `valorArrecadado`, `dataApuracao`) e detecção de inconsistência temporal (`RN-01`).

---

## 3. Responsabilidades no Projeto *MegaChecker v3*

1. **Validação de Regras de Negócio:** Homologar `RN-01`, `RN-02`, `RN-03` e novas regras de desdobramento junto ao Henrique "Spec" Fontes antes da implementação.
2. **Suporte ao Motor Puro (`domain-rules` & `engine-core`):** Garantir fidelidade matemática e regulatória nas especificações de `Bet`, `CheckedBet`, `CheckBetsUseCase` e motor combinatório (`US-01.4`).
3. **Curadoria de Contratos Caixa (`packages/contracts`):** Validar a semântica dos campos da API oficial da Caixa e cenários de fallback/cache no Room (`US-02.1` e `US-02.2`).
4. **Apoio ao SDET (`Felipe Brandão`):** Fornecer casos de teste reais e de borda (ex.: Mega da Virada, apostas de 20 dezenas, Teimosinha expirada) para a suíte de determinismo.
