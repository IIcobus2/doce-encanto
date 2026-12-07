# Roteiro para a gravação — Desafio 2

Use a [versão sem áudio](video-demonstracao-sem-audio.mp4) como guia. O vídeo tem 8:32. A atividade pede pelo menos 5 minutos com narração feita pelo estudante.

Abra o vídeo e grave a sua fala em uma tomada. Os tempos indicam as mudanças de cena. Use os parágrafos como guia e fale com suas palavras. Onde estiver [seu nome], diga seu nome.

## 0:00–0:34 · A proposta da loja

Oi, eu sou [seu nome]. Vou mostrar como funciona o Doce Encanto. A ideia veio de uma situação bem simples: imagine uma doceria que recebe tudo por mensagem. Uma pessoa pergunta o preço, outra quer saber se ainda tem brigadeiro, e alguém da loja precisa acompanhar os pedidos e atualizar o estoque. Aqui, eu reuni essas etapas numa loja virtual. Dá pra escolher o doce, fazer o pedido e conferir em que etapa ele está.

## 0:34–1:20 · Como o projeto foi planejado

Antes de entrar na loja, vale mostrar rapidamente como eu organizei o projeto. No repositório, os requisitos descrevem o que o cliente e o administrador podem fazer. Os diagramas ajudam a acompanhar o caminho que vai da vitrine até a confirmação do pedido. Também documentei as telas, as mensagens de erro e a estrutura do banco. Assim, se alguém quiser entender de onde veio uma decisão, consegue voltar à documentação e encontrar a regra.

## 1:20–2:05 · Como o código se encaixa

Por trás dessas telas, eu usei Python com Flask. As rotas recebem os dados, os serviços cuidam das regras da loja e os modelos representam os registros no banco. A parte que aparece no navegador usa HTML, CSS e JavaScript. Um detalhe importante está na confirmação: o pedido e a baixa do estoque são gravados na mesma transação. Se alguma etapa falhar, a operação volta atrás. Isso evita confirmar um pedido pela metade.

## 2:05–2:40 · Vitrine no celular

Agora vamos abrir a loja em uma tela menor. Eu vou filtrar por cupcakes pra mostrar a diferença entre um produto disponível e um que acabou. O cupcake de limão aparece com o selo de esgotado. O de red velvet continua disponível. Na própria vitrine, eu já consigo comparar o preço e saber o que posso comprar. Se quiser ver a descrição ou escolher a quantidade, é só abrir o produto.

## 2:40–3:14 · Detalhe do brigadeiro

Vou trocar de categoria e abrir o brigadeiro tradicional. A unidade custa quatro reais e cinquenta centavos. Dá pra ver a descrição e escolher a quantidade antes de colocar no carrinho. O seletor tem um limite, e o servidor confere esse valor também. Eu posso montar o carrinho antes de fazer login. Isso ajuda a decidir a compra sem ter que criar uma conta logo na primeira tela.

## 3:14–3:51 · Carrinho

Aqui no carrinho, eu vou passar de uma unidade pra duas. Quando clico em Atualizar, o subtotal muda pra nove reais. Também dá pra remover o doce ou continuar comprando. Agora vou clicar em Finalizar pedido. Como ainda tô como visitante, a loja abre a tela de entrada. A quantidade escolhida fica guardada durante essa troca de tela.

## 3:51–4:25 · Cadastro e retorno

Se eu já tivesse uma conta, era só entrar. Nesse exemplo eu vou usar o link de cadastro que aparece abaixo do formulário de entrada. O cadastro pede nome, e-mail e senha. O telefone é opcional. Eu aceito o aviso de privacidade e uso dados fictícios. Quando a conta é criada, volto pra finalização e os dois brigadeiros continuam ali. Posso seguir direto pra escolha de entrega.

## 4:25–5:00 · Entrega e pagamento

Na finalização, eu consigo comparar retirada e entrega. Se escolher retirada, aparece o endereço da doceria e a taxa fica zerada. Pra entrega, preciso informar um endereço e entram mais oito reais no total. Vou escolher entrega e Pix pra esse teste. O pagamento é simulado, então eu não preciso colocar dados bancários e nenhuma cobrança é feita. Agora posso confirmar.

## 5:00–5:36 · Pedido registrado

Pronto, o pedido foi recebido. A tela mostra o número, os dois brigadeiros e o total de dezessete reais. São nove reais pelos doces e oito pela entrega. Se eu fechar essa tela e voltar depois, o pedido continua em Meus pedidos. Por ali, eu posso abrir o detalhe de novo e conferir o status que a loja registrou.

## 5:36–6:08 · Painel administrativo

Agora eu vou olhar o mesmo pedido pelo lado da loja. O painel exige uma conta de administrador. Na lista, eu posso filtrar pelo status ou abrir direto o detalhe. Vou mudar de Recebido pra Em preparo e depois pra Pronto. Quando o cliente voltar ao histórico, ele consegue consultar essa mudança. No painel também dá pra editar produtos, preços e disponibilidade.

## 6:08–6:40 · Cadastro por teclado

Tem uma parte que fica mais fácil de perceber quando a gente usa só o teclado. Ao apertar Tab, aparece a opção de pular pro conteúdo. Depois eu sigo até os campos. Se mandar o cadastro com dados inválidos, o foco vai pro resumo de erros. Eu consigo abrir o primeiro erro pelo teclado e ir direto pro campo de e-mail. Isso ajuda a corrigir o que faltou sem procurar no formulário inteiro.

## 6:40–7:15 · Privacidade e recuperação

Aqui estão duas telas que ajudam quando alguém precisa de mais informação. O aviso de privacidade explica quais dados o projeto usa e pede que o cadastro seja feito com dados fictícios. Se eu abrir um endereço que não existe, a página de erro tem um botão pra voltar à vitrine. Os testes também conferiram que o histórico de pedidos é separado por conta.

## 7:15–7:51 · O que os testes confirmaram

Pra fechar, o resultado da suíte de testes do projeto. Foram cento e oitenta casos aprovados, com noventa e sete por cento de cobertura no código Python medido. A suíte verifica regras de cadastro, carrinho, pedidos, estoque e permissões. Os testes de integração usam um banco descartável. A compra que eu mostrei também foi feita numa cópia local com dados de exemplo.

## 7:51–8:32 · Acesso ao projeto

Os endereços estão na tela. No site, dá pra explorar a vitrine e consultar o aviso de privacidade. No repositório estão o código, o manual, os diagramas e os testes. Com isso, eu mostrei o caminho completo de uma compra, desde a escolha do doce até a atualização do pedido pela loja. Obrigado por acompanhar.
