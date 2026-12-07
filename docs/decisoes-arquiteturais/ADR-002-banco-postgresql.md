# ADR-002 — PostgreSQL como SGBD e `schema.sql` como fonte do esquema

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
O Problema em Foco exige um SGBD "de fácil manutenção e popular". O modelo de dados usa restrições `CHECK`, FK composta, transações com bloqueio de linha (`FOR UPDATE`) e precisa de hospedagem gratuita.

## Decisão
PostgreSQL 16+. O arquivo `database/schema.sql` é a **fonte oficial** do esquema: o banco de produção e o de testes são criados a partir dele. Os modelos SQLAlchemy o espelham, sem gerar o esquema. Não se usam extensões não nativas: a busca sem acentos usa a função `fn_normalizar_busca`, baseada em `translate`, porque a extensão `unaccent` pode não estar disponível no provedor (constatado no ambiente de validação).

## Alternativas consideradas
- **MySQL/MariaDB:** popular e viável, mas com menos opções gratuitas gerenciadas e com `CHECK` historicamente limitado.
- **SQLite:** inadequado para produção concorrente; não reproduz `FOR UPDATE`.
- **Migrações automáticas (Alembic) desde o início:** adiadas para evitar complexidade. Se o esquema mudar após a implantação, cria-se `database/migracoes/NNN-descricao.sql` e registra-se no CHANGELOG.

## Consequências
- (+) Integridade garantida no banco (validada por 29 cenários em `tests/database/validacao_schema.sql`).
- (−) É preciso manter `schema.sql` e os modelos ORM sincronizados (risco R11), mitigado pelos testes de integração no PostgreSQL.
