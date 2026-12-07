# SD02 — Diagrama de Sequência: Atualizar Status do Pedido (UC15)

Rastreabilidade: RF017; RN009, RN010, RN012, RN020; HU19.

```mermaid
sequenceDiagram
    autonumber
    actor A as Administradora
    participant N as Navegador (View)
    participant AC as AdminController
    participant PS as PedidoService
    participant P as Pedido (entidade)
    participant DB as PostgreSQL

    A->>N: Aciona ação (ex.: "Saiu para entrega") na TA06
    N->>AC: POST /admin/pedidos/{id}/status (novo_status, token CSRF)
    AC->>AC: @login_required + @admin_obrigatorio (RF020)
    alt usuário não é ADMIN
        AC-->>N: 403 + TE02 "Acesso negado"
    else administrador
        AC->>PS: alterar_status(id, novo_status, responsavel)
        PS->>DB: BEGIN
        PS->>DB: SELECT pedido WHERE id = ? FOR UPDATE
        DB-->>PS: pedido (status atual, modalidade)
        PS->>P: pode_transicionar_para(novo_status)
        alt transição inválida (RN010)
            P-->>PS: false
            PS->>DB: ROLLBACK
            PS-->>AC: TransicaoInvalidaError
            AC-->>N: 303 → TA06 + "Transição de status inválida"
        else transição válida
            P-->>PS: true
            PS->>DB: UPDATE pedido SET status = novo_status
            alt novo_status = CANCELADO
                PS->>DB: UPDATE produto SET estoque = estoque + qtd (RN009)
                PS->>DB: UPDATE pagamento → ESTORNADO ou CANCELADO (RN012)
            else novo_status = ENTREGUE e forma = NA_ENTREGA
                PS->>DB: UPDATE pagamento SET status = APROVADO (RN012)
            end
            PS->>DB: INSERT historico_status_pedido (anterior → novo, responsável) (RN020)
            PS->>DB: COMMIT
            PS-->>AC: pedido atualizado
            AC-->>N: 303 → TA06 + "Status atualizado para Saiu para entrega"
        end
    end
```
