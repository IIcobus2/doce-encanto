# 07 — Modelagem do Banco de Dados

Seguindo a Situação-Problema 1, o projeto de dados parte do **diagrama de classes de persistência** ([classes-dominio](../diagrams/classes/classes-dominio.md)) e é refinado nos modelos **conceitual → lógico normalizado → físico**. O SGBD é o **PostgreSQL 16+** ([ADR-002](decisoes-arquiteturais/ADR-002-banco-postgresql.md)).

| Artefato | Local |
|---|---|
| Modelo conceitual | §1 deste documento |
| Modelo lógico | §2 deste documento |
| Modelo físico (script DDL) | [`database/schema.sql`](../database/schema.sql) |
| Dados de exemplo (fictícios) | [`database/seed.sql`](../database/seed.sql) |
| DER | [`diagrams/banco-de-dados/der.md`](../diagrams/banco-de-dados/der.md) |
| Dicionário de dados | [08-dicionario-de-dados.md](08-dicionario-de-dados.md) |
| Validação das restrições | [`tests/database/validacao_schema.sql`](../tests/database/validacao_schema.sql) |

## 1. Modelo conceitual

### 1.1. Entidades

| Entidade | Descrição | Atributos descritivos principais |
|---|---|---|
| USUÁRIO | Pessoa com conta no sistema (cliente ou administrador) | nome, e-mail, senha, telefone, perfil, situação |
| ENDEREÇO | Local de entrega cadastrado por um cliente | apelido, CEP, logradouro, número, complemento, bairro, cidade, UF |
| CATEGORIA | Agrupamento de produtos da vitrine | nome, descrição, situação |
| PRODUTO | Doce comercializado | nome, descrição, preço, estoque, imagem, situação |
| PEDIDO | Compra realizada por um cliente | modalidade, status, taxa de entrega, observação, data |
| ITEM DO PEDIDO | Produto incluído em um pedido (entidade associativa) | quantidade, preço unitário praticado |
| PAGAMENTO | Pagamento (simulado) de um pedido | forma, status, código da transação |
| HISTÓRICO DE STATUS | Registro de cada mudança de status de um pedido | status anterior, status novo, data/hora |

### 1.2. Relacionamentos e cardinalidades

| Relacionamento | Cardinalidade | Leitura |
|---|---|---|
| USUÁRIO **possui** ENDEREÇO | 1 : 0..N | Um usuário possui zero ou mais endereços; cada endereço pertence a exatamente um usuário. |
| USUÁRIO **realiza** PEDIDO | 1 : 0..N | Um cliente realiza zero ou mais pedidos; cada pedido é de exatamente um cliente. |
| ENDEREÇO **recebe** PEDIDO | 0..1 : 0..N | Um pedido de entrega tem exatamente um endereço; um de retirada, nenhum. Um endereço pode receber vários pedidos. |
| CATEGORIA **agrupa** PRODUTO | 1 : 0..N | Cada produto pertence a exatamente uma categoria. |
| PEDIDO **contém** PRODUTO (via ITEM DO PEDIDO) | N : M | Um pedido contém um ou mais produtos; um produto aparece em zero ou mais pedidos. |
| PEDIDO **é pago por** PAGAMENTO | 1 : 1 | Todo pedido tem exatamente um pagamento, criado na finalização. O banco garante "no máximo um" (`UNIQUE`); a obrigatoriedade é garantida pela transação do serviço de pedido. |
| PEDIDO **registra** HISTÓRICO | 1 : 1..N | Todo pedido tem ao menos o registro de criação, também gravado na mesma transação. |
| USUÁRIO **é responsável por** HISTÓRICO | 1 : 0..N | Cada mudança registra quem a fez (cliente ou administrador). |

### 1.3. Diagrama conceitual

```mermaid
flowchart LR
    U[USUÁRIO] ---|"1 — possui — 0..N"| E[ENDEREÇO]
    U ---|"1 — realiza — 0..N"| P[PEDIDO]
    E ---|"0..1 — recebe — 0..N"| P
    C[CATEGORIA] ---|"1 — agrupa — 0..N"| PR[PRODUTO]
    P ---|"1..N — contém — 0..N"| PR
    P ---|"1 — é pago por — 1"| PG[PAGAMENTO]
    P ---|"1 — registra — 1..N"| H[HISTÓRICO DE STATUS]
    U ---|"1 — responsável — 0..N"| H
```

O DER completo, com atributos, está em [`der.md`](../diagrams/banco-de-dados/der.md).

## 2. Modelo lógico (relacional)

Notação: <u>sublinhado</u> = chave primária; `#` = chave estrangeira.

- **usuario** (<u>id</u>, nome, email *[único]*, senha_hash, telefone, perfil, ativo, criado_em, atualizado_em)
- **endereco** (<u>id</u>, #usuario_id → usuario, apelido, cep, logradouro, numero, complemento, bairro, cidade, uf, ativo, criado_em) — chave candidata adicional *(id, usuario_id)*
- **categoria** (<u>id</u>, nome *[único, sem caixa]*, descricao, ativa, criado_em)
- **produto** (<u>id</u>, #categoria_id → categoria, nome, descricao, preco, estoque, imagem_url, ativo, criado_em, atualizado_em)
- **pedido** (<u>id</u>, #usuario_id → usuario, #(endereco_id, usuario_id) → endereco(id, usuario_id), modalidade, status, taxa_entrega, observacao, criado_em, atualizado_em)
- **item_pedido** (<u>#pedido_id, #produto_id</u>, quantidade, preco_unitario)
- **pagamento** (<u>id</u>, #pedido_id → pedido *[único]*, forma, status, codigo_transacao *[único]*, criado_em, atualizado_em)
- **historico_status_pedido** (<u>id</u>, #pedido_id → pedido, status_anterior, status_novo, #usuario_id → usuario, registrado_em)
- **vw_pedido_total** (visão): pedido_id, usuario_id, modalidade, status, criado_em, subtotal, taxa_entrega, total, quantidade_itens

### 2.1. Mapeamento classe → tabela

| Classe (UML) | Tabela | Observação |
|---|---|---|
| `Usuario` | `usuario` | `Perfil` (enumeração) → `VARCHAR` + `CHECK` |
| `Endereco` | `endereco` | Composição com `Usuario` |
| `Categoria`, `Produto` | `categoria`, `produto` | Associação 1:N |
| `Pedido` | `pedido` | `Modalidade` e `StatusPedido` → `VARCHAR` + `CHECK` |
| `ItemPedido` | `item_pedido` | Classe de associação; PK composta |
| `Pagamento` | `pagamento` | 1:1 implementado por FK + `UNIQUE` |
| `HistoricoStatusPedido` | `historico_status_pedido` | — |
| `Carrinho`, `ItemCarrinho` | *(não persistidas)* | Mantidas na sessão do navegador ([ADR-005](decisoes-arquiteturais/ADR-005-carrinho-em-sessao.md)) |
| Operações `calcular_subtotal()` / `calcular_total()` | `vw_pedido_total` | Valores derivados calculados, não armazenados |

## 3. Normalização

| Forma normal | Verificação | Resultado |
|---|---|---|
| **1FN** | Todos os atributos são atômicos e não há grupos repetidos. Os itens do pedido ficam em `item_pedido`, e não em colunas repetidas no pedido; os endereços ficam em uma tabela própria, e não em campos múltiplos do usuário. | Atende |
| **2FN** | A única PK composta é `item_pedido(pedido_id, produto_id)`; `quantidade` e `preco_unitario` dependem da chave **inteira** (o preço praticado é daquele produto **naquele** pedido). Nas demais tabelas a PK é simples. | Atende |
| **3FN** | Não há dependências transitivas entre atributos não-chave, com as decisões documentadas abaixo. **Subtotal e total não são armazenados** (seriam derivados dos itens); são calculados pela visão `vw_pedido_total`. | Atende, com as exceções controladas abaixo |

### 3.1. Decisões conscientes (redundância controlada)

| # | Situação | Análise | Decisão |
|---|---|---|---|
| N1 | `item_pedido.preco_unitario` repete `produto.preco` | **Não é redundância.** O preço praticado é um fato histórico do pedido (RN007) e pode divergir do preço atual. | Mantido |
| N2 | `pedido.taxa_entrega` | É o valor **vigente no momento** da compra; o parâmetro pode mudar depois. Não é derivável. | Mantido |
| N3 | `pedido.status` × último registro de `historico_status_pedido` | O status atual é derivável do histórico (redundância). É mantido para simplificar filtros e índices (`ix_pedido_status_data`) e para permitir restrições `CHECK`. A consistência é garantida porque o serviço atualiza os dois **na mesma transação**. | Redundância controlada e documentada |
| N4 | `endereco.cep` → `cidade`, `uf` | Em tese, o CEP determina a cidade e a UF (dependência transitiva). Porém, há CEPs genéricos de cidade e mudanças de logradouro, e normalizar exigiria manter uma base nacional de CEPs (fora do escopo). | Mantido no endereço, sem tabela de CEP |
| N5 | Endereço "congelado" para o histórico | Em vez de copiar o endereço para o pedido, os endereços são **imutáveis**, com exclusão lógica (RN015). Assim os pedidos antigos continuam apontando para os dados corretos, sem duplicação. | Imutabilidade |

## 4. Modelo físico — decisões

| Decisão | Justificativa |
|---|---|
| `INTEGER GENERATED ALWAYS AS IDENTITY` nas chaves | Padrão SQL; impede a inserção manual de IDs; capacidade suficiente para o volume acadêmico. |
| Domínios como `VARCHAR` + `CHECK`, e não `ENUM` | Mais simples de evoluir (alterar uma restrição em vez de um tipo) e legível no dicionário. |
| `NUMERIC(10,2)` para valores monetários | Precisão decimal exata; nunca ponto flutuante (RN008). |
| `TIMESTAMPTZ` | Armazena o instante em UTC; a aplicação exibe no fuso `America/Sao_Paulo` (RNF014). |
| FK composta `fk_pedido_endereco_do_usuario` | Garante no banco que o endereço pertence ao cliente do pedido (RN015/RN017). |
| `ON DELETE RESTRICT` em entidades de negócio | Impede a perda de histórico (RN016); `CASCADE` apenas em partes do pedido (itens, pagamento, histórico). |
| Índices parciais (`WHERE ativo`) | Otimizam as consultas da vitrine e da lista de endereços ativos. |
| Gatilho `fn_definir_atualizado_em` | Mantém `atualizado_em` sem depender da aplicação. |
| Função `fn_normalizar_busca` | Busca sem diferenciar acentos e maiúsculas (RF003) usando apenas funções nativas, sem a extensão `unaccent`. |
| Visão `vw_pedido_total` | Centraliza o cálculo de subtotal e total (RN008). |

## 5. Restrições de integridade

| Tipo | Restrições |
|---|---|
| Entidade (PK) | `pk_usuario`, `pk_endereco`, `pk_categoria`, `pk_produto`, `pk_pedido`, `pk_item_pedido`, `pk_pagamento`, `pk_historico_status_pedido` |
| Referencial (FK) | `fk_endereco_usuario`, `fk_produto_categoria`, `fk_pedido_usuario`, `fk_pedido_endereco_do_usuario`, `fk_item_pedido_pedido`, `fk_item_pedido_produto`, `fk_pagamento_pedido`, `fk_historico_pedido`, `fk_historico_usuario` |
| Unicidade | `uq_usuario_email`, `uq_endereco_id_usuario`, `uq_categoria_nome` (índice em `lower(nome)`), `uq_pagamento_pedido`, `uq_pagamento_codigo` |
| Domínio (CHECK) | `ck_usuario_*`, `ck_endereco_*`, `ck_categoria_nome`, `ck_produto_*`, `ck_pedido_*`, `ck_item_pedido_*`, `ck_pagamento_*`, `ck_historico_*` (detalhadas no [dicionário](08-dicionario-de-dados.md)) |
| Semântica (aplicação) | Regras dependentes de estado e transição: RN003, RN005, RN009 (revalidação), RN010 (transições), RN011, RN014 |

## 6. Verificação realizada

Em 2026-12-07, os scripts `schema.sql` e `seed.sql` foram executados com sucesso em uma instância temporária do **PostgreSQL 16.2**. Em seguida rodou o script [`validacao_schema.sql`](../tests/database/validacao_schema.sql):

- **3 cenários positivos** aprovados: pedido de entrega com total calculado pela visão; pedido de retirada; busca sem acento.
- **26 cenários negativos** rejeitados, cada um pela restrição esperada.

Para repetir a verificação, siga as instruções no cabeçalho do script.
