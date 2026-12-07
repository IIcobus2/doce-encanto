# Changelog

Todas as mudanças relevantes deste projeto são registradas aqui.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/); versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado — Desafio 2, sprint S1 (fundação e autenticação) — 2026-12-07
- Estrutura Flask MVC com *application factory*, configuração por ambiente, extensões, Blueprints e cabeçalhos de segurança (T02).
- Comandos `flask init-db`, `seed` e `criar-admin` (T03).
- Cadastro, entrada, saída e acesso restrito à administração (HU05, HU06, HU07, HU21; RF005–RF007, RF020).
- Layout base responsivo com Bootstrap 5.3.9 local, formulários acessíveis, aviso de privacidade e páginas de erro TE01–TE04 (T06, parcial).
- Testes com PostgreSQL descartável e integração contínua no GitHub Actions (T04).
- Preparação da implantação: `render.yaml`, `backend/.env.example` e rota `/saude` (T05; a implantação ainda não foi executada).

### Adicionado — Desafio 1 (documentação) — 2026-12-07
- Definição do tema: **Doce Encanto — Loja Virtual de Doces Artesanais** (empresa fictícia; amplia o cenário de cupcakes do PIT I) — [ADR-008](docs/decisoes-arquiteturais/ADR-008-tema-e-base-reconstruida.md).
- Levantamento das exigências acadêmicas e matriz de conformidade (`docs/00`).
- Visão geral, escopo e MVP (`docs/01`, `docs/02`).
- 20 requisitos funcionais, 14 não funcionais, 21 regras de negócio e 21 histórias de usuário com critérios de aceitação (`docs/03`–`05`).
- Arquitetura MVC (Python/Flask + PostgreSQL) e 9 ADRs (`docs/06`, `docs/decisoes-arquiteturais/`).
- Modelos conceitual, lógico (3FN) e físico; `database/schema.sql`, `database/seed.sql` (dados fictícios); dicionário de dados (`docs/07`, `docs/08`).
- Script de validação do esquema (`tests/database/validacao_schema.sql`), executado no PostgreSQL 16.2: 3 cenários positivos e 26 negativos aprovados.
- Diagramas UML: casos de uso (+ expandidos), classes (domínio e MVC), sequência (3), atividades (2), estados, componentes, implantação e DER (`diagrams/`).
- IHC/UX/UI: princípios, personas, mapa conceitual, mapa de navegação, wireframes, paleta com contraste verificado, catálogo de mensagens e estados (`docs/09`).
- Plano de testes com 61 casos de teste e modelos de avaliação, bugs, evidências, correções e laudo (`docs/10`, `entregas/desafio-03/`).
- Gerenciamento (backlog de 65 pontos, sprints, marcos, Kaizen), rastreabilidade, riscos e checklist (`docs/11`–`14`).
- `README.md`, `CONTRIBUTING.md` (guia de desenvolvimento), `ROADMAP.md`, `.gitignore`.

### Decisões de projeto registradas
- Busca sem acento implementada por `fn_normalizar_busca` (nativa), e não pela extensão `unaccent`, que não estava disponível no ambiente de validação.
