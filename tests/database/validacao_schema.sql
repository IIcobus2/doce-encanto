-- =============================================================================
-- Doce Encanto — validação das restrições de integridade do schema (PostgreSQL)
--
-- Executar em um banco DESCARTÁVEL, logo após schema.sql e seed.sql:
--   psql "$URL_BANCO_TESTE" -v ON_ERROR_STOP=1 -f database/schema.sql
--   psql "$URL_BANCO_TESTE" -v ON_ERROR_STOP=1 -f database/seed.sql
--   psql "$URL_BANCO_TESTE" -v ON_ERROR_STOP=1 -f tests/database/validacao_schema.sql
--
-- Resultado esperado: mensagens NOTICE "OK ..." e, ao final, "VALIDAÇÃO CONCLUÍDA".
-- Qualquer violação inesperada interrompe a execução com EXCEPTION "FALHOU: ...".
-- Todo o script roda em uma transação desfeita ao final (ROLLBACK): não deixa dados.
-- =============================================================================

BEGIN;

-- Executa um comando que DEVE falhar com a restrição informada.
CREATE FUNCTION pg_temp.esperar_violacao(caso TEXT, comando TEXT, restricao TEXT)
RETURNS VOID LANGUAGE plpgsql AS $$
DECLARE
    violada TEXT;
BEGIN
    BEGIN
        EXECUTE comando;
    EXCEPTION
        WHEN integrity_constraint_violation OR check_violation OR unique_violation
             OR foreign_key_violation OR not_null_violation OR generated_always THEN
            GET STACKED DIAGNOSTICS violada = CONSTRAINT_NAME;
            IF restricao IS NULL OR violada = restricao THEN
                RAISE NOTICE 'OK  % (%)', caso, COALESCE(violada, SQLERRM);
                RETURN;
            END IF;
            RAISE EXCEPTION 'FALHOU: % — esperada %, violada %', caso, restricao, violada;
    END;
    RAISE EXCEPTION 'FALHOU: % — o comando deveria ter sido rejeitado', caso;
END;
$$;

-- ---------------------------------------------------------------------------
-- Massa de dados válida (cenário positivo)
-- ---------------------------------------------------------------------------
INSERT INTO usuario (nome, email, senha_hash, perfil) VALUES
    ('Cliente Teste', 'cliente@exemplo.com', 'hash-ficticio', 'CLIENTE'),
    ('Admin Teste',   'admin@exemplo.com',   'hash-ficticio', 'ADMIN');

INSERT INTO endereco (usuario_id, apelido, cep, logradouro, numero, bairro, cidade, uf)
SELECT id, 'Casa', '01001000', 'Rua Exemplo', '10', 'Centro', 'Cidade Exemplo', 'SP'
FROM usuario WHERE email = 'cliente@exemplo.com';

DO $$
DECLARE
    v_cliente  INTEGER := (SELECT id FROM usuario WHERE email = 'cliente@exemplo.com');
    v_endereco INTEGER := (SELECT id FROM endereco WHERE usuario_id = v_cliente);
    v_pedido   INTEGER;
    v_total    NUMERIC(10,2);
BEGIN
    INSERT INTO pedido (usuario_id, endereco_id, modalidade, taxa_entrega)
    VALUES (v_cliente, v_endereco, 'ENTREGA', 8.00) RETURNING id INTO v_pedido;

    INSERT INTO item_pedido (pedido_id, produto_id, quantidade, preco_unitario)
    SELECT v_pedido, id, 2, preco FROM produto WHERE nome = 'Brigadeiro tradicional';   -- 2 x 4,50

    INSERT INTO item_pedido (pedido_id, produto_id, quantidade, preco_unitario)
    SELECT v_pedido, id, 1, preco FROM produto WHERE nome = 'Pão de mel';               -- 1 x 8,00

    INSERT INTO pagamento (pedido_id, forma, status, codigo_transacao)
    VALUES (v_pedido, 'PIX_SIMULADO', 'APROVADO', gen_random_uuid());

    INSERT INTO historico_status_pedido (pedido_id, status_anterior, status_novo, usuario_id)
    VALUES (v_pedido, NULL, 'RECEBIDO', v_cliente);

    SELECT total INTO v_total FROM vw_pedido_total WHERE pedido_id = v_pedido;
    IF v_total <> 25.00 THEN                                                             -- 9,00 + 8,00 + 8,00
        RAISE EXCEPTION 'FALHOU: total calculado % (esperado 25.00)', v_total;
    END IF;
    RAISE NOTICE 'OK  pedido válido criado; total da view = %', v_total;

    -- Pedido de retirada (sem endereço e sem taxa) com pagamento na entrega.
    INSERT INTO pedido (usuario_id, modalidade) VALUES (v_cliente, 'RETIRADA') RETURNING id INTO v_pedido;
    INSERT INTO pagamento (pedido_id, forma) VALUES (v_pedido, 'NA_ENTREGA');
    RAISE NOTICE 'OK  pedido de retirada criado';

    IF (SELECT count(*) FROM produto WHERE fn_normalizar_busca(nome) LIKE fn_normalizar_busca('%PAO DE MEL%')) <> 1 THEN
        RAISE EXCEPTION 'FALHOU: busca sem acento não encontrou "Pão de mel"';
    END IF;
    RAISE NOTICE 'OK  busca sem diferenciar acentos/maiúsculas';
END;
$$;

-- ---------------------------------------------------------------------------
-- Cenários negativos (cada um deve ser rejeitado pela restrição indicada)
-- ---------------------------------------------------------------------------
SELECT pg_temp.esperar_violacao('e-mail duplicado (RN013)',
    $c$INSERT INTO usuario (nome, email, senha_hash) VALUES ('Outro', 'cliente@exemplo.com', 'h')$c$, 'uq_usuario_email');
SELECT pg_temp.esperar_violacao('e-mail não normalizado (RN013)',
    $c$INSERT INTO usuario (nome, email, senha_hash) VALUES ('Outro', 'Outro@Exemplo.com', 'h')$c$, 'ck_usuario_email');
SELECT pg_temp.esperar_violacao('perfil inválido (RN018)',
    $c$INSERT INTO usuario (nome, email, senha_hash, perfil) VALUES ('Outro', 'o@exemplo.com', 'h', 'ROOT')$c$, 'ck_usuario_perfil');
SELECT pg_temp.esperar_violacao('telefone com letras',
    $c$INSERT INTO usuario (nome, email, senha_hash, telefone) VALUES ('Outro', 't@exemplo.com', 'h', '11ab')$c$, 'ck_usuario_telefone');
SELECT pg_temp.esperar_violacao('CEP inválido',
    $c$INSERT INTO endereco (usuario_id, apelido, cep, logradouro, numero, bairro, cidade, uf)
       VALUES ((SELECT min(id) FROM usuario), 'X', '123', 'R', '1', 'B', 'C', 'SP')$c$, 'ck_endereco_cep');
SELECT pg_temp.esperar_violacao('UF em minúsculas',
    $c$INSERT INTO endereco (usuario_id, apelido, cep, logradouro, numero, bairro, cidade, uf)
       VALUES ((SELECT min(id) FROM usuario), 'X', '12345678', 'R', '1', 'B', 'C', 'sp')$c$, 'ck_endereco_uf');
SELECT pg_temp.esperar_violacao('categoria duplicada ignorando caixa (RN019)',
    $c$INSERT INTO categoria (nome) VALUES ('CUPCAKES')$c$, 'uq_categoria_nome');
SELECT pg_temp.esperar_violacao('preço zero (RN019)',
    $c$INSERT INTO produto (categoria_id, nome, preco) VALUES ((SELECT min(id) FROM categoria), 'Teste', 0)$c$, 'ck_produto_preco');
SELECT pg_temp.esperar_violacao('estoque negativo (RN009)',
    $c$UPDATE produto SET estoque = -1 WHERE nome = 'Pão de mel'$c$, 'ck_produto_estoque');
SELECT pg_temp.esperar_violacao('URL de imagem sem HTTPS (RN019)',
    $c$UPDATE produto SET imagem_url = 'http://exemplo.com/a.png' WHERE nome = 'Pão de mel'$c$, 'ck_produto_imagem_url');
SELECT pg_temp.esperar_violacao('entrega sem endereço (RN015)',
    $c$INSERT INTO pedido (usuario_id, modalidade) VALUES ((SELECT min(id) FROM usuario), 'ENTREGA')$c$, 'ck_pedido_modalidade_endereco');
SELECT pg_temp.esperar_violacao('retirada com taxa (RN004)',
    $c$INSERT INTO pedido (usuario_id, modalidade, taxa_entrega) VALUES ((SELECT min(id) FROM usuario), 'RETIRADA', 8)$c$, 'ck_pedido_modalidade_endereco');
SELECT pg_temp.esperar_violacao('endereço de outro cliente (RN015/RN017)',
    $c$INSERT INTO pedido (usuario_id, endereco_id, modalidade, taxa_entrega)
       VALUES ((SELECT id FROM usuario WHERE email = 'admin@exemplo.com'), (SELECT min(id) FROM endereco), 'ENTREGA', 8)$c$,
    'fk_pedido_endereco_do_usuario');
SELECT pg_temp.esperar_violacao('status inexistente (RN010)',
    $c$UPDATE pedido SET status = 'PAGO' WHERE modalidade = 'ENTREGA'$c$, 'ck_pedido_status');
SELECT pg_temp.esperar_violacao('retirada com status de entrega (RN010)',
    $c$UPDATE pedido SET status = 'SAIU_PARA_ENTREGA' WHERE modalidade = 'RETIRADA'$c$, 'ck_pedido_status_modalidade');
SELECT pg_temp.esperar_violacao('entrega com status de retirada (RN010)',
    $c$UPDATE pedido SET status = 'PRONTO_PARA_RETIRADA' WHERE modalidade = 'ENTREGA'$c$, 'ck_pedido_status_modalidade');
SELECT pg_temp.esperar_violacao('quantidade acima de 20 (RN002)',
    $c$UPDATE item_pedido SET quantidade = 21$c$, 'ck_item_pedido_quantidade');
SELECT pg_temp.esperar_violacao('mesmo produto duas vezes no pedido',
    $c$INSERT INTO item_pedido SELECT pedido_id, produto_id, 1, preco_unitario FROM item_pedido LIMIT 1$c$, 'pk_item_pedido');
SELECT pg_temp.esperar_violacao('segundo pagamento para o mesmo pedido',
    $c$INSERT INTO pagamento (pedido_id, forma) SELECT pedido_id, 'NA_ENTREGA' FROM pagamento LIMIT 1$c$, 'uq_pagamento_pedido');
SELECT pg_temp.esperar_violacao('pagamento na entrega com código de transação (RN012)',
    $c$UPDATE pagamento SET codigo_transacao = gen_random_uuid() WHERE forma = 'NA_ENTREGA'$c$, 'ck_pagamento_codigo');
SELECT pg_temp.esperar_violacao('Pix simulado sem código de transação (RN012)',
    $c$UPDATE pagamento SET codigo_transacao = NULL WHERE forma = 'PIX_SIMULADO'$c$, 'ck_pagamento_codigo');
SELECT pg_temp.esperar_violacao('histórico sem mudança de status (RN020)',
    $c$INSERT INTO historico_status_pedido (pedido_id, status_anterior, status_novo, usuario_id)
       SELECT pedido_id, 'RECEBIDO', 'RECEBIDO', usuario_id FROM historico_status_pedido LIMIT 1$c$, 'ck_historico_mudanca');
SELECT pg_temp.esperar_violacao('excluir produto já vendido (RN016)',
    $c$DELETE FROM produto WHERE id IN (SELECT produto_id FROM item_pedido)$c$, 'fk_item_pedido_produto');
SELECT pg_temp.esperar_violacao('excluir categoria com produtos (RN016)',
    $c$DELETE FROM categoria WHERE id IN (SELECT categoria_id FROM produto)$c$, 'fk_produto_categoria');
SELECT pg_temp.esperar_violacao('excluir fisicamente endereço usado em pedido (RN015)',
    $c$DELETE FROM endereco WHERE id IN (SELECT endereco_id FROM pedido)$c$, 'fk_pedido_endereco_do_usuario');
SELECT pg_temp.esperar_violacao('informar id manualmente (IDENTITY ALWAYS)',
    $c$INSERT INTO categoria (id, nome) VALUES (999, 'Nova')$c$, NULL);

DO $$ BEGIN RAISE NOTICE 'VALIDAÇÃO CONCLUÍDA: 26 cenários negativos rejeitados corretamente'; END $$;

ROLLBACK;
