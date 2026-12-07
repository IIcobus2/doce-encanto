# 3. Interface (IHC)

## 3.1. Princípios aplicados

Aplicação dos princípios de IHC apresentados no material da disciplina:

| Princípio | Como foi aplicado |
|---|---|
| Clara | Rótulos simples ("Finalizar pedido", "Meus pedidos"); preço e disponibilidade em destaque. |
| Consistente | Mesmo cabeçalho, rodapé e estilo de botões em todas as telas; os status têm sempre o mesmo nome e cor. |
| Simples | A compra é feita em poucas telas; o campo de endereço só aparece quando a modalidade escolhida é "Entrega". |
| Controlada pelo usuário | Nada acontece sem uma ação do usuário; o pedido só é criado na confirmação. |
| Direta | O contador do carrinho muda ao adicionar um item; o subtotal é atualizado ao alterar a quantidade. |
| Empática e reversível | Itens podem ser removidos do carrinho; formulários mantêm os dados digitados após um erro; ações administrativas irreversíveis pedem confirmação. |
| Dá resposta | Mensagens de sucesso e erro após cada ação; status do pedido visível ao cliente. |
| Esteticamente agradável | Paleta de confeitaria (cacau `#6B3E26`, creme `#FFF8F1`, morango `#B0174F`) com contraste adequado à leitura. |

## 3.2. Mapa conceitual

```mermaid
flowchart TB
    LOJA((Doce Encanto)) -->|oferece| CAT[Categorias]
    CAT -->|agrupam| PROD[Produtos]
    PROD -->|têm| PRECO[Preço e estoque]
    CLI[Cliente] -->|monta| CAR[Carrinho]
    CAR -->|contém| PROD
    CAR -->|vira| PED[Pedido]
    PED -->|é| MOD{Entrega ou retirada}
    PED -->|tem| PAG[Pagamento simulado]
    PED -->|passa por| ST[Status]
    ADM[Administrador] -->|mantém| PROD
    ADM -->|atualiza| ST
    CLI -->|acompanha| ST
```

## 3.3. Mapa navegacional

```mermaid
flowchart LR
    T01[T01 Vitrine] --> T02[T02 Produto]
    T01 --> T03[T03 Carrinho]
    T02 --> T03
    T03 -->|Finalizar| T06[T06 Finalizar pedido]
    T03 -.->|sem login| T04[T04 Entrar]
    T04 <--> T05[T05 Criar conta]
    T04 -.->|volta| T06
    T06 --> T07[T07 Pedido]
    T08[T08 Meus pedidos] --> T07
    T04 -.->|administrador| A01[A01 Pedidos da loja]
    A01 --> A02[A02 Detalhe do pedido]
    A01 --> A03[A03 Produtos] --> A04[A04 Formulário de produto]
    A01 --> A05[A05 Categorias]
```

| Tela | Rota | Acesso |
|---|---|---|
| T01 Vitrine | `/` | Público |
| T02 Produto | `/produtos/<id>` | Público |
| T03 Carrinho | `/carrinho` | Público |
| T04 Entrar | `/entrar` | Público |
| T05 Criar conta | `/cadastro` | Público |
| T06 Finalizar pedido | `/pedidos/finalizar` | Cliente |
| T07 Pedido (confirmação e detalhes) | `/pedidos/<id>` | Cliente dono do pedido |
| T08 Meus pedidos | `/pedidos` | Cliente |
| A01 Pedidos da loja | `/admin` | Administrador |
| A02 Detalhe do pedido | `/admin/pedidos/<id>` | Administrador |
| A03 Produtos | `/admin/produtos` | Administrador |
| A04 Formulário de produto | `/admin/produtos/novo`, `/admin/produtos/<id>` | Administrador |
| A05 Categorias | `/admin/categorias` | Administrador |
| Erros | 403, 404, 500 e sessão expirada | Todos |

## 3.4. Wireframes das principais telas

Esboços de baixa fidelidade, pensados primeiro para o celular. As telas implementadas seguem esta estrutura.

**T01 — Vitrine**
```text
┌────────────────────────────────────────┐
│ Doce Encanto    Entrar   Carrinho (2)  │
├────────────────────────────────────────┤
│ (Todos) (Brigadeiros) (Cupcakes) ...   │
│ ┌───────────────┐ ┌───────────────┐    │
│ │    [foto]     │ │    [foto]     │    │
│ │ Brigadeiro    │ │ Cupcake de    │    │
│ │ tradicional   │ │ limão         │    │
│ │ R$ 4,50       │ │ R$ 11,00      │    │
│ │ [Ver]         │ │ [Esgotado]    │    │
│ └───────────────┘ └───────────────┘    │
└────────────────────────────────────────┘
```

**T03 — Carrinho**
```text
┌────────────────────────────────────────┐
│ Seu carrinho                           │
│ Brigadeiro tradicional                 │
│ R$ 4,50 × [ 6 ] [Atualizar] [Remover]  │
│ Pão de mel                             │
│ R$ 8,00 × [ 1 ] [Atualizar] [Remover]  │
│ Subtotal ................... R$ 35,00  │
│ [ Finalizar pedido ]                   │
│ [ Continuar comprando ]                │
└────────────────────────────────────────┘
```

**T06 — Finalizar pedido**
```text
┌────────────────────────────────────────┐
│ Finalizar pedido                       │
│ Como deseja receber?                   │
│ (•) Entrega (R$ 8,00)   ( ) Retirada   │
│ Endereço de entrega                    │
│ [__________________________________]   │
│ Pagamento (simulado)                   │
│ (•) Pix  ( ) Cartão  ( ) Na entrega    │
│ Observação (opcional) [____________]   │
│ Subtotal R$ 35,00 · Taxa R$ 8,00       │
│ Total R$ 43,00                         │
│ [ Confirmar pedido ]                   │
└────────────────────────────────────────┘
```

**T07 — Pedido**
```text
┌────────────────────────────────────────┐
│ Pedido nº 12              [Em preparo] │
│ 6× Brigadeiro tradicional   R$ 27,00   │
│ 1× Pão de mel                R$ 8,00   │
│ Taxa R$ 8,00 · Total R$ 43,00          │
│ Entrega: Rua Exemplo, 10               │
│ Pagamento: Pix (simulado)              │
└────────────────────────────────────────┘
```

**A01 — Pedidos da loja (administrador)**
```text
┌──────────────────────────────────────────────────────────────┐
│ Admin: Pedidos | Produtos | Categorias | Sair                │
│ Status: [Todos ▾] [Filtrar]                                  │
├──────────────────────────────────────────────────────────────┤
│ Nº │ Data        │ Cliente   │ Total    │ Status             │
│ 12 │ 07/12 14:02 │ Cliente X │ R$ 43,00 │ Recebido [Ver]     │
└──────────────────────────────────────────────────────────────┘
```

## 3.5. Mensagens de erro e de sucesso

| Situação | Mensagem |
|---|---|
| Produto adicionado | "Produto adicionado ao carrinho." |
| Quantidade acima do estoque | "Quantidade indisponível. Máximo: N." |
| Produto esgotado | "Este produto está esgotado." |
| Carrinho vazio | "Seu carrinho está vazio." |
| Conta criada | "Conta criada com sucesso! Boas compras." |
| E-mail já cadastrado | "Este e-mail já está cadastrado. Deseja entrar?" |
| Senha fraca | "A senha deve ter pelo menos 8 caracteres, com letras e números." |
| Senhas diferentes | "As senhas não coincidem." |
| Login inválido | "E-mail ou senha inválidos." |
| Saída | "Você saiu da sua conta." |
| Endereço ausente na entrega | "Informe o endereço de entrega." |
| Endereço muito curto | "O endereço deve ter pelo menos 10 caracteres." |
| Estoque insuficiente ao confirmar | "Alguns itens não têm estoque suficiente: {itens}. Ajuste seu carrinho." |
| Pedido criado | "Pedido nº {n} recebido!" |
| Status alterado (admin) | "Status do pedido atualizado para {status}." |
| Mudança de status inválida | "Não é possível mudar o pedido para este status." |
| Excluir produto já vendido | "Este produto já foi vendido; desative-o em vez de excluir." |
| Produto/categoria salvos (admin) | "Produto salvo." / "Categoria salva." |
| Ativar/desativar (admin) | "Produto ativado." / "Produto desativado." (idem para categoria) |
| Produto excluído (admin) | "Produto excluído." |
| Categoria repetida (admin) | "Já existe uma categoria com este nome." |
| Preço inválido (admin) | "Informe um preço entre R$ 0,01 e R$ 9.999,99." |
| Estoque inválido (admin) | "Informe um estoque entre 0 e 9999." |
| Página inexistente (404) | "Página não encontrada." |
| Acesso negado (403) | "Acesso negado. Esta área é restrita." |
| Erro interno (500) | "Algo deu errado. Tente novamente em instantes." |
| Sessão expirada | "Sua sessão expirou. Recarregue a página e tente novamente." |

Estados sem dados: vitrine sem produtos ("Ainda não há doces disponíveis"), carrinho vazio, "Você ainda não fez pedidos" e "Nenhum pedido encontrado" (administração).
