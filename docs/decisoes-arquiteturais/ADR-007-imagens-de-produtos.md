# ADR-007 — Imagens de produtos por URL ou arquivos estáticos

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
O plano gratuito de hospedagem não garante disco persistente, então uploads seriam perdidos a cada deploy. Serviços de armazenamento de objetos adicionariam configuração e possíveis custos.

## Decisão
O produto guarda `imagem_url`, que pode ser (a) um caminho de imagem versionada em `frontend/static/img/produtos/` (`/static/...`) ou (b) uma URL `https://` informada pela administradora. Sem imagem, exibe-se um *placeholder* ilustrado. As imagens do catálogo de demonstração devem ser **de autoria própria ou com licença que permita o uso** (por exemplo, domínio público ou CC0), com a fonte registrada.

## Consequências
- (+) Simples, sem custos e sem perda de arquivos.
- (−) Sem upload pela interface, o que é aceitável para o MVP (fora do escopo, ver [02](../02-escopo.md)).
- (−) URLs externas podem deixar de funcionar; o *placeholder* cobre essa falha.
