# 11 — Gerenciamento do Projeto

## 1. Metodologia de desenvolvimento

**Scrum adaptado para desenvolvimento individual, com quadro Kanban.**

| Elemento do Scrum | Adaptação |
|---|---|
| Papéis | O estudante acumula os papéis de *Product Owner*, *Scrum Master* e time; o(a) tutor(a) e os avaliadores atuam como partes interessadas. |
| Sprint | 1 semana (time-box). |
| Planejamento | No início de cada sprint, selecionar histórias do backlog priorizado e quebrá-las em tarefas de 2 a 12 horas, conforme orientação do PIT I. |
| Reunião diária | Substituída por um registro diário curto (o que fiz, o que farei, bloqueios) no quadro Kanban (GitHub Projects, gratuito). |
| Revisão | Demonstração do incremento no ambiente hospedado, gravada em vídeo curto quando possível (serve de evidência). |
| Retrospectiva | Registro *Kaizen* de uma melhoria por sprint (§9). |
| Quadro | Colunas: *Backlog → A fazer (sprint) → Em andamento (limite de 2) → Em teste → Concluído*. |

**Justificativa:** ciclos curtos com entregas demonstráveis reduzem o risco de chegar ao prazo sem software funcional. O limite de itens em andamento evita frentes abertas demais para uma única pessoa.

## 2. Definições de preparado e de pronto

| Definição | Critérios |
|---|---|
| **Pronta para desenvolvimento** (*Definition of Ready*) | Ter história com CAs, RN vinculadas, tela identificada (TL/TA) e CTs previstos na matriz. |
| **Pronta** (*Definition of Done*) | Ter código no padrão MVC; testes unitários e de integração da história passando; `ruff` sem erros; mensagens e estados de UI conforme o [catálogo](09-ux-ui.md) §11–12; implantado no Render; documentação afetada atualizada (RF/HU/matriz/CHANGELOG); CAs verificados. |

## 3. Backlog do produto (priorizado)

Pontos em Fibonacci; prioridade conforme [05-historias-de-usuario.md](05-historias-de-usuario.md); a sprint é a planejada (§4).

| Ordem | ID | História | Pontos | Prioridade | Sprint |
|---|---|---|---|---|---|
| 1 | HU05 | Criar conta | 3 | A | S1 |
| 2 | HU06 | Entrar na conta | 2 | A | S1 |
| 3 | HU07 | Sair da conta | 1 | A | S1 |
| 4 | HU21 | Acesso restrito à administração | 2 | A | S1 |
| 5 | HU16 | Gerenciar categorias | 3 | A | S2 |
| 6 | HU17 | Gerenciar produtos | 5 | A | S2 |
| 7 | HU01 | Ver a vitrine | 3 | A | S2 |
| 8 | HU02 | Filtrar por categoria | 2 | A | S2 |
| 9 | HU04 | Ver detalhes do produto | 2 | A | S2 |
| 10 | HU08 | Adicionar ao carrinho | 3 | A | S3 |
| 11 | HU09 | Revisar o carrinho | 2 | A | S3 |
| 12 | HU10 | Gerenciar endereços | 3 | A | S3 |
| 13 | HU11 | Finalizar pedido | 8 | A | S4 |
| 14 | HU12 | Escolher forma de pagamento (simulado) | 5 | A | S4 |
| 15 | HU13 | Acompanhar meus pedidos | 3 | A | S5 |
| 16 | HU18 | Ver pedidos da loja | 3 | A | S5 |
| 17 | HU19 | Atualizar status do pedido | 5 | A | S5 |
| 18 | HU03 | Buscar por nome | 2 | B | S5 |
| 19 | HU14 | Cancelar meu pedido | 3 | B | S5 |
| 20 | HU20 | Painel do dia | 3 | C | S6 |
| 21 | HU15 | Editar perfil | 2 | C | S6 |
| | | **Total** | **65** | | |

### 3.1. Itens técnicos (não são histórias de usuário)

| ID | Item | Sprint | Estimativa (h) |
|---|---|---|---|
| T01 | Criar o repositório no GitHub, publicar a documentação do D1 e configurar `.gitignore` | S0 | 2 |
| T02 | Estrutura Flask (*application factory*, config por ambiente, extensões, Blueprints vazios) | S1 | 4 |
| T03 | Comandos `flask init-db`, `seed` e `criar-admin`; banco local | S1 | 4 |
| T04 | *Fixtures* de teste com PostgreSQL descartável + CI no GitHub Actions (`ruff` + `pytest`) | S1 | 6 |
| T05 | *Walking skeleton*: deploy inicial no Render + Neon (página "olá" + conexão com o banco) | S1 | 4 |
| T06 | Layout base (`base.html`, paleta, componentes, mensagens *flash*, páginas TE01–TE04) | S1–S2 | 6 |
| T07 | Manual do usuário (`docs/15-manual-do-usuario.md`) | S6 | 4 |
| T08 | Roteiro e gravação do vídeo narrado do D2 (≥ 5 min) | S6 | 4 |
| T09 | Consolidar as 5 avaliações em PDF | S8 | 2 |
| T10 | Roteiro e gravação do vídeo de melhorias do D3 (≤ 5 min) | S8 | 3 |

### 3.2. Exemplo de quebra em tarefas (HU11 — Finalizar pedido, 8 pontos)

| Tarefa | Estimativa (h) |
|---|---|
| Formulário `FinalizacaoForm` e template TL06 (com revelação progressiva) | 4 |
| `PedidoService.finalizar` com transação, `FOR UPDATE` e exceções de domínio | 6 |
| Tela TL07 (confirmação) e PRG | 2 |
| Testes unitários (taxa, área de entrega, mínimo) | 3 |
| Testes de integração (CT030–CT035, CT038), incluindo concorrência | 6 |
| Atualizar documentação e CHANGELOG | 1 |

## 4. Etapas de implementação e cronograma sugerido

As datas reais dependem do calendário do AVA, que não consta dos documentos da disciplina (AM06). O cronograma usa **semanas relativas** e deve ser ajustado pelo estudante assim que os prazos forem conhecidos.

| Semana | Sprint | Objetivo | Itens | Marco |
|---|---|---|---|---|
| 1–2 | S0 | Concluir e revisar o D1; obter feedback de colegas; publicar no GitHub | T01; validação por pares (§8) | **M1 — Entrega do D1** |
| 3 | S1 | Fundação: estrutura, banco, CI, deploy inicial e autenticação | T02–T06; HU05, HU06, HU07, HU21 (8 pts) | — |
| 4 | S2 | Catálogo administrável e vitrine | HU16, HU17, HU01, HU02, HU04 (15 pts) | — |
| 5 | S3 | Carrinho e endereços | HU08, HU09, HU10 (8 pts) | — |
| 6 | S4 | Finalização e pagamento simulado | HU11, HU12 (13 pts) | **M2a — Fluxo de compra completo (MVP de compra)** |
| 7 | S5 | Ciclo de vida do pedido + itens "Should" | HU13, HU18, HU19, HU03, HU14 (16 pts) | **M2b — MVP completo** |
| 8 | S6 | Itens "Could", testes de sistema, inspeção heurística, manual, vídeo | HU20, HU15 (5 pts); T07, T08 | **M2 — Entrega do D2** |
| 9 | S7 | Avaliações com 5 usuários; registro de bugs e evidências | TU01–TU05; formulários | — |
| 10 | S8 | Correções, retestes, laudo, PDF, vídeo de melhorias | Correções; T09, T10 | **M3 — Entrega do D3** |

**Capacidade:** cerca de 8 a 16 pontos por sprint. A S5 (16 pts) é a mais carregada; se a velocidade medida em S1–S3 for menor, HU03 e HU14 passam para a S6 e os itens "Could" saem do escopo.

## 5. Marcos de entrega

| Marco | Critério de conclusão | Evidência |
|---|---|---|
| **M1 — D1** | Todos os itens EX01–EX09 em "Concluído" (exceto os que dependem do estudante); repositório público com a documentação; link informado no modelo de entrega | Link do repositório; [00](00-exigencias-academicas.md) atualizado |
| **M2a** | CT027–CT038 aprovados no ambiente local | Relatório do pytest |
| **M2b** | Todas as histórias A aceitas | Matriz de rastreabilidade atualizada |
| **M2 — D2** | Critérios de aprovação da release ([10](10-plano-de-testes.md) §6); aplicação hospedada; manual; vídeo ≥ 5 min; modelo de entrega preenchido | Links + relatórios |
| **M3 — D3** | 5 avaliações reais + PDF; Críticos/Altos tratados; laudo; vídeo ≤ 5 min | Pasta `entregas/desafio-03/` completa |

## 6. Dependências entre atividades

```mermaid
flowchart LR
    T01[T01 Repositório] --> T02[T02 Estrutura Flask]
    T02 --> T03[T03 Banco e comandos]
    T03 --> T04[T04 Testes e CI]
    T02 --> T05[T05 Deploy inicial]
    T02 --> T06[T06 Layout base]
    T03 --> AUTH[HU05-07, HU21 Autenticação]
    AUTH --> CAT[HU16-17 Catálogo admin]
    CAT --> VIT[HU01-04 Vitrine]
    VIT --> CAR[HU08-09 Carrinho]
    AUTH --> END[HU10 Endereços]
    CAR --> FIN[HU11-12 Finalização]
    END --> FIN
    FIN --> ACO[HU13-14 Acompanhamento]
    FIN --> ADM[HU18-20 Pedidos admin]
    ACO --> SIS[Testes de sistema + manual + vídeo D2]
    ADM --> SIS
    T05 --> SIS
    SIS --> AVA[Avaliações 5 usuários]
    AVA --> COR[Correções + laudo + vídeo D3]
```

**Caminho crítico:** T01 → T02 → T03 → autenticação → catálogo → vitrine → carrinho → finalização → acompanhamento/admin → testes de sistema → avaliações → correções. Atrasos em qualquer um desses itens atrasam a entrega final. Por isso o **deploy inicial (T05) foi antecipado para a S1**: isso elimina cedo o risco de hospedagem.

## 7. Critérios de conclusão do projeto

1. Todos os marcos M1, M2 e M3 atingidos.
2. Matriz de conformidade ([00](00-exigencias-academicas.md)) com todas as exigências obrigatórias em "Concluído".
3. Documentação consistente com o código (revisão final pelo [checklist](14-checklist-de-entrega.md)).
4. Repositório público organizado, sem segredos e sem dados pessoais, apto a servir de portfólio.

## 8. Validação do planejamento com colegas (Situação 1)

O Problema em Foco (Situação 1) pede críticas de colegas sobre a solução planejada. **Ainda não foi realizado.** Procedimento sugerido:

1. Compartilhar com 2 ou 3 colegas o link do repositório (ou [01-visao-geral](01-visao-geral.md), [02-escopo](02-escopo.md) e [09-ux-ui](09-ux-ui.md)).
2. Perguntar: (a) o escopo é claro e realista? (b) falta alguma funcionalidade essencial? (c) as telas são compreensíveis?
3. Registrar as sugestões recebidas, as adotadas e as rejeitadas (com motivo) em `entregas/desafio-01/feedback-colegas.md`.
4. Atualizar os documentos afetados e o CHANGELOG.

## 9. Estratégia de melhoria contínua (Kaizen)

| Prática | Como | Quando |
|---|---|---|
| Retrospectiva PDCA | *Plan*: uma melhoria escolhida; *Do*: aplicar na sprint seguinte; *Check*: medir (velocidade, defeitos, tempo de teste); *Act*: padronizar no guia de desenvolvimento/DoD ou descartar | Fim de cada sprint |
| Métricas simples | Pontos concluídos por sprint; defeitos encontrados × corrigidos; cobertura de testes; SUS | Atualizadas em ROADMAP/CHANGELOG |
| Causa raiz | "5 porquês" para todo defeito Crítico ou Alto; prevenção registrada (por exemplo, um novo teste de regressão) | Ao corrigir |
| Feedback de usuários | Ciclo do D3: avaliar → registrar → priorizar → corrigir → retestar → documentar | D3 |
| Documentação viva | Toda mudança de comportamento atualiza RF/RN → HU → matriz → testes | Sempre |

Registro das retrospectivas: seção "Kaizen" do [ROADMAP](../ROADMAP.md).
