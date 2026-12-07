# 12 — Matriz de Rastreabilidade

Liga cada requisito às suas origens e aos artefatos que o realizam e verificam, nos dois sentidos: do requisito ao teste e do teste ao requisito. **Toda alteração de requisito deve atualizar esta matriz** ([guia de desenvolvimento](../CONTRIBUTING.md)).

Fontes: RF/RNF em [03](03-requisitos.md); RN em [04](04-regras-de-negocio.md); HU em [05](05-historias-de-usuario.md); UC em [casos de uso](../diagrams/casos-de-uso/casos-de-uso-expandidos.md); telas em [09](09-ux-ui.md) §6; tabelas em [08](08-dicionario-de-dados.md); CT em [10](10-plano-de-testes.md) §5.

## 1. Requisitos funcionais → artefatos → testes

| RF | Prior. | RN | HU | UC | Telas | Tabelas / objetos | Casos de teste | Estado |
|---|---|---|---|---|---|---|---|---|
| RF001 | M | RN001 | HU01 | UC01 | TL01 | produto, categoria | CT001, CT002, CT003, CT004 | Especificado |
| RF002 | M | RN001 | HU02 | UC01 | TL01 | categoria, produto | CT005 | Especificado |
| RF003 | S | RN001 | HU03 | UC01 | TL01 | produto, `fn_normalizar_busca` | CT006, CT007, CT053 | Especificado |
| RF004 | M | RN001, RN002 | HU04 | UC02 | TL02 | produto | CT008 | Especificado |
| RF005 | M | RN013, RN014, RN018 | HU05 | UC04 | TL05 | usuario | CT009, CT010, CT011, CT012, CT013 | Especificado |
| RF006 | M | RN014, RN021 | HU06 | UC05 | TL04 | usuario | CT014, CT015 | Especificado |
| RF007 | M | — | HU07 | UC05 | (menu) | — | CT016 | Especificado |
| RF008 | M | RN001, RN002, RN006 | HU08, HU09 | UC03 | TL01, TL02, TL03 | (sessão), produto | CT018, CT019, CT020, CT021, CT022 | Especificado |
| RF009 | M | RN015, RN017 | HU10 | UC06 | TL10 | endereco | CT023, CT024, CT025, CT026 | Especificado |
| RF010 | M | RN002–RN009, RN012, RN015 | HU11 | UC07 | TL06, TL07 | pedido, item_pedido, produto, historico_status_pedido, vw_pedido_total | CT027–CT035, CT038 | Especificado |
| RF011 | M | RN012 | HU12 | UC08 | TL06, TL07 | pagamento | CT036, CT037 | Especificado |
| RF012 | M | RN017, RN020 | HU13 | UC09 | TL08, TL09 | pedido, vw_pedido_total, historico_status_pedido | CT039, CT040 | Especificado |
| RF013 | S | RN009, RN010, RN011, RN012 | HU14 | UC10 | TL09 | pedido, pagamento, produto, historico_status_pedido | CT041, CT042 | Especificado |
| RF014 | M | RN016, RN019 | HU16 | UC12 | TA04 | categoria | CT043 | Especificado |
| RF015 | M | RN007, RN016, RN019 | HU17 | UC13 | TA02, TA03 | produto | CT044, CT045 | Especificado |
| RF016 | M | RN018 | HU18 | UC14 | TA05, TA06 | pedido, vw_pedido_total | CT046 | Especificado |
| RF017 | M | RN009, RN010, RN012, RN020 | HU19 | UC15 | TA06 | pedido, pagamento, produto, historico_status_pedido | CT047, CT048 | Especificado |
| RF018 | C | RN008 | HU20 | UC16 | TA01 | vw_pedido_total | CT049 | Especificado |
| RF019 | C | RN014 | HU15 | UC11 | TL11 | usuario | CT061 | Especificado |
| RF020 | M | RN006, RN017, RN018 | HU21 | UC05 | TE02 | usuario (perfil) | CT013, CT050 | Especificado |

**Estados possíveis:** Especificado → Implementado → Testado (CTs aprovados) → Aceito (HU aceita) → Validado (avaliação de usuários).

## 2. Requisitos não funcionais → verificação

| RNF | Verificação | Diagrama / documento |
|---|---|---|
| RNF001 Usabilidade | TU01–TU05, SUS, inspeção heurística | [09](09-ux-ui.md) §1–2 |
| RNF002 Responsividade | CT051 | [09](09-ux-ui.md) §9 |
| RNF003 Acessibilidade | CT052 | [09](09-ux-ui.md) §4.1, §10 |
| RNF004 Hash de senha | CT009 | [06](06-arquitetura.md) §8 |
| RNF005 CSRF/cookies | CT017 | [06](06-arquitetura.md) §8 |
| RNF006 Injeção/XSS | CT053 | [06](06-arquitetura.md) §8 |
| RNF007 Desempenho | CT054 | — |
| RNF008 Disponibilidade | CT059 | [Implantação](../diagrams/implantacao/implantacao.puml) |
| RNF009 Manutenibilidade | `ruff` + cobertura ≥ 70% (critério de release, [10](10-plano-de-testes.md) §6) | [Classes MVC](../diagrams/classes/classes-mvc.md) |
| RNF010 Compatibilidade | CT055 | — |
| RNF011 Privacidade | CT037 + inspeção de logs | [06](06-arquitetura.md) §10 |
| RNF012 Confiabilidade | CT031, CT032, CT035, CT056 | [SD01](../diagrams/sequencia/sd01-finalizar-pedido.md) |
| RNF013 Segredos | CT057 | [06](06-arquitetura.md) §9 |
| RNF014 Localização | CT058 | [09](09-ux-ui.md) |

## 3. Regras de negócio → testes e reforço no banco

| RN | Casos de teste | Reforço no banco | Diagrama |
|---|---|---|---|
| RN001 | CT002, CT003, CT020 | — | AD01 |
| RN002 | CT019, CT060 | `ck_item_pedido_quantidade` | AD01 |
| RN003 | CT022, CT034 | — | AD01 |
| RN004 | CT028, CT060 | `ck_pedido_modalidade_endereco` | AD01 |
| RN005 | CT029 | — | AD01, SD01 |
| RN006 | CT027 | — | SD03 |
| RN007 | CT030, CT033, CT045 | `item_pedido.preco_unitario` | SD01 |
| RN008 | CT021, CT028 | `vw_pedido_total` | — |
| RN009 | CT030, CT031, CT032, CT041 | `ck_produto_estoque` | SD01, SD02 |
| RN010 | CT047, CT060 | `ck_pedido_status`, `ck_pedido_status_modalidade` | Estados, SD02 |
| RN011 | CT042 | — | Estados |
| RN012 | CT036, CT041, CT048, CT060 | `ck_pagamento_*` | SD01, SD02 |
| RN013 | CT010, CT060 | `uq_usuario_email`, `ck_usuario_email` | SD03 |
| RN014 | CT011, CT061 | — | — |
| RN015 | CT025, CT038, CT060 | `fk_pedido_endereco_do_usuario` | SD01 |
| RN016 | CT043, CT044, CT060 | `ON DELETE RESTRICT` | — |
| RN017 | CT026, CT038, CT040 | `fk_pedido_endereco_do_usuario` | — |
| RN018 | CT013, CT060 | `ck_usuario_perfil` | — |
| RN019 | CT043, CT044, CT060 | `uq_categoria_nome`, `ck_produto_*` | — |
| RN020 | CT030, CT039, CT048, CT060 | `historico_status_pedido`, `ck_historico_*` | SD01, SD02 |
| RN021 | CT015 | `usuario.ativo` | SD03 |

## 4. Objetivos específicos → artefatos

| Objetivo | Artefatos |
|---|---|
| OE01 | [03](03-requisitos.md), [04](04-regras-de-negocio.md), [05](05-historias-de-usuario.md), esta matriz |
| OE02 | [diagrams/](../diagrams/README.md) |
| OE03 | [07](07-modelagem-de-dados.md), [08](08-dicionario-de-dados.md), [`schema.sql`](../database/schema.sql) |
| OE04 | [09](09-ux-ui.md) |
| OE05–OE07 | Código em `backend/` e `frontend/` (D2), [06](06-arquitetura.md) |
| OE08 | [10](10-plano-de-testes.md), [`entregas/desafio-03/`](../entregas/desafio-03/) |

## 5. Cobertura (verificada em 2026-12-07)

| Verificação | Resultado |
|---|---|
| RF com ao menos 1 HU, 1 UC, 1 tela e 1 CT | 20 de 20 |
| RNF com método de verificação | 14 de 14 |
| RN com ao menos 1 CT | 21 de 21 |
| HU vinculadas a algum RF | 21 de 21 |
| CT vinculados a algum requisito | 61 de 61 |
