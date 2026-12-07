# Diagramas — Modelagem UML e de Dados

Todos os diagramas são mantidos **como texto**, o que os torna versionáveis e comparáveis no Git ([ADR-009](../docs/decisoes-arquiteturais/ADR-009-diagramas-como-codigo.md)).

- **Mermaid** (`.md`): renderizado automaticamente pelo GitHub.
- **PlantUML** (`.puml`): usado onde a notação UML específica (atores, componentes, nós, raias) é necessária. Cada `.puml` tem ao lado o `.svg` gerado a partir dele.

| Diagrama UML | Arquivo | Ferramenta | Rastreabilidade |
|---|---|---|---|
| Casos de uso (geral) | [casos-de-uso/casos-de-uso.puml](casos-de-uso/casos-de-uso.puml) ([SVG](casos-de-uso/casos-de-uso.svg)) | PlantUML | UC01–UC16 |
| Casos de uso expandidos | [casos-de-uso/casos-de-uso-expandidos.md](casos-de-uso/casos-de-uso-expandidos.md) | Texto | UC × RF × HU |
| Classes — domínio/persistência | [classes/classes-dominio.md](classes/classes-dominio.md) | Mermaid | Base do modelo de dados |
| Classes — visão MVC | [classes/classes-mvc.md](classes/classes-mvc.md) | Mermaid | Arquitetura |
| Sequência — finalizar pedido | [sequencia/sd01-finalizar-pedido.md](sequencia/sd01-finalizar-pedido.md) | Mermaid | UC07, UC08 |
| Sequência — atualizar status | [sequencia/sd02-atualizar-status.md](sequencia/sd02-atualizar-status.md) | Mermaid | UC15 |
| Sequência — autenticação | [sequencia/sd03-autenticacao.md](sequencia/sd03-autenticacao.md) | Mermaid | UC05 |
| Atividades — processo de compra | [atividades/ad01-processo-de-compra.puml](atividades/ad01-processo-de-compra.puml) ([SVG](atividades/ad01-processo-de-compra.svg)) | PlantUML | UC01–UC08 |
| Atividades — processamento do pedido | [atividades/ad02-processamento-do-pedido.puml](atividades/ad02-processamento-do-pedido.puml) ([SVG](atividades/ad02-processamento-do-pedido.svg)) | PlantUML | UC09, UC10, UC14, UC15 |
| Estados — ciclo de vida do pedido | [estados/estado-pedido.md](estados/estado-pedido.md) | Mermaid | RN010 |
| Componentes | [componentes/componentes.puml](componentes/componentes.puml) ([SVG](componentes/componentes.svg)) | PlantUML | Arquitetura MVC |
| Implantação | [implantacao/implantacao.puml](implantacao/implantacao.puml) ([SVG](implantacao/implantacao.svg)) | PlantUML | Hospedagem |
| DER (lógico/físico) | [banco-de-dados/der.md](banco-de-dados/der.md) | Mermaid | `database/schema.sql` |

## Como renderizar os arquivos PlantUML

1. **VS Code:** extensão "PlantUML" (jebbs), com Java instalado → `Alt+D` para pré-visualizar.
2. **Linha de comando:** baixe `plantuml.jar` (versão estável em <https://github.com/plantuml/plantuml/releases>) e execute, na pasta `diagrams/`:
   ```bash
   java -jar plantuml.jar -charset UTF-8 -tsvg */*.puml
   ```
   Os arquivos usam `!pragma layout smetana` quando necessário, por isso **não exigem Graphviz**.

> Sempre que um `.puml` for alterado, gere novamente o `.svg` correspondente e versione os dois juntos.

## Verificação realizada (2026-12-07)

- Os 5 arquivos PlantUML foram renderizados sem erro com o PlantUML 1.2024.7 e revisados visualmente.
- Os 12 blocos Mermaid do repositório (diagramas e documentos) passaram por *parse* e renderização com Mermaid 11 em navegador *headless*, sem erros.
