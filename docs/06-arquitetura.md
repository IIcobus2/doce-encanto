# 06 — Arquitetura de Software

## 1. Arquitetura geral

A Doce Encanto é um **monólito web em camadas**, com renderização no servidor (*server-side rendering*) e organizado no padrão **MVC**, como indica o material da disciplina. A escolha prioriza simplicidade, baixo custo e facilidade de execução. Não há microsserviços, SPA nem API separada, porque nada disso agregaria valor ao escopo ([ADR-001](decisoes-arquiteturais/ADR-001-stack-python-flask-mvc.md)).

```mermaid
flowchart LR
    U["Usuário<br/>(navegador)"] -- "Requisição HTTP(S)" --> R["Router<br/>(Flask url_map)"]
    R -- "dados" --> C["Controller<br/>(Blueprints)"]
    C <-- "dados" --> M["Model<br/>(serviços + entidades ORM)"]
    M <-- "SQL parametrizado" --> DB[("PostgreSQL")]
    C -- "dados" --> V["View<br/>(templates Jinja2 + CSS/JS)"]
    V -- "HTML" --> U
```

O fluxo reproduz a Figura 2 do material ("Exemplo de MVC em aplicação web"): Usuário → Router → Controller ⇄ Model; Controller → View → HTML → Usuário.

Visões UML complementares:

- [Diagrama de componentes](../diagrams/componentes/componentes.puml)
- [Diagrama de implantação](../diagrams/implantacao/implantacao.puml)
- [Diagrama de classes MVC](../diagrams/classes/classes-mvc.md)

## 2. Padrão MVC e responsabilidades das camadas

| Camada | Implementação | Responsabilidades | Não deve |
|---|---|---|---|
| **Model — entidades** | `backend/app/models/` (SQLAlchemy 2.x) | Representar as tabelas, os relacionamentos e as regras locais da entidade (por exemplo, `Produto.esta_disponivel()`, `Pedido.pode_transicionar_para()`). | Conhecer HTTP, sessão ou templates. |
| **Model — serviços de domínio** | `backend/app/services/` | Orquestrar os casos de uso e as regras de negócio que envolvem várias entidades (finalizar pedido, mudar status, cancelar), controlar transações e lançar exceções de domínio. | Renderizar HTML ou ler `request` diretamente. |
| **Controller** | `backend/app/controllers/` (Flask Blueprints) | Receber a requisição, validar a entrada (formulários WTForms), checar a autenticação e a autorização, chamar o serviço, escolher a View ou o redirecionamento e definir as mensagens (*flash*). | Conter regra de negócio ou SQL. |
| **View** | `frontend/templates/` (Jinja2) + `frontend/static/` (CSS/JS) | Apresentar os dados, os formulários, as mensagens e os estados (carregando, vazio, erro), com acessibilidade e responsividade. | Acessar o banco ou decidir regras. |
| Suporte | `forms/`, `extensions.py`, `config.py`, `cli.py` | Validação de entrada, extensões (db, login, CSRF), configuração por ambiente e comandos administrativos. | — |

> Para manter a camada Model coesa e testável, ela foi dividida em **entidades** e **serviços**. Os serviços concentram as regras RN003–RN012, o que permite testá-las sem servidor HTTP.

## 3. Comunicação entre os componentes

1. O navegador envia `GET` (navegação) ou `POST` (formulários com token CSRF). Pequenas interações de JavaScript, como o seletor de quantidade e a confirmação de remoção, **não** dependem de API JSON: a aplicação funciona com JavaScript desabilitado (melhoria progressiva).
2. O controller converte a entrada em tipos de domínio (`Decimal`, `int`, enums) por meio dos formulários.
3. O controller chama um serviço; o serviço usa a sessão do SQLAlchemy dentro de uma transação (`db.session.begin()`).
4. O serviço devolve entidades ou objetos de resultado, ou lança uma exceção de domínio (§7).
5. O controller renderiza a View (`render_template`) ou aplica o padrão **Post/Redirect/Get** após operações de escrita, o que evita reenvio duplicado.
6. A comunicação com o banco usa o driver `psycopg` (PostgreSQL), por TLS em produção.

## 4. Organização dos diretórios

```text
ProjetoIntegrador/
├── backend/
│   ├── app/
│   │   ├── __init__.py            # application factory: create_app()
│   │   ├── config.py              # Config, DevConfig, TestConfig, ProdConfig
│   │   ├── extensions.py          # db, login_manager, csrf
│   │   ├── models/                # MODEL (entidades)
│   │   │   ├── enums.py           # Perfil, Modalidade, StatusPedido, FormaPagamento, StatusPagamento
│   │   │   ├── usuario.py         # Usuario, Endereco
│   │   │   ├── catalogo.py        # Categoria, Produto
│   │   │   └── pedido.py          # Pedido, ItemPedido, Pagamento, HistoricoStatusPedido
│   │   ├── services/              # MODEL (regras de negócio / casos de uso)
│   │   │   ├── excecoes.py        # RegraNegocioError e subclasses
│   │   │   ├── catalogo_service.py
│   │   │   ├── carrinho.py        # Carrinho (sessão) e ItemCarrinho
│   │   │   ├── pedido_service.py
│   │   │   └── pagamento_service.py   # SimuladorPagamento (Strategy)
│   │   ├── controllers/           # CONTROLLER (Blueprints)
│   │   │   ├── vitrine.py  auth.py  carrinho.py  conta.py
│   │   │   ├── pedidos.py  admin.py  erros.py
│   │   ├── forms/                 # WTForms: validação de entrada
│   │   └── cli.py                 # flask init-db | seed | criar-admin
│   ├── requirements.txt           # versões fixadas
│   ├── wsgi.py                    # ponto de entrada (Gunicorn)
│   └── .env.example               # variáveis sem valores reais
├── frontend/
│   ├── templates/                 # VIEW (Jinja2)
│   │   ├── base.html  componentes/  vitrine/  auth/  carrinho/
│   │   ├── conta/  pedidos/  admin/  erros/
│   └── static/  css/  js/  img/
├── database/  schema.sql  seed.sql
└── tests/  conftest.py  unit/  integration/  functional/
```

A separação entre `frontend/` (Views e recursos estáticos) e `backend/` (Model e Controller) atende à exigência de apresentar código de front-end e de back-end distintos. O Flask é configurado com `template_folder` e `static_folder` apontando para `frontend/` ([ADR-003](decisoes-arquiteturais/ADR-003-estrutura-frontend-backend.md)).

## 5. Tecnologias recomendadas

| Camada | Tecnologia | Uso |
|---|---|---|
| Linguagem | Python 3.12 | Back-end |
| Framework web | Flask 3.x | Roteamento, Blueprints, templates |
| ORM | SQLAlchemy 2.x + Flask-SQLAlchemy | Mapeamento objeto-relacional, consultas parametrizadas |
| Driver | psycopg 3 | Conexão com o PostgreSQL |
| SGBD | PostgreSQL 16+ | Persistência |
| Autenticação | Flask-Login + `werkzeug.security` | Sessão de usuário e hash de senha |
| Formulários / CSRF | Flask-WTF (WTForms) | Validação no servidor e proteção CSRF |
| View | Jinja2, HTML5, CSS3, JavaScript (ES2020, sem framework) | Interface |
| Componentes de UI | Bootstrap 5 (servido localmente) | Grid responsivo e componentes acessíveis |
| Servidor WSGI | Gunicorn | Produção |
| Testes | pytest, pytest-cov, cliente de testes do Flask; Playwright para Python (opcional, E2E) | Testes automatizados |
| Qualidade | ruff (linter/formatador) | PEP 8 |
| Auditoria de interface | Lighthouse (Chrome DevTools) | Acessibilidade e desempenho |
| Hospedagem | Render (Web Service, plano gratuito) + Neon (PostgreSQL, plano gratuito) | Produção |
| Versionamento | Git + GitHub | Código e documentação |

As versões exatas serão fixadas em `backend/requirements.txt` no início do Desafio 2.

## 6. Justificativa das escolhas tecnológicas

| Escolha | Justificativa | Alternativas descartadas |
|---|---|---|
| Python + Flask | Aceito pela disciplina; framework minimalista, em que o MVC fica explícito no código (o próprio estudante organiza as camadas, o que tem valor didático); curva de aprendizado curta; pytest é simples e poderoso. | Django (MVT com muitas convenções implícitas); Spring Boot (mais verboso e com deploy gratuito mais pesado); PHP/Laravel (viável, mas não escolhido pelo estudante). |
| Renderização no servidor | Menos código e menos superfícies de ataque (sem API pública, CORS ou tokens); funciona bem em celulares simples; SEO natural. | SPA (React/Vue): exigiria API REST, duplicaria validações e aumentaria a complexidade. |
| PostgreSQL | SGBD popular e livre, exigido "não obscuro"; `CHECK`, FKs compostas, `IDENTITY` e transações robustas; plano gratuito gerenciado disponível ([ADR-002](decisoes-arquiteturais/ADR-002-banco-postgresql.md)). | MySQL (viável, com menos opções de hospedagem gratuita); SQLite (não adequado à produção concorrente). |
| Bootstrap | Acelera a responsividade e oferece componentes com ARIA; reduz o risco de prazo. | CSS puro (mais trabalho); Tailwind (exige etapa de build). |
| Render + Neon | Gratuitos, com deploy a partir do GitHub, HTTPS automático e PostgreSQL gerenciado ([ADR-006](decisoes-arquiteturais/ADR-006-hospedagem-gratuita.md)). | Servidor próprio (custo e manutenção). |

## 7. Tratamento de erros

| Nível | Origem | Tratamento | Resposta ao usuário |
|---|---|---|---|
| Validação de entrada | Formulário inválido (WTForms) | O controller reexibe o formulário com os erros por campo (HTTP 422 em POST). | Mensagem junto ao campo + resumo no topo, com foco movido para o resumo |
| Regra de negócio | Exceções de domínio: `EstoqueInsuficienteError`, `PedidoMinimoError`, `ForaDaAreaEntregaError`, `TransicaoInvalidaError`, `CancelamentoNaoPermitidoError` (subclasses de `RegraNegocioError`) | O serviço faz *rollback* e lança a exceção; o controller captura, define a mensagem *flash* e redireciona (PRG). | Mensagem clara e acionável (catálogo em [09-ux-ui.md](09-ux-ui.md) §11) |
| Autenticação/autorização | Flask-Login / decorador `@admin_obrigatorio` | Usuário não autenticado é redirecionado ao login com `next`; cliente em rota de admin recebe 403; recurso de outro cliente recebe 404 (RN017). | Páginas 403 e 404 amigáveis |
| CSRF | `CSRFError` | Handler global (400). | "Sua sessão expirou. Recarregue a página e tente novamente." |
| Recurso inexistente / método | 404 / 405 | Handlers globais. | Página amigável com link para a vitrine |
| Erro inesperado | Exceção não tratada / erro de banco | *Rollback* da sessão, registro em log com identificador de correlação e handler 500. | "Algo deu errado. Tente novamente em instantes. (Código: XXXX)" — sem *stack trace* |

**Logs:** módulo `logging` com saída em `stdout` (coletada pelo Render), nível `INFO` em produção. Não registram senhas, hashes, endereços nem telefones (RNF011).

## 8. Segurança da aplicação

Medidas organizadas com base no OWASP Top 10 (2021):

| Risco | Medida |
|---|---|
| A01 — Controle de acesso quebrado | `@login_required` e `@admin_obrigatorio` em todas as rotas protegidas; consultas sempre filtradas por `usuario_id` do usuário logado (RN017); perfil não aceito em formulários públicos (RN018). |
| A02 — Falhas criptográficas | Hash de senha com sal (`generate_password_hash`); HTTPS obrigatório em produção; `SECRET_KEY` aleatória vinda de variável de ambiente; conexão TLS com o banco (`sslmode=require`). |
| A03 — Injeção | ORM com parâmetros vinculados; escape automático do Jinja2; proibição de `|safe` sobre dados do usuário. |
| A04 — Design inseguro | Regras no servidor (o cliente nunca define preço, taxa ou status); transação única no checkout; revalidação de preço e estoque. |
| A05 — Configuração incorreta | `DEBUG=False` em produção; cabeçalhos `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy` e `Content-Security-Policy` restrita a `'self'`. |
| A06 — Componentes vulneráveis | Dependências fixadas; `pip-audit` antes de cada entrega. |
| A07 — Falhas de autenticação | Mensagem genérica (RN021); política de senha (RN014); regeneração da sessão no login; cookies `HttpOnly`, `Secure` e `SameSite=Lax`. Limitação de tentativas de login fica como evolução futura. |
| A08 — Integridade de dados | Proteção CSRF em todos os POST; nenhum `pickle` com dados externos. |
| A09 — Falhas de log | Log de erros 500 e de mudanças de status (histórico no banco, RN020). |
| A10 — SSRF | Não há requisições do servidor a URLs fornecidas pelo usuário; a URL de imagem é apenas exibida no navegador, sem *download* pelo servidor. |

## 9. Configuração e validação dos dados

### 9.1. Variáveis de ambiente (`.env.example`)

| Variável | Exemplo | Descrição |
|---|---|---|
| `FLASK_ENV` / `APP_CONFIG` | `production` | Perfil de configuração |
| `SECRET_KEY` | *(gerar aleatória)* | Assinatura de sessão e CSRF |
| `DATABASE_URL` | `postgresql+psycopg://usuario:senha@host/db?sslmode=require` | Conexão com o banco (nunca versionar o valor real) |
| `VALOR_MINIMO_PEDIDO` | `20.00` | RN003 |
| `TAXA_ENTREGA` | `8.00` | RN004 |
| `CIDADE_ENTREGA` / `UF_ENTREGA` | `Cidade Exemplo` / `SP` | RN005 (valores fictícios) |
| `ENDERECO_LOJA` | `Rua Fictícia, 100` | Exibido na retirada |

### 9.2. Validação em camadas (defesa em profundidade)

1. **Navegador (HTML5):** `required`, `minlength`, `pattern` e `type=email|number`. Serve **somente para orientar o usuário**.
2. **Formulários (WTForms):** tipos, tamanhos e formatos. É **autoritativa**.
3. **Serviços (domínio):** regras RN001–RN021 que dependem do estado (estoque, status, propriedade).
4. **Banco (PostgreSQL):** `NOT NULL`, `CHECK`, `UNIQUE` e `FOREIGN KEY`. É a **última linha de defesa** e garante a integridade mesmo diante de falhas na aplicação.

Valores monetários usam `Decimal`/`NUMERIC(10,2)`; entradas de texto passam por `strip()`; o e-mail é normalizado para minúsculas (RN013); CEP e telefone são armazenados somente com dígitos.

## 10. Privacidade (LGPD)

- Coleta mínima: nome, e-mail, telefone (opcional) e endereço, usados apenas para o pedido.
- Aviso de privacidade no cadastro, com finalidade, dados coletados e contato.
- Nenhum dado financeiro é coletado (pagamento simulado).
- Os avaliadores do Desafio 3 devem usar **dados fictícios** nos cadastros; o roteiro de avaliação reforça essa orientação.

## 11. Estratégia de hospedagem

Ver detalhes em [ADR-006](decisoes-arquiteturais/ADR-006-hospedagem-gratuita.md) e no [diagrama de implantação](../diagrams/implantacao/implantacao.puml).

| Ambiente | Aplicação | Banco | Observação |
|---|---|---|---|
| Desenvolvimento | `flask run` (local) | PostgreSQL local ou Docker | `.env` local, não versionado |
| Teste automatizado | pytest + cliente do Flask | Sem banco (unitários); PostgreSQL descartável (integração), criado a partir de `schema.sql` | Mesmo SGBD da produção, para que `CHECK`, FKs compostas e `FOR UPDATE` sejam testados de fato. Ver [10-plano-de-testes.md](10-plano-de-testes.md) §3 |
| Produção | Render Web Service (Gunicorn), deploy automático pelo `main` | Neon PostgreSQL (TLS) | O plano gratuito hiberna por inatividade (primeiro acesso lento) |

## 12. Manutenção e evolução

- **Versionamento:** Git com a branch `main` estável e branches `feature/<id-hu>`; mensagens no padrão *Conventional Commits* (`feat:`, `fix:`, `docs:`, `test:`).
- **Versões:** SemVer (`0.x` durante o desenvolvimento; `1.0.0` na entrega do D2); alterações registradas no [CHANGELOG](../CHANGELOG.md).
- **Integração contínua (recomendada):** GitHub Actions executando `ruff` e `pytest` a cada *push*, sem custo em repositórios públicos.
- **Documentação viva:** qualquer mudança de requisito atualiza RF/RN → HU → matriz de rastreabilidade → testes ([guia de desenvolvimento](../CONTRIBUTING.md)).
- **Pontos de extensão previstos:**
  - `pagamento_service` usa uma interface de estratégia (`ProvedorPagamento`), o que permite trocar o simulador por um gateway real sem alterar os controllers.
  - Parâmetros de negócio externos ao código.
  - Notificações podem ser adicionadas como observadores das mudanças de status.
