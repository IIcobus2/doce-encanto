# Doce Encanto — Loja Virtual de Doces Artesanais

Projeto Integrador Transdisciplinar em Engenharia de Software II (PIT II) — Universidade Cruzeiro do Sul.

Aplicação web responsiva para uma doceria artesanal (empresa fictícia):
- **Cliente:** vê a vitrine, monta o carrinho, faz o pedido para entrega ou retirada, com pagamento **simulado**, e acompanha o status.
- **Loja:** mantém categorias e produtos e atualiza os pedidos.

## Documentação

| Documento | Conteúdo |
|---|---|
| [1. Projeto](docs/01-projeto.md) | Revisão do PIT I, problema, objetivo, escopo, requisitos, regras de negócio e tecnologias |
| [2. Modelagem UML](docs/02-modelagem-uml.md) | Casos de uso, classes, sequência e atividades |
| [3. Interface (IHC)](docs/03-interface.md) | Princípios, mapa conceitual, mapa navegacional, wireframes e mensagens |
| [4. Banco de dados](docs/04-banco-de-dados.md) | Modelos conceitual, lógico e físico e dicionário de dados |
| [5. Testes](docs/05-testes.md) | Plano e casos de teste; avaliação por cinco usuários |
| [6. Manual do usuário](docs/06-manual-do-usuario.md) | Como usar a loja e a administração |
| [Entregas](entregas/README.md) | Artefatos de cada desafio |

## Tecnologias

Python 3.12 · Flask 3 (padrão MVC) · PostgreSQL · HTML, CSS e JavaScript (Jinja2 e Bootstrap 5) · pytest · Vercel + Supabase (gratuitos)

```text
backend/app/models, services   → Model (entidades e regras de negócio)
backend/app/controllers         → Controller (rotas)
frontend/templates, static      → View (páginas)
database/schema.sql             → modelo físico do banco
tests/                          → testes automatizados
```

## Como executar

Requisitos: Python 3.12 e um banco PostgreSQL 16 vazio.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r backend/requirements-dev.txt
Copy-Item backend/.env.example backend/.env     # preencha SECRET_KEY e DATABASE_URL

flask --app backend/wsgi.py init-db             # cria as tabelas
flask --app backend/wsgi.py seed                # catálogo de exemplo
flask --app backend/wsgi.py criar-admin         # cria o administrador
flask --app backend/wsgi.py run                 # http://127.0.0.1:5000
```

No Linux ou macOS: `python3.12 -m venv .venv` e `source .venv/bin/activate`.

## Testes

```bash
ruff check .
pytest
```

Os testes usam PostgreSQL real. Sem a variável `TEST_DATABASE_URL`, um servidor temporário é iniciado automaticamente (pacote `pgserver`). Os mesmos testes rodam no GitHub Actions a cada envio.

## Implantação (Vercel + Supabase, planos gratuitos)

- **Aplicação:** Vercel, função Python na região de São Paulo (`gru1`). O ponto de entrada é o [`main.py`](main.py) e a configuração está em [`vercel.json`](vercel.json). Cada envio à branch `main` publica uma nova versão.
- **Banco:** PostgreSQL no Supabase, no esquema `doce_encanto`, criado a partir de `database/schema.sql`. Ele não é exposto pela API pública do Supabase; a aplicação conecta com um usuário próprio, com acesso somente a esse esquema, pelo *pooler* em modo transação.
- **Variáveis de ambiente na Vercel:** `APP_CONFIG=production`, `SECRET_KEY`, `DATABASE_URL`, `TAXA_ENTREGA` e `ENDERECO_LOJA`. Os valores reais não são versionados.
- **Conferência:** a rota `/saude` responde `200` quando a aplicação e o banco estão disponíveis.
- **Atenção:** no plano gratuito, o Supabase pausa projetos sem uso por uma semana. Se a loja ficar fora do ar, reative o projeto no painel do Supabase.

## Limitações conhecidas

- Não há limite de tentativas de login.
- Duas confirmações do mesmo pedido enviadas exatamente ao mesmo tempo podem gerar dois pedidos. O botão é desabilitado após o primeiro clique e recarregar a página não reenvia o pedido.

## Privacidade

O material da disciplina e o modelo de entrega preenchido (com nome e RGM) não são versionados (`.gitignore`). Todos os dados de exemplo são fictícios.
