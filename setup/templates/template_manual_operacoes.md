# Manual de Operações: [Nome do Serviço / CLI]

- **Versão:** v1.0.0
- **Classificação:** Guia Operacional & Uso
- **Responsáveis:** [Nome / Papel]
- **Status:** Ativo
- **Data:** [Mês/AAAA]

---

## 1. Visão Geral
[Resumo do objetivo do CLI/ferramenta e público-alvo (operadores, devs, pipelines CI/CD).]

---

## 2. Instalação e Configuração
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```
- **Variáveis de Ambiente:** [Listar variáveis obrigatórias e opcionais, ex.: `GITHUB_TOKEN`, `GH_OWNER`, `GH_REPO`, `GH_PROJECT`]

---

## 3. Catálogo de Comandos e Fluxos Operacionais
| Comando | Finalidade | Exemplo de Uso |
| :--- | :--- | :--- |
| `[comando]` | `[descrição]` | `[exemplo completo]` |

---

## 4. Contratos de Saída e Exit Codes
- **`0`:** Sucesso (`{"ok": true, ...}` em `stdout`).
- **`1`:** Erro de execução/validação (`{"ok": false, ...}` em `stdout`).
- **`2`:** Erro de autenticação (`AuthError`).
- **`3`:** Erro de API externa / recurso não encontrado.

---

## 5. Boas Práticas de Segurança
- Nunca expor tokens em logs, commits ou argumentos de linha de comando.
- Utilizar `--confirm` em operações destrutivas.
