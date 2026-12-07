# 02 — Escopo do Projeto

O escopo foi dimensionado para um **projeto acadêmico individual**. A prioridade é ter um fluxo de compra completo e confiável, em vez de muitas funcionalidades.

## 1. Funcionalidades contempladas

| Módulo | Funcionalidades | Requisitos |
|---|---|---|
| Vitrine | Listar produtos disponíveis, filtrar por categoria, buscar por nome, ver detalhes | RF001–RF004 |
| Conta | Cadastrar cliente, autenticar, encerrar sessão, editar perfil, gerenciar endereços | RF005–RF007, RF009, RF019 |
| Carrinho | Adicionar, alterar quantidade, remover itens e ver subtotal | RF008 |
| Pedido | Finalizar pedido (entrega ou retirada), pagamento simulado, histórico, acompanhamento e cancelamento | RF010–RF013 |
| Administração | Categorias, produtos (preço, estoque, ativação), pedidos (lista, filtro, mudança de status), painel do dia | RF014–RF018 |
| Segurança | Controle de acesso por perfil (CLIENTE/ADMIN) | RF020 |

## 2. Funcionalidades fora do escopo

| Item | Motivo |
|---|---|
| Pagamento real (gateway, cartão ou Pix real) | Custo, risco e tratamento de dados financeiros ([ADR-004](decisoes-arquiteturais/ADR-004-pagamento-simulado.md)) |
| Recuperação de senha por e-mail | Depende de serviço de e-mail transacional (custo e configuração) |
| Notificações por e-mail, SMS ou WhatsApp | Depende de serviços externos |
| Cálculo de frete por distância ou integração com transportadoras | Complexidade; substituído por taxa fixa e cidade atendida (RN004, RN005) |
| Consulta automática de CEP em serviço externo | Dependência externa; endereço digitado manualmente |
| Cupons de desconto, programa de fidelidade, avaliações de produtos | Não essenciais ao MVP |
| Upload de imagens para armazenamento próprio | O disco da hospedagem gratuita não é persistente; imagens por URL ou arquivos estáticos ([ADR-007](decisoes-arquiteturais/ADR-007-imagens-de-produtos.md)) |
| Encomendas personalizadas (bolos sob medida, agendamento de data) | Exigem um fluxo de orçamento próprio |
| Aplicativo móvel nativo | Substituído por web responsiva (decisão do estudante) |
| Múltiplas lojas, emissão de nota fiscal, relatórios financeiros | Fora do contexto acadêmico |
| Login social (Google, Facebook) | Não essencial; dependência externa |

## 3. Restrições

| ID | Restrição |
|---|---|
| RE01 | Desenvolvimento individual, conciliado com outras atividades do curso. |
| RE02 | Linguagem do back-end entre as aceitas pela disciplina (Python escolhido). |
| RE03 | Arquitetura MVC (indicada pela disciplina). |
| RE04 | Front-end em HTML, CSS e JavaScript. |
| RE05 | Somente serviços **gratuitos**; qualquer custo exige autorização prévia do estudante. |
| RE06 | SGBD popular (PostgreSQL). |
| RE07 | Código e documentação públicos no GitHub, sem segredos nem dados pessoais. |
| RE08 | Avaliação por exatamente cinco usuários reais no Desafio 3. |
| RE09 | Prazos definidos pelo calendário do AVA (não informados nos documentos). |

## 4. Premissas

| ID | Premissa |
|---|---|
| PR01 | Os planos gratuitos de hospedagem (Render) e de banco (Neon) continuarão disponíveis durante a disciplina. As condições desses planos podem mudar e devem ser conferidas no momento da implantação. |
| PR02 | O estudante terá acesso a cinco colegas ou profissionais dispostos a testar a aplicação. |
| PR03 | Os avaliadores terão um navegador moderno (desktop ou celular) e acesso à internet. |
| PR04 | Os valores de negócio (pedido mínimo de R$ 20,00, taxa de entrega de R$ 8,00 e cidade atendida) são **parâmetros fictícios** e configuráveis. |
| PR05 | A loja atende uma única cidade e opera com uma única conta de administrador no MVP (a estrutura permite mais). |
| PR06 | O catálogo de exemplo (seed) é fictício e serve apenas para demonstração. |

## 5. Dependências

| ID | Dependência | Tipo | Impacto se indisponível |
|---|---|---|---|
| DP01 | GitHub (repositório público) | Externa, gratuita | Entrega do D1/D2 comprometida |
| DP02 | Render (hospedagem web) | Externa, gratuita | Sem link público; alternativa: PythonAnywhere ou Koyeb ([ADR-006](decisoes-arquiteturais/ADR-006-hospedagem-gratuita.md)) |
| DP03 | Neon (PostgreSQL gerenciado) | Externa, gratuita | Alternativa: Supabase (PostgreSQL) |
| DP04 | Bibliotecas Python (Flask, SQLAlchemy, Flask-Login, Flask-WTF, psycopg, pytest) | Código aberto | Versões fixadas em `requirements.txt` |
| DP05 | Bootstrap 5 (CSS/JS) | Código aberto | Pode ser servido localmente em `frontend/static` |
| DP06 | Cinco avaliadores | Humana | Desafio 3 bloqueado (ver riscos) |

## 6. Critérios de sucesso

| ID | Critério | Como medir |
|---|---|---|
| CS01 | Todos os requisitos **Must** do MVP implementados e aprovados nos casos de teste correspondentes | Matriz de rastreabilidade + relatório de testes |
| CS02 | Suíte automatizada sem falhas e cobertura de linhas ≥ 70% em `models` e `services` | `pytest --cov` |
| CS03 | Aplicação acessível por HTTPS em link público durante o período de avaliação | Verificação manual + evidência |
| CS04 | Cinco avaliações reais registradas no formulário e consolidadas em PDF | `entregas/desafio-03/avaliacoes/` |
| CS05 | Todo defeito de severidade **Crítica** ou **Alta** relatado corrigido ou justificado no laudo | Registro de bugs + laudo |
| CS06 | Pontuação média SUS ≥ 68 (referência de usabilidade "acima da média") | Formulário de avaliação (meta, não resultado) |
| CS07 | Documentação consistente com o código entregue | Revisão final pelo checklist [14](14-checklist-de-entrega.md) |

## 7. Definição do MVP (Produto Mínimo Viável)

O MVP é o menor conjunto que permite **um cliente comprar e a loja processar o pedido de ponta a ponta**:

1. Vitrine com filtro por categoria e detalhes do produto (RF001, RF002, RF004).
2. Cadastro, login e logout (RF005–RF007).
3. Carrinho (RF008) e endereços (RF009).
4. Finalização do pedido com pagamento simulado (RF010, RF011).
5. Acompanhamento de pedidos pelo cliente (RF012).
6. Administração de categorias, produtos e pedidos, com atualização de status (RF014–RF017).
7. Controle de acesso por perfil (RF020).

**Incrementos pós-MVP (se houver tempo, nesta ordem):** busca por nome (RF003) → cancelamento pelo cliente (RF013) → painel do dia (RF018) → edição de perfil (RF019).

A priorização completa (MoSCoW) está em [03-requisitos.md](03-requisitos.md) §4.
