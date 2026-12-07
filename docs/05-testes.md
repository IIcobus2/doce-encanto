# 5. Plano de Testes

## 5.1. Estratégia

A estratégia segue o Modelo em V do material da disciplina: cada etapa da especificação tem um nível de teste correspondente.

| Nível | O que verifica | Como | Quem |
|---|---|---|---|
| Unitário | Regras isoladas: senha, carrinho, cálculo de total, mudança de status | pytest, sem banco | Desenvolvedor |
| Integração | Rotas + regras + banco PostgreSQL (transações e restrições) | pytest + cliente de testes do Flask, com banco descartável criado a partir de `schema.sql` | Desenvolvedor |
| Sistema | A aplicação completa no ambiente hospedado, no celular e no computador | Roteiro manual | Desenvolvedor |
| Aceitação | A solução atende ao público | Avaliação por **cinco colegas ou profissionais** (Desafio 3) | Avaliadores |

- **Verificação** ("construímos certo?"): testes automatizados e revisão do código em relação aos requisitos.
- **Validação** ("construímos a coisa certa?"): avaliação pelos cinco usuários.

Os testes automatizados rodam a cada envio ao GitHub (GitHub Actions). Comando local: `pytest`.

## 5.2. Casos de teste

**Tipo:** P = positivo, N = negativo.

| ID | Requisito | Tipo | Cenário | Resultado esperado |
|---|---|---|---|---|
| CT01 | RF01, RN01 | P | Abrir a vitrine | Produtos ativos de categorias ativas, com nome e preço |
| CT02 | RF01, RN01 | N | Produto inativo ou de categoria inativa | Não aparece na vitrine |
| CT03 | RF01, RN01 | N | Produto com estoque zero | Aparece como "Esgotado", sem opção de compra |
| CT04 | RF02 | P | Filtrar por categoria | Somente produtos da categoria |
| CT05 | RF03 | P/N | Abrir um produto; abrir um produto inexistente | Detalhes exibidos; página 404 |
| CT06 | RF04, RN09, RN10 | P | Cadastro válido | Conta criada como cliente; senha gravada como *hash* |
| CT07 | RF04, RN09 | N | E-mail repetido (mesmo com outras maiúsculas); senha fraca; senhas diferentes | Mensagem junto ao campo; conta não criada |
| CT08 | RF05 | P/N | Login correto; senha errada | Entra; "E-mail ou senha inválidos" |
| CT09 | RF05 | P | Sair | Sessão encerrada |
| CT10 | RF06, RN02 | P | Adicionar, alterar a quantidade e remover itens | Carrinho e subtotal corretos |
| CT11 | RF06, RN02 | N | Quantidade maior que o estoque ou que 20; produto esgotado | Recusado com mensagem |
| CT12 | RF07, RN03 | N | Finalizar sem login | Vai para o login; o carrinho é mantido |
| CT13 | RF07, RN04, RN05, RN06 | P | Finalizar com entrega e endereço | Pedido "Recebido", taxa de R$ 8,00, preço gravado, estoque baixado, carrinho vazio |
| CT14 | RF07, RN04 | P | Finalizar com retirada | Pedido sem endereço e sem taxa |
| CT15 | RF07, RN04 | N | Entrega sem endereço | Mensagem "Informe o endereço de entrega" |
| CT16 | RF07, RN06 | N | Estoque acabou antes da confirmação | Pedido não criado; estoque inalterado; mensagem |
| CT17 | RF08, RN11 | P/N | Ver "Meus pedidos"; tentar abrir o pedido de outro cliente | Somente os próprios pedidos; 404 |
| CT18 | RF09 | P/N | Criar e editar categoria; nome repetido | Salva; mensagem de nome repetido |
| CT19 | RF10 | P/N | Criar e editar produto; preço zero; estoque negativo | Salva; mensagem junto ao campo |
| CT20 | RF10, RN05 | P | Alterar o preço de um produto já vendido | Pedidos antigos mantêm o preço original |
| CT21 | RF11, RN07 | P | Avançar o status (Recebido → Em preparo → Pronto → Entregue) | Status atualizado e visível ao cliente |
| CT22 | RF11, RN06, RN07 | P/N | Cancelar pedido Recebido; tentar alterar pedido Entregue | Estoque devolvido; alteração recusada |
| CT23 | RF12 | N | Visitante e cliente acessando `/admin` | Visitante vai ao login; cliente vê "Acesso negado" (403) |
| CT24 | RNF03 | N | Formulário enviado sem token CSRF | Recusado ("Sessão expirada") |
| CT25 | Banco | P/N | `validacao_schema.sql` | Todas as restrições funcionam |
| CT26 | RNF01 | P | Telas em 360 px (celular) e 1366 px (computador) | Sem rolagem horizontal; tudo legível |

CT01–CT25 são automatizados com pytest. O CT26 e os testes de sistema são manuais, com capturas de tela como evidência.

**Última execução (07/12/2026):** 180 testes automatizados aprovados, com 97% de cobertura do código. CT26 aprovado na aplicação hospedada, sem rolagem horizontal em 360 px e em 1366 px ([evidências](../entregas/desafio-02/evidencias/)).

## 5.3. Critérios de aprovação

- Todos os testes automatizados passam (local e na CI).
- Todos os requisitos funcionais têm ao menos um caso de teste aprovado.
- Nenhum erro grave (que impeça comprar ou administrar pedidos) fica sem correção na entrega.

## 5.4. Avaliação por cinco usuários (Desafio 3)

- Cada avaliador recebe o link da aplicação e preenche o [formulário de avaliação](../entregas/desafio-03/formulario-de-avaliacao.md), com os campos mínimos pedidos pela disciplina.
- Os erros relatados, as correções feitas e as evidências (capturas de tela) são consolidados no [laudo de qualidade](../entregas/desafio-03/laudo-de-qualidade.md).
- As cinco avaliações são reunidas em um PDF.
- Nenhum resultado é inventado, e as falhas encontradas não são ocultadas.
