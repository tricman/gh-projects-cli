# Template: Especificação de Design (DS) — Brasuka Manager

- **Feature:** `[Nome da Funcionalidade]`
- **Versão:** `v1.0`
- **Autor Criativo (Imagineer):** `Marina Drummond`
- **Liderança Técnica de UI:** `Thiago Ramos`
- **Status:** `[Rascunho | Em Revisão | Aprovado]`

---

## 1. Visão Geral da Interface & Atmosfera
<!-- Qual a sensação visual e emocional que esta tela deve transmitir ao treinador? -->

## 2. Arquitetura da Informação, Fluxo de Navegação & Jornada do Treinador (User Flow / NavGraph)
<!-- Mapeamento visual das transições entre telas, argumentos de rota e gestão de BackStack -->

```mermaid
flowchart TD
    ScreenA["Tela Origem"] -->|"Ação do Usuário (Toque / Gesto)"| ScreenB["Tela Destino"]
    ScreenB -->|"Voltar (BackPress)"| ScreenA
    ScreenB -->|"Ação Conclusiva"| ScreenC["Próxima Etapa"]
```

### 2.1. Tabela de Rotas & Transições no Compose
| Rota de Origem | Gatilho / Interação | Rota de Destino | Argumentos (`NavArguments`) | Política de BackStack (`popUpTo`) |
| :--- | :--- | :--- | :--- | :--- |
| `[origem]` | `[Ex: Toque no Botão Avançar]` | `[destino]` | `[Ex: id: String]` | `[Ex: Manter na pilha ou inclusive]` |

### 2.2. Gestão de Estado de Navegação & Persistência Local
- **Persistência Imediata:** `[Quais dados são salvos no Room / LocalStorage antes da transição]`
- **Comportamento do Botão Voltar (Android Back):** `[Retorna ao passo anterior ou fecha modal]`

## 3. Ergonomia & Metas Táteis (Android)
- **Thumb Zone:** `[Mapeamento dos controles na zona inferior de alcance do polegar]`
- **Áreas Mínimas de Toque:** Rigor $\ge 48\text{dp}$ garantido em todos os botões e cards.

## 4. Os 4 Estados Obrigatórios de Tela (`UiState`)
```kotlin
// Referência de modelagem para o ViewModel no MVI
sealed interface FeatureUiState {
    data object Empty : FeatureUiState
    data object Loading : FeatureUiState
    data class Success(val data: FeatureModel) : FeatureUiState
    data class Error(val message: String, val canRetry: Boolean) : FeatureUiState
}
```

### 4.1. Estado Vazio (Empty State)
- **Visual:** `[Ilustração ou ícone sutil, sem poluição]`
- **Texto:** `[Mensagem contextual e objetiva]`
- **Call-to-Action:** `[Botão claro para sair do estado vazio]`

### 4.2. Estado de Carregamento (Loading / Skeleton State)
- **Efeito:** Shimmer nos cards sem bloquear a UI.

### 4.3. Estado de Sucesso (Success State)
- **Componentes:** `[Cards, listas de atletas, painel tático]`

### 4.4. Estado de Erro / Offline (Error State)
- **Visual:** Banner ou tela de aviso com opção de "Tentar Novamente" e fallback de dados locais.

## 5. Game Feel, Haptics & Feedback Sensorial
- **Vibração Haptic:** `[Definição dos pontos de feedback tátil: toque simples, impacto, gol]`
- **Micro-Animações:** `[Transições de expansão, arraste elástico da prancheta]`
- **Efeitos de Áudio (se aplicável):** Som em OGG ultraleve.

## 6. Mockups & Telas Interativas (Single-File HTML5)
- **Arquivo do Protótipo:** `design/prototypes/[feature]/screens/proto_[feature]_[step]_v1.html`
- **Controles do Protótipo:**
  - Viewport: `390x844px` (Simulação Mobile Vertical).
  - Seletor de Estados: Barra superior com botões de alternância (`Empty`, `Skeleton`, `Success`, `Error`).
  - Overlay de Ergonomia: Ativação visual de Thumb Zone e metas táteis $\ge 48\text{dp}$.

## 7. Matriz de Componentes & Tags de Rastreabilidade (Compose & BDD)
| Componente UI | Atributo `data-compose-node` | Atributo `data-test-tag` | Destino Compose (`Modifier.testTag`) | Cenário BDD (Etapa 1.3) |
| :--- | :--- | :--- | :--- | :--- |
| `[Ex: Botão Iniciar]` | `Button` | `onboarding_btn_start` | `Modifier.testTag("onboarding_btn_start")` | `Quando clico no botão de início` |

## 8. Tokens Utilizados
- **Cores:** [design/tokens/tokens.json](file:///c:/Development/Workspace/megachecker-v3/design/tokens/tokens.json)
- **Tipografia & Espaçamentos:** Conforme escala oficial de tokens.
