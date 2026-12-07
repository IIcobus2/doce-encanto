# ADR-001 — Stack Python + Flask em MVC com renderização no servidor

- **Status:** Aceito — **Data:** 2026-12-07 — **Decisor:** estudante

## Contexto
A SP2 exige back-end em Java, PHP, C#, .NET ou Python, com o padrão MVC, e front-end em HTML, CSS e JavaScript. O projeto é individual, deve ter baixo custo e ser fácil de executar e hospedar.

## Decisão
Python 3.12 + Flask 3.x, com Blueprints como Controllers, SQLAlchemy 2.x (entidades) + camada de serviços como Model e templates Jinja2 + CSS/JS como View. Monólito com renderização no servidor e melhoria progressiva com JavaScript.

## Alternativas consideradas
- **Django:** muito produtivo, mas seu padrão MVT e as convenções implícitas escondem a separação MVC que a disciplina quer exercitar.
- **Spring Boot (Java):** robusto e valorizado, porém mais verboso e com deploy gratuito mais pesado.
- **API REST + SPA (React/Vue):** dobraria o trabalho (duas aplicações, validação duplicada, CORS e tokens) sem ganho para o escopo.

## Consequências
- (+) MVC explícito e didático; pouco código de infraestrutura; testes simples com pytest.
- (+) Sem build de front-end; páginas leves no celular.
- (−) Interatividade limitada a JavaScript progressivo, o que é aceitável para o escopo.
- (−) Organização das camadas depende de disciplina, garantida pelas regras do [guia de desenvolvimento](../../CONTRIBUTING.md).
