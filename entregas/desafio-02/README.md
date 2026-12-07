# Desafio 2 — Codificação

| Item exigido | Entrega |
|---|---|
| Linguagem do back-end | Python 3.12 (Flask 3, padrão MVC) |
| Banco de dados | PostgreSQL (Supabase) |
| Hospedagem | Vercel (aplicação) e Supabase (banco), planos gratuitos |
| Plataforma | Web responsiva (celular e computador) |
| Modo de codificação | Tradicional |
| Repositório com o código | https://github.com/IIcobus2/doce-encanto |
| Solução em funcionamento | https://doce-encanto-swart-phi.vercel.app |
| Manual do usuário | [docs/06-manual-do-usuario.md](../../docs/06-manual-do-usuario.md) |
| Testes | [docs/05-testes.md](../../docs/05-testes.md); executados automaticamente no GitHub Actions |
| Vídeo narrado (mínimo de 5 minutos) | [Demonstração, 5 min 13 s](video-demonstracao.mp4), com locução sintética em português brasileiro. A entrega pede narração do estudante. [Vídeo-base sem áudio](video-demonstracao-sem-audio.mp4) e [roteiro de gravação](roteiro-video.md) |

## Evidências da aplicação hospedada

Capturas de tela da versão em produção, em [`evidencias/`](evidencias/), feitas em 07/12/2026 com o navegador nas larguras de celular (360 px, página inteira) e de computador (1366 px):

| Arquivos | Tela |
|---|---|
| `01-vitrine-*` | Vitrine com filtro por categoria e produto esgotado |
| `02-produto-*` | Detalhes do produto e botão "Adicionar ao carrinho" |
| `03-carrinho-vazio-*` | Carrinho vazio |
| `04-cadastro-*` e `05-entrar-*` | Cadastro e entrada |
| `06-privacidade-*` | Aviso de privacidade |
| `07-pagina-inexistente-404-*` | Página de erro 404 |
| `08-admin-exige-login-*` | Área administrativa redireciona o visitante para a entrada |

Nas duas larguras, nenhuma dessas páginas apresentou rolagem horizontal (largura do conteúdo igual à da tela), o que atende ao caso de teste CT26.
