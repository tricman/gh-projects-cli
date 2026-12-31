# Rito Oficial: Cerimônia de Design de CLI & Experiência de Terminal (Etapa 1.2)

- **Versão:** v2.0.0
- **Classificação:** Governança e Ritos do Lean Engineering Flow
- **Etapa do Ciclo:** 1.2 Design de CLI, Ergonomia de Terminal & Contratos de Saída
- **Diretriz:** Zero Waste / Design Once, Execute Forward
- **Facilitadores:** CLI / DX Specialist & Product Lead
- **Apoio em Tooling:** [Leo Prado (Staff AI-Assisted Engineer & Antigravity Specialist)](../squad/LEO_PRADO_ANTIGRAVITY_SPECIALIST.md)
- **Status:** Ativo e Obrigatório
- **Data:** Dezembro de 2026 (Adaptado para CLI Python — `gh-projects-cli`)

---

## 1. Propósito do Rito

Transformar User Stories priorizadas no Discovery em uma **Especificação de Design de CLI (DS)** executável e sem ambiguidades, cobrindo:

1. Árvore de comandos e subcomandos (`<recurso> <ação>`);
2. Flags, opções, argumentos e textos de `--help`;
3. Contratos de saída: Modo Humano (tabela/texto) e Modo Máquina (`--json` determinístico);
4. Separação estrita entre `stdout` (dados) e `stderr` (erros, avisos, spinners);
5. Exit codes semânticos e mensagens de erro acionáveis;
6. Comportamento não-interativo para scripts, CI/CD e agentes de IA.

Princípio operacional:

> **Design once, execute the same contract forward.**

```mermaid
flowchart TD
    US["User Story (GitHub Projects)"] --> DS["Especificação de Design de CLI (DS)"]
    DS --> Tree["Árvore de Comandos & Flags"]
    DS --> Out["Contrato stdout (Tabela / --json)"]
    DS --> Err["Contrato stderr & Exit Codes"]
    Tree & Out & Err --> BDD["EF / BDD (Etapa 1.3)"]
    BDD --> Impl["Implementação Python CLI (Etapa 3)"]
```

---

## 2. Princípios Zero-Waste de Design CLI

### ZW-01 — Contrato único de comando e saída
A assinatura do comando (`args`, `options`, `flags`, `--json`, exit codes) aprovada na Etapa 1.2 é a fonte de verdade para a Especificação Funcional (Etapa 1.3) e para os testes de `CliRunner` na Etapa 3.

### ZW-02 — Dual-Mode: Humano & Máquina
Todo comando de leitura/listagem deve suportar:
- **Modo Humano (padrão):** Saída legível no terminal, respeitando `NO_COLOR` e largura de TTY.
- **Modo Máquina (`--json`):** JSON válido, determinístico, sem códigos ANSI e sem mensagens de progresso misturadas no `stdout`.

### ZW-03 — Real CLI Interface, Fake Backend
Na prototipação de ajuda (`--help`) e validação de ergonomia, valida-se a interface do parser sem acoplamento com chamadas reais à API do GitHub.

---

## 3. Checklist de Ergonomia & Padrões de Terminal

1. **Nomenclatura Previsível:** Seguir padrão `<recurso> <ação>` (ex.: `list`, `get`, `create`, `update`, `delete`).
2. **Flags Globais Consistentes:** `--json`, `--quiet`, `--verbose`, `--help`, `--version`.
3. **Segurança em Mutações:** Operações destrutivas exigem confirmação em TTY ou flag explícita (`--yes` / `--force`) em scripts, além de suporte a `--dry-run` quando aplicável.
4. **Exit Codes Padronizados:**
   - `0`: Sucesso.
   - `1`: Erro de execução / API / negócio.
   - `2`: Erro de sintaxe / argumentos inválidos.
5. **Erros Acionáveis:** Toda falha em `stderr` deve informar o que falhou e o próximo passo sugerido (ex.: variável `GITHUB_TOKEN` ausente ou escopo `project` necessário).

---

## 4. Saídas (Outputs Oficiais)

1. **Especificação de Design de CLI (DS):** `design/[feature]/DS_[Feature]_v1.x.md` (ou seção dedicada na EF quando o escopo for pequeno).
2. **Exemplos de Uso & `--help`:** Transcripts simulados de entrada/saída (humano e `--json`).
3. **Handoff Oficial para a Etapa 1.3:** Passagem para elaboração da Especificação Funcional (EF) com cenários BDD.

---

## 5. Quality Gate (Definition of Ready - DoR para Etapa 1.3)

- [ ] Assinatura completa do comando, subcomandos, argumentos e flags definida.
- [ ] Contrato de saída `--json` e saída humana especificados.
- [ ] Separação `stdout`/`stderr` e exit codes definidos.
- [ ] Comportamento em modo não-interativo (CI/agentes) validado.
- [ ] Registro da sessão atualizado no diário do projeto.

---

## ⚡ Aceleração Antigravity (Features & Tooling Recomendados)

- **Slash Commands:** `/grill-me` (alinhamento de flags e casos de borda de UX no terminal), `/plan`.
- **Artefatos & UI:** `Artifacts` com exemplos de `--help`, payloads `--json` e diagramas Mermaid de fluxo de comando.
