# Roteiro do vídeo narrado — Desafio 2 (mínimo de 5 minutos)

Sugestão de roteiro para a gravação. Grave a tela com narração (por exemplo, com o OBS Studio ou com a gravação de tela do Windows, `Win + Alt + R`). Tempo total previsto: cerca de 7 minutos.

| Tempo | Tela | O que mostrar e falar |
|---|---|---|
| 0:00–0:40 | README no GitHub | Apresentação: nome, curso e disciplina. O problema (doceria que vende por mensagens) e a solução (loja virtual Doce Encanto, empresa fictícia). |
| 0:40–1:30 | `docs/` no GitHub | A documentação: requisitos, diagramas UML, interface, banco de dados (DER e dicionário) e plano de testes. |
| 1:30–2:15 | Código no VS Code | Organização MVC: `models` e `services` (Model), `controllers` (Controller), `frontend/templates` (View). Mostrar `pedido_service.py`: o pedido e a baixa de estoque são gravados em uma única transação. |
| 2:15–3:30 | Aplicação no ar (celular ou modo responsivo do navegador) | Vitrine e filtro por categoria; produto esgotado; detalhes do produto; adicionar ao carrinho; alterar a quantidade. |
| 3:30–4:45 | Aplicação | "Finalizar pedido" sem login → criar conta → volta à finalização. Escolher entrega, informar o endereço, Pix (simulado) e confirmar. Mostrar o número do pedido e "Meus pedidos". |
| 4:45–5:45 | Aplicação (administrador) | Entrar como administrador. Lista de pedidos; mudar o status para "Em preparo" e "Pronto"; mostrar ao cliente o novo status. Cadastrar ou editar um produto. |
| 5:45–6:30 | Tratamento de erros | Senha fraca no cadastro, endereço em branco na entrega, página inexistente (404) e cliente tentando acessar `/admin` (403). |
| 6:30–7:00 | GitHub Actions | Os 176 testes automatizados passando. Encerramento. |

Dica: antes de gravar, faça um pedido de teste e deixe uma aba com o administrador já conectado.
