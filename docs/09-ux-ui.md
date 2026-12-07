# 09 — Interface e Experiência do Usuário (IHC, UX e UI)

Nesta etapa, os protótipos são **documentais**: wireframes em texto (versionáveis), mapas e especificações. O protótipo navegável em HTML estático é opcional e está descrito em [prototypes/README.md](../prototypes/README.md).

## 1. Princípios de IHC aplicados

Os princípios abaixo são os do material teórico do PIT II, cada um com sua aplicação concreta.

| Princípio (material da disciplina) | Aplicação na Doce Encanto |
|---|---|
| **Clara** | Rótulos em linguagem simples ("Finalizar pedido", e não "Checkout"); preço e disponibilidade em destaque; cada tela com um único objetivo principal. |
| **Consistente** | Mesmo cabeçalho, rodapé, estilos de botão e posição das ações em todas as telas; botão primário sempre à direita (desktop) ou embaixo (celular); mesmos rótulos de status em todo o sistema. |
| **Simples** | Compra em até 5 telas (RNF001); revelação progressiva (o endereço só aparece se a modalidade for "Entrega"); sem campos desnecessários. |
| **Controlada pelo usuário** | Nada acontece sem ação explícita: não há redirecionamentos automáticos com tempo nem carrossel automático; o usuário escolhe a quantidade e confirma o pedido. |
| **Direta** | Causa e efeito visíveis: alterar a quantidade atualiza o subtotal na hora; o contador do carrinho muda ao adicionar. |
| **Empática e reversível** | "Desfazer" ao remover item do carrinho; confirmação antes de ações irreversíveis (cancelar pedido, excluir produto); formulários preservam os dados após erro. |
| **Dá resposta (feedback)** | Mensagens de sucesso e erro após cada ação; estados de carregamento em botões; linha do tempo do pedido. |
| **Esteticamente agradável** | Paleta inspirada em confeitaria (cacau, creme e morango), fotos grandes dos doces e espaço em branco generoso. |

Também foram consideradas as **10 heurísticas de Nielsen**: visibilidade do status, correspondência com o mundo real, controle e liberdade, consistência, prevenção de erros, reconhecimento em vez de memorização, flexibilidade, design minimalista, recuperação de erros e ajuda. Elas formam o roteiro da inspeção heurística no [plano de testes](10-plano-de-testes.md) §4.1.

## 2. Experiência do usuário (UX)

### 2.1. Jornada da persona Marina (cliente, celular)

| Etapa | Ação | Ponto de atenção | Solução de projeto |
|---|---|---|---|
| Descobrir | Abre o link recebido | Primeiro acesso lento (hospedagem gratuita) | Página leve; aviso aos avaliadores (RNF008) |
| Escolher | Filtra "Brigadeiros" e abre um produto | Saber se há estoque | Selo "Esgotado" e quantidade máxima visíveis |
| Montar | Adiciona 6 unidades | Confirmar que deu certo | Mensagem + contador no ícone do carrinho |
| Revisar | Abre o carrinho | Pedido mínimo | Barra "Faltam R$ X para o pedido mínimo" |
| Identificar-se | Cria conta | Formulário longo no celular | Apenas 5 campos; teclado adequado (`type=email`, `tel`) |
| Concluir | Escolhe entrega e Pix simulado | Insegurança com pagamento | Aviso claro "Pagamento simulado — nenhum dado bancário é solicitado" |
| Acompanhar | Consulta o status | Ansiedade sobre a entrega | Linha do tempo com data e hora de cada etapa |

### 2.2. Persona Seu Carlos (baixa familiaridade digital)

Fonte base de 16 px (ampliável até 200% sem quebrar o layout), alvos de toque de no mínimo 44 × 44 px, textos sem jargão e ícones sempre acompanhados de rótulo.

### 2.3. Persona Dona Lúcia (administradora)

Lista de pedidos ordenada como **fila de produção** (mais antigos primeiro), com filtros por status. Ações de status mostradas como botões grandes, somente os válidos (prevenção de erro, RN010).

## 3. Mapa conceitual

Exigido na revisão de IHC (SP1); representa os conceitos do domínio e suas relações.

```mermaid
flowchart TB
    LOJA((Doce Encanto)) -->|oferece| CAT[Categorias]
    CAT -->|agrupam| PROD[Produtos]
    PROD -->|têm| PRECO[Preço] & EST[Estoque] & FOTO[Foto]
    CLI[Cliente] -->|monta| CAR[Carrinho]
    CAR -->|contém| PROD
    CLI -->|cadastra| END[Endereços]
    CAR -->|vira| PED[Pedido]
    PED -->|tem| MOD{Modalidade}
    MOD -->|entrega| END
    MOD -->|retirada| LOJA
    PED -->|é pago por| PAG[Pagamento simulado]
    PED -->|evolui por| ST[Status]
    ADM[Administradora] -->|gerencia| PROD
    ADM -->|atualiza| ST
    CLI -->|acompanha| ST
```

## 4. Interface do usuário (UI) — identidade visual proposta

### 4.1. Paleta de cores (com contraste verificado)

Razões calculadas pela fórmula de luminância relativa do WCAG 2.1. O mínimo AA é **4,5:1** para texto normal e **3:1** para componentes de interface.

| Token | Cor | Uso | Contraste sobre branco / creme |
|---|---|---|---|
| `--cor-primaria` (cacau) | `#6B3E26` | Botões primários, cabeçalho, links | 8,97 / 8,52 |
| `--cor-primaria-escura` | `#4E2C1A` | *Hover* / pressionado | 12,36 / 11,74 |
| `--cor-destaque` (morango) | `#B0174F` | Preço, contador do carrinho, anel de foco | 6,81 / 6,47 |
| `--cor-fundo` (creme) | `#FFF8F1` | Fundo da página | — |
| `--cor-superficie` | `#FFFFFF` | Cartões e formulários | — |
| `--cor-texto` | `#2B1D16` | Texto principal | 16,28 / 15,46 |
| `--cor-texto-secundario` | `#6B5B53` | Descrições, legendas | 6,47 / 6,14 |
| `--cor-borda-campo` | `#8C7A6E` | Bordas de campos de formulário | 4,10 / 3,89 (≥ 3:1) |
| `--cor-borda-decorativa` | `#D9C7B8` | Divisórias de cartões (decorativo) | — |
| `--cor-sucesso` | `#23692A` | Mensagens e selo "Entregue" | 6,72 / 6,38 |
| `--cor-erro` | `#B3261E` | Mensagens de erro | 6,54 / 6,21 |
| `--cor-atencao` | `#8A5300` | Selos "Em preparo", "Saiu para entrega" | 6,33 / 6,01 |
| `--cor-info` | `#1F5FAD` | Selo "Recebido", avisos | 6,37 / 6,05 |
| `--cor-neutra` | `#5F5F5F` | Selo "Cancelado", "Esgotado" | 6,39 / 6,07 |

Texto branco sobre `--cor-primaria`: 8,97:1; sobre `--cor-destaque`: 6,81:1. Selos (texto sobre fundo claro): informativo 5,42; atenção 5,67; sucesso 5,86; neutro 5,45; erro 5,55. **A cor nunca é o único indicador**: os selos também têm texto e as mensagens têm ícone e texto.

### 4.2. Tipografia

- **Família:** pilha de fontes do sistema (`system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`). Não há download de fontes externas, o que favorece o desempenho e a privacidade.
- **Escala:** corpo 16 px (1 rem); pequeno 14 px; H3 20 px; H2 24 px; H1 28 px (celular) / 32 px (desktop). Altura de linha 1,5.
- **Hierarquia:** nome do produto em seminegrito; preço em negrito na cor de destaque.

### 4.3. Componentes e estilo

Bordas arredondadas (8 px) e sombras suaves nos cartões; ícones de linha com rótulo; botões em três níveis (primário preenchido, secundário com contorno, terciário como link). Fotos em proporção 1:1 com *placeholder* ilustrado quando não houver imagem ([ADR-007](decisoes-arquiteturais/ADR-007-imagens-de-produtos.md)).

**Marca (proposta):** logotipo tipográfico "Doce Encanto" em cacau, com um pequeno ícone de cupcake em linha, criado no próprio projeto, sem imagens de terceiros.

## 5. Mapa de navegação

```mermaid
flowchart LR
    subgraph Publico["Área pública"]
        TL01[TL01 Vitrine] --> TL02[TL02 Detalhe do produto]
        TL01 --> TL03[TL03 Carrinho]
        TL02 --> TL03
        TL04[TL04 Entrar] <--> TL05[TL05 Criar conta]
    end
    subgraph Cliente["Área do cliente (autenticado)"]
        TL06[TL06 Finalização] --> TL07[TL07 Confirmação]
        TL07 --> TL09[TL09 Detalhe do pedido]
        TL08[TL08 Meus pedidos] --> TL09
        TL10[TL10 Meus endereços]
        TL11[TL11 Meu perfil]
    end
    subgraph Admin["Administração (perfil ADMIN)"]
        TA01[TA01 Painel] --> TA05[TA05 Pedidos] --> TA06[TA06 Detalhe do pedido]
        TA01 --> TA02[TA02 Produtos] --> TA03[TA03 Formulário de produto]
        TA01 --> TA04[TA04 Categorias]
    end
    TL03 -->|Finalizar| TL06
    TL03 -.->|sem login| TL04
    TL04 -.->|cliente: volta ao destino| TL06
    TL04 -.->|admin| TA01
    TL06 -.->|sem endereço| TL10
    MENU((Menu do cabeçalho)) --> TL01 & TL03 & TL08 & TL10 & TL11 & TL04
    ERR[TE01 404 / TE02 403 / TE03 500 / TE04 Sessão expirada] -.-> TL01
```

## 6. Inventário de telas

| Código | Tela | Rota prevista | Acesso | RF |
|---|---|---|---|---|
| TL01 | Vitrine (início) | `/` `?categoria=&q=&pagina=` | Público | RF001–RF003 |
| TL02 | Detalhe do produto | `/produtos/<id>` | Público | RF004, RF008 |
| TL03 | Carrinho | `/carrinho` | Público | RF008 |
| TL04 | Entrar | `/entrar` | Público | RF006 |
| TL05 | Criar conta | `/cadastro` | Público | RF005 |
| TL06 | Finalização do pedido | `/pedidos/finalizar` | Cliente | RF010, RF011 |
| TL07 | Confirmação do pedido | `/pedidos/<id>/confirmacao` | Cliente (dono) | RF010 |
| TL08 | Meus pedidos | `/pedidos` | Cliente | RF012 |
| TL09 | Detalhe/acompanhamento do pedido | `/pedidos/<id>` | Cliente (dono) | RF012, RF013 |
| TL10 | Meus endereços | `/conta/enderecos` | Cliente | RF009 |
| TL11 | Meu perfil | `/conta/perfil` | Cliente | RF019 |
| TA01 | Painel do dia | `/admin` | Admin | RF018 |
| TA02 | Produtos (lista) | `/admin/produtos` | Admin | RF015 |
| TA03 | Formulário de produto | `/admin/produtos/novo`, `/admin/produtos/<id>` | Admin | RF015 |
| TA04 | Categorias | `/admin/categorias` | Admin | RF014 |
| TA05 | Pedidos (lista) | `/admin/pedidos?status=&data=` | Admin | RF016 |
| TA06 | Detalhe do pedido (admin) | `/admin/pedidos/<id>` | Admin | RF016, RF017 |
| TE01 | Página não encontrada (404) | — | Todos | RNF012 |
| TE02 | Acesso negado (403) | — | Todos | RF020 |
| TE03 | Erro inesperado (500) | — | Todos | RNF012 |
| TE04 | Sessão expirada (CSRF, 400) | — | Todos | RNF005 |

## 7. Fluxos de interação

| Fluxo | Telas | Detalhe |
|---|---|---|
| F1 — Compra (caminho feliz) | TL01 → TL02 → TL03 → TL06 → TL07 | [AD01](../diagrams/atividades/ad01-processo-de-compra.puml), [SD01](../diagrams/sequencia/sd01-finalizar-pedido.md) |
| F2 — Compra sem login | TL03 → TL04/TL05 → TL06 | Carrinho e destino preservados (RN006) |
| F3 — Acompanhar/cancelar | TL08 → TL09 → (confirmação) → TL09 | UC09/UC10 |
| F4 — Processar pedido (loja) | TA01 → TA05 → TA06 | [AD02](../diagrams/atividades/ad02-processamento-do-pedido.puml), [SD02](../diagrams/sequencia/sd02-atualizar-status.md) |
| F5 — Atualizar catálogo | TA02 → TA03 → TA02 | UC13 |

## 8. Wireframes das principais telas (baixa fidelidade)

Os wireframes são *mobile-first* (≈ 360 px). Legenda: `[Botão]`, `( ) opção`, `[____]` campo, `▢` imagem, `◉` ícone.

### TL01 — Vitrine (celular)

```text
┌────────────────────────────────────┐
│ ☰  Doce Encanto           🛒 (3)   │  ← cabeçalho fixo; contador do carrinho
├────────────────────────────────────┤
│ [🔍 Buscar doces...          ] [Ir]│
│ (Todos) (Brigadeiros) (Bolos no    │  ← chips de categoria, rolagem horizontal
│  pote) (Cupcakes) (Tortas) (Kits)  │
├────────────────────────────────────┤
│ ┌───────────────┐┌───────────────┐ │
│ │      ▢        ││      ▢        │ │
│ │ Brigadeiro    ││ Cupcake de    │ │
│ │ tradicional   ││ limão         │ │
│ │ R$ 4,50       ││ R$ 11,00      │ │
│ │ [Adicionar]   ││ [ESGOTADO]    │ │  ← selo neutro; botão desabilitado
│ └───────────────┘└───────────────┘ │
│            ... (12 por página)     │
│   [‹ Anterior]  1 / 2  [Próxima ›] │
├────────────────────────────────────┤
│ Rodapé: endereço da loja · horário │
│ · Aviso de privacidade             │
└────────────────────────────────────┘
```

**Desktop (≥ 992 px):** grade de 4 colunas; busca e categorias em uma barra lateral esquerda; menu completo no cabeçalho ("Início · Meus pedidos · Entrar · Carrinho (3)").

### TL02 — Detalhe do produto

```text
┌────────────────────────────────────┐
│ ‹ Voltar à vitrine        🛒 (3)   │
│ ┌────────────────────────────────┐ │
│ │              ▢                 │ │  ← imagem 1:1 com texto alternativo
│ └────────────────────────────────┘ │
│ Brigadeiros gourmet                │  ← categoria (link)
│ Brigadeiro de pistache             │  ← H1
│ R$ 6,00                            │
│ Creme de pistache coberto com      │
│ pistache picado. Unidade.          │
│ ✓ Disponível (máx. 20 por pedido)  │
│ Quantidade: [ – ] [ 1 ] [ + ]      │
│ [      Adicionar ao carrinho     ] │
└────────────────────────────────────┘
```

### TL03 — Carrinho

```text
┌────────────────────────────────────┐
│ Seu carrinho (2 itens)             │
│ ┌────────────────────────────────┐ │
│ │ ▢ Brigadeiro tradicional       │ │
│ │   R$ 4,50 × [–][ 6 ][+]        │ │
│ │   Subtotal: R$ 27,00 [Remover] │ │
│ ├────────────────────────────────┤ │
│ │ ▢ Pão de mel                   │ │
│ │   R$ 8,00 × [–][ 1 ][+]        │ │
│ │   Subtotal: R$ 8,00  [Remover] │ │
│ └────────────────────────────────┘ │
│ ⓘ Item removido. [Desfazer]        │  ← aparece após remoção
│ Subtotal ................ R$ 35,00 │
│ Taxa de entrega: calculada na      │
│ finalização                        │
│ [        Finalizar pedido        ] │
│ [ Continuar comprando ]            │
└────────────────────────────────────┘
Variação: subtotal < R$ 20,00 →
│ ⚠ Faltam R$ 7,50 para o pedido     │
│   mínimo de R$ 20,00.              │
│ [ Finalizar pedido ] (desabilitado)│
```

### TL04/TL05 — Entrar / Criar conta

```text
┌────────────────────────────────────┐   ┌────────────────────────────────────┐
│ Entrar                             │   │ Criar conta                        │
│ E-mail                             │   │ Nome completo *                    │
│ [______________________________]   │   │ [______________________________]   │
│ Senha                              │   │ E-mail *                           │
│ [______________________] [👁 Mostrar]│   │ [______________________________]   │
│ ✖ E-mail ou senha inválidos.       │   │ Telefone (opcional)                │
│ [            Entrar             ]  │   │ [______________________________]   │
│ Não tem conta? Criar conta         │   │ Senha * (mín. 8, letra e número)   │
└────────────────────────────────────┘   │ [______________________] [👁]       │
                                         │ Confirmar senha *                  │
                                         │ [______________________]           │
                                         │ [✓] Li o aviso de privacidade      │
                                         │ [          Criar conta          ]  │
                                         └────────────────────────────────────┘
```

### TL06 — Finalização do pedido

```text
┌────────────────────────────────────┐
│ Finalizar pedido   ① Entrega ② Pag.│  ← indicador de progresso
│ Como deseja receber?               │
│ (•) Entrega (R$ 8,00)              │
│ ( ) Retirada na loja (grátis)      │
│ Endereço de entrega                │  ← oculto se "Retirada"
│ (•) Casa — Rua Exemplo, 10 ...     │
│ ( ) Trabalho — Av. Fictícia, 200   │
│ [+ Cadastrar novo endereço]        │
│ Forma de pagamento                 │
│ ⓘ Pagamento SIMULADO — ambiente    │
│   acadêmico. Nenhum dado bancário  │
│   é solicitado.                    │
│ (•) Pix (simulado)                 │
│ ( ) Cartão (simulado)              │
│ ( ) Pagar na entrega/retirada      │
│ Observação (opcional)              │
│ [______________________________]   │
│ ── Resumo ──────────────────────── │
│ 2 itens ................. R$ 35,00 │
│ Taxa de entrega .......... R$ 8,00 │
│ Total ................... R$ 43,00 │
│ [        Confirmar pedido        ] │  ← vira "Processando..." e fica desabilitado
└────────────────────────────────────┘
```

### TL07 — Confirmação

```text
┌────────────────────────────────────┐
│ ✓ Pedido nº 42 recebido!           │
│ Pagamento: Pix (simulado) —        │
│ Aprovado                           │
│ Total: R$ 43,00 · Entrega em       │
│ Rua Exemplo, 10                    │
│ [ Acompanhar pedido ] [ Voltar à   │
│ vitrine ]                          │
└────────────────────────────────────┘
```

### TL09 — Detalhe/acompanhamento do pedido

```text
┌────────────────────────────────────┐
│ Pedido nº 42        [Em preparo]   │  ← selo com texto
│ ● Recebido ......... 07/12 14:02   │
│ ● Em preparo ....... 07/12 14:20   │
│ ○ Saiu para entrega                │
│ ○ Entregue                         │
│ Itens: 6× Brigadeiro trad. R$27,00 │
│        1× Pão de mel       R$ 8,00 │
│ Taxa R$ 8,00 · Total R$ 43,00      │
│ Pagamento: Pix (simulado) Aprovado │
│ [Cancelar pedido]  ← só se Recebido│
└────────────────────────────────────┘
```

### TA05/TA06 — Pedidos (administração, desktop)

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Doce Encanto · Admin   Painel | Pedidos | Produtos | Categorias | Sair   │
├──────────────────────────────────────────────────────────────────────────┤
│ Pedidos  Status: [Recebido ▾]  Data: [07/12/2026]  [Filtrar]             │
│ Nº  │ Data/hora   │ Cliente        │ Modalidade │ Total    │ Status       │
│ 41  │ 07/12 13:55 │ Cliente Exemplo│ Retirada   │ R$ 24,00 │ [Recebido]   │
│ 42  │ 07/12 14:02 │ Cliente Exemplo│ Entrega    │ R$ 43,00 │ [Recebido]   │
├──────────────────────────────────────────────────────────────────────────┤
│ TA06 — Pedido nº 42 · Entrega · Rua Exemplo, 10 · Tel. (xx) xxxxx-xxxx    │
│ Itens ... · Pagamento: Pix (simulado) Aprovado · Histórico ...            │
│ Ações disponíveis:  [ Iniciar preparo ]   [ Cancelar pedido ]             │
└──────────────────────────────────────────────────────────────────────────┘
```

### TA03 — Formulário de produto

```text
┌──────────────────────────────────────────────────────┐
│ Novo produto                                         │
│ Categoria * [Brigadeiros gourmet ▾]                  │
│ Nome *      [_________________________]              │
│ Descrição   [_________________________]              │
│ Preço (R$) *[ 0,00 ]   Estoque * [ 0 ]               │
│ URL da imagem (https://...) [______________]  ▢ prévia│
│ [✓] Ativo (visível na vitrine)                       │
│ [ Cancelar ]                          [ Salvar ]     │
└──────────────────────────────────────────────────────┘
```

## 9. Responsividade

| Faixa (Bootstrap) | Largura | Vitrine | Navegação | Tabelas (admin) |
|---|---|---|---|---|
| xs | < 576 px | 2 colunas | Menu recolhido (☰) | Viram cartões empilhados |
| sm/md | 576–991 px | 3 colunas | Menu recolhido | Rolagem horizontal **dentro** do contêiner |
| lg+ | ≥ 992 px | 4 colunas + filtros laterais | Menu completo | Tabela completa |

Imagens com `max-width: 100%` e `loading="lazy"`; nenhum elemento de largura fixa maior que 320 px; teste obrigatório em 360, 768 e 1366 px (RNF002).

## 10. Acessibilidade (WCAG 2.1 AA — itens aplicáveis)

- HTML semântico (`header`, `nav`, `main`, `footer`, `h1`–`h3` em ordem) e atributo `lang="pt-BR"`.
- Link "Pular para o conteúdo" como primeiro elemento focável.
- Todos os campos com `<label for>`; obrigatórios marcados com texto ("obrigatório") além do asterisco.
- Erros associados ao campo por `aria-describedby` e `aria-invalid="true"`; resumo de erros com `role="alert"` e foco programático.
- Mensagens *flash* em região `aria-live="polite"`; erros em `role="alert"`.
- Foco visível: contorno de 3 px na cor de destaque (6,47:1 sobre creme).
- Navegação completa por teclado; nenhuma armadilha de foco; diálogos de confirmação com foco gerenciado e `Esc` para fechar.
- Texto alternativo descritivo nos produtos (alt = nome do produto); imagens decorativas com `alt=""`.
- Alvos de toque ≥ 44 × 44 px; zoom de até 200% sem perda de conteúdo; nenhum bloqueio de zoom no `viewport`.
- Contrastes verificados (§4.1); a informação nunca é transmitida apenas pela cor.
- Verificação: Lighthouse (meta ≥ 90) + navegação manual por teclado + leitor de tela NVDA (amostra das telas TL01, TL03 e TL06).

## 11. Mensagens de erro e sucesso (catálogo)

Diretrizes: dizer **o que aconteceu** e **o que fazer**, em linguagem simples, sem culpar o usuário e sem detalhes técnicos.

| Código | Tipo | Situação | Mensagem |
|---|---|---|---|
| MSG01 | Sucesso | Produto adicionado | "Produto adicionado ao carrinho." |
| MSG02 | Erro | Quantidade acima do disponível | "Quantidade indisponível. Máximo: {n}." |
| MSG03 | Aviso | Pedido mínimo | "Faltam {valor} para o pedido mínimo de {mínimo}." |
| MSG04 | Sucesso | Conta criada | "Conta criada com sucesso! Boas compras." |
| MSG05 | Erro | E-mail já cadastrado | "Este e-mail já está cadastrado. Deseja entrar?" |
| MSG06 | Erro | Senha fora da política | "A senha deve ter pelo menos 8 caracteres, com letras e números." |
| MSG07 | Erro | Confirmação diferente | "As senhas não coincidem." |
| MSG08 | Erro | Login inválido | "E-mail ou senha inválidos." |
| MSG09 | Info | Logout | "Você saiu da sua conta." |
| MSG10 | Erro | CEP inválido | "Informe um CEP válido com 8 dígitos." |
| MSG11 | Erro | Fora da área de entrega | "No momento entregamos apenas em {cidade}/{UF}. Escolha retirada ou outro endereço." |
| MSG12 | Erro | Estoque mudou na finalização | "Alguns itens mudaram de disponibilidade: {lista}. Revise seu carrinho." |
| MSG13 | Aviso | Preço mudou | "O preço de {produto} foi atualizado. Revise o total antes de confirmar." |
| MSG14 | Sucesso | Pedido criado | "Pedido nº {n} recebido!" |
| MSG15 | Confirmação | Cancelar pedido | "Deseja cancelar o pedido nº {n}? Esta ação não pode ser desfeita." |
| MSG16 | Sucesso | Pedido cancelado | "Pedido cancelado. O valor pago (simulado) foi estornado." |
| MSG17 | Erro | Cancelamento fora do prazo | "Este pedido não pode mais ser cancelado." |
| MSG18 | Sucesso | Status alterado (admin) | "Status atualizado para {rótulo}." |
| MSG19 | Erro | Transição inválida (admin) | "Transição de status inválida." |
| MSG20 | Erro | Excluir produto vendido | "Produto já vendido; desative-o em vez de excluir." |
| MSG21 | Erro | Excluir categoria com produtos | "A categoria possui produtos; desative-a em vez de excluir." |
| MSG22 | Erro | Categoria duplicada | "Já existe uma categoria com este nome." |
| MSG23 | Erro | 404 | "Página não encontrada. Ela pode ter sido removida ou o endereço está incorreto." |
| MSG24 | Erro | 403 | "Acesso negado. Esta área é restrita." |
| MSG25 | Erro | 500 | "Algo deu errado do nosso lado. Tente novamente em instantes. (Código: {id})" |
| MSG26 | Erro | CSRF/sessão | "Sua sessão expirou. Recarregue a página e tente novamente." |
| MSG27 | Sucesso | Endereço salvo / removido | "Endereço salvo." / "Endereço removido." |
| MSG28 | Sucesso | Produto/categoria salvos | "Produto salvo." / "Categoria salva." |

## 12. Estados de carregamento e de ausência de dados

| Situação | Tratamento |
|---|---|
| Envio de formulário | Botão desabilitado com o texto "Processando..." e indicador giratório (evita duplo envio); fallback sem JavaScript garantido por PRG. |
| Primeiro acesso lento (hospedagem gratuita) | Aviso no roteiro dos avaliadores; a página não depende de JavaScript para exibir conteúdo. |
| Imagem carregando ou ausente | Espaço reservado com proporção fixa (sem "pulo" de layout) e *placeholder* ilustrado. |
| Vitrine vazia | "Ainda não há doces disponíveis. Volte em breve!" |
| Busca sem resultados | "Nenhum doce encontrado para '{termo}'." + [Limpar busca] |
| Carrinho vazio | "Seu carrinho está vazio." + [Ver doces] |
| Sem pedidos | "Você ainda não fez pedidos." + [Ver doces] |
| Sem endereços | "Você ainda não cadastrou endereços." + [Cadastrar endereço] |
| Admin sem pedidos no filtro | "Nenhum pedido com este filtro." |
| Painel sem pedidos hoje | Contadores zerados + "Nenhum pedido hoje." |

## 13. Protótipos conceituais

- **Baixa fidelidade:** wireframes da §8 (este documento).
- **Média fidelidade (opcional, recomendado antes do D2):** páginas HTML/CSS estáticas em `prototypes/`, usando a paleta da §4, que depois podem virar a base dos templates Jinja2. Ver [prototypes/README.md](../prototypes/README.md).
- A **validação dos protótipos com colegas** (exigida na SP1 como "feedback de seus colegas") ainda **não foi realizada**; está planejada em [11-gerenciamento-do-projeto.md](11-gerenciamento-do-projeto.md) §8.
