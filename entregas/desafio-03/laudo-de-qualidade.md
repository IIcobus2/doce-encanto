# Laudo de Qualidade — Doce Encanto

> Laudo preliminar com resultados da verificação técnica e de cinco sessões simuladas por agentes de IA. A validação com colegas ou profissionais solicitada pela disciplina está pendente.

## 1. Identificação

| Campo | Valor |
|---|---|
| Versão avaliada (commit) | `636e314` (branch `main`, publicada em 07/12/2026) |
| Endereço da aplicação | https://doce-encanto-swart-phi.vercel.app |
| Data da avaliação técnica e das sessões simuladas | 07/12/2026 |

## 2. Resumo dos testes

| Item | Resultado |
|---|---|
| Testes automatizados (aprovados / total) | 180 / 180, com 97% de cobertura do código (07/12/2026; também executados no GitHub Actions) |
| Teste de sistema na aplicação hospedada (CT26) | Aprovado: sem rolagem horizontal em 360 px e 1366 px ([evidências](../desafio-02/evidencias/)) |
| Sessões simuladas | 5 perfis, com testes direcionados, inspeção e verificação no navegador |
| Avaliações de colegas ou profissionais | Pendentes |

## 3. Erros encontrados e correções

### 3.1. Encontrados na verificação (revisão do código e testes, antes das avaliações)

| Nº | Erro encontrado | Origem | Gravidade | Correção realizada | Evidência | Situação |
|---|---|---|---|---|---|---|
| 1 | Se um produto fosse excluído enquanto o cliente estava na tela de finalização, o pedido era confirmado só com o restante do carrinho, sem avisar o cliente | Revisão de código | Alta | A finalização recusa o pedido e avisa o cliente quando algum produto exibido deixou de existir | Teste `test_produto_excluido_durante_a_finalizacao`: falha sem a correção e passa com ela; commit `886b459` | Corrigido |
| 2 | Ao editar um produto, o administrador podia gravar um estoque antigo por cima de uma venda feita enquanto o formulário estava aberto | Revisão de código | Média | A gravação é recusada com a mensagem "O estoque deste produto mudou enquanto o formulário estava aberto" | Teste `test_edicao_com_estoque_desatualizado`; commit `886b459` | Corrigido |
| 3 | No cancelamento de um pedido, o estoque devolvido podia ser cortado no limite de 9999 unidades sem aviso | Revisão de código | Baixa | O cancelamento devolve todo o estoque ou é recusado com mensagem | Teste `test_cancelamento_que_ultrapassaria_o_estoque_maximo`; commit `886b459` | Corrigido |
| 4 | O ponto de entrada da hospedagem dependia de variável de ambiente para usar a configuração de produção | Revisão de código | Média | `main.py` sempre usa a configuração de produção; conexão com o banco sem pool local (adequado à função da Vercel) | Teste `test_configuracao_de_producao`; commit `886b459` | Corrigido |

### 3.2. Observações das sessões simuladas

| Perfil | Resultado observado | Sugestão registrada |
|---|---|---|
| Comprador no celular | 11 testes da vitrine passaram. Filtro por categoria e selo de esgotado aparecem nas capturas em 360 px. | Preservar a categoria ao voltar do detalhe à vitrine. |
| Cliente de primeira compra | 90 testes selecionados passaram. O carrinho foi preservado na autenticação e a entrega com Pix simulado totalizou R$ 17,00 no cenário registrado. | Explicar em “Meus pedidos” como atualizar o status exibido. |
| Operador de estoque | 54 testes selecionados passaram, incluindo permissões e fluxo de status. O painel oferece exclusão até em itens vendidos, cuja exclusão o servidor recusa. | Dar destaque a “Desativar” para itens com vendas. |
| Comprador por teclado | 3 testes de senha passaram. No navegador local, o resumo recebeu foco e seu primeiro link levou ao e-mail. | Direcionar os links de erro dos grupos do checkout à primeira opção acionável. |
| Cliente atento à privacidade | 13 testes selecionados passaram. O pagamento simulado é informado e o histórico fica restrito à conta autenticada. | Pedir dados fictícios diretamente acima dos campos do cadastro. |

As seleções dos perfis têm casos em comum. O total da suíte é 180 testes.

## 4. Situação das melhorias

Os quatro ajustes da seção 3.1 antecedem a simulação. Os quatro testes de regressão passaram na reexecução de 07/12/2026. As cinco sugestões da seção 3.2 estão registradas para avaliação.

## 5. Pendências (não corrigidas) e justificativa

| Erro/sugestão | Justificativa |
|---|---|
| Não há limite de tentativas de login | Fora do escopo básico da disciplina; registrado em "Limitações conhecidas" no README |
| Duas confirmações do mesmo pedido enviadas exatamente ao mesmo tempo podem gerar dois pedidos | Caso raro: o botão é desabilitado após o primeiro clique e recarregar a página não reenvia o pedido; registrado no README |

## 6. Conclusão

A suíte completa aprovou os 180 testes e atingiu 97% de cobertura do código Python medido. A demonstração local verificou a compra e a atualização do status. A rodada simulada registrou oportunidades de melhoria na navegação, nas instruções e na operação do catálogo. O parecer final depende das cinco avaliações de colegas ou profissionais.

Evidências: [capturas da aplicação hospedada](../desafio-02/evidencias/), [cinco fichas simuladas](avaliacoes-simuladas.pdf) e [vídeo local sem narração, 4 min 21 s](video-testes-e-correcoes.mp4).
