# Guia de Desenvolvimento — Doce Encanto (PIT II)

Consulte este guia **antes de qualquer implementação ou alteração**. Ele reúne as convenções, regras e procedimentos que mantêm o código consistente com a documentação.

## 1. Contexto acadêmico

- Disciplina: **Projeto Integrador Transdisciplinar em Engenharia de Software II (PIT II)** — Universidade Cruzeiro do Sul.
- Três desafios: **D1 Documentação**, **D2 Codificação**, **D3 Qualidade**. As exigências e seu estado estão em [`docs/00-exigencias-academicas.md`](docs/00-exigencias-academicas.md).
- Fontes oficiais de requisitos acadêmicos: `PITESoftwareII.pdf` e `PIT_atividade (8).docx` (na raiz, **não versionados**).
- A entrega do PIT I do estudante não estava disponível; a base foi reconstruída ([ADR-008](docs/decisoes-arquiteturais/ADR-008-tema-e-base-reconstruida.md)).

## 2. Objetivos do sistema

**Doce Encanto** (empresa fictícia) é uma loja virtual de doces artesanais, web responsiva e pensada primeiro para celular: vitrine, carrinho, pedido (entrega ou retirada), **pagamento simulado**, acompanhamento de status e administração de catálogo e pedidos. Fonte de verdade: [`docs/02-escopo.md`](docs/02-escopo.md) e [`docs/03-requisitos.md`](docs/03-requisitos.md).

## 3. Arquitetura definida

- Monólito **MVC** com renderização no servidor: **Python 3.12 + Flask 3**, **SQLAlchemy 2**, **Jinja2**, **PostgreSQL 16+** ([ADR-001](docs/decisoes-arquiteturais/ADR-001-stack-python-flask-mvc.md)).
- `backend/app/models` (entidades) + `backend/app/services` (regras de negócio) = **Model**; `backend/app/controllers` (Blueprints) = **Controller**; `frontend/templates` + `frontend/static` = **View** ([ADR-003](docs/decisoes-arquiteturais/ADR-003-estrutura-frontend-backend.md)).
- `database/schema.sql` é a **fonte oficial** do esquema ([ADR-002](docs/decisoes-arquiteturais/ADR-002-banco-postgresql.md)).
- Hospedagem: Render + Neon, planos gratuitos ([ADR-006](docs/decisoes-arquiteturais/ADR-006-hospedagem-gratuita.md)).
- **Não introduzir:** microsserviços, SPA/API separada, filas, cache distribuído, ORMs ou frameworks adicionais, nem serviços pagos.

## 4. Convenções de código

- Python: PEP 8, verificado com `ruff check` e `ruff format`; *type hints* em serviços e modelos; docstrings curtas em português.
- Valores monetários: sempre `Decimal`/`NUMERIC(10,2)`, nunca `float`.
- Datas: armazenar em UTC (`TIMESTAMPTZ`); exibir em `America/Sao_Paulo`.
- Templates: herdar de `base.html`; nunca usar `|safe` em dados do usuário; textos da interface conforme o catálogo de mensagens ([`docs/09`](docs/09-ux-ui.md) §11).
- JavaScript apenas como melhoria progressiva: a aplicação deve funcionar sem JS.
- Formulários de escrita sempre via POST, com CSRF e padrão Post/Redirect/Get.

## 5. Padrões de nomenclatura

| Elemento | Padrão | Exemplo |
|---|---|---|
| Identificadores de domínio | Português | `Pedido`, `calcular_total()` |
| Classes Python | PascalCase | `PedidoService` |
| Funções, variáveis, módulos | snake_case | `pedido_service.py` |
| Tabelas e colunas | snake_case, singular | `item_pedido.preco_unitario` |
| Restrições e índices SQL | `pk_`, `fk_`, `uq_`, `ck_`, `ix_` | `ck_pedido_status` |
| Valores de domínio | MAIÚSCULAS | `SAIU_PARA_ENTREGA` |
| Rotas | minúsculas com hífen, em português | `/pedidos/<id>/confirmacao` |
| Testes | `test_<comportamento>` com o ID do caso de teste na docstring | `test_cancelar_pedido_recebido` (CT041) |
| Branches / commits | `feature/HU11-finalizar-pedido`; Conventional Commits | `feat(pedidos): finaliza pedido (HU11)` |
| Artefatos | RF001, RNF001, RN001, HU01, UC01, CT001, TL01/TA01/TE01, BUG-001, EV-001, COR-001 | — |

## 6. Regras de desenvolvimento

1. Implementar por história de usuário, seguindo a ordem do [backlog](docs/11-gerenciamento-do-projeto.md) §3.
2. Antes de implementar uma história, conferir RF, RN, CAs, telas e CTs na [matriz](docs/12-matriz-de-rastreabilidade.md).
3. Regras de negócio ficam nos **serviços/entidades**, nunca só no template ou no JavaScript. Restrições do banco são a última linha de defesa.
4. Toda escrita com mais de uma tabela deve usar **uma transação**; a finalização de pedido usa `SELECT ... FOR UPDATE`.
5. Nada de segredos no código: usar variáveis de ambiente e manter `.env.example` sem valores.
6. Não ativar serviços ou planos pagos.
7. Não reescrever o histórico de branches publicadas.
8. Mudanças mínimas e rastreáveis: cada alteração deve corresponder a uma HU, a um BUG ou a um item técnico (T01…).

## 7. Regras de documentação

- Português do Brasil, linguagem técnica e formal.
- Markdown para textos; Mermaid ou PlantUML para diagramas ([ADR-009](docs/decisoes-arquiteturais/ADR-009-diagramas-como-codigo.md)). Ao alterar um `.puml`, gerar novamente o `.svg`.
- Não duplicar conteúdo: referenciar o documento-fonte.
- **Não inventar** dados, resultados de testes, avaliações, referências bibliográficas ou informações acadêmicas.
- Separar o que é **exigência da faculdade** do que é **recomendação técnica**.
- Decisões arquiteturais relevantes geram um novo ADR em `docs/decisoes-arquiteturais/`.

## 8. Estratégia de testes

Resumo de [`docs/10-plano-de-testes.md`](docs/10-plano-de-testes.md):

- **Unitários** (sem banco) para regras puras; **integração** com PostgreSQL descartável criado a partir de `schema.sql` (nunca SQLite).
- Cada CA de história deve ter ao menos um caso de teste (CT); citar o ID do CT no teste.
- Antes de considerar uma história pronta: `ruff check`, `pytest` sem falhas e cobertura ≥ 70% em `models`/`services`.
- `tests/database/validacao_schema.sql` deve continuar passando após qualquer mudança no esquema.

## 9. Restrições do projeto

Projeto individual; somente serviços gratuitos; SGBD PostgreSQL; linguagem Python; padrão MVC; repositório público sem dados pessoais (nome/RGM, dados de avaliadores) e sem o material da disciplina; avaliação por 5 usuários reais no D3; vídeo do D2 com no mínimo 5 min e do D3 com no máximo 5 min.

## 10. Critérios de qualidade

*Definition of Done* em [`docs/11`](docs/11-gerenciamento-do-projeto.md) §2. Requisitos não funcionais em [`docs/03`](docs/03-requisitos.md) §3, especialmente acessibilidade WCAG 2.1 AA (contrastes já verificados na paleta), segurança (OWASP Top 10, §8 da arquitetura) e responsividade de 360 a 1920 px.

## 11. Procedimento para atualizar a documentação

Quando o comportamento mudar (nova regra, correção ou feedback):

1. Atualizar o requisito ou a regra (`docs/03`/`04`) e a história/CA (`docs/05`).
2. Atualizar os diagramas afetados (`diagrams/`) e, se houver mudança de dados, `database/schema.sql` + `docs/07` + `docs/08` + `tests/database/validacao_schema.sql`.
3. Atualizar os casos de teste (`docs/10`) e a [matriz de rastreabilidade](docs/12-matriz-de-rastreabilidade.md).
4. Atualizar `docs/00` (conformidade), `docs/14` (checklist), `ROADMAP.md` e `CHANGELOG.md`.
5. Atualizar a seção 13 deste guia.

## 12. Consistência entre código e requisitos

- IDs de requisito e de história aparecem em mensagens de commit e nas docstrings dos testes.
- Os valores de domínio no código (enums) devem ser **idênticos** aos `CHECK` do `schema.sql` e ao [dicionário](docs/08-dicionario-de-dados.md) §11.
- As transições de status implementadas devem coincidir com o [diagrama de estados](diagrams/estados/estado-pedido.md) (verificado pelo CT047).
- Os parâmetros de negócio (pedido mínimo, taxa, cidade) só podem vir da configuração, nunca de valores fixos espalhados no código.

## 13. Estado atual do projeto (2026-12-07)

- **D1:** documentação completa em `docs/` e `diagrams/`; `schema.sql` validado no PostgreSQL 16.2 (CT060 aprovado). Pendências do estudante: feedback de colegas, consulta ao tutor (R01), criação do repositório GitHub e confirmação dos prazos do AVA.
- **D2:** sprint S1 implementada e testada localmente (HU05, HU06, HU07, HU21; T02–T04; T06 parcial). Pendências: primeira execução da integração contínua, implantação no Render + Neon (T05) e verificação visual e de acessibilidade no navegador. Próximo passo: sprint S2.
- **D3:** modelos prontos em `entregas/desafio-03/`; nenhuma avaliação realizada.
