# ADR-004 — Pagamento simulado, sem gateway real

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
O cenário do PIT I cita "pagamento". Integrar um gateway real exigiria conta comercial, possíveis custos, tratamento de dados financeiros (PCI DSS e LGPD) e um ambiente de homologação. Também há a restrição de não usar serviços pagos sem autorização.

## Decisão
Implementar um **simulador de pagamento** (`SimuladorPagamento`) atrás da interface `ProvedorPagamento` (padrão *Strategy*). As formas são Pix simulado, cartão simulado e pagamento na entrega/retirada. **Nenhum dado de cartão ou conta é solicitado ou armazenado.** A interface exibe claramente o aviso "Pagamento simulado — ambiente acadêmico" (RN012).

## Consequências
- (+) Fluxo de compra completo, demonstrável e sem custos ou riscos.
- (+) O ponto de extensão permite trocar por um gateway real no futuro sem alterar os controllers.
- (−) Não demonstra integração com terceiros, o que é aceitável e declarado no escopo.
