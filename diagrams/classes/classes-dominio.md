# Diagrama de Classes — Domínio e Persistência

Representa as classes da camada **Model** (entidades) e as enumerações. É a base do projeto de dados ([docs/07](../../docs/07-modelagem-de-dados.md)). `Carrinho` e `ItemCarrinho` são **transitórias** (ficam na sessão do navegador e não são persistidas; [ADR-005](../../docs/decisoes-arquiteturais/ADR-005-carrinho-em-sessao.md)).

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
        +datetime criado_em
        +definir_senha(senha: str) None
        +verificar_senha(senha: str) bool
        +eh_admin() bool
    }

    class Endereco {
        +int id
        +str apelido
        +str cep
        +str logradouro
        +str numero
        +str complemento
        +str bairro
        +str cidade
        +str uf
        +bool ativo
        +formatado() str
        +desativar() None
    }

    class Categoria {
        +int id
        +str nome
        +str descricao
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
        +quantidade_maxima() int
        +baixar_estoque(qtd: int) None
        +repor_estoque(qtd: int) None
    }

    class Pedido {
        +int id
        +Modalidade modalidade
        +StatusPedido status
        +Decimal taxa_entrega
        +str observacao
        +datetime criado_em
        +calcular_subtotal() Decimal
        +calcular_total() Decimal
        +transicoes_permitidas() list~StatusPedido~
        +pode_transicionar_para(novo: StatusPedido) bool
        +pode_ser_cancelado_pelo_cliente() bool
    }

    class ItemPedido {
        +int quantidade
        +Decimal preco_unitario
        +calcular_subtotal() Decimal
    }

    class Pagamento {
        +int id
        +FormaPagamento forma
        +StatusPagamento status
        +UUID codigo_transacao
        +aprovar() None
        +estornar_ou_cancelar() None
    }

    class HistoricoStatusPedido {
        +int id
        +StatusPedido status_anterior
        +StatusPedido status_novo
        +datetime registrado_em
    }

    class Carrinho {
        <<transient>>
        +adicionar(produto: Produto, qtd: int) None
        +atualizar(produto_id: int, qtd: int) None
        +remover(produto_id: int) None
        +calcular_subtotal() Decimal
        +esta_vazio() bool
        +limpar() None
    }

    class ItemCarrinho {
        <<transient>>
        +int produto_id
        +int quantidade
        +Decimal preco_exibido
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
    class StatusPedido {
        <<enumeration>>
        RECEBIDO
        EM_PREPARO
        SAIU_PARA_ENTREGA
        PRONTO_PARA_RETIRADA
        ENTREGUE
        CANCELADO
    }
    class FormaPagamento {
        <<enumeration>>
        PIX_SIMULADO
        CARTAO_SIMULADO
        NA_ENTREGA
    }
    class StatusPagamento {
        <<enumeration>>
        PENDENTE
        APROVADO
        ESTORNADO
        CANCELADO
    }

    Usuario "1" *-- "0..*" Endereco : possui
    Usuario "1" --> "0..*" Pedido : realiza
    Pedido "0..*" --> "0..1" Endereco : entregue em
    Categoria "1" o-- "0..*" Produto : agrupa
    Pedido "1" *-- "1..*" ItemPedido : contém
    ItemPedido "0..*" --> "1" Produto : refere-se a
    Pedido "1" *-- "1" Pagamento : é pago por
    Pedido "1" *-- "1..*" HistoricoStatusPedido : registra
    HistoricoStatusPedido "0..*" --> "1" Usuario : responsável
    Carrinho "1" *-- "0..*" ItemCarrinho : contém
    ItemCarrinho "0..*" ..> "1" Produto : referencia
    Usuario ..> Perfil
    Pedido ..> Modalidade
    Pedido ..> StatusPedido
    Pagamento ..> FormaPagamento
    Pagamento ..> StatusPagamento
```

## Notas de modelagem

| Elemento | Decisão |
|---|---|
| Composição `Usuario *-- Endereco` | O endereço não existe sem o usuário. No banco, porém, a exclusão física de usuários com pedidos é bloqueada (`RESTRICT`), o que preserva o histórico. |
| Agregação `Categoria o-- Produto` | O produto é classificado pela categoria, mas a categoria não "possui" o ciclo de vida do produto. |
| Composição `Pedido *-- ItemPedido/Pagamento/Historico` | Partes do pedido; no banco, `ON DELETE CASCADE`. |
| `ItemPedido` | Classe de associação entre `Pedido` e `Produto`; guarda o preço congelado (RN007). |
| `ItemCarrinho.preco_exibido` | Preço mostrado ao adicionar; permite detectar mudança de preço antes de confirmar (HU11 CA#7). |
| `Pedido.pode_transicionar_para()` | Implementa a máquina de estados da RN010 ([diagrama de estados](../estados/estado-pedido.md)). |
| Métodos `calcular_*` | Correspondem à visão `vw_pedido_total` no banco (RN008). |
