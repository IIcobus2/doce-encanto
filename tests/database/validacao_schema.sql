-- =============================================================================
-- Doce Encanto — validação das restrições do banco (executar em banco DESCARTÁVEL,
-- após schema.sql e seed.sql). Tudo é desfeito ao final (ROLLBACK).
-- Resultado esperado: NOTICEs "OK ..." e "VALIDAÇÃO CONCLUÍDA".
-- =============================================================================

BEGIN;

CREATE FUNCTION pg_temp.esperar_violacao(caso TEXT, comando TEXT, restricao TEXT)
RETURNS VOID LANGUAGE plpgsql AS $$
DECLARE
    violada TEXT;
BEGIN
    BEGIN
        EXECUTE comando;
    EXCEPTION
        WHEN integrity_constraint_violation OR check_violation OR unique_violation
             OR foreign_key_violation OR not_null_violation THEN
            GET STACKED DIAGNOSTICS violada = CONSTRAINT_NAME;
            IF violada = restricao THEN
                RAISE NOTICE 'OK  %', caso;
                RETURN;
            END IF;
            RAISE EXCEPTION 'FALHOU: % — esperada %, violada %', caso, restricao, violada;
    END;
    RAISE EXCEPTION 'FALHOU: % — o comando deveria ter sido rejeitado', caso;
END;
$$;

-- Cenário válido: um pedido de entrega e um de retirada.
INSERT INTO usuario (nome, email, senha_hash) VALUES ('Cliente Teste', 'cliente@exemplo.com', 'hash-ficticio');

INSERT INTO pedido (usuario_id, modalidade, endereco_entrega, forma_pagamento, taxa_entrega)
SELECT id, 'ENTREGA', 'Rua Exemplo, 10 - Centro', 'PIX', 8.00 FROM usuario;

INSERT INTO item_pedido (pedido_id, produto_id, quantidade, preco_unitario)
SELECT (SELECT max(id) FROM pedido), id, 2, preco FROM produto WHERE nome = 'Pão de mel';

INSERT INTO pedido (usuario_id, modalidade, forma_pagamento)
SELECT id, 'RETIRADA', 'NA_ENTREGA' FROM usuario;

DO $$ BEGIN RAISE NOTICE 'OK  pedidos válidos (entrega e retirada) criados'; END $$;

-- Cenários inválidos.
SELECT pg_temp.esperar_violacao('e-mail duplicado',
    $c$INSERT INTO usuario (nome, email, senha_hash) VALUES ('Outro', 'cliente@exemplo.com', 'h')$c$, 'uq_usuario_email');
SELECT pg_temp.esperar_violacao('e-mail com maiúsculas',
    $c$INSERT INTO usuario (nome, email, senha_hash) VALUES ('Outro', 'Outro@Exemplo.com', 'h')$c$, 'ck_usuario_email');
SELECT pg_temp.esperar_violacao('perfil inexistente',
    $c$INSERT INTO usuario (nome, email, senha_hash, perfil) VALUES ('Outro', 'o@exemplo.com', 'h', 'ROOT')$c$, 'ck_usuario_perfil');
SELECT pg_temp.esperar_violacao('categoria duplicada',
    $c$INSERT INTO categoria (nome) VALUES ('CUPCAKES')$c$, 'uq_categoria_nome');
SELECT pg_temp.esperar_violacao('preço zero',
    $c$INSERT INTO produto (categoria_id, nome, preco) VALUES ((SELECT min(id) FROM categoria), 'Teste', 0)$c$, 'ck_produto_preco');
SELECT pg_temp.esperar_violacao('estoque negativo',
    $c$UPDATE produto SET estoque = -1 WHERE nome = 'Pão de mel'$c$, 'ck_produto_estoque');
SELECT pg_temp.esperar_violacao('entrega sem endereço',
    $c$INSERT INTO pedido (usuario_id, modalidade, forma_pagamento) SELECT min(id), 'ENTREGA', 'PIX' FROM usuario$c$, 'ck_pedido_entrega');
SELECT pg_temp.esperar_violacao('retirada com taxa',
    $c$INSERT INTO pedido (usuario_id, modalidade, forma_pagamento, taxa_entrega) SELECT min(id), 'RETIRADA', 'PIX', 8 FROM usuario$c$, 'ck_pedido_entrega');
SELECT pg_temp.esperar_violacao('forma de pagamento inexistente',
    $c$UPDATE pedido SET forma_pagamento = 'BOLETO'$c$, 'ck_pedido_forma_pagamento');
SELECT pg_temp.esperar_violacao('status inexistente',
    $c$UPDATE pedido SET status = 'PAGO'$c$, 'ck_pedido_status');
SELECT pg_temp.esperar_violacao('quantidade acima de 20',
    $c$UPDATE item_pedido SET quantidade = 21$c$, 'ck_item_pedido_quantidade');
SELECT pg_temp.esperar_violacao('excluir produto já vendido',
    $c$DELETE FROM produto WHERE id IN (SELECT produto_id FROM item_pedido)$c$, 'fk_item_pedido_produto');
SELECT pg_temp.esperar_violacao('excluir categoria com produtos',
    $c$DELETE FROM categoria WHERE id IN (SELECT categoria_id FROM produto)$c$, 'fk_produto_categoria');

DO $$ BEGIN RAISE NOTICE 'VALIDAÇÃO CONCLUÍDA'; END $$;

ROLLBACK;
