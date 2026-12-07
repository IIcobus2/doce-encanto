# 2. Modelagem UML

Os diagramas estão em texto (PlantUML e Mermaid) para serem versionados no Git. Os diagramas Mermaid são exibidos diretamente pelo GitHub; os PlantUML têm a imagem `.svg` gerada ao lado do arquivo-fonte em [`diagrams/`](../diagrams/).

## 2.1. Diagrama de casos de uso

Fonte: [`diagrams/casos-de-uso.puml`](../diagrams/casos-de-uso.puml)

![Diagrama de casos de uso](../diagrams/casos-de-uso.svg)

| Caso de uso | Ator | Descrição | Requisitos |
|---|---|---|---|
| UC01 Consultar vitrine | Visitante | Ver os doces disponíveis, filtrar por categoria e abrir os detalhes. | RF01, RF02, RF03 |
| UC02 Gerenciar carrinho | Visitante | Adicionar, alterar e remover itens; ver o subtotal. | RF06 |
| UC03 Cadastrar-se | Visitante | Criar conta de cliente. | RF04 |
| UC04 Entrar / sair | Cliente, Administrador | Autenticar-se e encerrar a sessão. | RF05, RF12 |
| UC05 Finalizar pedido | Cliente | Transformar o carrinho em pedido. | RF07 |
| UC06 Acompanhar pedidos | Cliente | Consultar os próprios pedidos e o status. | RF08 |
| UC07 Manter categorias | Administrador | Cadastrar, editar, ativar e desativar categorias. | RF09 |
| UC08 Manter produtos | Administrador | Cadastrar, editar, ativar e desativar produtos. | RF10 |
| UC09 Gerenciar pedidos | Administrador | Listar pedidos e alterar o status. | RF11 |

O Cliente é uma especialização do Visitante: faz tudo o que o Visitante faz, além dos seus próprios casos de uso.

### UC05 — Finalizar pedido (caso de uso expandido)

- **Ator:** Cliente.
- **Pré-condição:** carrinho com ao menos um item.
- **Pós-condição:** pedido gravado com status "Recebido", estoque baixado e carrinho vazio.

**Fluxo principal**
1. O cliente aciona "Finalizar pedido" no carrinho.
2. O sistema verifica se o cliente está autenticado (RN03). *[A1]*
3. O sistema exibe a tela de finalização com o resumo dos itens.
4. O cliente escolhe "Entrega" e informa o endereço, ou escolhe "Retirada" (RN04).
5. O cliente escolhe a forma de pagamento simulada (RN08) e, se quiser, escreve uma observação.
6. O cliente confirma o pedido.
7. O sistema confere o estoque de todos os itens (RN06). *[A2]*
8. O sistema grava o pedido e os itens com o preço atual (RN05) e baixa o estoque, tudo em uma única transação.
9. O sistema esvazia o carrinho e exibe o número do pedido.

**Fluxos alternativos**
- **A1 — Cliente não autenticado:** o sistema leva à tela de login, mantendo o carrinho. Após entrar (ou criar a conta), o fluxo volta ao passo 3.
- **A2 — Estoque insuficiente:** nada é gravado; o sistema informa quais itens precisam ser ajustados e volta ao carrinho.
- **A3 — Dados inválidos** (endereço ausente na entrega, forma de pagamento não escolhida): o sistema mostra a mensagem junto ao campo e mantém os dados digitados.

## 2.2. Diagrama de classes

Classes da camada Model (entidades persistidas). O carrinho fica na sessão do navegador e não é gravado no banco.

```mermaid
classDiagram
    direction LR
    class Usuario {
        +int id
        +str nome
        +str email
        -str senha_hash
        +str telefone
        +Perfil perfil
        +bool ativo
        +definir_senha(senha)
        +verificar_senha(senha) bool
        +eh_admin() bool
    }
    class Categoria {
        +int id
        +str nome
        +bool ativa
    }
    class Produto {
        +int id
        +str nome
        +str descricao
        +Decimal preco
        +int estoque
        +str imagem_url
        +bool ativo
        +esta_disponivel() bool
    }
    class Pedido {
        +int id
        +Modalidade modalidade
        +str endereco_entrega
        +FormaPagamento forma_pagamento
        +StatusPedido status
        +Decimal taxa_entrega
        +str observacao
        +datetime criado_em
        +subtotal() Decimal
        +total() Decimal
        +proximos_status() list
    }
    class ItemPedido {
        +int quantidade
        +Decimal preco_unitario
        +subtotal() Decimal
    }
    class Perfil {
        <<enumeration>>
        CLIENTE
        ADMIN
    }
    class Modalidade {
        <<enumeration>>
        ENTREGA
        RETIRADA
    }
    class FormaPagamento {
        <<enumeration>>
        PIX
        CARTAO
        NA_ENTREGA
    }
    class StatusPedido {
        <<enumeration>>
        RECEBIDO
        EM_PREPARO
        PRONTO
        ENTREGUE
        CANCELADO
    }

    Usuario "1" --> "0..*" Pedido : realiza
    Categoria "1" o-- "0..*" Produto : agrupa
    Pedido "1" *-- "1..*" ItemPedido : contém
    ItemPedido "0..*" --> "1" Produto : refere-se a
    Usuario ..> Perfil
    Pedido ..> Modalidade
    Pedido ..> FormaPagamento
    Pedido ..> StatusPedido
```

## 2.3. Diagrama de sequência — Finalizar pedido

Mostra a comunicação entre as camadas MVC no UC05.

```mermaid
sequenceDiagram
    autonumber
    actor C as Cliente
    participant V as View (navegador)
    participant PC as Controller de pedidos
    participant PS as Serviço de pedidos (Model)
    participant DB as PostgreSQL

    C->>V: Confirma o pedido
    V->>PC: POST /pedidos/finalizar (modalidade, endereço, pagamento)
    PC->>PC: Verifica login e valida o formulário
    alt formulário inválido
        PC-->>V: Tela de finalização com as mensagens de erro
    else formulário válido
        PC->>PS: finalizar(cliente, carrinho, dados)
        PS->>DB: BEGIN
        PS->>DB: SELECT produtos do carrinho FOR UPDATE
        alt estoque insuficiente
            PS->>DB: ROLLBACK
            PS-->>PC: erro de estoque
            PC-->>V: Volta ao carrinho com a mensagem
        else estoque suficiente
            PS->>DB: INSERT pedido e itens (preço atual)
            PS->>DB: UPDATE produto SET estoque = estoque - quantidade
            PS->>DB: COMMIT
            PS-->>PC: pedido criado
            PC-->>V: Redireciona para a confirmação do pedido
        end
    end
    V-->>C: Exibe o resultado
```

## 2.4. Diagrama de atividades — Compra

Fonte: [`diagrams/atividades-compra.puml`](../diagrams/atividades-compra.puml)

![Diagrama de atividades da compra](../diagrams/atividades-compra.svg)
