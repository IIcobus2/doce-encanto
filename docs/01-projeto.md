# 1. Projeto — Visão, Escopo e Requisitos

## 1.1. Identificação

- **Sistema:** Doce Encanto — Loja Virtual de Doces Artesanais
- **Disciplina:** Projeto Integrador Transdisciplinar em Engenharia de Software II — Universidade Cruzeiro do Sul
- **Tipo:** aplicação web responsiva (celular e computador)

> *Doce Encanto* é uma empresa fictícia. O tema amplia o cenário da loja de cupcakes gourmet proposto no PIT I para uma doceria artesanal com catálogo variado.

## 1.2. Revisão do planejamento do PIT I

O PIT II pede a revisão do planejamento feito no PIT I. Como a entrega anterior não estava disponível, a base foi refeita nesta etapa a partir do cenário proposto naquela disciplina: vitrine virtual, pedido eletrônico, pagamento e entrega. As mudanças em relação àquele cenário são:

- o catálogo foi ampliado de cupcakes para doces em geral;
- a solução passou de aplicativo móvel para **aplicação web responsiva**, que funciona no navegador do celular e dispensa instalação, o que facilita o teste pelos avaliadores;
- o pagamento passou a ser **simulado**, sem cobrança real e sem dados bancários, porque um gateway real exigiria contrato e custos.

## 1.3. Problema e objetivo

Pequenas docerias costumam vender por mensagens: o cliente pergunta o que há disponível, a loja responde manualmente e anota os pedidos. Isso gera demora, erros de anotação, venda de itens esgotados e muitas perguntas sobre o andamento do pedido.

**Objetivo:** desenvolver uma loja virtual em que o cliente veja os doces disponíveis, faça o pedido para entrega ou retirada e acompanhe o status, enquanto a loja mantém o catálogo e atualiza os pedidos.

**Público-alvo:** clientes da doceria (uso principal pelo celular) e a proprietária ou atendente da loja (administração).

## 1.4. Escopo

**Contemplado:**
- vitrine com filtro por categoria e página de detalhes do produto;
- carrinho de compras;
- cadastro, entrada e saída de clientes;
- finalização do pedido (entrega com endereço ou retirada na loja) com pagamento simulado;
- consulta dos pedidos do cliente e do status de cada um;
- administração: categorias, produtos (preço, estoque e situação) e pedidos (lista e mudança de status).

**Fora do escopo:** pagamento real, recuperação de senha por e-mail, notificações, cálculo de frete por distância, cupons, avaliações de produtos e envio de imagens pela interface.

## 1.5. Requisitos funcionais

| ID | Requisito | Ator |
|---|---|---|
| RF01 | Exibir a vitrine com os produtos ativos de categorias ativas (imagem, nome e preço), indicando "Esgotado" quando o estoque for zero. | Visitante |
| RF02 | Filtrar a vitrine por categoria. | Visitante |
| RF03 | Exibir os detalhes de um produto. | Visitante |
| RF04 | Cadastrar cliente (nome, e-mail, telefone opcional e senha). | Visitante |
| RF05 | Entrar com e-mail e senha e sair da conta. | Cliente, Administrador |
| RF06 | Gerenciar o carrinho: adicionar produto, alterar quantidade, remover item e ver o subtotal. | Visitante |
| RF07 | Finalizar o pedido, escolhendo entrega (com endereço) ou retirada, a forma de pagamento simulada (Pix, cartão ou na entrega) e uma observação opcional. | Cliente |
| RF08 | Consultar os próprios pedidos e o status de cada um. | Cliente |
| RF09 | Cadastrar, editar, ativar e desativar categorias. | Administrador |
| RF10 | Cadastrar, editar, ativar e desativar produtos (nome, descrição, categoria, preço, estoque e imagem). | Administrador |
| RF11 | Listar os pedidos (com filtro por status), ver os detalhes e alterar o status. | Administrador |
| RF12 | Restringir a área administrativa a usuários com perfil de administrador. | Sistema |

## 1.6. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF01 | Interface responsiva, utilizável em celulares (a partir de 360 px) e computadores. |
| RNF02 | Usabilidade e acessibilidade: textos claros em português, campos com rótulos, contraste adequado e navegação por teclado. |
| RNF03 | Segurança: senhas armazenadas somente como *hash*, proteção CSRF nos formulários e consultas parametrizadas. |
| RNF04 | Tratamento de erros: mensagens claras ao usuário e páginas próprias para acesso negado (403), página inexistente (404) e erro interno (500). |
| RNF05 | Arquitetura MVC, back-end em Python (Flask) e banco PostgreSQL. |
| RNF06 | Testes automatizados com pytest. |
| RNF07 | Hospedagem gratuita, acessível por HTTPS. |

## 1.7. Regras de negócio

| ID | Regra |
|---|---|
| RN01 | Só aparecem na vitrine produtos ativos de categorias ativas. Produto com estoque zero aparece como "Esgotado" e não pode ser comprado. |
| RN02 | A quantidade de cada item vai de 1 até o estoque disponível, limitada a 20 unidades. |
| RN03 | Para finalizar o pedido é preciso estar autenticado; o carrinho é mantido após o login. |
| RN04 | Na entrega, o endereço é obrigatório e é cobrada uma taxa fixa (R$ 8,00, configurável). Na retirada não há taxa. |
| RN05 | O preço de cada item é gravado no pedido no momento da compra; mudanças posteriores de preço não alteram pedidos já feitos. |
| RN06 | Ao confirmar o pedido, o estoque é baixado. Se algum item não tiver estoque suficiente, o pedido não é criado. O cancelamento devolve o estoque. |
| RN07 | Status do pedido: Recebido → Em preparo → Pronto → Entregue. O administrador pode cancelar pedidos Recebidos ou Em preparo. Entregue e Cancelado são finais. |
| RN08 | O pagamento é simulado: registra-se apenas a forma escolhida, sem dados bancários. |
| RN09 | O e-mail é único (sem diferenciar maiúsculas e minúsculas). A senha tem no mínimo 8 caracteres, com letras e números. |
| RN10 | O cadastro público cria sempre um cliente. Administradores são criados por comando no servidor (`flask criar-admin`). |
| RN11 | O cliente vê somente os próprios pedidos. |

## 1.8. Tecnologias

| Item | Escolha |
|---|---|
| Linguagem do back-end | Python 3.12 |
| Framework e padrão | Flask 3, padrão MVC |
| Front-end | HTML, CSS e JavaScript (Jinja2 e Bootstrap 5) |
| Banco de dados | PostgreSQL 16 |
| Testes | pytest |
| Hospedagem | Vercel (aplicação) e Supabase (banco PostgreSQL), planos gratuitos |
| Modo de codificação | Tradicional |

**Organização MVC:**
- **Model:** `backend/app/models` (entidades) e `backend/app/services` (regras de negócio).
- **Controller:** `backend/app/controllers` (rotas).
- **View:** `frontend/templates` e `frontend/static`.
