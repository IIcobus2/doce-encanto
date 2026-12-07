# ADR-005 — Carrinho mantido na sessão, não no banco

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
O visitante deve poder montar o carrinho sem cadastro (RN006), e o carrinho é volátil.

## Decisão
O carrinho fica na **sessão assinada do Flask** (cookie), com uma lista enxuta de itens `{produto_id, quantidade, preco_exibido}`. O preço e o estoque **nunca** são confiados ao cookie: são revalidados no servidor ao exibir o carrinho e ao finalizar o pedido (RN009). Após o login, a sessão é regenerada e o carrinho é preservado.

## Alternativas consideradas
- **Tabela `carrinho` no banco:** permitiria carrinho entre dispositivos, mas exigiria tratar visitantes anônimos e limpar carrinhos abandonados; complexidade desnecessária.

## Consequências
- (+) Sem tabelas extras; funciona para visitantes.
- (−) O carrinho não acompanha o usuário em outro dispositivo e há limite de tamanho do cookie (cerca de 4 KB), suficiente para o volume esperado. Se necessário, limitar a 30 itens distintos.
