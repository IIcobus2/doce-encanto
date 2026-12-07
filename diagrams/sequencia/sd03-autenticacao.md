# SD03 — Diagrama de Sequência: Autenticação (UC05)

Rastreabilidade: RF006, RF020; RN006, RN021; HU06, HU21.

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuário
    participant N as Navegador (View)
    participant AU as AuthController
    participant AS as AuthService
    participant US as Usuario (entidade)
    participant DB as PostgreSQL

    U->>N: Acessa página protegida (ex.: /pedidos/finalizar)
    N->>AU: GET /pedidos/finalizar (sem sessão)
    AU-->>N: 302 → /entrar?next=/pedidos/finalizar (RN006)
    U->>N: Informa e-mail e senha (TL04)
    N->>AU: POST /entrar (email, senha, next, token CSRF)
    AU->>AS: autenticar(email, senha)
    AS->>AS: Normaliza e-mail (strip + lower) (RN013)
    AS->>DB: SELECT usuario WHERE email = ?
    DB-->>AS: usuário ou vazio
    alt usuário inexistente, inativo ou senha incorreta
        AS->>US: verificar_senha(senha)
        Note over AS,US: Faz a verificação mesmo sem usuário (hash fictício),<br/>para que o tempo de resposta não revele quais e-mails existem
        AS-->>AU: None
        AU-->>N: 200 + TL04 reexibida com "E-mail ou senha inválidos" (RN021)
    else credenciais válidas
        AS->>US: verificar_senha(senha)
        US-->>AS: true
        AS-->>AU: usuário
        AU->>AU: login_user() + regenera sessão, preservando o carrinho
        alt perfil = ADMIN
            AU-->>N: 303 → /admin (TA01)
        else perfil = CLIENTE
            AU->>AU: Valida que "next" é caminho interno (evita redirecionamento aberto)
            AU-->>N: 303 → next ou / (TL01)
        end
    end
```
