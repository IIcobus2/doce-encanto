# 08 — Dicionário de Dados

- **SGBD:** PostgreSQL 16+
- **Fonte:** [`database/schema.sql`](../database/schema.sql). Em caso de divergência, prevalece o script, e este documento deve ser corrigido.
- **Legenda:** **Obrig.** = obrigatório (`NOT NULL`); **PK** = chave primária; **FK** = chave estrangeira; **UK** = valor único; **CK** = restrição `CHECK`; **—** = não se aplica.
- **Fuso:** todas as colunas `TIMESTAMPTZ` armazenam o instante em UTC; a exibição usa `America/Sao_Paulo`.

---

## 1. Tabela `usuario`

**Descrição:** contas de clientes e administradores. **Requisitos:** RF005, RF006, RF019, RF020.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_usuario` | Identificador do usuário | Referenciado por `endereco.usuario_id`, `pedido.usuario_id`, `historico_status_pedido.usuario_id` |
| nome | VARCHAR | 100 | Sim | — | CK `ck_usuario_nome`: ≥ 2 caracteres não brancos | Nome completo para exibição e entrega | — |
| email | VARCHAR | 254 | Sim | — | UK `uq_usuario_email`; CK `ck_usuario_email`: minúsculo, sem espaços nas pontas, formato `x@y.z` | Login e contato (RN013) | — |
| senha_hash | VARCHAR | 255 | Sim | — | — | Hash com sal da senha (Werkzeug). **Nunca** a senha em texto puro (RNF004) | — |
| telefone | VARCHAR | 11 | Não | NULL | CK `ck_usuario_telefone`: 10 ou 11 dígitos | Telefone com DDD, somente dígitos | — |
| perfil | VARCHAR | 10 | Sim | `'CLIENTE'` | CK `ck_usuario_perfil`: `CLIENTE`, `ADMIN` | Perfil de acesso (RN018) | — |
| ativo | BOOLEAN | — | Sim | `TRUE` | — | Conta habilitada; `FALSE` impede o login (RN021) | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora de criação | — |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | Gatilho `tg_usuario_atualizado_em` | Data/hora da última alteração | — |

## 2. Tabela `endereco`

**Descrição:** endereços de entrega do cliente; imutáveis, com exclusão lógica (RN015). **Requisitos:** RF009, RF010.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_endereco`; UK `uq_endereco_id_usuario` (id, usuario_id) | Identificador do endereço | Referenciado por `pedido(endereco_id, usuario_id)` |
| usuario_id | INTEGER | — | Sim | — | FK `fk_endereco_usuario` → `usuario.id` (RESTRICT) | Dono do endereço | N:1 com `usuario` |
| apelido | VARCHAR | 30 | Sim | — | CK `ck_endereco_obrigatorios` (não vazio) | Nome amigável (ex.: "Casa", "Trabalho") | — |
| cep | CHAR | 8 | Sim | — | CK `ck_endereco_cep`: 8 dígitos | CEP sem hífen | — |
| logradouro | VARCHAR | 120 | Sim | — | CK não vazio | Rua, avenida etc. | — |
| numero | VARCHAR | 10 | Sim | — | CK não vazio | Número (aceita "S/N") | — |
| complemento | VARCHAR | 60 | Não | NULL | — | Apartamento, bloco, referência | — |
| bairro | VARCHAR | 60 | Sim | — | CK não vazio | Bairro | — |
| cidade | VARCHAR | 60 | Sim | — | CK não vazio | Cidade; comparada com `CIDADE_ENTREGA` (RN005) | — |
| uf | CHAR | 2 | Sim | — | CK `ck_endereco_uf`: 2 letras maiúsculas | Unidade federativa | — |
| ativo | BOOLEAN | — | Sim | `TRUE` | — | `FALSE` = removido pelo cliente (exclusão lógica) | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora do cadastro | — |

**Índices:** `ix_endereco_usuario (usuario_id) WHERE ativo`.

## 3. Tabela `categoria`

**Descrição:** categorias da vitrine. **Requisitos:** RF002, RF014.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_categoria` | Identificador da categoria | Referenciado por `produto.categoria_id` |
| nome | VARCHAR | 50 | Sim | — | CK `ck_categoria_nome`: 2 a 50 caracteres; UK `uq_categoria_nome` em `lower(nome)` | Nome exibido no filtro (RN019) | — |
| descricao | VARCHAR | 255 | Não | NULL | — | Texto de apoio | — |
| ativa | BOOLEAN | — | Sim | `TRUE` | — | `FALSE` oculta a categoria e seus produtos (RN001) | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora do cadastro | — |

## 4. Tabela `produto`

**Descrição:** doces comercializados. **Requisitos:** RF001–RF004, RF015.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_produto` | Identificador do produto | Referenciado por `item_pedido.produto_id` |
| categoria_id | INTEGER | — | Sim | — | FK `fk_produto_categoria` → `categoria.id` (RESTRICT) | Categoria do produto | N:1 com `categoria` |
| nome | VARCHAR | 80 | Sim | — | CK `ck_produto_nome`: 3 a 80 caracteres | Nome comercial | — |
| descricao | VARCHAR | 500 | Não | NULL | — | Ingredientes, porção, observações | — |
| preco | NUMERIC | 10,2 | Sim | — | CK `ck_produto_preco`: > 0 e ≤ 9.999,99 | Preço atual de venda (R$) | — |
| estoque | INTEGER | — | Sim | `0` | CK `ck_produto_estoque`: 0 a 9.999 | Unidades disponíveis (RN009) | — |
| imagem_url | VARCHAR | 500 | Não | NULL | CK `ck_produto_imagem_url`: `https://…` ou `/static/…` | Imagem do produto ([ADR-007](decisoes-arquiteturais/ADR-007-imagens-de-produtos.md)) | — |
| ativo | BOOLEAN | — | Sim | `TRUE` | — | `FALSE` oculta o produto da vitrine (RN001, RN016) | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora do cadastro | — |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | Gatilho `tg_produto_atualizado_em` | Última alteração | — |

**Índices:** `ix_produto_categoria (categoria_id)`; `ix_produto_vitrine (categoria_id, nome) WHERE ativo`.

## 5. Tabela `pedido`

**Descrição:** pedidos de compra. **Requisitos:** RF010, RF012, RF013, RF016–RF018.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_pedido` | Número do pedido exibido ao cliente | Referenciado por `item_pedido`, `pagamento`, `historico_status_pedido` |
| usuario_id | INTEGER | — | Sim | — | FK `fk_pedido_usuario` → `usuario.id` (RESTRICT) | Cliente que fez o pedido | N:1 com `usuario` |
| endereco_id | INTEGER | — | Condicional | NULL | FK composta `fk_pedido_endereco_do_usuario` (endereco_id, usuario_id) → `endereco(id, usuario_id)`; CK `ck_pedido_modalidade_endereco` | Endereço de entrega; obrigatório se `ENTREGA`, nulo se `RETIRADA` (RN015) | N:0..1 com `endereco` |
| modalidade | VARCHAR | 10 | Sim | — | CK `ck_pedido_modalidade`: `ENTREGA`, `RETIRADA` | Forma de recebimento | — |
| status | VARCHAR | 20 | Sim | `'RECEBIDO'` | CK `ck_pedido_status`: `RECEBIDO`, `EM_PREPARO`, `SAIU_PARA_ENTREGA`, `PRONTO_PARA_RETIRADA`, `ENTREGUE`, `CANCELADO`; CK `ck_pedido_status_modalidade` | Status atual (RN010); redundância controlada com o histórico | — |
| taxa_entrega | NUMERIC | 10,2 | Sim | `0` | CK `ck_pedido_taxa`: ≥ 0; zero se `RETIRADA` | Taxa vigente na compra (RN004) | — |
| observacao | VARCHAR | 300 | Não | NULL | — | Observação do cliente (ex.: "sem granulado") | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora do pedido | — |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | Gatilho `tg_pedido_atualizado_em` | Última alteração | — |

**Índices:** `ix_pedido_usuario_data (usuario_id, criado_em DESC)`; `ix_pedido_status_data (status, criado_em)`; `ix_pedido_endereco (endereco_id) WHERE endereco_id IS NOT NULL`.

## 6. Tabela `item_pedido`

**Descrição:** itens de cada pedido (entidade associativa pedido × produto). **Requisitos:** RF010, RF012.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| pedido_id | INTEGER | — | Sim | — | PK `pk_item_pedido` (parte); FK `fk_item_pedido_pedido` → `pedido.id` (CASCADE) | Pedido ao qual o item pertence | N:1 com `pedido` |
| produto_id | INTEGER | — | Sim | — | PK (parte); FK `fk_item_pedido_produto` → `produto.id` (RESTRICT) | Produto vendido | N:1 com `produto` |
| quantidade | SMALLINT | — | Sim | — | CK `ck_item_pedido_quantidade`: 1 a 20 | Unidades compradas (RN002) | — |
| preco_unitario | NUMERIC | 10,2 | Sim | — | CK `ck_item_pedido_preco`: > 0 | Preço praticado no momento da compra (RN007) | — |

**Índices:** `ix_item_pedido_produto (produto_id)`.

## 7. Tabela `pagamento`

**Descrição:** pagamento **simulado** do pedido (1:1). Não armazena dados financeiros reais (RN012). **Requisitos:** RF011, RF013, RF017.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_pagamento` | Identificador do pagamento | — |
| pedido_id | INTEGER | — | Sim | — | UK `uq_pagamento_pedido`; FK `fk_pagamento_pedido` → `pedido.id` (CASCADE) | Pedido pago | 1:1 com `pedido` |
| forma | VARCHAR | 16 | Sim | — | CK `ck_pagamento_forma`: `PIX_SIMULADO`, `CARTAO_SIMULADO`, `NA_ENTREGA` | Forma escolhida pelo cliente | — |
| status | VARCHAR | 10 | Sim | `'PENDENTE'` | CK `ck_pagamento_status`: `PENDENTE`, `APROVADO`, `ESTORNADO`, `CANCELADO` | Situação do pagamento | — |
| codigo_transacao | UUID | — | Condicional | NULL | UK `uq_pagamento_codigo`; CK `ck_pagamento_codigo`: obrigatório nas formas on-line e nulo em `NA_ENTREGA` | Código fictício gerado pelo simulador | — |
| criado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora do registro | — |
| atualizado_em | TIMESTAMPTZ | — | Sim | `now()` | Gatilho `tg_pagamento_atualizado_em` | Última alteração de status | — |

## 8. Tabela `historico_status_pedido`

**Descrição:** trilha de auditoria do ciclo de vida do pedido (RN020). **Requisitos:** RF012, RF017.

| Atributo | Tipo | Tamanho | Obrig. | Padrão | Restrições | Descrição | Relacionamentos |
|---|---|---|---|---|---|---|---|
| id | INTEGER | — | Sim | IDENTITY (ALWAYS) | PK `pk_historico_status_pedido` | Identificador do registro | — |
| pedido_id | INTEGER | — | Sim | — | FK `fk_historico_pedido` → `pedido.id` (CASCADE) | Pedido alterado | N:1 com `pedido` |
| status_anterior | VARCHAR | 20 | Não | NULL | CK `ck_historico_status_anterior` (mesmo domínio de `pedido.status`) | Status antes da mudança; NULL na criação | — |
| status_novo | VARCHAR | 20 | Sim | — | CK `ck_historico_status_novo`; CK `ck_historico_mudanca`: diferente do anterior | Status após a mudança | — |
| usuario_id | INTEGER | — | Sim | — | FK `fk_historico_usuario` → `usuario.id` (RESTRICT) | Responsável (cliente ou administrador) | N:1 com `usuario` |
| registrado_em | TIMESTAMPTZ | — | Sim | `now()` | — | Data/hora da mudança | — |

**Índices:** `ix_historico_pedido_data (pedido_id, registrado_em)`.

## 9. Visão `vw_pedido_total`

**Descrição:** valores derivados do pedido (RN008); evita armazenar totais (3FN). **Requisitos:** RF010, RF012, RF016, RF018.

| Coluna | Tipo | Origem / cálculo |
|---|---|---|
| pedido_id | INTEGER | `pedido.id` |
| usuario_id | INTEGER | `pedido.usuario_id` |
| modalidade | VARCHAR(10) | `pedido.modalidade` |
| status | VARCHAR(20) | `pedido.status` |
| criado_em | TIMESTAMPTZ | `pedido.criado_em` |
| subtotal | NUMERIC(10,2) | `Σ(item_pedido.quantidade × item_pedido.preco_unitario)` (0 se não houver itens) |
| taxa_entrega | NUMERIC(10,2) | `pedido.taxa_entrega` |
| total | NUMERIC(10,2) | `subtotal + taxa_entrega` |
| quantidade_itens | INTEGER | `Σ(item_pedido.quantidade)` |

## 10. Objetos auxiliares

| Objeto | Tipo | Descrição |
|---|---|---|
| `fn_definir_atualizado_em()` | Função de gatilho (PL/pgSQL) | Atribui `now()` a `atualizado_em` antes de cada `UPDATE` |
| `tg_usuario_atualizado_em`, `tg_produto_atualizado_em`, `tg_pedido_atualizado_em`, `tg_pagamento_atualizado_em` | Gatilhos `BEFORE UPDATE` | Chamam a função acima |
| `fn_normalizar_busca(texto)` | Função SQL `IMMUTABLE` | Converte para minúsculas e remove acentos (RF003) |

## 11. Domínios (valores permitidos)

| Domínio | Valores | Usado em |
|---|---|---|
| Perfil | `CLIENTE`, `ADMIN` | `usuario.perfil` |
| Modalidade | `ENTREGA`, `RETIRADA` | `pedido.modalidade` |
| Status do pedido | `RECEBIDO`, `EM_PREPARO`, `SAIU_PARA_ENTREGA`, `PRONTO_PARA_RETIRADA`, `ENTREGUE`, `CANCELADO` | `pedido.status`, `historico_status_pedido.*` |
| Forma de pagamento | `PIX_SIMULADO`, `CARTAO_SIMULADO`, `NA_ENTREGA` | `pagamento.forma` |
| Status do pagamento | `PENDENTE`, `APROVADO`, `ESTORNADO`, `CANCELADO` | `pagamento.status` |

Os rótulos exibidos ao usuário (por exemplo, `SAIU_PARA_ENTREGA` → "Saiu para entrega") estão em [09-ux-ui.md](09-ux-ui.md) §11.
