# SD01 — Diagrama de Sequência: Finalizar Pedido (UC07 + UC08)

Cenário principal e alternativos (fragmentos `alt`) da finalização. Rastreabilidade: RF010, RF011; RN003–RN009, RN012, RN015, RN020; HU11, HU12.

```mermaid
sequenceDiagram
    autonumber
    actor C as Cliente
    participant N as Navegador (View)
    participant PC as PedidoController
    participant F as FinalizacaoForm
    participant PS as PedidoService
    participant PP as SimuladorPagamento
    participant DB as PostgreSQL

    C->>N: Aciona "Confirmar pedido" (TL06)
    N->>PC: POST /pedidos/confirmar (modalidade, endereco_id, forma, obs, token CSRF)
    PC->>PC: Verifica autenticação (RN006) e token CSRF
    PC->>F: validate()
    alt dados de formulário inválidos
        F-->>PC: erros por campo
        PC-->>N: 422 + TL06 com mensagens
    else formulário válido
        PC->>PS: finalizar(usuario, carrinho, modalidade, endereco_id, forma, obs)
        PS->>PS: Valida pedido mínimo (RN003)
        opt modalidade = ENTREGA
            PS->>DB: SELECT endereco WHERE id = ? AND usuario_id = ? AND ativo
            DB-->>PS: endereço
            PS->>PS: Valida área de entrega (RN005)
        end
        PS->>DB: BEGIN
        PS->>DB: SELECT produto WHERE id IN (...) FOR UPDATE
        DB-->>PS: produtos (preço e estoque atuais)
        PS->>PS: Revalida disponibilidade, estoque e preço (RN001, RN002, RN009)
        alt estoque insuficiente, produto indisponível ou preço alterado
            PS->>DB: ROLLBACK
            PS-->>PC: EstoqueInsuficienteError / PrecoAlteradoError
            PC-->>N: 303 → /carrinho + mensagem com os itens afetados
        else tudo válido
            PS->>DB: INSERT pedido (status RECEBIDO, taxa vigente) (RN004)
            PS->>DB: INSERT item_pedido (preço congelado) (RN007)
            PS->>DB: UPDATE produto SET estoque = estoque - qtd (RN009)
            PS->>PP: registrar(pedido, forma)
            alt forma = PIX_SIMULADO ou CARTAO_SIMULADO
                PP->>DB: INSERT pagamento (APROVADO, codigo_transacao UUID)
            else forma = NA_ENTREGA
                PP->>DB: INSERT pagamento (PENDENTE)
            end
            PS->>DB: INSERT historico_status_pedido (NULL → RECEBIDO) (RN020)
            PS->>DB: COMMIT
            PS-->>PC: pedido
            PC->>PC: Esvazia carrinho da sessão
            PC-->>N: 303 → /pedidos/{id}/confirmacao
            N->>PC: GET /pedidos/{id}/confirmacao
            PC-->>N: 200 + TL07 (número, resumo, pagamento)
        end
    end
    N-->>C: Exibe resultado
```

**Observações:**

- Toda a escrita ocorre entre `BEGIN` e `COMMIT` (RNF012). Qualquer exceção provoca `ROLLBACK`.
- `FOR UPDATE` bloqueia as linhas dos produtos, o que evita que dois clientes comprem a última unidade ao mesmo tempo (HU11 CA#5).
- O uso de *Post/Redirect/Get* (303) evita a criação de pedido duplicado ao recarregar a página.
- Erros de endereço (inexistente, de outro cliente ou fora da área) levantam `ForaDaAreaEntregaError` ou `RecursoNaoEncontrado` **antes** do `BEGIN`, e o controller reexibe a TL06 com a mensagem.
