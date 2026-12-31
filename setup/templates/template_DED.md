# Template: Dicionário & Estrutura de Dados (DED) — Brasuka Manager

- **Feature / Módulo:** `[Nome da Funcionalidade / Módulo]`
- **Versão:** `v1.0`
- **Arquiteto de Dados:** `Eduardo "Dudu" Castro`
- **Revisão Técnica:** `Marcus V. Silveira & Thiago Ramos`
- **Banco de Dados:** `Room Database (SQLite Embarcado no Android)`
- **Status:** `[Em Elaboração | Homologado]`

---

## 1. Visão Geral do Modelo Físico
<!-- Resumo do impacto no banco local Room, frequência de leitura/escrita e volumetria esperada -->

## 2. Diagrama Entidade-Relacionamento Físico (DER)

```mermaid
erDiagram
    CLUBE ||--o{ ATLETA : "possui no elenco"
    CLUBE {
        string id PK "UUID primário"
        string nome "Nome oficial do clube"
        int reputacao "Reputação 1-100"
        real saldo_financeiro "Saldo em reais"
    }
    ATLETA {
        string id PK "UUID primário"
        string clube_id FK "Vínculo com Clube"
        string nome "Nome do atleta"
        string posicao "Posição principal"
        int overall "Nível geral 1-99"
        int condicao_fisica "Percentual 0-100"
    }
```

---

## 3. Dicionário de Tabelas e Colunas

### Tabela: `[nome_tabela]`

* **Finalidade:** `[Descrição do que a tabela armazena]`
* **Estratégia de Cache:** `[Room Flow reativo / Consulta pontual]`

| Coluna | Tipo SQLite | Nulo? | Chave | Descrição / Restrição |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `TEXT` | Não | PK | Identificador único UUID v4. |
| `clube_id` | `TEXT` | Não | FK | Referência à tabela `clubes(id)`. |
| `nome` | `TEXT` | Não | - | Nome completo do registro. |
| `data_criacao` | `INTEGER` | Não | - | Timestamp epoch em milissegundos. |

---

## 4. Índices Estratégicos & Otimização de I/O

| Nome do Índice | Tabela Alvo | Colunas Indexadas | Justificativa de Performance |
| :--- | :--- | :--- | :--- |
| `idx_atleta_clube` | `atletas` | `(clube_id, posicao)` | Otimizar consulta da escalação tática (< 5ms). |

---

## 5. DDL do Room (Kotlin `@Entity` e `@Dao`)

```kotlin
@Entity(
    tableName = "atletas",
    foreignKeys = [
        ForeignKey(
            entity = ClubeEntity::class,
            parentColumns = ["id"],
            childColumns = ["clube_id"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index(value = ["clube_id", "posicao"])]
)
data class AtletaEntity(
    @PrimaryKey val id: String,
    @ColumnInfo(name = "clube_id") val clubeId: String,
    val nome: String,
    val posicao: String,
    val overall: Int,
    @ColumnInfo(name = "condicao_fisica") val condicaoFisica: Int
)
```

---

## 6. Estratégia de Migração de Versão do Banco

* **Versão Anterior do Schema:** `[X]`
* **Nova Versão do Schema:** `[X + 1]`
* **Tipo de Migração:**
  - [ ] `AutoMigration`: Modificação compatível sem necessidade de script SQL manual.
  - [ ] `Manual Migration`: Alteração estrutural com script `Migration(X, X+1)` explícito.
* **Script SQL de Migração (se manual):**
```sql
-- Script de migração testado no Room Migration Test
ALTER TABLE atletas ADD COLUMN nova_coluna INTEGER NOT NULL DEFAULT 0;
```
