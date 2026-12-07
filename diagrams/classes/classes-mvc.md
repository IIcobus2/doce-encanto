# Diagrama de Classes — Visão MVC (projeto)

Mostra como as classes e módulos se distribuem entre **Controller**, **Model (serviços + entidades)** e **View**, e as dependências permitidas (sempre de cima para baixo). Detalhes em [docs/06-arquitetura.md](../../docs/06-arquitetura.md).

```mermaid
classDiagram
    direction TB

    namespace Controller {
        class VitrineController {
            <<Blueprint vitrine>>
            +listar(categoria, termo, pagina)
            +detalhar(produto_id)
        }
        class AuthController {
            <<Blueprint auth>>
            +cadastrar()
            +entrar()
            +sair()
        }
        class CarrinhoController {
            <<Blueprint carrinho>>
            +ver()
            +adicionar(produto_id)
            +atualizar(produto_id)
            +remover(produto_id)
        }
        class PedidoController {
            <<Blueprint pedidos>>
            +finalizar()
            +confirmar()
            +listar_meus()
            +detalhar(pedido_id)
            +cancelar(pedido_id)
        }
        class ContaController {
            <<Blueprint conta>>
            +enderecos()
            +novo_endereco()
            +remover_endereco(endereco_id)
            +perfil()
        }
        class AdminController {
            <<Blueprint admin>>
            +painel()
            +categorias()
            +produtos()
            +pedidos(status, data)
            +alterar_status(pedido_id, novo_status)
        }
    }

    namespace Model {
        class CatalogoService {
            +listar_disponiveis(categoria_id, termo, pagina)
            +obter_disponivel(produto_id) Produto
            +salvar_produto(dados) Produto
            +excluir_produto(produto_id)
            +salvar_categoria(dados) Categoria
            +excluir_categoria(categoria_id)
        }
        class PedidoService {
            +finalizar(usuario, carrinho, modalidade, endereco_id, forma, obs) Pedido
            +alterar_status(pedido_id, novo, responsavel) Pedido
            +cancelar_pelo_cliente(pedido_id, cliente) Pedido
            +listar_do_cliente(cliente) list
            +resumo_do_dia(data) dict
        }
        class ProvedorPagamento {
            <<interface>>
            +registrar(pedido, forma) Pagamento
        }
        class SimuladorPagamento {
            +registrar(pedido, forma) Pagamento
        }
        class AuthService {
            +cadastrar_cliente(dados) Usuario
            +autenticar(email, senha) Usuario
        }
        class RegraNegocioError {
            <<exception>>
            +mensagem: str
        }
        class Entidades {
            <<SQLAlchemy>>
            Usuario, Endereco, Categoria, Produto
            Pedido, ItemPedido, Pagamento, HistoricoStatusPedido
        }
    }

    namespace View {
        class Templates {
            <<Jinja2>>
            base.html, vitrine/*, carrinho/*
            pedidos/*, conta/*, admin/*, erros/*
        }
        class Static {
            <<CSS/JS>>
            css/estilos.css
            js/interacoes.js
        }
    }

    VitrineController ..> CatalogoService
    CarrinhoController ..> CatalogoService
    PedidoController ..> PedidoService
    AuthController ..> AuthService
    ContaController ..> Entidades
    AdminController ..> CatalogoService
    AdminController ..> PedidoService
    PedidoService ..> ProvedorPagamento
    SimuladorPagamento ..|> ProvedorPagamento
    CatalogoService ..> Entidades
    PedidoService ..> Entidades
    AuthService ..> Entidades
    PedidoService ..> RegraNegocioError : lança
    VitrineController ..> Templates : render_template
    PedidoController ..> Templates : render_template
    AdminController ..> Templates : render_template
    Templates ..> Static
```

**Regras de dependência:**

- Controllers dependem de serviços (ou, em consultas simples de leitura, das entidades) e de templates.
- Serviços dependem de entidades e nunca de `request`, `session` ou templates. O `Carrinho` é recebido como objeto já reconstruído pelo controller.
- Views recebem apenas dados prontos; não consultam o banco.
- `ProvedorPagamento` é o ponto de extensão para um gateway real no futuro (padrão *Strategy*).
