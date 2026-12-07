# ADR-006 — Hospedagem gratuita: Render + Neon

- **Status:** Aceito, a confirmar na implantação (S1) — **Data:** 2026-12-07

## Contexto
O D2 exige um link da solução em funcionamento. A restrição RE05 proíbe custos sem autorização. É necessário HTTPS, PostgreSQL gerenciado e deploy simples a partir do GitHub.

## Decisão
- **Aplicação:** Render, Web Service no plano gratuito, executando Gunicorn, com deploy automático a partir da branch `main`.
- **Banco:** Neon, PostgreSQL gerenciado no plano gratuito, conectado com `sslmode=require`.
- Toda a configuração é feita por variáveis de ambiente (`DATABASE_URL`, `SECRET_KEY` etc.).

As condições dos planos gratuitos (limites, hibernação, retenção) **mudam com o tempo** e devem ser conferidas nos sites oficiais no momento da implantação. Nenhuma cobrança deve ser ativada sem autorização do estudante.

## Alternativas (contingência, risco R04)
- **Aplicação:** Koyeb ou PythonAnywhere (este último tem restrições de banco no plano gratuito).
- **Banco:** Supabase (PostgreSQL gerenciado).

## Consequências
- (+) Custo zero, HTTPS automático e deploy contínuo.
- (−) Hibernação por inatividade (primeiro acesso lento, risco R05), comunicada aos avaliadores.
- (−) Dependência de terceiros, mitigada pela portabilidade (Gunicorn + PostgreSQL padrão).
