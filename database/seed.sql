-- =============================================================================
-- Doce Encanto — dados de EXEMPLO para demonstração (fictícios)
--
-- Contém apenas catálogo (categorias e produtos). NÃO contém usuários:
-- contas são criadas pela aplicação (cadastro público) ou por `flask criar-admin` (RN018),
-- para que nenhuma senha ou hash fique versionado.
--
-- Nomes, descrições, preços e estoques são fictícios e servem apenas para demonstração.
-- Execução (após schema.sql):
--   psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/seed.sql
-- =============================================================================

BEGIN;

INSERT INTO categoria (nome, descricao) VALUES
    ('Brigadeiros gourmet', 'Brigadeiros artesanais em sabores clássicos e especiais.'),
    ('Bolos no pote',       'Bolos em camadas servidos no pote, prontos para comer.'),
    ('Cupcakes',            'Cupcakes com cobertura artesanal.'),
    ('Tortas e fatias',     'Fatias de tortas doces.'),
    ('Kits presente',       'Caixas montadas para presentear.');

INSERT INTO produto (categoria_id, nome, descricao, preco, estoque)
SELECT c.id, v.nome, v.descricao, v.preco, v.estoque
FROM (VALUES
    ('Brigadeiros gourmet', 'Brigadeiro tradicional',      'Chocolate meio amargo com granulado belga. Unidade.',   4.50, 120),
    ('Brigadeiros gourmet', 'Brigadeiro de pistache',      'Creme de pistache coberto com pistache picado. Unidade.', 6.00,  60),
    ('Brigadeiros gourmet', 'Beijinho de coco',            'Coco fresco e cravo. Unidade.',                         4.50,  80),
    ('Bolos no pote',       'Bolo no pote de ninho com morango', 'Massa branca, creme de leite em pó e morangos. 250 ml.', 16.00, 25),
    ('Bolos no pote',       'Bolo no pote de chocolate',   'Massa de cacau e ganache. 250 ml.',                    15.00,  30),
    ('Cupcakes',            'Cupcake red velvet',          'Massa red velvet com cobertura de cream cheese.',      12.00,  20),
    ('Cupcakes',            'Cupcake de limão siciliano',  'Massa de limão com merengue maçaricado.',              11.00,   0),
    ('Tortas e fatias',     'Fatia de torta holandesa',    'Creme holandês, base de biscoito e ganache.',          18.00,  12),
    ('Tortas e fatias',     'Pão de mel',                  'Recheio de doce de leite, coberto com chocolate.',      8.00,  40),
    ('Kits presente',       'Caixa com 12 brigadeiros',    'Sortidos, em caixa presente.',                        52.00,  10)
) AS v (categoria, nome, descricao, preco, estoque)
JOIN categoria c ON c.nome = v.categoria;

COMMIT;
