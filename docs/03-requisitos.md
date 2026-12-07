# 03 — Engenharia de Requisitos

Este documento reúne os requisitos funcionais (RF), os requisitos não funcionais (RNF) e a priorização. As regras de negócio (RN) estão em [04-regras-de-negocio.md](04-regras-de-negocio.md), as histórias de usuário e os critérios de aceitação em [05-historias-de-usuario.md](05-historias-de-usuario.md) e a rastreabilidade em [12-matriz-de-rastreabilidade.md](12-matriz-de-rastreabilidade.md).

## 1. Atores

| Ator | Descrição |
|---|---|
| **Visitante** | Pessoa não autenticada que navega pela vitrine e monta o carrinho. |
| **Cliente** | Visitante cadastrado e autenticado; herda as capacidades do Visitante (generalização). |
| **Administrador** | Proprietária ou atendente da loja, com perfil `ADMIN`; gerencia o catálogo e os pedidos. |

## 2. Requisitos funcionais

Prioridade MoSCoW: **M** = Must (obrigatório no MVP), **S** = Should (importante), **C** = Could (desejável).

| ID | Requisito | Ator | Prior. | RN relacionadas |
|---|---|---|---|---|
| RF001 | O sistema deve exibir a vitrine com os produtos ativos de categorias ativas, mostrando imagem, nome, preço e indicação de "Esgotado" quando o estoque for zero, com paginação de 12 itens por página. | Visitante, Cliente | M | RN001 |
| RF002 | O sistema deve permitir filtrar a vitrine por categoria. | Visitante, Cliente | M | RN001 |
| RF003 | O sistema deve permitir buscar produtos por parte do nome, sem diferenciar maiúsculas, minúsculas e acentos. | Visitante, Cliente | S | RN001 |
| RF004 | O sistema deve exibir os detalhes de um produto: imagem, nome, descrição, categoria, preço e disponibilidade. | Visitante, Cliente | M | RN001, RN002 |
| RF005 | O sistema deve permitir o cadastro de cliente com nome, e-mail, telefone (opcional), senha e confirmação de senha, mediante ciência do aviso de privacidade. | Visitante | M | RN013, RN014, RN018 |
| RF006 | O sistema deve autenticar usuários por e-mail e senha. | Cliente, Administrador | M | RN014, RN021 |
| RF007 | O sistema deve permitir encerrar a sessão (logout). | Cliente, Administrador | M | — |
| RF008 | O sistema deve permitir gerenciar o carrinho: adicionar produto com quantidade, alterar a quantidade, remover item e exibir subtotal; o carrinho deve existir também para o visitante. | Visitante, Cliente | M | RN001, RN002, RN006 |
| RF009 | O sistema deve permitir ao cliente cadastrar, listar e remover endereços de entrega. | Cliente | M | RN015, RN017 |
| RF010 | O sistema deve permitir ao cliente finalizar o pedido escolhendo a modalidade (entrega ou retirada), o endereço (quando for entrega), a forma de pagamento e uma observação opcional, exibindo um resumo com subtotal, taxa e total antes da confirmação. | Cliente | M | RN002–RN009, RN012, RN015 |
| RF011 | O sistema deve registrar o pagamento simulado do pedido nas formas "Pix (simulado)", "Cartão (simulado)" e "Pagar na entrega/retirada", sem coletar dados financeiros. | Cliente | M | RN012 |
| RF012 | O sistema deve permitir ao cliente consultar seus pedidos (lista e detalhes), com itens, valores, forma e status do pagamento e linha do tempo dos status. | Cliente | M | RN017, RN020 |
| RF013 | O sistema deve permitir ao cliente cancelar um pedido próprio enquanto ele estiver com status "Recebido". | Cliente | S | RN009, RN010, RN011, RN012 |
| RF014 | O sistema deve permitir ao administrador cadastrar, editar, ativar e desativar categorias, e excluir categorias sem produtos. | Administrador | M | RN016, RN019 |
| RF015 | O sistema deve permitir ao administrador cadastrar, editar, ativar e desativar produtos (nome, descrição, categoria, preço, estoque e URL da imagem), e excluir produtos nunca vendidos. | Administrador | M | RN007, RN016, RN019 |
| RF016 | O sistema deve permitir ao administrador listar os pedidos, filtrando por status e por data, e consultar os detalhes de cada pedido. | Administrador | M | RN018 |
| RF017 | O sistema deve permitir ao administrador alterar o status de um pedido somente para os próximos status válidos, registrando o histórico. | Administrador | M | RN009, RN010, RN012, RN020 |
| RF018 | O sistema deve exibir ao administrador um painel com a quantidade de pedidos do dia por status e o valor total dos pedidos não cancelados do dia. | Administrador | C | RN008 |
| RF019 | O sistema deve permitir ao cliente editar o nome e o telefone e alterar a senha (informando a senha atual). | Cliente | C | RN014 |
| RF020 | O sistema deve restringir as funcionalidades administrativas ao perfil `ADMIN` e as funcionalidades de conta e pedido a usuários autenticados. | Todos | M | RN006, RN017, RN018 |

## 3. Requisitos não funcionais

Classificação baseada nas características de qualidade da ISO/IEC 25010.

| ID | Categoria | Requisito | Critério de verificação |
|---|---|---|---|
| RNF001 | Usabilidade | A interface deve seguir os princípios de IHC do material da disciplina e as heurísticas de Nielsen; uma compra deve poder ser concluída a partir da vitrine em no máximo 5 telas. | Inspeção heurística + teste de usabilidade; meta SUS ≥ 68 |
| RNF002 | Usabilidade / Portabilidade | O layout deve ser responsivo, pensado primeiro para celular, sem rolagem horizontal em larguras de 360 px a 1920 px. | Teste manual nas larguras 360, 768 e 1366 px |
| RNF003 | Acessibilidade | Atender às diretrizes WCAG 2.1 nível AA nos itens aplicáveis: contraste mínimo de 4,5:1 no texto, rótulos em todos os campos, navegação por teclado com foco visível, texto alternativo em imagens e mensagens de erro associadas aos campos. | Lighthouse (Acessibilidade ≥ 90) + checklist manual |
| RNF004 | Segurança | As senhas devem ser armazenadas apenas como hash com sal (algoritmo padrão do Werkzeug: scrypt ou PBKDF2), nunca em texto puro. | Teste unitário + inspeção do banco |
| RNF005 | Segurança | Todos os formulários que alteram estado devem ter proteção CSRF; o cookie de sessão deve ser `HttpOnly`, `SameSite=Lax` e `Secure` em produção. | Teste de integração (POST sem token → 400) + inspeção dos cabeçalhos |
| RNF006 | Segurança | O acesso ao banco deve usar o ORM com consultas parametrizadas (prevenção de injeção de SQL); toda saída nos templates deve ter escape automático (prevenção de XSS). | Revisão de código + teste com entrada maliciosa |
| RNF007 | Desempenho | As páginas da vitrine, do carrinho e do pedido devem responder em até 2 s (percentil 95) com até 10 usuários simultâneos, desconsiderando o "despertar" do plano gratuito. | Medição com as ferramentas de desenvolvedor do navegador |
| RNF008 | Disponibilidade | A aplicação deve estar acessível por HTTPS durante todo o período de avaliação do Desafio 3; uma espera de até 60 s no primeiro acesso após inatividade (plano gratuito) é tolerada e deve ser comunicada aos avaliadores. | Verificação diária no período de avaliação |
| RNF009 | Manutenibilidade | O código deve seguir o padrão MVC, o estilo PEP 8 (verificado por linter) e ter cobertura de testes ≥ 70% em `models` e `services`. | `ruff check` + `pytest --cov` |
| RNF010 | Compatibilidade | Suporte às duas últimas versões do Chrome, Edge e Firefox no desktop e do Chrome no Android. | Teste de sistema |
| RNF011 | Privacidade (LGPD) | Coletar apenas os dados necessários (nome, e-mail, telefone opcional e endereço); exibir aviso de privacidade no cadastro; não registrar senhas nem dados pessoais em logs. | Inspeção + revisão de logs |
| RNF012 | Confiabilidade | A finalização do pedido (itens, baixa de estoque, pagamento e histórico) deve ocorrer em uma única transação atômica; erros devem exibir páginas amigáveis (403, 404, 500) sem expor detalhes técnicos. | Teste de integração com falha simulada |
| RNF013 | Implantação / Segurança | Toda configuração sensível (chave secreta, URL do banco) deve vir de variáveis de ambiente; nenhum segredo pode ser versionado. | Inspeção do repositório + `.env.example` |
| RNF014 | Localização | Interface em português do Brasil; valores em reais (R$ 1.234,56); datas no formato dd/mm/aaaa; fuso `America/Sao_Paulo`. | Teste funcional |

## 4. Priorização de funcionalidades

### 4.1. MoSCoW

| Classe | Requisitos | Observação |
|---|---|---|
| **Must** | RF001, RF002, RF004, RF005, RF006, RF007, RF008, RF009, RF010, RF011, RF012, RF014, RF015, RF016, RF017, RF020 | Compõem o MVP |
| **Should** | RF003, RF013 | Primeiro incremento após o MVP |
| **Could** | RF018, RF019 | Somente se houver folga no cronograma |
| **Won't (nesta versão)** | Itens da seção 2 de [02-escopo.md](02-escopo.md) | Fora do escopo |

### 4.2. Ordem de implementação (valor × dependência)

1. RF020 e RF005–RF007 (base de autenticação e autorização).
2. RF014 e RF015 (catálogo administrável, pré-requisito da vitrine com dados).
3. RF001, RF002 e RF004 (vitrine).
4. RF008 (carrinho).
5. RF009, RF010 e RF011 (fechamento do pedido).
6. RF012, RF016 e RF017 (ciclo de vida do pedido).
7. RF003 e RF013 (Should).
8. RF018 e RF019 (Could).

## 5. Validação dos requisitos

Seguindo o material da disciplina, cada requisito foi revisado quanto a:

- **Correção:** descreve uma necessidade real do cenário (problemas P1–P5 de [01-visao-geral.md](01-visao-geral.md)).
- **Ambiguidade:** um único significado; termos de domínio definidos no glossário abaixo.
- **Modificabilidade:** identificador único e redação atômica.
- **Rastreabilidade:** cada RF está ligado a histórias, casos de uso, telas, tabelas e casos de teste ([12](12-matriz-de-rastreabilidade.md)).

A **validação com partes interessadas** (críticas de colegas, conforme o Problema em Foco, Situação 1) ainda **não foi realizada** e está planejada em [11-gerenciamento-do-projeto.md](11-gerenciamento-do-projeto.md) §8.

## 6. Glossário

| Termo | Definição |
|---|---|
| Vitrine | Página pública com o catálogo de produtos disponíveis. |
| Produto disponível | Produto ativo, de categoria ativa e com estoque maior que zero (RN001). |
| Carrinho | Lista temporária de itens que o usuário pretende comprar, guardada na sessão do navegador ([ADR-005](decisoes-arquiteturais/ADR-005-carrinho-em-sessao.md)). |
| Modalidade | Forma de recebimento: `ENTREGA` (com taxa) ou `RETIRADA` (na loja, sem taxa). |
| Pagamento simulado | Registro de pagamento sem transação financeira real ([ADR-004](decisoes-arquiteturais/ADR-004-pagamento-simulado.md)). |
| Status do pedido | Etapa do ciclo de vida do pedido (RN010). |
| Subtotal | Soma de quantidade × preço unitário dos itens. |
| Total | Subtotal + taxa de entrega. |
