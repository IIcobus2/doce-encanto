# ADR-009 — Diagramas como código (Mermaid + PlantUML)

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
A documentação deve ser versionável no GitHub. Diagramas em ferramentas gráficas proprietárias geram binários difíceis de comparar.

## Decisão
- **Mermaid** (blocos em `.md`) para classes, sequência, estados, ER e fluxogramas, porque o GitHub os renderiza nativamente.
- **PlantUML** (`.puml`) para casos de uso, atividades com raias, componentes e implantação, notações UML que o Mermaid não oferece de forma adequada. O `.svg` gerado é versionado junto.
- Layout `smetana` no PlantUML, para dispensar a instalação do Graphviz.

## Consequências
- (+) Diferenças legíveis em *pull requests*; os diagramas evoluem junto com o código.
- (−) Os `.svg` do PlantUML precisam ser regenerados manualmente após cada alteração (instruções em [diagrams/README.md](../../diagrams/README.md)).
