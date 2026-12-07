# 05 — Histórias de Usuário e Critérios de Aceitação

As histórias seguem o **modelo de cartão do PIT I** (ID, Título, Requerente, Ação, Comentários, Critérios de aceitação, Regras de negócio, Requisito não funcional, Prioridade e Pontos de história). Isso dá continuidade ao formato exigido naquela disciplina.

- **Prioridade (escala do PIT I):** **A** = essencial (MVP / Must); **B** = importante (Should); **C** = desejável (Could). As letras D e E não foram usadas.
- **Pontos de história:** escala de Fibonacci (1, 2, 3, 5, 8), estimados por complexidade relativa.
- **Critérios de aceitação (CA):** formato *Dado / Quando / Então*. Cada CA é verificado por um caso de teste ([10-plano-de-testes.md](10-plano-de-testes.md)).

## 1. Mapa de afinidade (agrupamento por tema)

| Tema | Histórias | Pontos |
|---|---|---|
| T1 — Vitrine | HU01, HU02, HU03, HU04 | 9 |
| T2 — Conta do cliente | HU05, HU06, HU07, HU10, HU15 | 11 |
| T3 — Compra | HU08, HU09, HU11, HU12 | 18 |
| T4 — Acompanhamento | HU13, HU14 | 6 |
| T5 — Administração da loja | HU16, HU17, HU18, HU19, HU20, HU21 | 21 |
| **Total** | **21 histórias** | **65** |

---

## 2. Tema T1 — Vitrine

### HU01 — Ver a vitrine
- **Requerente:** Visitante
- **Ação:** Como visitante, quero ver os doces disponíveis com foto, nome e preço, para escolher o que comprar sem precisar perguntar à loja.
- **Comentários:** Página inicial; 12 produtos por página; produtos esgotados aparecem com o selo "Esgotado".
- **Critérios de aceitação:**
  - CA#1 — Dado que existem produtos ativos de categorias ativas, quando acesso a página inicial, então vejo cada produto com imagem, nome e preço em R$.
  - CA#2 — Dado um produto inativo ou de categoria inativa, quando acesso a vitrine, então ele não é exibido.
  - CA#3 — Dado um produto ativo com estoque 0, quando acesso a vitrine, então ele aparece com o selo "Esgotado" e sem o botão "Adicionar".
  - CA#4 — Dado que não há produtos disponíveis, quando acesso a vitrine, então vejo a mensagem "Ainda não há doces disponíveis. Volte em breve!".
- **Regras de negócio:** RN001
- **Requisito não funcional:** RNF002, RNF003, RNF007
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF001

### HU02 — Filtrar por categoria
- **Requerente:** Visitante
- **Ação:** Como visitante, quero filtrar os doces por categoria, para encontrar rapidamente o tipo de doce que procuro.
- **Critérios de aceitação:**
  - CA#1 — Dado que seleciono a categoria "Brigadeiros", quando o filtro é aplicado, então vejo apenas produtos dessa categoria e o filtro ativo fica destacado.
  - CA#2 — Dado um filtro aplicado, quando seleciono "Todos", então a vitrine completa volta a ser exibida.
  - CA#3 — Dado uma categoria inativa, quando vejo a lista de filtros, então ela não aparece.
- **Regras de negócio:** RN001
- **Requisito não funcional:** RNF001
- **Prioridade:** A — **Pontos:** 2 — **RF:** RF002

### HU03 — Buscar por nome
- **Requerente:** Visitante
- **Ação:** Como visitante, quero buscar um doce pelo nome, para chegar direto ao produto que desejo.
- **Critérios de aceitação:**
  - CA#1 — Dado o termo "pistache", quando faço a busca, então vejo os produtos disponíveis cujo nome contém "Pistache", sem diferença entre maiúsculas e minúsculas.
  - CA#2 — Dado o termo "pao de mel" (sem acento), quando faço a busca, então o produto "Pão de mel" é encontrado.
  - CA#3 — Dado um termo sem resultados, quando faço a busca, então vejo "Nenhum doce encontrado para 'termo'" e um link para limpar a busca.
- **Regras de negócio:** RN001
- **Prioridade:** B — **Pontos:** 2 — **RF:** RF003

### HU04 — Ver detalhes do produto
- **Requerente:** Visitante
- **Ação:** Como visitante, quero ver os detalhes de um doce, para conhecer a descrição e decidir a quantidade.
- **Critérios de aceitação:**
  - CA#1 — Dado um produto disponível, quando abro seus detalhes, então vejo imagem, nome, categoria, descrição, preço, disponibilidade e um seletor de quantidade.
  - CA#2 — Dado um produto inexistente ou inativo, quando acesso a sua URL, então vejo a página "Página não encontrada" (404).
- **Regras de negócio:** RN001, RN002
- **Requisito não funcional:** RNF003
- **Prioridade:** A — **Pontos:** 2 — **RF:** RF004

---

## 3. Tema T2 — Conta do cliente

### HU05 — Criar conta
- **Requerente:** Visitante
- **Ação:** Como visitante, quero criar uma conta com e-mail e senha, para poder finalizar pedidos e acompanhá-los.
- **Comentários:** Exibir um aviso de privacidade resumido (LGPD) e exigir a confirmação de ciência.
- **Critérios de aceitação:**
  - CA#1 — Dado dados válidos, quando envio o cadastro, então a conta é criada com perfil CLIENTE, sou autenticado e vejo "Conta criada com sucesso!".
  - CA#2 — Dado um e-mail já cadastrado (inclusive com outra combinação de maiúsculas e minúsculas), quando envio, então vejo "Este e-mail já está cadastrado" no campo e-mail.
  - CA#3 — Dado uma senha sem número ou com menos de 8 caracteres, quando envio, então vejo a regra da senha descrita junto ao campo.
  - CA#4 — Dado confirmação de senha diferente, quando envio, então vejo "As senhas não coincidem".
  - CA#5 — Dado que um erro ocorreu, quando o formulário é reexibido, então os campos já preenchidos (exceto as senhas) são mantidos.
- **Regras de negócio:** RN013, RN014, RN018
- **Requisito não funcional:** RNF004, RNF005, RNF011
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF005

### HU06 — Entrar na conta
- **Requerente:** Cliente / Administrador
- **Ação:** Como usuário cadastrado, quero entrar com e-mail e senha, para acessar meus pedidos ou a administração.
- **Critérios de aceitação:**
  - CA#1 — Dado credenciais válidas de um cliente, quando entro, então sou redirecionado à página de origem (ou à vitrine) e vejo meu nome no menu.
  - CA#2 — Dado credenciais válidas de um administrador, quando entro, então sou redirecionado ao painel administrativo.
  - CA#3 — Dado e-mail ou senha inválidos, quando tento entrar, então vejo "E-mail ou senha inválidos", sem indicação de qual campo está errado.
  - CA#4 — Dado uma conta desativada, quando tento entrar, então o acesso é negado com a mesma mensagem genérica.
- **Regras de negócio:** RN014, RN021
- **Requisito não funcional:** RNF005
- **Prioridade:** A — **Pontos:** 2 — **RF:** RF006

### HU07 — Sair da conta
- **Requerente:** Cliente / Administrador
- **Ação:** Como usuário autenticado, quero sair da conta, para proteger meus dados em dispositivos compartilhados.
- **Critérios de aceitação:**
  - CA#1 — Dado que estou autenticado, quando clico em "Sair", então a sessão é encerrada, volto à vitrine e vejo "Você saiu da sua conta".
  - CA#2 — Dado que saí, quando tento acessar "Meus pedidos", então sou levado ao login.
- **Prioridade:** A — **Pontos:** 1 — **RF:** RF007

### HU10 — Gerenciar endereços
- **Requerente:** Cliente
- **Ação:** Como cliente, quero cadastrar e remover endereços de entrega, para não precisar digitá-los em cada pedido.
- **Comentários:** Endereços não são editáveis (RN015); para corrigir, o cliente cadastra outro.
- **Critérios de aceitação:**
  - CA#1 — Dado dados válidos (apelido, CEP de 8 dígitos, logradouro, número, bairro, cidade e UF), quando salvo, então o endereço aparece na minha lista.
  - CA#2 — Dado um CEP com formato inválido, quando salvo, então vejo "Informe um CEP válido com 8 dígitos".
  - CA#3 — Dado um endereço meu, quando confirmo a remoção, então ele deixa de aparecer na lista e na finalização, mas os pedidos antigos continuam mostrando o endereço.
  - CA#4 — Dado o ID de um endereço de outro cliente, quando tento removê-lo, então recebo 404.
- **Regras de negócio:** RN015, RN017
- **Requisito não funcional:** RNF003
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF009

### HU15 — Editar perfil
- **Requerente:** Cliente
- **Ação:** Como cliente, quero alterar meu nome, telefone e senha, para manter meus dados atualizados.
- **Critérios de aceitação:**
  - CA#1 — Dado novo nome e telefone válidos, quando salvo, então vejo "Dados atualizados".
  - CA#2 — Dado uma senha atual incorreta, quando tento trocar a senha, então vejo "Senha atual incorreta" e a senha não é alterada.
- **Regras de negócio:** RN014
- **Prioridade:** C — **Pontos:** 2 — **RF:** RF019

---

## 4. Tema T3 — Compra

### HU08 — Adicionar ao carrinho
- **Requerente:** Visitante
- **Ação:** Como visitante, quero adicionar doces ao carrinho com a quantidade desejada, para montar minha compra antes de me identificar.
- **Critérios de aceitação:**
  - CA#1 — Dado um produto disponível, quando adiciono 2 unidades, então vejo "Produto adicionado ao carrinho" e o contador do carrinho é atualizado.
  - CA#2 — Dado um produto já presente no carrinho, quando o adiciono novamente, então as quantidades são somadas, respeitando o limite.
  - CA#3 — Dado uma quantidade acima do estoque ou de 20, quando adiciono, então vejo "Quantidade indisponível. Máximo: N" e o carrinho não é alterado.
  - CA#4 — Dado um produto esgotado, quando tento adicioná-lo (inclusive por requisição direta), então a operação é recusada.
- **Regras de negócio:** RN001, RN002, RN006
- **Requisito não funcional:** RNF001
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF008

### HU09 — Revisar o carrinho
- **Requerente:** Visitante
- **Ação:** Como visitante, quero alterar quantidades e remover itens do carrinho, vendo o subtotal, para ajustar a compra.
- **Critérios de aceitação:**
  - CA#1 — Dado itens no carrinho, quando altero uma quantidade, então o subtotal do item e o subtotal geral são recalculados.
  - CA#2 — Dado um item, quando clico em "Remover", então ele sai do carrinho e vejo a opção "Desfazer" durante a mesma visualização.
  - CA#3 — Dado um carrinho vazio, quando o acesso, então vejo "Seu carrinho está vazio" e um botão "Ver doces".
  - CA#4 — Dado um subtotal abaixo de R$ 20,00, quando vejo o carrinho, então vejo quanto falta para o pedido mínimo e o botão "Finalizar" fica desabilitado.
- **Regras de negócio:** RN002, RN003, RN008
- **Prioridade:** A — **Pontos:** 2 — **RF:** RF008

### HU11 — Finalizar pedido
- **Requerente:** Cliente
- **Ação:** Como cliente, quero escolher entre entrega e retirada, informar o endereço e confirmar o pedido vendo o total, para concluir minha compra com segurança.
- **Comentários:** É a história de maior risco técnico (transação, estoque e concorrência). Ver o [diagrama de sequência SD01](../diagrams/sequencia/sd01-finalizar-pedido.md).
- **Critérios de aceitação:**
  - CA#1 — Dado que não estou autenticado, quando clico em "Finalizar", então sou levado ao login e, após entrar, volto à finalização com o carrinho preservado.
  - CA#2 — Dado a modalidade "Entrega" e um endereço meu na cidade atendida, quando reviso, então vejo subtotal, taxa de R$ 8,00 e total.
  - CA#3 — Dado a modalidade "Retirada", quando reviso, então a taxa é R$ 0,00 e o endereço da loja é exibido.
  - CA#4 — Dado um endereço fora da cidade atendida, quando confirmo com entrega, então vejo "No momento entregamos apenas em {cidade}/{UF}. Escolha retirada ou outro endereço."
  - CA#5 — Dado que outro cliente comprou o último item antes da minha confirmação, quando confirmo, então nenhum pedido é criado e vejo qual item está com estoque insuficiente.
  - CA#6 — Dado dados válidos, quando confirmo, então o pedido é criado com status RECEBIDO, o estoque é baixado, o carrinho é esvaziado e vejo a tela de confirmação com o número do pedido.
  - CA#7 — Dado que o preço de um produto mudou depois de ele entrar no carrinho, quando reviso, então vejo o preço atual e um aviso de alteração antes de confirmar.
- **Regras de negócio:** RN002, RN003, RN004, RN005, RN006, RN007, RN008, RN009, RN015, RN020
- **Requisito não funcional:** RNF012
- **Prioridade:** A — **Pontos:** 8 — **RF:** RF010

### HU12 — Escolher forma de pagamento (simulado)
- **Requerente:** Cliente
- **Ação:** Como cliente, quero escolher entre Pix, cartão ou pagamento na entrega (todos simulados), para entender como a loja receberá o pagamento.
- **Comentários:** A interface deve deixar claro que **é uma simulação** e não pedir dados de cartão.
- **Critérios de aceitação:**
  - CA#1 — Dado "Pix (simulado)" ou "Cartão (simulado)", quando confirmo o pedido, então o pagamento fica APROVADO e recebe um código de transação fictício.
  - CA#2 — Dado "Pagar na entrega/retirada", quando confirmo, então o pagamento fica PENDENTE.
  - CA#3 — Dado qualquer forma de pagamento, quando vejo a tela de pagamento, então nenhum campo de número de cartão, CVV ou dado bancário é exibido e há um aviso "Pagamento simulado — ambiente acadêmico".
- **Regras de negócio:** RN012
- **Requisito não funcional:** RNF011
- **Prioridade:** A — **Pontos:** 5 — **RF:** RF011

---

## 5. Tema T4 — Acompanhamento

### HU13 — Acompanhar meus pedidos
- **Requerente:** Cliente
- **Ação:** Como cliente, quero ver meus pedidos e o status atual de cada um, para saber quando meu doce chegará.
- **Critérios de aceitação:**
  - CA#1 — Dado que tenho pedidos, quando acesso "Meus pedidos", então vejo a lista do mais recente para o mais antigo, com número, data, total e status.
  - CA#2 — Dado um pedido meu, quando abro os detalhes, então vejo itens, valores, modalidade, endereço, pagamento e a linha do tempo dos status com data e hora.
  - CA#3 — Dado o número de um pedido de outro cliente, quando tento acessá-lo, então recebo 404.
  - CA#4 — Dado que não tenho pedidos, quando acesso a página, então vejo "Você ainda não fez pedidos" e um botão "Ver doces".
- **Regras de negócio:** RN017, RN020
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF012

### HU14 — Cancelar meu pedido
- **Requerente:** Cliente
- **Ação:** Como cliente, quero cancelar um pedido que ainda não entrou em preparo, para desistir da compra sem precisar contatar a loja.
- **Critérios de aceitação:**
  - CA#1 — Dado um pedido meu com status RECEBIDO, quando confirmo o cancelamento na caixa de confirmação, então o status passa a CANCELADO, o estoque é devolvido e o pagamento é estornado ou cancelado.
  - CA#2 — Dado um pedido em EM_PREPARO ou em status posterior, quando vejo os detalhes, então o botão "Cancelar" não é exibido e uma requisição direta é recusada com a mensagem "Este pedido não pode mais ser cancelado".
- **Regras de negócio:** RN009, RN010, RN011, RN012, RN020
- **Prioridade:** B — **Pontos:** 3 — **RF:** RF013

---

## 6. Tema T5 — Administração da loja

### HU16 — Gerenciar categorias
- **Requerente:** Administrador
- **Ação:** Como administradora, quero cadastrar, editar e ativar/desativar categorias, para organizar a vitrine.
- **Critérios de aceitação:**
  - CA#1 — Dado um nome novo e válido, quando salvo, então a categoria é criada e aparece na lista.
  - CA#2 — Dado um nome já existente (ignorando maiúsculas e minúsculas), quando salvo, então vejo "Já existe uma categoria com este nome".
  - CA#3 — Dado uma categoria com produtos, quando tento excluí-la, então vejo "A categoria possui produtos; desative-a em vez de excluir".
- **Regras de negócio:** RN016, RN019
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF014

### HU17 — Gerenciar produtos
- **Requerente:** Administrador
- **Ação:** Como administradora, quero cadastrar e editar produtos com preço, estoque e foto, para manter a vitrine atualizada.
- **Critérios de aceitação:**
  - CA#1 — Dado dados válidos, quando salvo, então o produto é criado e aparece na vitrine se estiver ativo e com estoque.
  - CA#2 — Dado preço ≤ 0 ou estoque negativo, quando salvo, então vejo a mensagem de validação junto ao campo.
  - CA#3 — Dado um produto já vendido, quando tento excluí-lo, então vejo "Produto já vendido; desative-o em vez de excluir".
  - CA#4 — Dado que altero o preço, quando consulto pedidos antigos, então eles mantêm o preço original.
- **Regras de negócio:** RN007, RN016, RN019
- **Prioridade:** A — **Pontos:** 5 — **RF:** RF015

### HU18 — Ver pedidos da loja
- **Requerente:** Administrador
- **Ação:** Como administradora, quero listar os pedidos filtrando por status e data, para organizar a produção do dia.
- **Critérios de aceitação:**
  - CA#1 — Dado pedidos em vários status, quando filtro por "RECEBIDO", então vejo apenas os pedidos recebidos, do mais antigo para o mais recente (fila de produção).
  - CA#2 — Dado um pedido, quando abro os detalhes, então vejo cliente, telefone, itens, modalidade, endereço, pagamento e histórico.
- **Regras de negócio:** RN018
- **Prioridade:** A — **Pontos:** 3 — **RF:** RF016

### HU19 — Atualizar status do pedido
- **Requerente:** Administrador
- **Ação:** Como administradora, quero avançar o status do pedido, para que o cliente acompanhe a preparação e a entrega.
- **Critérios de aceitação:**
  - CA#1 — Dado um pedido RECEBIDO, quando vejo as ações, então só aparecem "Iniciar preparo" e "Cancelar".
  - CA#2 — Dado um pedido de retirada em EM_PREPARO, quando avanço, então o status passa a PRONTO_PARA_RETIRADA (e não SAIU_PARA_ENTREGA).
  - CA#3 — Dado uma transição inválida enviada diretamente (por exemplo, RECEBIDO → ENTREGUE), quando processada, então é recusada com "Transição de status inválida".
  - CA#4 — Dado um pedido com pagamento na entrega, quando marco como ENTREGUE, então o pagamento passa a APROVADO.
  - CA#5 — Dado qualquer mudança de status, quando concluída, então um registro de histórico é criado com o meu usuário e a data/hora.
- **Regras de negócio:** RN009, RN010, RN012, RN020
- **Prioridade:** A — **Pontos:** 5 — **RF:** RF017

### HU20 — Painel do dia
- **Requerente:** Administrador
- **Ação:** Como administradora, quero ver um resumo dos pedidos do dia, para ter uma visão rápida do movimento.
- **Critérios de aceitação:**
  - CA#1 — Dado pedidos criados hoje (fuso America/Sao_Paulo), quando acesso o painel, então vejo a contagem por status e o valor total dos pedidos não cancelados.
  - CA#2 — Dado que não há pedidos hoje, quando acesso o painel, então vejo zeros e a mensagem "Nenhum pedido hoje".
- **Regras de negócio:** RN008
- **Prioridade:** C — **Pontos:** 3 — **RF:** RF018

### HU21 — Acesso restrito à administração
- **Requerente:** Administrador
- **Ação:** Como administradora, quero que somente contas administrativas acessem a área da loja, para proteger o catálogo e os dados dos clientes.
- **Critérios de aceitação:**
  - CA#1 — Dado um visitante, quando acessa `/admin`, então é redirecionado ao login.
  - CA#2 — Dado um cliente autenticado, quando acessa `/admin`, então vê a página "Acesso negado" (403).
  - CA#3 — Dado o formulário público de cadastro, quando enviado com um campo `perfil=ADMIN` forjado, então a conta é criada como CLIENTE.
- **Regras de negócio:** RN006, RN017, RN018
- **Requisito não funcional:** RNF005
- **Prioridade:** A — **Pontos:** 2 — **RF:** RF020
