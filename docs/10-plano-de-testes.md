# 10 — Plano de Testes

> **Situação:** plano elaborado no Desafio 1. **Nenhum teste da aplicação foi executado ainda**, porque o código não existe. A única verificação executada até agora foi a validação do esquema do banco ([§3.3](#33-verificação-já-executada)). Os resultados reais serão registrados nos modelos de [`entregas/desafio-03/`](../entregas/desafio-03/) durante os Desafios 2 e 3.

## 1. Objetivos

1. **Verificar** que o software foi construído conforme a especificação (RF, RNF e RN): "construímos certo o produto?".
2. **Validar** com usuários reais que o software resolve o problema: "construímos o produto certo?".
3. Produzir evidências para o laudo de qualidade (Desafio 3).

## 2. Estratégia — Modelo em V

A estratégia segue o Modelo em V apresentado no material da disciplina (Figura 1): cada artefato do lado esquerdo (verificação) tem um nível de teste correspondente no lado direito (validação).

| Lado esquerdo (especificação) | Nível de teste correspondente | Quem executa | Ferramenta |
|---|---|---|---|
| Requisitos (RF, RNF, HU, CA) | **Testes de aceitação** + **usabilidade** | Estudante + 5 avaliadores | Roteiro + formulário + SUS |
| Análise (casos de uso, RN) | **Testes de sistema** (fim a fim, não funcionais) | Estudante | Navegador, Lighthouse, DevTools; Playwright (opcional) |
| Arquitetura (MVC, componentes) | **Testes de integração** (controller ↔ service ↔ banco) | Estudante | pytest + cliente do Flask + PostgreSQL |
| Código (classes e funções) | **Testes unitários** | Estudante | pytest |

**Verificação estática (sem execução):** revisão dos documentos contra o checklist [14](14-checklist-de-entrega.md); revisão de código antes de cada *merge*; `ruff check`; `pip-audit`; inspeção heurística da interface.

## 3. Níveis e tipos de teste

### 3.1. Testes unitários
- **Escopo:** entidades e serviços com regras puras: política de senha (RN014), `Carrinho` (RN002, RN008), cálculo de taxa e total (RN004, RN008), área de entrega com normalização de acentos (RN005) e máquina de estados (RN010).
- **Técnicas:** particionamento em classes de equivalência e **análise de valor limite**. Por exemplo, para a quantidade: 0, 1, 20, 21 e o próprio estoque; para a senha: 7 e 8 caracteres.
- **Sem banco de dados**; execução em menos de 5 s.

### 3.2. Testes de integração
- **Escopo:** rotas do Flask (controller) → serviço → banco **PostgreSQL** real e descartável, criado a partir de `database/schema.sql` a cada execução da suíte. Cada teste roda em uma transação desfeita ao final.
- **Cobrem:** fluxos HTTP, CSRF, autenticação e autorização, transações (*commit*/*rollback*), restrições do banco e concorrência (`FOR UPDATE`).
- **Dados:** apenas fictícios, criados por *fixtures*.

### 3.3. Verificação já executada
Em 2026-12-07 foi executado o script [`tests/database/validacao_schema.sql`](../tests/database/validacao_schema.sql) no PostgreSQL 16.2: **3/3 cenários positivos** e **26/26 cenários negativos** se comportaram como esperado. Esse script integra a suíte de integração (CT060).

### 3.4. Testes funcionais
Verificam cada RF pela interface ou pelas rotas, com entradas válidas e inválidas, a partir dos critérios de aceitação das histórias. Cobertos pelos casos de teste da §5.

### 3.5. Testes de sistema
Aplicação completa no **ambiente hospedado** (Render + Neon). Cobrem os fluxos ponta a ponta F1–F5 ([09](09-ux-ui.md) §7) e os requisitos não funcionais: responsividade, acessibilidade, desempenho, compatibilidade, segurança básica, páginas de erro e localização.

### 3.6. Testes de aceitação
Uma história de usuário é **aceita** quando: (a) todos os casos de teste vinculados a ela passaram; (b) o fluxo foi demonstrado no ambiente hospedado; e (c) não há defeito aberto de severidade Crítica ou Alta vinculado a ela.

### 3.7. Testes de usabilidade
Avaliação por **cinco usuários reais** (colegas ou profissionais), exigida no Desafio 3, com roteiro de tarefas, formulário padronizado e questionário SUS ([modelo](../entregas/desafio-03/avaliacoes/MODELO-formulario-de-avaliacao.md)).

| Tarefa | Descrição para o avaliador | Sucesso quando |
|---|---|---|
| TU01 | "Encontre o brigadeiro de pistache e coloque 4 unidades no carrinho." | Item no carrinho com quantidade 4 |
| TU02 | "Crie uma conta (use dados fictícios) e finalize um pedido para entrega pagando com Pix simulado." | Tela de confirmação exibida |
| TU03 | "Descubra em que etapa está o seu pedido." | Avaliador informa o status corretamente |
| TU04 | "Faça outro pedido para retirada e cancele-o." | Pedido com status "Cancelado" |
| TU05 | *(opcional, com credencial de administrador de demonstração fornecida em particular)* "Cadastre um novo doce e avance um pedido até 'Entregue'." | Produto visível na vitrine; pedido "Entregue" |

## 4. Ambiente, ferramentas e dados

| Item | Definição |
|---|---|
| Ambiente local | Python 3.12, PostgreSQL 16+ (local ou Docker), navegador Chrome atualizado |
| Ambiente de sistema/aceitação | URL pública no Render + banco Neon com dados de demonstração (`seed.sql`) |
| Execução automatizada | `pytest -q --cov=backend/app --cov-report=term-missing` |
| Integração contínua (recomendada) | GitHub Actions com serviço `postgres` para os testes de integração |
| Massa de dados | Exclusivamente **fictícia**. Avaliadores orientados a não usar dados pessoais reais (LGPD) |
| Administrador de demonstração | Criado por `flask criar-admin`. A credencial **não** é versionada e é entregue aos avaliadores em particular |

### 4.1. Inspeção heurística (verificação)
Antes das avaliações com usuários, o estudante percorre TL01–TL11 e TA01–TA06 aplicando as 10 heurísticas de Nielsen e registra os problemas encontrados no [registro de bugs](../entregas/desafio-03/correcoes/MODELO-registro-de-bugs.md), com a origem "Inspeção heurística".

## 5. Casos de teste

Legenda: **Nível** U = unitário, I = integração, F = funcional, S = sistema. **Tipo** P = positivo, N = negativo. **Automação** A = automatizado (pytest), M = manual.

| ID | Nível | Tipo | Auto. | Requisito / regra | Origem (HU/CA) | Cenário e resultado esperado |
|---|---|---|---|---|---|---|
| CT001 | F | P | A | RF001 | HU01 CA#1 | Vitrine lista produtos ativos de categorias ativas com nome, imagem e preço formatado "R$ 4,50". |
| CT002 | I | N | A | RF001, RN001 | HU01 CA#2 | Produto inativo e produto de categoria inativa **não** aparecem. |
| CT003 | F | N | A | RF001, RN001 | HU01 CA#3 | Produto com estoque 0 exibe "Esgotado" e não tem o botão "Adicionar". |
| CT004 | F | N | A | RF001 | HU01 CA#4 | Sem produtos disponíveis → mensagem de vitrine vazia. |
| CT005 | I | P | A | RF002 | HU02 CA#1–3 | Filtro por categoria mostra apenas a categoria; "Todos" restaura; categoria inativa não aparece no filtro. |
| CT006 | I | P | A | RF003 | HU03 CA#1–2 | Busca "PISTACHE" e "pao de mel" encontram "Brigadeiro de pistache" e "Pão de mel". |
| CT007 | F | N | A | RF003 | HU03 CA#3 | Busca sem resultado → mensagem com o termo e link "Limpar busca". |
| CT008 | F | P/N | A | RF004 | HU04 CA#1–2 | Detalhe exibe todos os campos; ID inexistente ou produto inativo → 404. |
| CT009 | I | P | A | RF005, RNF004 | HU05 CA#1 | Cadastro válido cria `CLIENTE`, autentica, e `senha_hash` ≠ senha (hash verificável). |
| CT010 | I | N | A | RF005, RN013 | HU05 CA#2 | E-mail já cadastrado, inclusive com outra caixa (`Cliente@Exemplo.com`) → "Este e-mail já está cadastrado". |
| CT011 | U | N | A | RN014 | HU05 CA#3 | Valores limite da senha: "abc1234" (7) → inválida; "abcdefgh" (sem número) → inválida; "12345678" (sem letra) → inválida; "abcd1234" (8) → válida. |
| CT012 | I | N | A | RF005 | HU05 CA#4–5 | Confirmação diferente → mensagem; nome e e-mail preservados; campos de senha vazios. |
| CT013 | I | N | A | RN018 | HU21 CA#3 | POST de cadastro com `perfil=ADMIN` forjado → conta criada como `CLIENTE`. |
| CT014 | I | P | A | RF006 | HU06 CA#1–2 | Login de cliente volta ao `next` (interno); login de admin vai para `/admin`; `next` externo (`https://malicioso`) é ignorado. |
| CT015 | I | N | A | RF006, RN021 | HU06 CA#3–4 | Senha errada, e-mail inexistente e conta inativa → a **mesma** mensagem genérica. |
| CT016 | I | P | A | RF007 | HU07 CA#1–2 | Logout encerra a sessão; acesso posterior a `/pedidos` redireciona ao login. |
| CT017 | I | N | A | RNF005 | — | POST sem token CSRF em formulário de escrita → 400 e TE04. |
| CT018 | U | P | A | RF008 | HU08 CA#1–2 | `Carrinho.adicionar` cria o item e soma a quantidade quando o produto já existe. |
| CT019 | U | N | A | RN002 | HU08 CA#3 | Quantidade 0, −1, 21 e estoque+1 → recusada; 1, 20 e igual ao estoque → aceita. |
| CT020 | I | N | A | RN001 | HU08 CA#4 | POST direto para adicionar produto esgotado ou inativo → recusado; carrinho inalterado. |
| CT021 | U | P | A | RN008 | HU09 CA#1–2 | Subtotal com `Decimal` (ex.: 3 × 4,50 = 13,50 exato); remover e desfazer restaura o item. |
| CT022 | F | N | A | RN003 | HU09 CA#3–4 | Subtotal R$ 19,99 → aviso "Faltam R$ 0,01" e botão desabilitado; R$ 20,00 → habilitado; carrinho vazio → estado vazio. |
| CT023 | I | P | A | RF009 | HU10 CA#1 | Endereço válido é salvo e listado. |
| CT024 | I | N | A | RF009 | HU10 CA#2 | CEP "1234-567", "abcdefgh" ou com 7 dígitos → mensagem MSG10. |
| CT025 | I | P | A | RN015 | HU10 CA#3 | Remover endereço → `ativo=false`; some da lista e da finalização; pedido antigo continua exibindo o endereço. |
| CT026 | I | N | A | RN017 | HU10 CA#4 | Remover endereço de outro cliente → 404 e nenhuma alteração. |
| CT027 | I | P | A | RN006 | HU11 CA#1 | Visitante com carrinho aciona "Finalizar" → login → retorna à TL06 com o carrinho intacto. |
| CT028 | U | P | A | RN004, RN008 | HU11 CA#2–3 | Entrega: taxa 8,00 e total = subtotal + 8,00; retirada: taxa 0,00. |
| CT029 | U | N | A | RN005 | HU11 CA#4 | Cidade "Outra Cidade" → fora da área; "cidade exemplo" e "Cidade Exemplo" (variações de caixa e acento) → dentro da área. |
| CT030 | I | P | A | RF010, RN007, RN009, RN020 | HU11 CA#6 | Finalização válida: pedido `RECEBIDO`; itens com `preco_unitario` = preço atual; estoque baixado; 1 registro de histórico; carrinho vazio; redirecionamento 303 para TL07. |
| CT031 | I | N | A | RN009 | HU11 CA#5 | Estoque reduzido entre a revisão e a confirmação → nenhum pedido, item ou pagamento gravado; mensagem MSG12. |
| CT032 | I | N | A | RN009, RNF012 | HU11 CA#5 | **Concorrência:** duas finalizações simultâneas pela última unidade → exatamente uma sucede; estoque final 0 (nunca negativo). |
| CT033 | I | N | A | RN007 | HU11 CA#7 | Preço alterado após entrar no carrinho → aviso MSG13 e nenhum pedido criado até nova confirmação. |
| CT034 | I | N | A | RN003 | — | POST direto de finalização com subtotal < R$ 20,00 → recusado no servidor. |
| CT035 | I | N | A | RNF012 | — | Falha simulada no registro do pagamento → *rollback* completo (nenhum pedido nem baixa de estoque). |
| CT036 | I | P | A | RF011, RN012 | HU12 CA#1–2 | Pix/Cartão simulados → `APROVADO` com UUID; "Pagar na entrega" → `PENDENTE` sem código. |
| CT037 | F | P | M | RF011, RNF011 | HU12 CA#3 | TL06 não contém campos de cartão ou dados bancários e exibe o aviso de simulação. |
| CT038 | I | N | A | RN015, RN017 | — | Finalização com `endereco_id` de outro cliente (forjado) → recusada; nenhum pedido criado. |
| CT039 | I | P | A | RF012, RN020 | HU13 CA#1–2, CA#4 | Lista somente os próprios pedidos, do mais recente ao mais antigo; detalhe com linha do tempo; sem pedidos → estado vazio. |
| CT040 | I | N | A | RN017 | HU13 CA#3 | Acesso ao pedido de outro cliente → 404. |
| CT041 | I | P | A | RF013, RN009, RN012 | HU14 CA#1 | Cancelar pedido `RECEBIDO` → `CANCELADO`; estoque devolvido; pagamento `ESTORNADO` (Pix) ou `CANCELADO` (na entrega); histórico registrado. |
| CT042 | I | N | A | RN011 | HU14 CA#2 | Cancelar pedido `EM_PREPARO` pelo cliente → MSG17 e nenhuma alteração. |
| CT043 | I | P/N | A | RF014, RN016, RN019 | HU16 CA#1–3 | CRUD de categoria; nome duplicado sem diferenciar caixa → MSG22; excluir categoria com produtos → MSG21. |
| CT044 | I | P/N | A | RF015, RN016, RN019 | HU17 CA#1–3 | CRUD de produto; preço 0 ou 10.000,00, estoque −1 ou URL `http://` → erros de validação; excluir produto vendido → MSG20. |
| CT045 | I | P | A | RN007 | HU17 CA#4 | Alterar o preço do produto não altera o `preco_unitario` nem o total de pedidos existentes. |
| CT046 | I | P | A | RF016 | HU18 CA#1–2 | Filtro por status retorna somente o status escolhido, do mais antigo ao mais recente; o detalhe exibe todos os dados. |
| CT047 | U | P/N | A | RN010 | HU19 CA#1–3 | Matriz completa de transições (6 × 6 status × 2 modalidades): somente as da [tabela de transições](../diagrams/estados/estado-pedido.md) são permitidas. |
| CT048 | I | P | A | RF017, RN012, RN020 | HU19 CA#4–5 | Marcar `ENTREGUE` com pagamento na entrega → pagamento `APROVADO`; histórico com o admin como responsável. |
| CT049 | I | P | A | RF018 | HU20 CA#1–2 | Painel conta os pedidos do dia no fuso de São Paulo (pedido às 23h30 local de ontem **não** entra); sem pedidos → zeros. |
| CT050 | I | N | A | RF020 | HU21 CA#1–2 | Visitante em `/admin/*` → login; cliente em `/admin/*` → 403 (TE02). |
| CT051 | S | P | M | RNF002 | — | Telas TL01, TL03, TL06, TL09 e TA05 sem rolagem horizontal em 360, 768 e 1366 px. |
| CT052 | S | P | M | RNF003 | — | Lighthouse Acessibilidade ≥ 90 em TL01, TL03, TL05 e TL06; fluxo F1 completo apenas com teclado; foco visível. |
| CT053 | S | N | A/M | RNF006 | — | Busca com `' OR '1'='1` não altera o resultado nem gera erro; produto com nome `<script>alert(1)</script>` é exibido como texto. |
| CT054 | S | P | M | RNF007 | — | Tempo de resposta (p95) ≤ 2 s em TL01, TL03 e TL06, aplicação já "acordada". |
| CT055 | S | P | M | RNF010 | — | Fluxo F1 em Chrome, Edge, Firefox (desktop) e Chrome Android. |
| CT056 | S | N | M | RNF012 | — | URL inexistente → TE01; erro forçado em ambiente de teste → TE03 com código, sem *stack trace*. |
| CT057 | S | N | M | RNF013 | — | Repositório sem `.env`, chaves ou URLs com senha (busca por padrões no histórico do Git). |
| CT058 | F | P | A | RNF014 | — | Valores em "R$ 1.234,56"; datas em "dd/mm/aaaa hh:mm" no fuso de São Paulo. |
| CT059 | S | P | M | RNF008 | — | URL pública acessível por HTTPS em verificação diária durante o período de avaliação. |
| CT060 | I | P/N | A | RN002–RN020 (banco) | — | `validacao_schema.sql`: 3 cenários positivos e 26 negativos. **Executado em 2026-12-07: aprovado.** |
| CT061 | I | P/N | A | RF019, RN014 | HU15 CA#1–2 | Editar nome e telefone válidos → "Dados atualizados"; trocar a senha com a senha atual incorreta → "Senha atual incorreta" e o hash permanece o mesmo. |

Os testes de **usabilidade** TU01–TU05 (§3.7) e a pontuação SUS complementam a validação.

## 6. Critérios de entrada, aprovação e conclusão

| Critério | Definição |
|---|---|
| **Entrada (integração/sistema)** | Código da história concluído; testes unitários da história passando; `ruff` sem erros. |
| **Entrada (avaliação com usuários)** | Todos os CTs de prioridade **Must** aprovados no ambiente hospedado; nenhum defeito Crítico aberto; roteiro e formulário prontos. |
| **Aprovação de um caso de teste** | O resultado obtido é igual ao esperado e há evidência registrada (log do pytest, captura de tela ou vídeo). |
| **Aprovação da release (D2)** | 100% dos CTs automatizados passando; cobertura ≥ 70% em `models` e `services`; nenhum defeito Crítico ou Alto aberto; todas as histórias A aceitas. |
| **Conclusão (D3)** | 5 avaliações registradas; todos os defeitos relatados classificados; Críticos/Altos corrigidos e retestados (ou justificados no laudo); laudo emitido. |

### 6.1. Severidade dos defeitos

| Severidade | Definição | Exemplo |
|---|---|---|
| **Crítica** | Impede um fluxo essencial ou corrompe dados; sem contorno. | Pedido criado sem baixar estoque; não é possível finalizar. |
| **Alta** | Funcionalidade importante incorreta, com contorno difícil, ou falha de segurança. | Cliente vê pedido de outro cliente. |
| **Média** | Comportamento incorreto com contorno simples. | Filtro de data ignora o fuso. |
| **Baixa** | Cosmético ou de texto. | Erro de digitação; alinhamento. |

**Prioridade de correção:** Crítica e Alta antes da entrega; Média conforme o tempo disponível; Baixa registrada para melhoria contínua.

## 7. Verificação × validação no projeto

| Atividade | V ou V | Momento | Artefato |
|---|---|---|---|
| Revisão de requisitos e da rastreabilidade | Verificação | D1 | [12](12-matriz-de-rastreabilidade.md) |
| Validação do esquema do banco (script) | Verificação | D1 (feito) | CT060 |
| Revisão de código + linter | Verificação | D2, contínuo | PRs/commits |
| Testes unitários e de integração | Verificação | D2 | Relatório do pytest |
| Inspeção heurística | Verificação | Fim do D2 | Registro de bugs |
| Testes de sistema e aceitação | Validação (pelo estudante) | Fim do D2 | Registro de evidências |
| Avaliação por 5 usuários + SUS | Validação (por usuários) | D3 | Formulários + PDF |

## 8. Matriz de rastreabilidade requisitos × testes

A matriz completa RF/RNF/RN → HU → UC → CT está em [12-matriz-de-rastreabilidade.md](12-matriz-de-rastreabilidade.md) §2.

## 9. Integridade dos resultados

- **Nenhum resultado será simulado ou inventado.** Avaliações, bugs, evidências e laudo só serão preenchidos com dados reais, coletados durante os Desafios 2 e 3.
- Falhas encontradas **não serão ocultadas** (exigência do Problema em Foco, Situação 3). Defeitos não corrigidos aparecem no laudo com justificativa.
- Cada evidência registra data, ambiente (URL e *commit*) e quem executou.

## 10. Modelos para as próximas etapas

| Modelo | Arquivo |
|---|---|
| Formulário de avaliação por cinco usuários (com SUS) | [MODELO-formulario-de-avaliacao.md](../entregas/desafio-03/avaliacoes/MODELO-formulario-de-avaliacao.md) |
| Registro de bugs | [MODELO-registro-de-bugs.md](../entregas/desafio-03/correcoes/MODELO-registro-de-bugs.md) |
| Registro de evidências | [MODELO-registro-de-evidencias.md](../entregas/desafio-03/evidencias/MODELO-registro-de-evidencias.md) |
| Registro de correções e melhorias | [MODELO-registro-de-correcoes.md](../entregas/desafio-03/correcoes/MODELO-registro-de-correcoes.md) |
| Laudo de qualidade | [MODELO-laudo-de-qualidade.md](../entregas/desafio-03/laudo-de-qualidade/MODELO-laudo-de-qualidade.md) |
