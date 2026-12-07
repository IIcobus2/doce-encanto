# 04 — Regras de Negócio

As regras de negócio (RN) são **independentes da tecnologia** e devem ser implementadas na camada **Model** (entidades e serviços de domínio), nunca apenas na interface. Quando aplicável, o banco reforça a regra por meio de restrições (`CHECK`, `UNIQUE`, `FOREIGN KEY`); a coluna "Reforço no BD" indica onde isso acontece.

Os parâmetros fictícios (valores e cidade) ficam em variáveis de configuração ([06-arquitetura.md](06-arquitetura.md) §9).

| ID | Nome | Descrição | Reforço no BD |
|---|---|---|---|
| RN001 | Disponibilidade de produto | Um produto aparece na vitrine somente se estiver **ativo** e sua **categoria estiver ativa**. Ele só pode ser adicionado ao carrinho se o **estoque for maior que zero**; caso contrário, é exibido como "Esgotado", com o botão de compra desabilitado. | — |
| RN002 | Quantidade por item | A quantidade de cada item no carrinho ou no pedido deve ser um número inteiro entre **1** e o **menor valor entre o estoque disponível e 20**. | `item_pedido.quantidade BETWEEN 1 AND 20` |
| RN003 | Valor mínimo do pedido | O subtotal do pedido deve ser de **pelo menos R$ 20,00** (parâmetro `VALOR_MINIMO_PEDIDO`). | — |
| RN004 | Taxa de entrega | A modalidade `ENTREGA` cobra uma taxa fixa de **R$ 8,00** (parâmetro `TAXA_ENTREGA`); a modalidade `RETIRADA` não tem taxa. A taxa vigente é gravada no pedido. | `ck_pedido_modalidade_endereco` |
| RN005 | Área de entrega | Só há entrega para endereços na cidade atendida (parâmetro `CIDADE_ENTREGA`/`UF_ENTREGA`). A comparação ignora maiúsculas, minúsculas e acentos. Endereços de outras cidades podem ser cadastrados, mas não são aceitos na finalização com entrega. | — |
| RN006 | Autenticação para comprar | Qualquer visitante pode montar o carrinho, mas a **finalização exige autenticação**. Após o login, o carrinho da sessão é preservado. | — |
| RN007 | Congelamento de preço | Cada item do pedido registra o **preço unitário vigente no momento da compra**. Mudanças posteriores de preço não alteram pedidos existentes. | `item_pedido.preco_unitario` |
| RN008 | Cálculo do total | **Subtotal** = Σ (quantidade × preço unitário); **Total** = subtotal + taxa de entrega. Os valores usam aritmética decimal com 2 casas (nunca ponto flutuante). | `vw_pedido_total` |
| RN009 | Controle de estoque | Na finalização, o sistema **revalida** disponibilidade, preço e estoque de cada item e **baixa o estoque na mesma transação** que cria o pedido. Se algum item não tiver estoque suficiente, **nada é gravado** e o cliente é informado de qual item ajustar. No cancelamento, o estoque é **devolvido**. | `produto.estoque >= 0` |
| RN010 | Ciclo de vida do pedido | Transições permitidas: `RECEBIDO → EM_PREPARO` ou `CANCELADO`; `EM_PREPARO → SAIU_PARA_ENTREGA` (somente entrega), `PRONTO_PARA_RETIRADA` (somente retirada) ou `CANCELADO`; `SAIU_PARA_ENTREGA → ENTREGUE`; `PRONTO_PARA_RETIRADA → ENTREGUE`. `ENTREGUE` e `CANCELADO` são finais. Ver o [diagrama de estados](../diagrams/estados/estado-pedido.md). | `ck_pedido_status`, `ck_pedido_status_modalidade` |
| RN011 | Cancelamento pelo cliente | O cliente só pode cancelar o próprio pedido enquanto o status for `RECEBIDO`. Depois disso, apenas o administrador cancela (até `EM_PREPARO`). | — |
| RN012 | Pagamento simulado | `PIX_SIMULADO` e `CARTAO_SIMULADO` geram pagamento `APROVADO` no ato, com código de transação fictício (UUID). `NA_ENTREGA` gera pagamento `PENDENTE`, que passa a `APROVADO` quando o pedido fica `ENTREGUE`. No cancelamento, o pagamento `APROVADO` passa a `ESTORNADO` e o `PENDENTE` passa a `CANCELADO`. **Nenhum dado de cartão ou conta é solicitado nem armazenado.** | `ck_pagamento_forma`, `ck_pagamento_status` |
| RN013 | E-mail único | Cada conta tem um e-mail único. O e-mail é normalizado (espaços removidos e letras minúsculas) antes de gravar e comparar. | `uq_usuario_email`, `ck_usuario_email` |
| RN014 | Política de senha | A senha deve ter **no mínimo 8 caracteres**, com pelo menos **uma letra e um número**. A confirmação deve ser igual à senha. | — (somente o hash é armazenado) |
| RN015 | Endereço de entrega | A modalidade `ENTREGA` exige um endereço **ativo pertencente ao próprio cliente**. Endereços **não são editáveis**; para corrigir, o cliente cadastra outro. A remoção é **lógica** (`ativo = false`), o que preserva o histórico dos pedidos. | `fk_pedido_endereco_do_usuario` (FK composta) |
| RN016 | Exclusão no catálogo | Produto já incluído em algum pedido **não pode ser excluído**, apenas desativado. Categoria com produtos **não pode ser excluída**, apenas desativada. | `ON DELETE RESTRICT` |
| RN017 | Isolamento de dados | O cliente só acessa os próprios pedidos e endereços. A tentativa de acessar um recurso de outro cliente retorna "não encontrado" (404), sem revelar que o recurso existe. | — |
| RN018 | Perfil administrativo | O cadastro público sempre cria contas com perfil `CLIENTE`. Contas `ADMIN` são criadas apenas por comando de linha (`flask criar-admin`) por quem tem acesso ao servidor. | `ck_usuario_perfil` |
| RN019 | Validação do catálogo | Nome de categoria único (2 a 50 caracteres); nome de produto com 3 a 80 caracteres; preço entre R$ 0,01 e R$ 9.999,99; estoque inteiro entre 0 e 9.999; URL da imagem, se informada, deve começar com `https://` ou `/static/`. | `uq_categoria_nome`, `ck_produto_*` |
| RN020 | Histórico de status | Toda criação de pedido e toda mudança de status gera um registro com o status anterior, o novo status, a data/hora e o usuário responsável. | `historico_status_pedido` |
| RN021 | Regras de autenticação | Uma falha de login exibe uma mensagem **genérica** ("E-mail ou senha inválidos"), sem indicar qual dos dois está errado. Contas com `ativo = false` não podem autenticar. | `usuario.ativo` |

## Rastreabilidade resumida RN → RF

| RN | RFs |
|---|---|
| RN001 | RF001, RF002, RF003, RF004, RF008 |
| RN002 | RF004, RF008, RF010 |
| RN003, RN004, RN005 | RF010 |
| RN007 | RF010, RF015 |
| RN006 | RF008, RF010, RF020 |
| RN008 | RF010, RF018 |
| RN009 | RF010, RF013, RF017 |
| RN010 | RF013, RF017 |
| RN011 | RF013 |
| RN012 | RF010, RF011, RF013, RF017 |
| RN013 | RF005 |
| RN014 | RF005, RF006, RF019 |
| RN015 | RF009, RF010 |
| RN016 | RF014, RF015 |
| RN017 | RF009, RF012, RF020 |
| RN018 | RF005, RF016, RF020 |
| RN019 | RF014, RF015 |
| RN020 | RF012, RF017 |
| RN021 | RF006 |
