# 4. Banco de Dados

- **SGBD:** PostgreSQL 16, popular, gratuito e de fácil manutenção.
- **Modelo físico:** [`database/schema.sql`](../database/schema.sql)
- **Dados de exemplo (fictícios):** [`database/seed.sql`](../database/seed.sql)
- **Validação das restrições:** [`tests/database/validacao_schema.sql`](../tests/database/validacao_schema.sql)

## 4.1. Modelo conceitual

Derivado do diagrama de classes de persistência ([02-modelagem-uml.md](02-modelagem-uml.md) §2.2).

| Entidade | Descrição |
|---|---|
| USUÁRIO | Pessoa com conta: cliente ou administrador. |
| CATEGORIA | Agrupamento dos produtos na vitrine. |
| PRODUTO | Doce vendido pela loja. |
| PEDIDO | Compra feita por um cliente, com modalidade, forma de pagamento simulada e status. |
| ITEM DO PEDIDO | Produto incluído em um pedido, com quantidade e preço praticado (entidade associativa entre PEDIDO e PRODUTO). |

| Relacionamento | Cardinalidade |
|---|---|
| USUÁRIO realiza PEDIDO | 1 : 0..N |
| CATEGORIA agrupa PRODUTO | 1 : 0..N |
| PEDIDO contém PRODUTO (por meio de ITEM DO PEDIDO) | N : M (um pedido tem 1..N itens; um produto aparece em 0..N pedidos) |

## 4.2. Modelo lógico (diagrama entidade-relacionamento)

```mermaid
erDiagram
    USUARIO ||--o{ PEDIDO : realiza
    CATEGORIA ||--o{ PRODUTO : agrupa
    PEDIDO ||--|{ ITEM_PEDIDO : contem
    PRODUTO ||--o{ ITEM_PEDIDO : "vendido em"

    USUARIO {
        integer id PK
        varchar nome
        varchar email UK
        varchar senha_hash
        varchar telefone
        varchar perfil
        boolean ativo
        timestamptz criado_em
        timestamptz atualizado_em
    }
    CATEGORIA {
        integer id PK
        varchar nome UK
        boolean ativa
    }
    PRODUTO {
        integer id PK
        integer categoria_id FK
        varchar nome
        varchar descricao
        numeric preco
        integer estoque
        varchar imagem_url
        boolean ativo
        timestamptz criado_em
        timestamptz atualizado_em
    }
    PEDIDO {
        integer id PK
        integer usuario_id FK
        varchar modalidade
        varchar endereco_entrega
        varchar forma_pagamento
        varchar status
        numeric taxa_entrega
        varchar observacao
        timestamptz criado_em
        timestamptz atualizado_em
    }
    ITEM_PEDIDO {
        integer pedido_id PK,FK
        integer produto_id PK,FK
        smallint quantidade
        numeric preco_unitario
    }
```

**Esquema relacional** (<u>sublinhado</u> = chave primária; `#` = chave estrangeira):
- usuario (<u>id</u>, nome, email, senha_hash, telefone, perfil, ativo, criado_em, atualizado_em)
- categoria (<u>id</u>, nome, ativa)
- produto (<u>id</u>, #categoria_id, nome, descricao, preco, estoque, imagem_url, ativo, criado_em, atualizado_em)
- pedido (<u>id</u>, #usuario_id, modalidade, endereco_entrega, forma_pagamento, status, taxa_entrega, observacao, criado_em, atualizado_em)
- item_pedido (<u>#pedido_id, #produto_id</u>, quantidade, preco_unitario)

### Normalização

- **1FN:** todos os atributos são atômicos; os itens do pedido ficam em uma tabela própria, sem colunas repetidas.
- **2FN:** na única chave composta, de `item_pedido`, a quantidade e o preço dependem da chave inteira (o preço é o praticado **naquele** pedido).
- **3FN:** não há dependências transitivas. O subtotal e o total **não são armazenados**: são calculados a partir dos itens e da taxa.
- **Decisões:**
  - `item_pedido.preco_unitario` não duplica `produto.preco`: é o preço histórico da compra (RN05).
  - O endereço de entrega é gravado no próprio pedido como o endereço usado naquela compra, o que dispensa uma tabela de endereços.

## 4.3. Modelo físico — decisões principais

- Chaves primárias `INTEGER GENERATED ALWAYS AS IDENTITY`.
- Valores monetários em `NUMERIC(10,2)`, para não haver erros de arredondamento.
- Datas em `TIMESTAMPTZ`, exibidas no fuso de São Paulo.
- Valores permitidos garantidos por `CHECK`, como status, perfil e modalidade.
- `ON DELETE RESTRICT` impede apagar categorias com produtos e produtos já vendidos.
- Um gatilho atualiza `atualizado_em` em cada alteração.

O script foi executado em PostgreSQL 16 e a validação passou: pedidos válidos aceitos e 13 operações inválidas rejeitadas pela restrição esperada.

## 4.4. Dicionário de dados

Legenda: **PK** chave primária · **FK** chave estrangeira · **UK** valor único · **Obr.** obrigatório.

### Tabela `usuario` — contas de clientes e administradores

| Atributo | Tipo | Tamanho | Obr. | Padrão | Restrições | Descrição |
|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | identidade | PK | Identificador |
| nome | VARCHAR | 100 | Sim | — | mínimo 2 caracteres | Nome do usuário |
| email | VARCHAR | 254 | Sim | — | UK; minúsculo; formato de e-mail | Login e contato (RN09) |
| senha_hash | VARCHAR | 255 | Sim | — | — | *Hash* da senha (nunca a senha) |
| telefone | VARCHAR | 11 | Não | — | 10 ou 11 dígitos | Telefone com DDD |
| perfil | VARCHAR | 10 | Sim | `CLIENTE` | `CLIENTE` ou `ADMIN` | Perfil de acesso (RN10) |
| ativo | BOOLEAN | — | Sim | `TRUE` | — | Conta habilitada |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data de criação |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | gatilho | Última alteração |

**Relacionamentos:** é referenciada por `pedido.usuario_id`.

### Tabela `categoria` — categorias da vitrine

| Atributo | Tipo | Tamanho | Obr. | Padrão | Restrições | Descrição |
|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | identidade | PK | Identificador |
| nome | VARCHAR | 50 | Sim | — | UK (sem diferenciar maiúsculas); 2 a 50 caracteres | Nome exibido no filtro |
| ativa | BOOLEAN | — | Sim | `TRUE` | — | `FALSE` oculta a categoria e seus produtos (RN01) |

**Relacionamentos:** é referenciada por `produto.categoria_id`.

### Tabela `produto` — doces vendidos

| Atributo | Tipo | Tamanho | Obr. | Padrão | Restrições | Descrição |
|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | identidade | PK | Identificador |
| categoria_id | INTEGER | — | Sim | — | FK → categoria.id (RESTRICT) | Categoria do produto |
| nome | VARCHAR | 80 | Sim | — | 3 a 80 caracteres | Nome do doce |
| descricao | VARCHAR | 500 | Não | — | — | Descrição |
| preco | NUMERIC | 10,2 | Sim | — | > 0 e ≤ 9.999,99 | Preço atual (R$) |
| estoque | INTEGER | — | Sim | `0` | 0 a 9.999 | Unidades disponíveis (RN06) |
| imagem_url | VARCHAR | 500 | Não | — | começa com `https://` ou `/static/` | Imagem do produto |
| ativo | BOOLEAN | — | Sim | `TRUE` | — | `FALSE` oculta da vitrine |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data de criação |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | gatilho | Última alteração |

**Relacionamentos:** N:1 com `categoria`; é referenciada por `item_pedido.produto_id`.

### Tabela `pedido` — pedidos de compra

| Atributo | Tipo | Tamanho | Obr. | Padrão | Restrições | Descrição |
|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | identidade | PK | Número do pedido |
| usuario_id | INTEGER | — | Sim | — | FK → usuario.id (RESTRICT) | Cliente |
| modalidade | VARCHAR | 10 | Sim | — | `ENTREGA` ou `RETIRADA` | Forma de recebimento (RN04) |
| endereco_entrega | VARCHAR | 200 | Na entrega | — | obrigatório (mín. 10 caracteres) na entrega; nulo na retirada | Endereço usado neste pedido |
| forma_pagamento | VARCHAR | 10 | Sim | — | `PIX`, `CARTAO` ou `NA_ENTREGA` | Pagamento simulado (RN08) |
| status | VARCHAR | 12 | Sim | `RECEBIDO` | `RECEBIDO`, `EM_PREPARO`, `PRONTO`, `ENTREGUE` ou `CANCELADO` | Situação (RN07) |
| taxa_entrega | NUMERIC | 10,2 | Sim | `0` | ≥ 0; zero na retirada | Taxa cobrada na compra |
| observacao | VARCHAR | 300 | Não | — | — | Observação do cliente |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data do pedido |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | gatilho | Última alteração |

**Relacionamentos:** N:1 com `usuario`; 1:N com `item_pedido`.

### Tabela `item_pedido` — itens de cada pedido

| Atributo | Tipo | Tamanho | Obr. | Padrão | Restrições | Descrição |
|---|---|---|---|---|---|---|
| pedido_id | INTEGER | — | Sim | — | PK (parte); FK → pedido.id (CASCADE) | Pedido |
| produto_id | INTEGER | — | Sim | — | PK (parte); FK → produto.id (RESTRICT) | Produto |
| quantidade | SMALLINT | — | Sim | — | 1 a 20 | Unidades (RN02) |
| preco_unitario | NUMERIC | 10,2 | Sim | — | > 0 | Preço na data da compra (RN05) |

**Relacionamentos:** N:1 com `pedido` e N:1 com `produto`.
