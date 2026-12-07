# 01 — Visão Geral do Projeto

## 1. Nome do sistema

**Doce Encanto — Loja Virtual de Doces Artesanais**

Identificador técnico: `doce-encanto`.

> *Doce Encanto* é uma **empresa fictícia**, criada para fins acadêmicos. O cenário amplia o caso da loja de cupcakes gourmet proposto no material do PIT I para uma doceria artesanal com um catálogo mais variado. Nenhum dado de empresa real foi utilizado.

## 2. Contextualização

Pequenas docerias artesanais costumam vender por três canais: balcão, aplicativos de mensagens e redes sociais. Os doces são produzidos em pequenos lotes (brigadeiros gourmet, bolos no pote, cupcakes, tortas, docinhos para festa e kits para presente), e a disponibilidade varia ao longo da semana.

No cenário hipotético da Doce Encanto, a proprietária atende os pedidos manualmente por mensagens. Ela envia fotos e preços a cada cliente, anota os pedidos em papel ou em planilha e confirma os pagamentos um a um. O material do PIT I descreve uma experiência anterior malsucedida com um aplicativo construído sem levantamento adequado de requisitos, que gerou reclamações e prejudicou a imagem da empresa. Esse histórico reforça a necessidade de um processo de engenharia cuidadoso.

## 3. Descrição do problema

| # | Problema | Efeito |
|---|---|---|
| P1 | Não há catálogo atualizado e centralizado: preços e disponibilidade são informados manualmente a cada conversa. | Respostas lentas, informações divergentes e perda de vendas fora do horário de atendimento. |
| P2 | Pedidos são anotados manualmente. | Erros de quantidade, sabor e endereço; retrabalho. |
| P3 | Não há controle simples de estoque dos itens produzidos. | Venda de itens já esgotados e cancelamentos. |
| P4 | O cliente não sabe em que etapa está o seu pedido. | Muitas mensagens perguntando "meu pedido já saiu?". |
| P5 | Não há histórico estruturado de pedidos. | Dificuldade de consultar compras anteriores e de acompanhar o movimento do dia. |

## 4. Justificativa

Uma loja virtual simples, com vitrine, carrinho, pedido eletrônico e acompanhamento de status, ataca diretamente os problemas P1 a P5 sem exigir infraestrutura cara. Do ponto de vista acadêmico, o domínio é conhecido, limitado e rico o bastante para exercitar todas as exigências do PIT II: modelagem UML, banco de dados relacional normalizado, arquitetura MVC, IHC, testes e avaliação por usuários.

## 5. Solução proposta

Uma **aplicação web responsiva**, pensada primeiro para celular, desenvolvida em **Python com Flask** no padrão **MVC** e com banco **PostgreSQL**, que oferece:

- **Para clientes:** vitrine com categorias e busca, detalhes do produto, carrinho, cadastro e login, endereços de entrega, finalização do pedido (entrega ou retirada), **pagamento simulado** e acompanhamento do status do pedido.
- **Para a loja (administrador):** cadastro de categorias e produtos (preço, estoque, ativação), lista de pedidos filtrada por status, atualização do status com histórico e um painel resumido do dia.

O pagamento é **simulado** de forma deliberada ([ADR-004](decisoes-arquiteturais/ADR-004-pagamento-simulado.md)): integrar um gateway real geraria custos e riscos, além de envolver dados financeiros, o que é incompatível com um projeto acadêmico.

## 6. Objetivo geral

Desenvolver, documentar, testar e validar com usuários uma aplicação web funcional para a venda on-line de doces artesanais, aplicando práticas de engenharia de software (requisitos, UML, modelagem de dados, MVC, testes e melhoria contínua) conforme as exigências do PIT II.

## 7. Objetivos específicos

| ID | Objetivo específico | Desafio |
|---|---|---|
| OE01 | Especificar requisitos funcionais, não funcionais, regras de negócio e histórias de usuário rastreáveis. | D1 |
| OE02 | Elaborar os diagramas UML de casos de uso, classes, sequência, atividades, componentes e implantação. | D1 |
| OE03 | Modelar o banco de dados nos níveis conceitual, lógico (3FN) e físico, com dicionário de dados. | D1 |
| OE04 | Projetar a interface (wireframes, mapa de navegação, mensagens, estados) com base em princípios de IHC e acessibilidade. | D1 |
| OE05 | Implementar front-end (HTML, CSS, JavaScript) e back-end (Python/Flask, MVC) com tratamento de erros. | D2 |
| OE06 | Automatizar testes unitários e de integração com pytest e executar testes funcionais e de sistema. | D2/D3 |
| OE07 | Hospedar a aplicação em ambiente gratuito e acessível por link público. | D2 |
| OE08 | Obter avaliações de cinco usuários reais, registrar defeitos e evidências, corrigir e emitir um laudo de qualidade. | D3 |

## 8. Público-alvo

- **Clientes finais:** pessoas que compram doces para consumo próprio, presentes ou pequenas comemorações, em geral pelo celular.
- **Operação da loja:** proprietária e atendente(s) da doceria, que cadastram produtos e processam pedidos, em geral pelo computador ou tablet.

## 9. Partes interessadas

| Parte interessada | Papel | Interesse principal |
|---|---|---|
| Estudante (desenvolvedor) | Analista, arquiteto, desenvolvedor e testador | Cumprir as exigências do PIT II e compor portfólio |
| Professor(a)-tutor(a) | Avaliador acadêmico | Conformidade com os desafios e qualidade técnica |
| Proprietária da doceria (fictícia) | Cliente do projeto / administradora | Vender mais e organizar os pedidos |
| Clientes da doceria (personas) | Usuários finais | Comprar com rapidez e saber o status do pedido |
| Cinco avaliadores (colegas ou profissionais) | Usuários de teste (Desafio 3) | Testar a solução e registrar defeitos e sugestões |

## 10. Personas (hipotéticas)

| Persona | Perfil | Necessidade | Frustração atual |
|---|---|---|---|
| **Marina, 29 anos** — cliente | Compra presentes pelo celular no horário de almoço | Ver o que está disponível e pedir em poucos toques | Esperar resposta no aplicativo de mensagens |
| **Seu Carlos, 61 anos** — cliente | Usa o celular com fonte ampliada e pouca familiaridade com aplicativos | Textos legíveis, botões grandes, linguagem simples | Interfaces confusas e letras pequenas |
| **Dona Lúcia, 45 anos** — proprietária (administradora) | Produz os doces e atende os pedidos | Lista clara dos pedidos do dia e controle simples de estoque | Anotações em papel e pedidos esquecidos |

> As personas são instrumentos de projeto e não representam pessoas reais.

## 11. Resultados esperados

- Aplicação web funcional e hospedada, com link público, atendendo ao MVP definido em [02-escopo.md](02-escopo.md).
- Documentação técnica e acadêmica completa e versionada no GitHub.
- Suíte de testes automatizados executável, com relatório de cobertura.
- Cinco avaliações de usuários reais registradas, defeitos tratados e laudo de qualidade emitido.
- Vídeos de demonstração (D2, mínimo de 5 minutos) e de melhorias (D3, máximo de 5 minutos).

> Esses resultados são **metas**. Nenhum deles foi alcançado ainda; o estado atual está em [00-exigencias-academicas.md](00-exigencias-academicas.md).
