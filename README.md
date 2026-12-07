# Doce Encanto — Loja Virtual de Doces Artesanais

> Projeto Integrador Transdisciplinar em Engenharia de Software II (PIT II) — Universidade Cruzeiro do Sul.
> *Doce Encanto* é uma **empresa fictícia**, criada para fins acadêmicos.

Aplicação web responsiva, pensada primeiro para celular, em que clientes de uma doceria artesanal consultam a vitrine, montam o carrinho, fazem pedidos para entrega ou retirada (com **pagamento simulado**) e acompanham o status. A loja administra o catálogo e processa os pedidos.

## Estado atual

| Desafio | Situação |
|---|---|
| **D1 — Documentação** | ✅ Documentação, UML, modelagem de dados (script SQL validado em PostgreSQL) e plano de testes concluídos. Pendentes: feedback de colegas, publicação no GitHub e consulta ao tutor ([checklist](docs/14-checklist-de-entrega.md)). |
| **D2 — Codificação** | ⏳ Não iniciado; aguarda aprovação para implementar. |
| **D3 — Qualidade** | ⏳ Modelos de avaliação, bugs, evidências, correções e laudo prontos. |

Detalhes em [ROADMAP.md](ROADMAP.md) e na [matriz de conformidade](docs/00-exigencias-academicas.md).

## Funcionalidades (escopo planejado)

- **Cliente:** vitrine com categorias e busca; detalhes do produto; carrinho; cadastro e login; endereços; finalização com entrega ou retirada; pagamento simulado (Pix, cartão ou na entrega); acompanhamento e cancelamento de pedidos.
- **Administração:** categorias, produtos (preço, estoque, ativação), fila de pedidos por status, atualização de status com histórico e painel do dia.

Escopo, itens fora do escopo e MVP: [docs/02-escopo.md](docs/02-escopo.md).

## Arquitetura e tecnologias

Monólito **MVC** com renderização no servidor ([docs/06-arquitetura.md](docs/06-arquitetura.md)):

| Camada | Tecnologia |
|---|---|
| View | Jinja2, HTML5, CSS3, JavaScript, Bootstrap 5 (em `frontend/`) |
| Controller | Flask 3 (Blueprints) (em `backend/app/controllers`) |
| Model | SQLAlchemy 2 + serviços de domínio (em `backend/app/models` e `services`) |
| Banco | PostgreSQL 16+ ([schema](database/schema.sql)) |
| Testes | pytest, pytest-cov |
| Hospedagem planejada | Render (aplicação) + Neon (banco), planos gratuitos |

## Estrutura do repositório

```text
├── README.md · CONTRIBUTING.md · ROADMAP.md · CHANGELOG.md · .gitignore
├── docs/                      # documentação (00 a 14) + ADRs
│   └── decisoes-arquiteturais/
├── diagrams/                  # UML e DER (Mermaid / PlantUML + SVG)
├── database/                  # schema.sql (oficial) e seed.sql (dados fictícios)
├── prototypes/                # protótipos de interface
├── frontend/                  # View: templates e estáticos (D2)
├── backend/                   # Model + Controller: aplicação Flask (D2)
├── tests/                     # testes automatizados (database/ já disponível)
└── entregas/                  # artefatos por desafio (D1, D2, D3)
```

## Documentação

| # | Documento |
|---|---|
| 00 | [Exigências acadêmicas e matriz de conformidade](docs/00-exigencias-academicas.md) |
| 01 | [Visão geral](docs/01-visao-geral.md) |
| 02 | [Escopo e MVP](docs/02-escopo.md) |
| 03 | [Requisitos (RF/RNF)](docs/03-requisitos.md) |
| 04 | [Regras de negócio](docs/04-regras-de-negocio.md) |
| 05 | [Histórias de usuário](docs/05-historias-de-usuario.md) |
| 06 | [Arquitetura](docs/06-arquitetura.md) |
| 07 | [Modelagem de dados](docs/07-modelagem-de-dados.md) |
| 08 | [Dicionário de dados](docs/08-dicionario-de-dados.md) |
| 09 | [UX/UI](docs/09-ux-ui.md) |
| 10 | [Plano de testes](docs/10-plano-de-testes.md) |
| 11 | [Gerenciamento do projeto](docs/11-gerenciamento-do-projeto.md) |
| 12 | [Matriz de rastreabilidade](docs/12-matriz-de-rastreabilidade.md) |
| 13 | [Matriz de riscos](docs/13-matriz-de-riscos.md) |
| 14 | [Checklist de entrega](docs/14-checklist-de-entrega.md) |
| — | [Diagramas UML](diagrams/README.md) · [ADRs](docs/decisoes-arquiteturais/README.md) |

## Banco de dados (disponível desde o D1)

Requisitos: PostgreSQL 16+ e `psql`. Em um banco **vazio**:

```bash
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/schema.sql
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/seed.sql            # catálogo fictício
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f tests/database/validacao_schema.sql   # opcional: valida restrições (não grava dados)
```

No Windows, se aparecerem erros de codificação, defina antes `PGCLIENTENCODING=UTF8`.

## Execução da aplicação

> Será documentada no Desafio 2: ambiente virtual Python 3.12, `pip install -r backend/requirements.txt`, variáveis de `.env.example`, `flask --app backend/wsgi run` e `pytest`.

**Variáveis de ambiente previstas:** `SECRET_KEY`, `DATABASE_URL`, `VALOR_MINIMO_PEDIDO`, `TAXA_ENTREGA`, `CIDADE_ENTREGA`, `UF_ENTREGA`, `ENDERECO_LOJA` ([docs/06](docs/06-arquitetura.md) §9). Nunca versione valores reais.

## Solução de problemas

| Sintoma | Causa provável | Solução |
|---|---|---|
| `invalid byte sequence for encoding "UTF8"` ao rodar os scripts | Codificação do cliente `psql` no Windows | `set PGCLIENTENCODING=UTF8` (cmd) ou `$env:PGCLIENTENCODING="UTF8"` (PowerShell) |
| `relation ... already exists` | Script executado em um banco que já tem o esquema | Use um banco vazio ou recrie-o |
| Primeiro acesso à aplicação hospedada demora | Hibernação do plano gratuito | Aguarde até 1 minuto e recarregue |

## Privacidade e direitos autorais

O material da disciplina (`PITESoftwareII.pdf`) e o modelo de entrega preenchido (`PIT_atividade*.docx`, com nome e RGM) estão no `.gitignore` e **não** devem ser publicados. Dados de teste e de avaliação são fictícios ou anonimizados.

## Autoria

*[Nome do estudante — a preencher pelo autor]* — Engenharia de Software, Universidade Cruzeiro do Sul.
