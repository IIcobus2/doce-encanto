# 6. Manual do Usuário

Este manual descreve o uso da loja virtual **Doce Encanto**, uma empresa fictícia. Utilize somente dados fictícios. O pagamento é **simulado**: nenhuma cobrança é feita e nenhum dado bancário é solicitado.

## 6.1. Acesso

A loja funciona no navegador do celular ou do computador, sem instalação. Acesse o endereço informado pela equipe responsável (na execução local, em geral, `http://127.0.0.1:5000`).

O cabeçalho apresenta os caminhos principais: **Início**, **Carrinho (n)** — em que *n* é a quantidade de unidades —, **Entrar** e **Criar conta**. Após a entrada, o cliente passa a ver **Meus pedidos** e **Sair**.

## 6.2. Cadastro e entrada

**Para criar uma conta:**

1. Selecione **Criar conta**.
2. Informe o nome completo, o e-mail, o telefone com DDD (opcional) e a senha, repetindo-a na confirmação. A senha deve ter pelo menos 8 caracteres, com letras e números.
3. Marque a leitura do aviso de privacidade e selecione **Criar conta**.

**Para entrar:** selecione **Entrar**, informe o e-mail e a senha e confirme. Para encerrar o acesso, selecione **Sair**.

## 6.3. Vitrine

A página inicial exibe os doces disponíveis, com imagem, nome e preço. Selecione uma categoria para filtrar a lista, ou **Todos** para voltar à lista completa. Selecione **Ver** para abrir os detalhes do produto. Itens sem estoque aparecem como **Esgotado** e não podem ser comprados.

## 6.4. Carrinho

1. Na página do produto, informe a quantidade e selecione **Adicionar ao carrinho**. O limite é o estoque disponível, até 20 unidades por produto.
2. No carrinho, altere a quantidade e selecione **Atualizar**, ou selecione **Remover** para retirar o item.
3. Confira o subtotal e selecione **Finalizar pedido**.

Não é necessário ter conta para montar o carrinho, que é mantido após a entrada ou o cadastro.

## 6.5. Finalização do pedido

A finalização exige que o cliente esteja identificado. Caso não esteja, a loja abre a tela de entrada; após entrar, ou criar a conta pelo link **Criar conta** dessa tela, a finalização é retomada.

1. Escolha como deseja receber:
   - **Entrega:** informe o endereço (rua, número e bairro). É cobrada uma taxa fixa, exibida na tela (R$ 8,00 na configuração padrão).
   - **Retirada:** não há taxa; a tela informa o endereço da loja.
2. Escolha a forma de pagamento simulada: **Pix**, **Cartão** ou **Na entrega**.
3. Se desejar, escreva uma observação.
4. Confira o subtotal, a taxa e o total e selecione **Confirmar pedido**.

A loja exibe o número do pedido. Se algum item deixar de ter estoque suficiente antes da confirmação, o pedido não é criado: ajuste o carrinho e confirme novamente.

## 6.6. Acompanhamento dos pedidos

Em **Meus pedidos** são listados os seus pedidos, do mais recente para o mais antigo. Selecione o número para ver os itens, os valores e o status:

| Status | Significado |
|---|---|
| Recebido | O pedido foi registrado. |
| Em preparo | A loja está preparando os doces. |
| Pronto | O pedido está pronto para entrega ou retirada. |
| Entregue | O pedido foi concluído. |
| Cancelado | O pedido foi cancelado pela loja. |

A página não se atualiza sozinha; recarregue-a para ver o status mais recente.

## 6.7. Administração

### Criação do administrador

Contas de administrador são criadas somente por comando no servidor, na pasta do projeto, com o ambiente configurado conforme o [README](../README.md):

```bash
flask --app backend/wsgi.py criar-admin
```

Informe o nome, o e-mail e a senha quando solicitado (a senha não aparece durante a digitação). Depois, use **Entrar** na loja: o administrador é levado à lista de pedidos, e o cabeçalho exibe **Pedidos**, **Produtos** e **Categorias**.

### Categorias

- **Criar:** em **Categorias**, informe o nome e selecione **Salvar categoria**. Não são aceitos nomes repetidos.
- **Editar:** selecione **Editar**, altere o nome e salve.
- **Desativar ou ativar:** a categoria desativada, assim como os seus produtos, deixa de aparecer na vitrine.

### Produtos

- **Criar:** em **Produtos**, selecione **Novo produto** e informe nome, categoria, descrição (opcional), preço, estoque e endereço da imagem (opcional, iniciado por `https://` ou `/static/`). Sem imagem, é exibida uma figura padrão.
- **Editar:** selecione **Editar**. A mudança de preço não altera pedidos já feitos.
- **Desativar ou ativar:** o produto desativado deixa de aparecer na vitrine.
- **Excluir:** permitido apenas para produtos nunca vendidos; os demais devem ser desativados.

### Pedidos e status

Em **Pedidos** é possível filtrar a lista por status e selecionar **Ver** para consultar os dados do cliente e do pedido. São exibidos somente os botões das mudanças permitidas:

| Status atual | Mudanças permitidas |
|---|---|
| Recebido | Em preparo ou Cancelado |
| Em preparo | Pronto ou Cancelado |
| Pronto | Entregue |
| Entregue e Cancelado | Nenhuma (situação final) |

O cancelamento pede confirmação, não pode ser desfeito e devolve os itens ao estoque.
