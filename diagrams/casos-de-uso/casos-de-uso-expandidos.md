# Casos de Uso — Diagrama Geral e Casos Expandidos

- **Diagrama:** [`casos-de-uso.puml`](casos-de-uso.puml) (fonte PlantUML), com a imagem [`casos-de-uso.svg`](casos-de-uso.svg) gerada a partir dele.
- **Formato:** o mesmo do exemplo do material do PIT I (nome, identificador, descrição, pré-condições, pós-condições, curso básico e cursos alternativos).
- **Telas:** os códigos `TLxx` (cliente), `TAxx` (administração) e `TExx` (erros) estão definidos em [docs/09-ux-ui.md](../../docs/09-ux-ui.md) §6.

![Diagrama de casos de uso](casos-de-uso.svg)

## 1. Resumo dos casos de uso

| UC | Nome | Ator(es) | Relações | RF | HU |
|---|---|---|---|---|---|
| UC01 | Consultar vitrine (filtrar/buscar) | Visitante (Cliente por herança) | — | RF001, RF002, RF003 | HU01, HU02, HU03 |
| UC02 | Visualizar detalhes do produto | Visitante | «extend» UC01 | RF004 | HU04 |
| UC03 | Gerenciar carrinho | Visitante | — | RF008 | HU08, HU09 |
| UC04 | Cadastrar conta | Visitante | — | RF005 | HU05 |
| UC05 | Autenticar-se (entrar/sair) | Cliente, Administrador | — | RF006, RF007, RF020 | HU06, HU07, HU21 |
| UC06 | Gerenciar endereços | Cliente | — | RF009 | HU10 |
| UC07 | Finalizar pedido | Cliente | «include» UC08 | RF010 | HU11 |
| UC08 | Realizar pagamento simulado | Cliente | incluído por UC07 | RF011 | HU12 |
| UC09 | Acompanhar pedidos | Cliente | — | RF012 | HU13 |
| UC10 | Cancelar pedido | Cliente | «extend» UC09 | RF013 | HU14 |
| UC11 | Editar perfil | Cliente | — | RF019 | HU15 |
| UC12 | Manter categorias | Administrador | — | RF014 | HU16 |
| UC13 | Manter produtos | Administrador | — | RF015 | HU17 |
| UC14 | Gerenciar pedidos | Administrador | — | RF016 | HU18 |
| UC15 | Atualizar status do pedido | Administrador | «extend» UC14 | RF017 | HU19 |
| UC16 | Visualizar painel do dia | Administrador | — | RF018 | HU20 |

---

## 2. Casos de uso expandidos

### UC03 — Gerenciar carrinho

- **Identificador:** UC03
- **Descrição:** o visitante adiciona produtos ao carrinho, altera quantidades e remove itens.
- **Atores:** Visitante (e Cliente, por herança).
- **Pré-condições:** existe ao menos um produto disponível (RN001).
- **Pós-condições:** o carrinho da sessão reflete os itens e as quantidades escolhidos.

**Curso básico de ação**

1. O caso de uso começa quando o visitante, na TL01 – Vitrine ou na TL02 – Detalhe do produto, escolhe uma quantidade e aciona "Adicionar ao carrinho".
2. O sistema verifica a disponibilidade do produto (RN001) e o limite de quantidade (RN002). *<Curso alternativo A>*
3. O sistema adiciona o item ao carrinho (ou soma a quantidade, se o item já existir), atualiza o contador e exibe "Produto adicionado ao carrinho".
4. O visitante acessa a TL03 – Carrinho.
5. O sistema exibe os itens com preço atual, subtotal por item, subtotal geral e quanto falta para o pedido mínimo (RN003).
6. O visitante altera a quantidade de um item. *<Curso alternativo B>* *<Curso alternativo C>*
7. O sistema recalcula os subtotais (RN008).
8. O caso de uso termina quando o visitante sai do carrinho ou aciona "Finalizar pedido" (UC07).

**Curso alternativo A — produto indisponível ou quantidade acima do limite**
- A2. O sistema não altera o carrinho e exibe "Quantidade indisponível. Máximo: N" ou "Produto esgotado".
- A3. O caso de uso retorna ao passo 1.

**Curso alternativo B — remover item**
- B6. O visitante aciona "Remover" em um item.
- B7. O sistema remove o item e oferece "Desfazer". Se o visitante desfizer, o item volta com a quantidade anterior.
- B8. Se o carrinho ficar vazio, o sistema exibe o estado vazio ("Seu carrinho está vazio" + "Ver doces").

**Curso alternativo C — preço ou estoque mudou desde a inclusão**
- C5. Ao exibir o carrinho, o sistema detecta um preço diferente ou um estoque menor que a quantidade escolhida.
- C6. O sistema atualiza o preço, ajusta a quantidade ao estoque (ou marca o item como esgotado) e exibe um aviso.

---

### UC04 — Cadastrar conta

- **Identificador:** UC04
- **Descrição:** o visitante cria uma conta de cliente.
- **Atores:** Visitante.
- **Pré-condições:** o visitante não está autenticado.
- **Pós-condições:** a conta foi criada com perfil `CLIENTE` (RN018), a senha foi armazenada como hash (RNF004) e o usuário está autenticado.

**Curso básico de ação**

1. O caso de uso começa quando o visitante aciona "Criar conta".
2. O sistema exibe a TL05 – Cadastro com nome, e-mail, telefone (opcional), senha, confirmação de senha, o aviso de privacidade e o campo de ciência.
3. O visitante preenche os dados, confirma a ciência e envia.
4. O sistema normaliza o e-mail (RN013) e valida formato, unicidade e política de senha (RN014). *<Curso alternativo A>* *<Curso alternativo B>*
5. O sistema cria a conta com perfil `CLIENTE`, inicia a sessão e exibe "Conta criada com sucesso!".
6. O caso de uso termina com o redirecionamento para a página de origem (por exemplo, a finalização do pedido) ou para a vitrine.

**Curso alternativo A — e-mail já cadastrado**
- A4. O sistema reexibe o formulário com "Este e-mail já está cadastrado" e um link "Entrar".

**Curso alternativo B — dados inválidos**
- B4. O sistema reexibe o formulário com as mensagens junto a cada campo inválido, mantendo os valores digitados (exceto as senhas) e movendo o foco para o resumo de erros.

---

### UC05 — Autenticar-se (entrar/sair)

- **Identificador:** UC05
- **Descrição:** o usuário entra com e-mail e senha ou encerra a sessão.
- **Atores:** Cliente, Administrador.
- **Pré-condições:** a conta existe e está ativa.
- **Pós-condições:** sessão iniciada (com identificador regenerado) ou encerrada.

**Curso básico de ação (entrar)**

1. O caso de uso começa quando o usuário acessa a TL04 – Login, por iniciativa própria ou porque foi redirecionado de uma página protegida (RN006).
2. O usuário informa e-mail e senha.
3. O sistema localiza a conta pelo e-mail normalizado e verifica o hash da senha e a situação da conta (RN021). *<Curso alternativo A>*
4. O sistema inicia a sessão.
5. O sistema redireciona: perfil `ADMIN` → TA01 – Painel; perfil `CLIENTE` → página de origem (`next`, validada como caminho interno) ou TL01. O carrinho da sessão é preservado (RN006).
6. O caso de uso termina.

**Curso alternativo A — credenciais inválidas ou conta inativa**
- A3. O sistema exibe "E-mail ou senha inválidos", sem indicar o campo incorreto, e mantém o e-mail preenchido.

**Curso alternativo B — sair**
- B1. O usuário autenticado aciona "Sair".
- B2. O sistema encerra a sessão e redireciona à TL01 com "Você saiu da sua conta".

---

### UC07 — Finalizar pedido *(inclui UC08)*

- **Identificador:** UC07
- **Descrição:** o cliente transforma o carrinho em pedido, escolhendo modalidade, endereço e forma de pagamento.
- **Atores:** Cliente.
- **Pré-condições:** carrinho não vazio, com subtotal ≥ R$ 20,00 (RN003). O cliente deve estar autenticado (RN006); se não estiver, aplica-se o *Curso alternativo Alfa*.
- **Pós-condições:** em uma única transação (RNF012), o pedido foi criado com status `RECEBIDO`, os itens com preço congelado (RN007), o estoque foi baixado (RN009), o pagamento foi registrado (UC08) e o histórico inicial foi gravado (RN020). O carrinho foi esvaziado.

**Curso básico de ação**

1. O caso de uso começa quando o cliente aciona "Finalizar pedido" na TL03 – Carrinho. *<Curso alternativo Alfa>*
2. O sistema exibe a TL06 – Finalização com o resumo dos itens, a escolha da modalidade (Entrega/Retirada), a lista de endereços ativos do cliente, as formas de pagamento simuladas e o campo de observação.
3. O cliente escolhe "Entrega" e seleciona um endereço. *<Curso alternativo Beta: retirada>* *<Curso alternativo Gama: sem endereço>*
4. O sistema calcula e exibe subtotal, taxa de entrega (RN004) e total (RN008).
5. O cliente escolhe a forma de pagamento e aciona "Confirmar pedido".
6. O sistema valida o endereço: ele deve pertencer ao cliente (RN015/RN017) e estar na área de entrega (RN005). *<Curso alternativo Delta>*
7. O sistema inicia uma transação e bloqueia, para atualização, os registros dos produtos do carrinho.
8. O sistema revalida disponibilidade, preço e estoque de cada item (RN001, RN002, RN009) e o pedido mínimo (RN003). *<Curso alternativo Épsilon>* *<Curso alternativo Zeta>*
9. O sistema cria o pedido, os itens com o preço atual e baixa o estoque.
10. O sistema executa UC08 – Realizar pagamento simulado.
11. O sistema registra o histórico (`NULL → RECEBIDO`) e confirma a transação.
12. O sistema esvazia o carrinho e exibe a TL07 – Confirmação com o número do pedido, o resumo, a situação do pagamento e o link "Acompanhar pedido".
13. O caso de uso termina.

**Curso alternativo Alfa — cliente não autenticado**
- Alfa1. O sistema redireciona à TL04 – Login, preservando o carrinho e o destino.
- Alfa2. O cliente entra ou se cadastra (UC05/UC04) e retorna ao passo 2.

**Curso alternativo Beta — retirada na loja**
- Beta3. O cliente escolhe "Retirada".
- Beta4. O sistema oculta a seleção de endereço, exibe o endereço da loja e define taxa R$ 0,00. O caso segue no passo 5, e o passo 6 é ignorado.

**Curso alternativo Gama — cliente sem endereço cadastrado**
- Gama3. O sistema exibe "Cadastre um endereço para entrega" e um formulário rápido (UC06), ou a opção de retirada.
- Gama4. Após o cadastro, o caso retorna ao passo 3.

**Curso alternativo Delta — endereço fora da área de entrega**
- Delta6. O sistema exibe "No momento entregamos apenas em {cidade}/{UF}. Escolha retirada ou outro endereço." e retorna ao passo 3.

**Curso alternativo Épsilon — estoque insuficiente ou produto indisponível**
- Épsilon8. O sistema desfaz a transação (*rollback*), sem gravar nada.
- Épsilon9. O sistema atualiza o carrinho (ajusta ou remove os itens afetados), informa quais itens mudaram e retorna à TL03 – Carrinho.

**Curso alternativo Zeta — preço alterado após a revisão**
- Zeta8. O sistema detecta um preço diferente do exibido na revisão, desfaz a transação, atualiza o carrinho, exibe "O preço de {produto} foi atualizado. Revise o total antes de confirmar." e retorna ao passo 2.

---

### UC08 — Realizar pagamento simulado *(incluído por UC07)*

- **Identificador:** UC08
- **Descrição:** registra o pagamento do pedido sem transação financeira real.
- **Atores:** Cliente (indiretamente, pela escolha feita no UC07).
- **Pré-condições:** pedido criado dentro da transação do UC07.
- **Pós-condições:** existe exatamente um pagamento para o pedido (RN012).

**Curso básico de ação**

1. O caso de uso começa quando o UC07 solicita o registro do pagamento com a forma escolhida.
2. Para `PIX_SIMULADO` ou `CARTAO_SIMULADO`, o simulador gera um código de transação fictício (UUID) e registra o pagamento como `APROVADO`. *<Curso alternativo A>*
3. O caso de uso termina e devolve o controle ao UC07.

**Curso alternativo A — pagar na entrega/retirada**
- A2. O sistema registra o pagamento `NA_ENTREGA` como `PENDENTE`, sem código de transação. Ele passa a `APROVADO` quando o pedido fica `ENTREGUE` (UC15).

---

### UC09 — Acompanhar pedidos

- **Identificador:** UC09
- **Descrição:** o cliente consulta os próprios pedidos e o histórico de status.
- **Atores:** Cliente.
- **Pré-condições:** cliente autenticado.
- **Pós-condições:** nenhuma alteração de dados.

**Curso básico de ação**

1. O caso de uso começa quando o cliente acessa a TL08 – Meus pedidos.
2. O sistema lista **somente** os pedidos do cliente (RN017), do mais recente para o mais antigo, com número, data, total e status. *<Curso alternativo A: nenhum pedido>*
3. O cliente seleciona um pedido.
4. O sistema exibe a TL09 – Detalhe do pedido: itens, valores, modalidade, endereço, pagamento e a linha do tempo de status (RN020). *<Curso alternativo B>*
5. O caso de uso termina.

**Curso alternativo A — nenhum pedido**
- A2. O sistema exibe "Você ainda não fez pedidos" e o botão "Ver doces".

**Curso alternativo B — pedido de outro cliente ou inexistente**
- B4. O sistema exibe a TE01 – Página não encontrada (404).

---

### UC10 — Cancelar pedido *(estende UC09)*

- **Identificador:** UC10
- **Ponto de extensão:** passo 4 do UC09, quando o pedido está com status `RECEBIDO`.
- **Atores:** Cliente.
- **Pré-condições:** o pedido pertence ao cliente e está `RECEBIDO` (RN011).
- **Pós-condições:** pedido `CANCELADO`, estoque devolvido (RN009), pagamento `ESTORNADO` ou `CANCELADO` (RN012) e histórico registrado (RN020), tudo na mesma transação.

**Curso básico de ação**

1. O caso de uso começa quando o cliente aciona "Cancelar pedido" na TL09.
2. O sistema pede confirmação ("Deseja cancelar o pedido nº X? Esta ação não pode ser desfeita.").
3. O cliente confirma. *<Curso alternativo A: desiste>*
4. O sistema verifica novamente o status atual. *<Curso alternativo B>*
5. O sistema cancela o pedido, devolve o estoque, atualiza o pagamento e registra o histórico.
6. O sistema reexibe a TL09 com "Pedido cancelado".

**Curso alternativo A** — A3. O cliente desiste; nada é alterado.

**Curso alternativo B — status mudou (a loja iniciou o preparo)**
- B4. O sistema exibe "Este pedido não pode mais ser cancelado" e mantém o pedido inalterado.

---

### UC13 — Manter produtos

- **Identificador:** UC13
- **Descrição:** a administradora cadastra, edita, ativa/desativa e exclui produtos.
- **Atores:** Administrador.
- **Pré-condições:** usuário autenticado com perfil `ADMIN` (RF020) e ao menos uma categoria cadastrada.
- **Pós-condições:** catálogo atualizado; pedidos existentes não são afetados (RN007).

**Curso básico de ação (cadastrar)**

1. O caso de uso começa quando a administradora aciona "Novo produto" na TA02 – Produtos.
2. O sistema exibe a TA03 – Formulário de produto (categoria, nome, descrição, preço, estoque, URL da imagem e ativo).
3. A administradora preenche e salva.
4. O sistema valida os dados (RN019). *<Curso alternativo A>*
5. O sistema grava o produto e retorna à TA02 com "Produto salvo".
6. O caso de uso termina.

**Curso alternativo A — dados inválidos** — A4. O sistema reexibe o formulário com as mensagens junto aos campos.

**Curso alternativo B — editar** — B1. A administradora escolhe "Editar" em um produto; o fluxo segue como no básico, com os dados preenchidos.

**Curso alternativo C — ativar/desativar** — C1. A administradora alterna a situação; o produto passa a ser exibido ou ocultado na vitrine (RN001).

**Curso alternativo D — excluir**
- D1. A administradora aciona "Excluir" e confirma.
- D2. Se o produto já foi vendido, o sistema recusa com "Produto já vendido; desative-o em vez de excluir" (RN016). Caso contrário, exclui o produto.

---

### UC15 — Atualizar status do pedido *(estende UC14)*

- **Identificador:** UC15
- **Ponto de extensão:** TA06 – Detalhe do pedido (administração), quando o pedido não está em status final.
- **Atores:** Administrador.
- **Pré-condições:** perfil `ADMIN`; pedido em status não final.
- **Pós-condições:** status alterado conforme RN010, histórico registrado (RN020) e efeitos colaterais aplicados (estoque e pagamento), na mesma transação.

**Curso básico de ação**

1. O caso de uso começa quando a administradora abre um pedido na TA06.
2. O sistema exibe **apenas** as ações permitidas para o status e a modalidade atuais (RN010). Por exemplo, para `EM_PREPARO` de entrega: "Saiu para entrega" e "Cancelar".
3. A administradora escolhe a ação.
4. O sistema valida a transição no servidor. *<Curso alternativo A>*
5. O sistema atualiza o status e registra o histórico com a administradora como responsável. *<Curso alternativo B>* *<Curso alternativo C>*
6. O sistema reexibe a TA06 com "Status atualizado para {rótulo}".

**Curso alternativo A — transição inválida** (requisição forjada ou concorrência)
- A4. O sistema recusa com "Transição de status inválida" e não altera nada.

**Curso alternativo B — pedido ENTREGUE com pagamento na entrega**
- B5. O sistema também muda o pagamento `PENDENTE` → `APROVADO` (RN012).

**Curso alternativo C — cancelamento pela loja**
- C5. O sistema pede confirmação, devolve o estoque (RN009) e estorna ou cancela o pagamento (RN012).

---

## 3. Casos de uso de cadastro simples (resumo)

| UC | Fluxo principal | Alternativos relevantes |
|---|---|---|
| UC01 | Exibir produtos disponíveis paginados → aplicar filtro de categoria ou termo de busca → reexibir. | Nenhum resultado → estado vazio com "limpar busca". |
| UC02 | Selecionar produto → exibir detalhes e seletor de quantidade. | Produto inexistente ou inativo → 404. Esgotado → botão desabilitado. |
| UC06 | Listar endereços ativos → cadastrar (validar CEP, UF e campos obrigatórios) → remover (exclusão lógica, com confirmação). | Endereço de outro cliente → 404. |
| UC11 | Editar nome e telefone → salvar; trocar senha exigindo a senha atual. | Senha atual incorreta → mensagem e nenhuma alteração. |
| UC12 | Listar → criar/editar (nome único) → ativar/desativar → excluir somente sem produtos. | Nome duplicado; categoria com produtos (RN016). |
| UC14 | Listar pedidos com filtros de status e data → abrir detalhe (TA06). | Nenhum pedido no filtro → estado vazio. |
| UC16 | Exibir contagem por status e total dos pedidos não cancelados do dia (fuso de São Paulo). | Sem pedidos → zeros e mensagem. |
