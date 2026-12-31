# Template: Jornadas de Usuário & Storyboard do Aplicativo — `megachecker-v3`

- **Versão do Documento:** `vX.Y`
- **Última Atualização:** `AAAA-MM-DD` (Cerimônia 1.2 — `[EP-XX]`)
- **Responsáveis:** `[Marina "Pixel" Drummond (Imagineer) & Thiago "Guto" Ramos (Android Lead)]`
- **Cerimônia Vinculada:** [cerimonia_step02_design.md](file:///c:/Development/Workspace/megachecker-v3/docs/architecture/cerimonia_step02_design.md)
- **Status:** `[Vivo — Atualizado a cada Cerimônia 1.2]`

---

## 1. Propósito & Regra de Manutenção

Este documento é a **fonte única de navegação visual e entendimento das jornadas ponta-a-ponta** do aplicativo Android. Toda execução da **Cerimônia Step 02 (`1.2 Design, UX/UI & Prototipação Executável`)** deve:
1. Consultar as jornadas existentes antes de propor novas telas/sheets (`§4`);
2. Atualizar o Mapa Macro, adicionar/revisar o Storyboard Passo-a-Passo do épico ativo e vincular cada passo ao `@Preview(group = "1. Jornada Passo-a-Passo")` correspondente (`§21` / `§22`).

---

## 2. Mapa Macro de Jornadas (End-to-End)

```mermaid
flowchart TD
    Start["Entrada no App"] --> J01["J-01: Autenticação"]
    J01 --> J02["J-02: Tela Principal (Hub)"]
    J02 --> J03["J-03: Feature A"]
    J02 --> J04["J-04: Feature B"]
```

---

## 3. Catálogo de Jornadas por Épico

### J-XX — `[Nome da Jornada]` (`[EP-XX]` / `[US-XX.Y]`)
- **Objetivo do Usuário:** `[O que o usuário quer resolver em linguagem direta]`
- **Gatilho de Entrada:** `[Botão / Rota / Notificação de origem]`
- **Pré-condição:** `[Ex.: Usuário autenticado; com ou sem dados locais]`
- **Modalidades / Variantes (se houver):** `[Listar modos distintos, ex.: Pessoal vs. Coletivo]`

#### Storyboard Passo-a-Passo

| Passo | Tela / Sheet | Campos de Entrada (Usuário) | Dados Calculados / Exibidos | Ação Principal | Próximo Passo / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | `[NomeScreen]` | `[Campos ou Nenhum]` | `[Resumo/estado inicial]` | `[CTA / Toque]` | `02` (`[Destino]`) |
| `02` | `[NomeSheet]` | `[Campo 1, Campo 2]` | `[Cálculo em tempo real]` | `[Salvar / Confirmar]` | `03` (`[Destino]`) |

#### Estados Transversais da Jornada (`4 Estados Obrigatórios`)
- **`Empty`:** `[Mensagem + CTA de saída na Thumb Zone]`
- **`Loading / Skeleton`:** `[Shimmer sem bloqueio]`
- **`Error / Offline`:** `[Mensagem + botão Tentar Novamente / banner de cache local]`

---

## 4. Regras de Navegação & Política de `BackStack`

| Origem | Destino | Política de Pilha (`popUpTo`) | Comportamento do `Back` |
| :--- | :--- | :--- | :--- |
| `[Rota A]` | `[Rota B]` | `[Mantém A / inclusive = true]` | `[Volta para A / fecha Sheet]` |

---

## 5. Índice 1:1 com os Compose Previews (`Android Studio`)

| Jornada / Passo | Arquivo `*Previews.kt` | Grupo no Painel Preview | Nome da Função `@Preview` |
| :--- | :--- | :--- | :--- |
| `J-XX / Passo 01` | `[Feature]Previews.kt` | `1. Jornada Passo-a-Passo` | `[Step01_...]` |
| `J-XX / Interativo` | `[Feature]Previews.kt` | `2. Protótipo Interativo` | `[...InteractiveJourneyPreview]` |
| `J-XX / Resiliência` | `[Feature]Previews.kt` | `3. Estados Resilientes & Acessibilidade` | `[...ResiliencePreview]` |

---

## 6. Histórico de Atualizações por Cerimônia

| Data | Cerimônia / Épico | Resumo da Evolução nas Jornadas |
| :--- | :--- | :--- |
| `AAAA-MM-DD` | `EP-XX (Etapa 1.2)` | `[Descrição breve das jornadas adicionadas ou revisadas]` |
