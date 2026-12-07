# Diagrama de Estados — Ciclo de Vida do Pedido (RN010)

Formaliza as transições permitidas do status do pedido. É implementado em `Pedido.pode_transicionar_para()` e reforçado no banco por `ck_pedido_status` e `ck_pedido_status_modalidade`.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> RECEBIDO : Cliente confirma o pedido (UC07)

    RECEBIDO --> EM_PREPARO : Admin inicia o preparo
    RECEBIDO --> CANCELADO : Cliente (RN011) ou admin cancela

    EM_PREPARO --> SAIU_PARA_ENTREGA : [modalidade = ENTREGA] admin despacha
    EM_PREPARO --> PRONTO_PARA_RETIRADA : [modalidade = RETIRADA] admin conclui
    EM_PREPARO --> CANCELADO : Somente admin cancela

    SAIU_PARA_ENTREGA --> ENTREGUE : Admin confirma a entrega
    PRONTO_PARA_RETIRADA --> ENTREGUE : Admin confirma a retirada

    ENTREGUE --> [*]
    CANCELADO --> [*]

    note right of CANCELADO
        Efeitos: estoque devolvido (RN009);
        pagamento APROVADO vira ESTORNADO
        e PENDENTE vira CANCELADO (RN012)
    end note
    note right of ENTREGUE
        Efeito: pagamento NA_ENTREGA
        PENDENTE vira APROVADO (RN012)
    end note
```

## Tabela de transições

| Status atual | Próximos status permitidos | Quem pode | Condição |
|---|---|---|---|
| — | `RECEBIDO` | Sistema (na finalização) | Pedido válido (UC07) |
| `RECEBIDO` | `EM_PREPARO` | Administrador | — |
| `RECEBIDO` | `CANCELADO` | Cliente (dono) ou administrador | — |
| `EM_PREPARO` | `SAIU_PARA_ENTREGA` | Administrador | Modalidade `ENTREGA` |
| `EM_PREPARO` | `PRONTO_PARA_RETIRADA` | Administrador | Modalidade `RETIRADA` |
| `EM_PREPARO` | `CANCELADO` | Administrador | — |
| `SAIU_PARA_ENTREGA` | `ENTREGUE` | Administrador | — |
| `PRONTO_PARA_RETIRADA` | `ENTREGUE` | Administrador | — |
| `ENTREGUE`, `CANCELADO` | *(nenhum — estados finais)* | — | — |

Toda transição gera um registro em `historico_status_pedido` (RN020).

## Rótulos exibidos ao usuário

| Valor | Rótulo | Cor do selo (ver [09-ux-ui](../../docs/09-ux-ui.md) §4) |
|---|---|---|
| `RECEBIDO` | Recebido | Informativo (azul) |
| `EM_PREPARO` | Em preparo | Atenção (âmbar) |
| `SAIU_PARA_ENTREGA` | Saiu para entrega | Atenção (âmbar) |
| `PRONTO_PARA_RETIRADA` | Pronto para retirada | Atenção (âmbar) |
| `ENTREGUE` | Entregue | Sucesso (verde) |
| `CANCELADO` | Cancelado | Neutro (cinza) |
