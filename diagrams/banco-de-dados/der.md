# DER — Diagrama Entidade-Relacionamento (modelo lógico/físico)

Notação *crow's foot* (pé de galinha), renderizada pelo Mermaid no GitHub. Fonte oficial do esquema: [`database/schema.sql`](../../database/schema.sql).

```mermaid
erDiagram
    USUARIO ||--o{ ENDERECO : "possui"
    USUARIO ||--o{ PEDIDO : "realiza"
    ENDERECO |o--o{ PEDIDO : "recebe (entrega)"
    CATEGORIA ||--o{ PRODUTO : "agrupa"
    PEDIDO ||--|{ ITEM_PEDIDO : "contém"
    PRODUTO ||--o{ ITEM_PEDIDO : "é vendido em"
    PEDIDO ||--|| PAGAMENTO : "é pago por"
    PEDIDO ||--|{ HISTORICO_STATUS_PEDIDO : "registra"
    USUARIO ||--o{ HISTORICO_STATUS_PEDIDO : "é responsável por"

    USUARIO {
        integer id PK
        varchar nome "100, NN"
        varchar email UK "254, NN, minúsculo"
        varchar senha_hash "255, NN"
        varchar telefone "11, só dígitos"
        varchar perfil "CLIENTE|ADMIN"
        boolean ativo "DEFAULT true"
        timestamptz criado_em
        timestamptz atualizado_em
    }
    ENDERECO {
        integer id PK
        integer usuario_id FK
        varchar apelido "30"
        char cep "8 dígitos"
        varchar logradouro "120"
        varchar numero "10"
        varchar complemento "60"
        varchar bairro "60"
        varchar cidade "60"
        char uf "2"
        boolean ativo "exclusão lógica"
        timestamptz criado_em
    }
    CATEGORIA {
        integer id PK
        varchar nome UK "50, único sem caixa"
        varchar descricao "255"
        boolean ativa
        timestamptz criado_em
    }
    PRODUTO {
        integer id PK
        integer categoria_id FK
        varchar nome "80"
        varchar descricao "500"
        numeric preco "10,2 > 0"
        integer estoque "0..9999"
        varchar imagem_url "500"
        boolean ativo
        timestamptz criado_em
        timestamptz atualizado_em
    }
    PEDIDO {
        integer id PK
        integer usuario_id FK
        integer endereco_id FK "NULL se RETIRADA"
        varchar modalidade "ENTREGA|RETIRADA"
        varchar status "RN010"
        numeric taxa_entrega "10,2"
        varchar observacao "300"
        timestamptz criado_em
        timestamptz atualizado_em
    }
    ITEM_PEDIDO {
        integer pedido_id PK,FK
        integer produto_id PK,FK
        smallint quantidade "1..20"
        numeric preco_unitario "congelado"
    }
    PAGAMENTO {
        integer id PK
        integer pedido_id FK,UK
        varchar forma "PIX_SIMULADO|CARTAO_SIMULADO|NA_ENTREGA"
        varchar status "PENDENTE|APROVADO|ESTORNADO|CANCELADO"
        uuid codigo_transacao UK
        timestamptz criado_em
        timestamptz atualizado_em
    }
    HISTORICO_STATUS_PEDIDO {
        integer id PK
        integer pedido_id FK
        varchar status_anterior "NULL na criação"
        varchar status_novo
        integer usuario_id FK
        timestamptz registrado_em
    }
```

> O relacionamento `ENDERECO → PEDIDO` é implementado pela **FK composta** `(endereco_id, usuario_id)`, que garante que o endereço pertence ao cliente do pedido.
