-- =============================================================================
-- Doce Encanto — Loja Virtual de Doces Artesanais (PIT II)
-- Modelo físico — PostgreSQL 16+
--
-- Fonte oficial do esquema. Documentação:
--   docs/07-modelagem-de-dados.md  (modelos conceitual, lógico e físico)
--   docs/08-dicionario-de-dados.md (dicionário de dados)
--
-- Execução (banco vazio):
--   psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/schema.sql
--
-- Convenções:
--   tabelas e colunas em snake_case, no singular, em português;
--   pk_/fk_/uq_/ck_/ix_ como prefixos de restrições e índices;
--   valores de domínio como VARCHAR + CHECK (portável e legível), não ENUM.
-- =============================================================================

BEGIN;

-- -----------------------------------------------------------------------------
-- Função de normalização para busca sem diferenciar maiúsculas e acentos (RF003).
-- Usa apenas funções nativas (sem a extensão unaccent, que pode não existir no provedor).
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION fn_normalizar_busca(texto TEXT)
RETURNS TEXT
LANGUAGE sql
IMMUTABLE
PARALLEL SAFE
AS $$
    SELECT translate(lower(texto),
                     'áàâãäéèêëíìîïóòôõöúùûüçñ',
                     'aaaaaeeeeiiiiooooouuuucn');
$$;

-- -----------------------------------------------------------------------------
-- Função utilitária: mantém a coluna atualizado_em.
-- -----------------------------------------------------------------------------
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
-- usuario — clientes e administradores (RF005, RF006, RF019, RF020)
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
    CONSTRAINT uq_usuario_email UNIQUE (email),                                  -- RN013
    CONSTRAINT ck_usuario_nome CHECK (char_length(btrim(nome)) >= 2),
    CONSTRAINT ck_usuario_email CHECK (email = lower(btrim(email))
                                       AND email LIKE '_%@_%._%'),               -- RN013
    CONSTRAINT ck_usuario_telefone CHECK (telefone IS NULL OR telefone ~ '^[0-9]{10,11}$'),
    CONSTRAINT ck_usuario_perfil CHECK (perfil IN ('CLIENTE', 'ADMIN'))          -- RN018
);

CREATE TRIGGER tg_usuario_atualizado_em
    BEFORE UPDATE ON usuario
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- endereco — endereços de entrega do cliente (RF009). Imutável; exclusão lógica (RN015).
-- -----------------------------------------------------------------------------
CREATE TABLE endereco (
    id           INTEGER      GENERATED ALWAYS AS IDENTITY,
    usuario_id   INTEGER      NOT NULL,
    apelido      VARCHAR(30)  NOT NULL,
    cep          CHAR(8)      NOT NULL,
    logradouro   VARCHAR(120) NOT NULL,
    numero       VARCHAR(10)  NOT NULL,
    complemento  VARCHAR(60),
    bairro       VARCHAR(60)  NOT NULL,
    cidade       VARCHAR(60)  NOT NULL,
    uf           CHAR(2)      NOT NULL,
    ativo        BOOLEAN      NOT NULL DEFAULT TRUE,
    criado_em    TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT pk_endereco PRIMARY KEY (id),
    -- Chave candidata usada pela FK composta de pedido (garante que o endereço é do próprio cliente).
    CONSTRAINT uq_endereco_id_usuario UNIQUE (id, usuario_id),
    CONSTRAINT fk_endereco_usuario FOREIGN KEY (usuario_id)
        REFERENCES usuario (id) ON UPDATE RESTRICT ON DELETE RESTRICT,
    CONSTRAINT ck_endereco_cep CHECK (cep ~ '^[0-9]{8}$'),
    CONSTRAINT ck_endereco_uf CHECK (uf ~ '^[A-Z]{2}$'),
    CONSTRAINT ck_endereco_obrigatorios CHECK (
        char_length(btrim(apelido)) > 0 AND char_length(btrim(logradouro)) > 0
        AND char_length(btrim(numero)) > 0 AND char_length(btrim(bairro)) > 0
        AND char_length(btrim(cidade)) > 0)
);

CREATE INDEX ix_endereco_usuario ON endereco (usuario_id) WHERE ativo;

-- -----------------------------------------------------------------------------
-- categoria — agrupamento de produtos na vitrine (RF002, RF014)
-- -----------------------------------------------------------------------------
CREATE TABLE categoria (
    id         INTEGER      GENERATED ALWAYS AS IDENTITY,
    nome       VARCHAR(50)  NOT NULL,
    descricao  VARCHAR(255),
    ativa      BOOLEAN      NOT NULL DEFAULT TRUE,
    criado_em  TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT pk_categoria PRIMARY KEY (id),
    CONSTRAINT ck_categoria_nome CHECK (char_length(btrim(nome)) BETWEEN 2 AND 50)  -- RN019
);

-- Unicidade sem diferenciar maiúsculas e minúsculas (RN019).
CREATE UNIQUE INDEX uq_categoria_nome ON categoria (lower(nome));

-- -----------------------------------------------------------------------------
-- produto — itens vendidos (RF001, RF003, RF004, RF015)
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
        REFERENCES categoria (id) ON UPDATE RESTRICT ON DELETE RESTRICT,           -- RN016
    CONSTRAINT ck_produto_nome CHECK (char_length(btrim(nome)) BETWEEN 3 AND 80),   -- RN019
    CONSTRAINT ck_produto_preco CHECK (preco > 0 AND preco <= 9999.99),             -- RN019
    CONSTRAINT ck_produto_estoque CHECK (estoque BETWEEN 0 AND 9999),               -- RN009, RN019
    CONSTRAINT ck_produto_imagem_url CHECK (imagem_url IS NULL
        OR imagem_url LIKE 'https://%' OR imagem_url LIKE '/static/%')              -- RN019
);

CREATE INDEX ix_produto_categoria ON produto (categoria_id);
CREATE INDEX ix_produto_vitrine ON produto (categoria_id, nome) WHERE ativo;

CREATE TRIGGER tg_produto_atualizado_em
    BEFORE UPDATE ON produto
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- pedido — compra realizada pelo cliente (RF010, RF012, RF013, RF016, RF017)
-- -----------------------------------------------------------------------------
CREATE TABLE pedido (
    id             INTEGER       GENERATED ALWAYS AS IDENTITY,
    usuario_id     INTEGER       NOT NULL,
    endereco_id    INTEGER,
    modalidade     VARCHAR(10)   NOT NULL,
    status         VARCHAR(20)   NOT NULL DEFAULT 'RECEBIDO',
    taxa_entrega   NUMERIC(10,2) NOT NULL DEFAULT 0,
    observacao     VARCHAR(300),
    criado_em      TIMESTAMPTZ   NOT NULL DEFAULT now(),
    atualizado_em  TIMESTAMPTZ   NOT NULL DEFAULT now(),
    CONSTRAINT pk_pedido PRIMARY KEY (id),
    CONSTRAINT fk_pedido_usuario FOREIGN KEY (usuario_id)
        REFERENCES usuario (id) ON UPDATE RESTRICT ON DELETE RESTRICT,
    -- FK composta: o endereço precisa pertencer ao mesmo cliente do pedido (RN015, RN017).
    -- Com MATCH SIMPLE (padrão), não é verificada quando endereco_id é NULL (retirada).
    CONSTRAINT fk_pedido_endereco_do_usuario FOREIGN KEY (endereco_id, usuario_id)
        REFERENCES endereco (id, usuario_id) ON UPDATE RESTRICT ON DELETE RESTRICT,
    CONSTRAINT ck_pedido_modalidade CHECK (modalidade IN ('ENTREGA', 'RETIRADA')),
    CONSTRAINT ck_pedido_status CHECK (status IN (
        'RECEBIDO', 'EM_PREPARO', 'SAIU_PARA_ENTREGA',
        'PRONTO_PARA_RETIRADA', 'ENTREGUE', 'CANCELADO')),                       -- RN010
    CONSTRAINT ck_pedido_taxa CHECK (taxa_entrega >= 0),
    -- Entrega exige endereço; retirada não tem endereço nem taxa (RN004, RN015).
    CONSTRAINT ck_pedido_modalidade_endereco CHECK (
        (modalidade = 'ENTREGA'  AND endereco_id IS NOT NULL) OR
        (modalidade = 'RETIRADA' AND endereco_id IS NULL AND taxa_entrega = 0)),
    -- Status exclusivos de cada modalidade (RN010).
    CONSTRAINT ck_pedido_status_modalidade CHECK (
        NOT (modalidade = 'RETIRADA' AND status = 'SAIU_PARA_ENTREGA') AND
        NOT (modalidade = 'ENTREGA'  AND status = 'PRONTO_PARA_RETIRADA'))
);

CREATE INDEX ix_pedido_usuario_data ON pedido (usuario_id, criado_em DESC);
CREATE INDEX ix_pedido_status_data ON pedido (status, criado_em);
CREATE INDEX ix_pedido_endereco ON pedido (endereco_id) WHERE endereco_id IS NOT NULL;

CREATE TRIGGER tg_pedido_atualizado_em
    BEFORE UPDATE ON pedido
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- item_pedido — itens do pedido, com preço congelado (RN007). Entidade associativa pedido × produto.
-- -----------------------------------------------------------------------------
CREATE TABLE item_pedido (
    pedido_id       INTEGER       NOT NULL,
    produto_id      INTEGER       NOT NULL,
    quantidade      SMALLINT      NOT NULL,
    preco_unitario  NUMERIC(10,2) NOT NULL,
    CONSTRAINT pk_item_pedido PRIMARY KEY (pedido_id, produto_id),
    CONSTRAINT fk_item_pedido_pedido FOREIGN KEY (pedido_id)
        REFERENCES pedido (id) ON UPDATE RESTRICT ON DELETE CASCADE,
    CONSTRAINT fk_item_pedido_produto FOREIGN KEY (produto_id)
        REFERENCES produto (id) ON UPDATE RESTRICT ON DELETE RESTRICT,            -- RN016
    CONSTRAINT ck_item_pedido_quantidade CHECK (quantidade BETWEEN 1 AND 20),    -- RN002
    CONSTRAINT ck_item_pedido_preco CHECK (preco_unitario > 0)
);

CREATE INDEX ix_item_pedido_produto ON item_pedido (produto_id);

-- -----------------------------------------------------------------------------
-- pagamento — pagamento SIMULADO do pedido, 1:1 (RF011, RN012). Nenhum dado financeiro real.
-- -----------------------------------------------------------------------------
CREATE TABLE pagamento (
    id                INTEGER      GENERATED ALWAYS AS IDENTITY,
    pedido_id         INTEGER      NOT NULL,
    forma             VARCHAR(16)  NOT NULL,
    status            VARCHAR(10)  NOT NULL DEFAULT 'PENDENTE',
    codigo_transacao  UUID,
    criado_em         TIMESTAMPTZ  NOT NULL DEFAULT now(),
    atualizado_em     TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT pk_pagamento PRIMARY KEY (id),
    CONSTRAINT uq_pagamento_pedido UNIQUE (pedido_id),
    CONSTRAINT uq_pagamento_codigo UNIQUE (codigo_transacao),
    CONSTRAINT fk_pagamento_pedido FOREIGN KEY (pedido_id)
        REFERENCES pedido (id) ON UPDATE RESTRICT ON DELETE CASCADE,
    CONSTRAINT ck_pagamento_forma CHECK (forma IN ('PIX_SIMULADO', 'CARTAO_SIMULADO', 'NA_ENTREGA')),
    CONSTRAINT ck_pagamento_status CHECK (status IN ('PENDENTE', 'APROVADO', 'ESTORNADO', 'CANCELADO')),
    -- Formas on-line simuladas sempre têm código de transação; pagamento na entrega não tem.
    CONSTRAINT ck_pagamento_codigo CHECK (
        (forma = 'NA_ENTREGA' AND codigo_transacao IS NULL) OR
        (forma <> 'NA_ENTREGA' AND codigo_transacao IS NOT NULL))
);

CREATE TRIGGER tg_pagamento_atualizado_em
    BEFORE UPDATE ON pagamento
    FOR EACH ROW EXECUTE FUNCTION fn_definir_atualizado_em();

-- -----------------------------------------------------------------------------
-- historico_status_pedido — trilha de auditoria do ciclo de vida (RN020)
-- -----------------------------------------------------------------------------
CREATE TABLE historico_status_pedido (
    id               INTEGER      GENERATED ALWAYS AS IDENTITY,
    pedido_id        INTEGER      NOT NULL,
    status_anterior  VARCHAR(20),
    status_novo      VARCHAR(20)  NOT NULL,
    usuario_id       INTEGER      NOT NULL,
    registrado_em    TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT pk_historico_status_pedido PRIMARY KEY (id),
    CONSTRAINT fk_historico_pedido FOREIGN KEY (pedido_id)
        REFERENCES pedido (id) ON UPDATE RESTRICT ON DELETE CASCADE,
    CONSTRAINT fk_historico_usuario FOREIGN KEY (usuario_id)
        REFERENCES usuario (id) ON UPDATE RESTRICT ON DELETE RESTRICT,
    CONSTRAINT ck_historico_status_anterior CHECK (status_anterior IS NULL OR status_anterior IN (
        'RECEBIDO', 'EM_PREPARO', 'SAIU_PARA_ENTREGA', 'PRONTO_PARA_RETIRADA', 'ENTREGUE', 'CANCELADO')),
    CONSTRAINT ck_historico_status_novo CHECK (status_novo IN (
        'RECEBIDO', 'EM_PREPARO', 'SAIU_PARA_ENTREGA', 'PRONTO_PARA_RETIRADA', 'ENTREGUE', 'CANCELADO')),
    CONSTRAINT ck_historico_mudanca CHECK (status_anterior IS DISTINCT FROM status_novo)
);

CREATE INDEX ix_historico_pedido_data ON historico_status_pedido (pedido_id, registrado_em);

-- -----------------------------------------------------------------------------
-- vw_pedido_total — valores derivados do pedido (RN008).
-- Subtotal e total NÃO são armazenados (evita dependência derivada; 3FN).
-- -----------------------------------------------------------------------------
CREATE VIEW vw_pedido_total AS
SELECT p.id                                                          AS pedido_id,
       p.usuario_id,
       p.modalidade,
       p.status,
       p.criado_em,
       COALESCE(SUM(i.quantidade * i.preco_unitario), 0)::NUMERIC(10,2)                  AS subtotal,
       p.taxa_entrega,
       (COALESCE(SUM(i.quantidade * i.preco_unitario), 0) + p.taxa_entrega)::NUMERIC(10,2) AS total,
       COALESCE(SUM(i.quantidade), 0)::INTEGER                                            AS quantidade_itens
FROM pedido p
LEFT JOIN item_pedido i ON i.pedido_id = p.id
GROUP BY p.id;

COMMENT ON TABLE usuario IS 'Contas de clientes e administradores (perfil).';
COMMENT ON TABLE endereco IS 'Endereços de entrega; imutáveis, com exclusão lógica (RN015).';
COMMENT ON TABLE categoria IS 'Categorias da vitrine.';
COMMENT ON TABLE produto IS 'Produtos (doces) do catálogo.';
COMMENT ON TABLE pedido IS 'Pedidos de compra; status atual mantido aqui por desempenho (ver histórico).';
COMMENT ON TABLE item_pedido IS 'Itens do pedido com preço unitário congelado (RN007).';
COMMENT ON TABLE pagamento IS 'Pagamento simulado (sem dados financeiros reais) (RN012).';
COMMENT ON TABLE historico_status_pedido IS 'Trilha de auditoria das mudanças de status (RN020).';
COMMENT ON VIEW vw_pedido_total IS 'Subtotal, taxa e total calculados a partir dos itens (RN008).';

COMMIT;
