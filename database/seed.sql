-- =============================================================================
-- Doce Encanto — catálogo de EXEMPLO (dados fictícios, apenas para demonstração)
-- Não cria usuários: contas vêm do cadastro ou de `flask criar-admin`.
--   psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/seed.sql
-- =============================================================================

BEGIN;

INSERT INTO categoria (nome) VALUES
    ('Brigadeiros'), ('Bolos no pote'), ('Cupcakes'), ('Tortas e fatias'), ('Kits presente');

INSERT INTO produto (categoria_id, nome, descricao, preco, estoque)
SELECT c.id, v.nome, v.descricao, v.preco, v.estoque
FROM (VALUES
    ('Brigadeiros',     'Brigadeiro tradicional',           'Chocolate meio amargo com granulado. Unidade.',       4.50, 120),
    ('Brigadeiros',     'Brigadeiro de pistache',           'Creme de pistache com pistache picado. Unidade.',     6.00,  60),
    ('Brigadeiros',     'Beijinho de coco',                 'Coco e cravo. Unidade.',                              4.50,  80),
    ('Bolos no pote',   'Bolo no pote de ninho com morango','Massa branca, creme de leite em pó e morangos.',     16.00,  25),
    ('Bolos no pote',   'Bolo no pote de chocolate',        'Massa de cacau e ganache.',                          15.00,  30),
    ('Cupcakes',        'Cupcake red velvet',               'Cobertura de cream cheese.',                         12.00,  20),
    ('Cupcakes',        'Cupcake de limão',                 'Massa de limão com merengue.',                       11.00,   0),
    ('Tortas e fatias', 'Fatia de torta holandesa',         'Creme holandês, base de biscoito e ganache.',        18.00,  12),
    ('Tortas e fatias', 'Pão de mel',                       'Recheio de doce de leite, coberto com chocolate.',    8.00,  40),
    ('Kits presente',   'Caixa com 12 brigadeiros',         'Sortidos, em caixa presente.',                       52.00,  10)
) AS v (categoria, nome, descricao, preco, estoque)
JOIN categoria c ON c.nome = v.categoria;

COMMIT;
