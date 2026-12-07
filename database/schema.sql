-- =============================================================================
-- Doce Encanto — Loja Virtual de Doces Artesanais (PIT II)
-- Modelo físico — PostgreSQL 16+
-- Documentação: docs/04-banco-de-dados.md (modelos e dicionário de dados)
--
-- Execução em banco vazio:
--   psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/schema.sql
-- =============================================================================

BEGIN;

-- Mantém a coluna atualizado_em sempre que a linha é alterada.
CREATE OR REPLACE FUNCTION fn_definir_atualizado_em()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    NEW.atualizado_em := now();
    RETURN NEW;
END;
$$;

-- -----------------------------------------------------------------------------
-- usuario — clientes e administradores
-- -----------------------------------------------------------------------------
CREATE TABLE usuario (
    id             INTEGER      GENERATED ALWAYS AS IDENTITY,
    nome           VARCHAR(100) NOT NULL,
    email          VARCHAR(254) NOT NULL,
    senha_hash     VARCHAR(255) NOT NULL,
    telefone       VARCHAR(11),
    perfil         VARCHAR(10)  NOT NULL DEFAULT 'CLIENTE',
    ativo          BOOLEAN      NOT NULL DEFAULT TRUE,
    criado_em      TIMESTAMPTZ  NOT NULL DEFAULT now(),
    atualizado_em  TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT pk_usuario PRIMARY KEY (id),
    CONSTRAINT uq_usuario_email UNIQUE (email),
    CONSTRAINT ck_usuario_nome CHECK (char_length(btrim(nome)) >= 2),
    CONSTRAINT ck_usuario_email CHECK (email = lower(btrim(email)) AND email LIKE '_%@_%._%'),
    CONSTRAINT ck_usuario_telefone CHECK (telefone IS NULL OR telefone ~ '^[0-9]{10,11}$'),
    CONSTRAINT ck_usuario_perfil CHECK (perfil IN ('CLIENTE', 'ADMIN'))
);

CREATE TRIGGER tg_usuario_atualizado_em
    BEFORE UPDATE ON usuario
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- categoria — agrupamento dos produtos na vitrine
-- -----------------------------------------------------------------------------
CREATE TABLE categoria (
    id     INTEGER     GENERATED ALWAYS AS IDENTITY,
    nome   VARCHAR(50) NOT NULL,
    ativa  BOOLEAN     NOT NULL DEFAULT TRUE,
    CONSTRAINT pk_categoria PRIMARY KEY (id),
    CONSTRAINT ck_categoria_nome CHECK (char_length(btrim(nome)) BETWEEN 2 AND 50)
);

-- Nome único sem diferenciar maiúsculas e minúsculas.
CREATE UNIQUE INDEX uq_categoria_nome ON categoria (lower(nome));

-- -----------------------------------------------------------------------------
-- produto — doces vendidos
-- -----------------------------------------------------------------------------
CREATE TABLE produto (
    id             INTEGER       GENERATED ALWAYS AS IDENTITY,
    categoria_id   INTEGER       NOT NULL,
    nome           VARCHAR(80)   NOT NULL,
    descricao      VARCHAR(500),
    preco          NUMERIC(10,2) NOT NULL,
    estoque        INTEGER       NOT NULL DEFAULT 0,
    imagem_url     VARCHAR(500),
    ativo          BOOLEAN       NOT NULL DEFAULT TRUE,
    criado_em      TIMESTAMPTZ   NOT NULL DEFAULT now(),
    atualizado_em  TIMESTAMPTZ   NOT NULL DEFAULT now(),
    CONSTRAINT pk_produto PRIMARY KEY (id),
    CONSTRAINT fk_produto_categoria FOREIGN KEY (categoria_id)
        REFERENCES categoria (id) ON DELETE RESTRICT,
    CONSTRAINT ck_produto_nome CHECK (char_length(btrim(nome)) BETWEEN 3 AND 80),
    CONSTRAINT ck_produto_preco CHECK (preco > 0 AND preco <= 9999.99),
    CONSTRAINT ck_produto_estoque CHECK (estoque BETWEEN 0 AND 9999),
    CONSTRAINT ck_produto_imagem_url CHECK (imagem_url IS NULL
        OR imagem_url LIKE 'https://%' OR imagem_url LIKE '/static/%')
);

CREATE INDEX ix_produto_categoria ON produto (categoria_id);

CREATE TRIGGER tg_produto_atualizado_em
    BEFORE UPDATE ON produto
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- pedido — compra do cliente. O pagamento é SIMULADO: guarda-se só a forma escolhida.
-- -----------------------------------------------------------------------------
CREATE TABLE pedido (
    id                INTEGER       GENERATED ALWAYS AS IDENTITY,
    usuario_id        INTEGER       NOT NULL,
    modalidade        VARCHAR(10)   NOT NULL,
    endereco_entrega  VARCHAR(200),
    forma_pagamento   VARCHAR(10)   NOT NULL,
    status            VARCHAR(12)   NOT NULL DEFAULT 'RECEBIDO',
    taxa_entrega      NUMERIC(10,2) NOT NULL DEFAULT 0,
    observacao        VARCHAR(300),
    criado_em         TIMESTAMPTZ   NOT NULL DEFAULT now(),
    atualizado_em     TIMESTAMPTZ   NOT NULL DEFAULT now(),
    CONSTRAINT pk_pedido PRIMARY KEY (id),
    CONSTRAINT fk_pedido_usuario FOREIGN KEY (usuario_id)
        REFERENCES usuario (id) ON DELETE RESTRICT,
    CONSTRAINT ck_pedido_modalidade CHECK (modalidade IN ('ENTREGA', 'RETIRADA')),
    CONSTRAINT ck_pedido_forma_pagamento CHECK (forma_pagamento IN ('PIX', 'CARTAO', 'NA_ENTREGA')),
    CONSTRAINT ck_pedido_status CHECK (status IN ('RECEBIDO', 'EM_PREPARO', 'PRONTO', 'ENTREGUE', 'CANCELADO')),
    CONSTRAINT ck_pedido_taxa CHECK (taxa_entrega >= 0),
    -- Entrega exige endereço; retirada não tem endereço nem taxa.
    CONSTRAINT ck_pedido_entrega CHECK (
        (modalidade = 'ENTREGA'  AND endereco_entrega IS NOT NULL
                                 AND char_length(btrim(endereco_entrega)) >= 10) OR
        (modalidade = 'RETIRADA' AND endereco_entrega IS NULL AND taxa_entrega = 0))
);

CREATE INDEX ix_pedido_usuario ON pedido (usuario_id, criado_em DESC);
CREATE INDEX ix_pedido_status ON pedido (status, criado_em);

CREATE TRIGGER tg_pedido_atualizado_em
    BEFORE UPDATE ON pedido
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- item_pedido — produtos de cada pedido, com o preço praticado na compra
-- -----------------------------------------------------------------------------
CREATE TABLE item_pedido (
    pedido_id       INTEGER       NOT NULL,
    produto_id      INTEGER       NOT NULL,
    quantidade      SMALLINT      NOT NULL,
    preco_unitario  NUMERIC(10,2) NOT NULL,
    CONSTRAINT pk_item_pedido PRIMARY KEY (pedido_id, produto_id),
    CONSTRAINT fk_item_pedido_pedido FOREIGN KEY (pedido_id)
        REFERENCES pedido (id) ON DELETE CASCADE,
    CONSTRAINT fk_item_pedido_produto FOREIGN KEY (produto_id)
        REFERENCES produto (id) ON DELETE RESTRICT,
    CONSTRAINT ck_item_pedido_quantidade CHECK (quantidade BETWEEN 1 AND 20),
    CONSTRAINT ck_item_pedido_preco CHECK (preco_unitario > 0)
);

CREATE INDEX ix_item_pedido_produto ON item_pedido (produto_id);

COMMIT;
