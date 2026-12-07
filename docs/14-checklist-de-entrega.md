# 14 — Checklist de Entrega

Lista para conferir **antes de cada entrega**. A matriz de conformidade completa, com fontes e estado, está em [00-exigencias-academicas.md](00-exigencias-academicas.md). Marque `[x]` somente o que estiver de fato concluído.

## Desafio 1 — Documentação

- [x] Visão geral, escopo e MVP revisados (`docs/01`, `docs/02`)
- [x] Requisitos (RF/RNF), regras de negócio e histórias com CAs (`docs/03`–`05`)
- [x] Diagramas UML: casos de uso, classes, sequência, atividades, componentes, implantação (+ estados)
- [x] IHC: princípios, mapa conceitual, mapa de navegação, wireframes, mensagens e estados (`docs/09`)
- [x] Modelos conceitual, lógico (3FN) e físico + DER (`docs/07`, `database/schema.sql`)
- [x] Dicionário de dados (`docs/08`)
- [x] Script SQL validado em PostgreSQL (CT060)
- [ ] Feedback de colegas sobre o planejamento registrado (`entregas/desafio-01/feedback-colegas.md`)
- [ ] Consulta ao(à) tutor(a) sobre a ausência da entrega do PIT I (risco R01)
- [ ] Repositório público criado no GitHub e documentação publicada
- [ ] Conferido que `PITESoftwareII.pdf`, `PIT_atividade*.docx` e `.env` **não** foram versionados
- [ ] Link do repositório informado no campo "Documentação" do modelo de entrega

## Desafio 2 — Codificação

- [ ] Front-end (HTML/CSS/JS) e back-end (Python/Flask, MVC) no GitHub
- [ ] Banco PostgreSQL funcional (local e hospedado)
- [ ] Tratamento de erros: validação por campo, mensagens de negócio, páginas 403/404/500/sessão expirada
- [ ] Testes automatizados passando; cobertura ≥ 70% em `models`/`services`; relatório salvo como evidência
- [ ] Aplicação hospedada e acessível por HTTPS
- [ ] Manual do usuário (`docs/15-manual-do-usuario.md`)
- [ ] Vídeo narrado de **no mínimo 5 minutos** demonstrando a solução
- [ ] Modelo de entrega preenchido:

| Campo do modelo `PIT_atividade` | Valor planejado |
|---|---|
| Linguagem do Back-end | Python 3.12 (Flask) |
| Banco de Dados | PostgreSQL |
| Hospedagem | Render (aplicação) + Neon (banco) — planos gratuitos |
| Plataforma | Web (responsiva, celular e desktop) |
| Modo de Codificação | (x) Tradicional |
| Link do repositório no GitHub | *a preencher* |
| Link da solução em funcionamento | *a preencher* |
| Link do vídeo narrado (mín. 5 min) | *a preencher* |

## Desafio 3 — Qualidade

- [ ] Cinco avaliações reais preenchidas (nome, data, o que funcionou, o que não funcionou e o que corrigir, o que não foi testado e por quê)
- [ ] Autorização dos avaliadores para citar os nomes
- [ ] PDF com as cinco avaliações
- [ ] Registro de bugs e de evidências preenchidos com dados reais
- [ ] Correções e melhorias implementadas, retestadas e registradas
- [ ] Laudo de qualidade (com erros, correções e evidências) e cópia no modelo de entrega
- [ ] Documentação atualizada após as correções (requisitos, matriz, CHANGELOG)
- [ ] Vídeo de **no máximo 5 minutos** apresentando as modificações
- [ ] Link do vídeo informado no modelo de entrega

## Verificação final de qualidade (todas as entregas)

- [ ] Nenhum segredo, senha ou dado pessoal no repositório nem no histórico do Git
- [ ] Links internos da documentação funcionando
- [ ] Documentação consistente com o código (RF implementados = RF documentados)
- [ ] `README.md`, `ROADMAP.md`, `CHANGELOG.md` e `CONTRIBUTING.md` com o estado atual
