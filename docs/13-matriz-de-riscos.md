# 13 — Matriz de Riscos

**Escalas:** Probabilidade (P) e Impacto (I) de 1 (baixo) a 3 (alto). **Exposição = P × I**: 1–2 Baixa; 3–4 Média; 6–9 Alta.

| ID | Risco | Categoria | P | I | Exp. | Estratégia | Mitigação / contingência | Gatilho de monitoramento | Responsável |
|---|---|---|---|---|---|---|---|---|---|
| R01 | A ausência da entrega do PIT I não ser aceita como "revisão do planejamento anterior" | Acadêmico | 2 | 3 | **6 Alta** | Mitigar | Declarar com transparência a reconstrução da base ([ADR-008](decisoes-arquiteturais/ADR-008-tema-e-base-reconstruida.md)); **consultar o(a) tutor(a) antes da entrega do D1**; se houver material do PIT I, incorporá-lo e registrar as diferenças | Resposta do(a) tutor(a) | Estudante |
| R02 | Prazos do AVA mais curtos que o cronograma de 10 semanas | Prazo | 2 | 3 | **6 Alta** | Mitigar | MVP enxuto; itens B/C cortáveis; *walking skeleton* na S1; ajustar o cronograma assim que as datas forem conhecidas | Velocidade < 8 pts/sprint | Estudante |
| R03 | Não conseguir 5 avaliadores, ou atrasos nas respostas | Acadêmico / Pessoas | 2 | 3 | **6 Alta** | Mitigar | Convidar 7 pessoas já na S5; agendar as sessões; formulário curto (cerca de 20 min); aceitar avaliação remota | Menos de 5 confirmações até a S7 | Estudante |
| R04 | Mudança ou fim do plano gratuito do Render/Neon, ou limites atingidos | Técnico / Custo | 2 | 2 | 4 Média | Mitigar | Alternativas documentadas (Koyeb/PythonAnywhere; Supabase); configuração 100% por variáveis de ambiente; **nunca ativar plano pago sem autorização** | Aviso do provedor / falha de deploy | Estudante |
| R05 | Hibernação do plano gratuito afetar a experiência dos avaliadores | Técnico / UX | 3 | 1 | 3 Média | Aceitar / Mitigar | Avisar no roteiro; "acordar" a aplicação antes das sessões agendadas | Reclamação no formulário | Estudante |
| R06 | Defeito de concorrência ou transação no checkout (estoque negativo, pedido parcial) | Técnico / Qualidade | 2 | 3 | **6 Alta** | Mitigar | Transação única + `FOR UPDATE` + `CHECK estoque >= 0` no banco; CT031, CT032 e CT035 obrigatórios antes do M2a | Falha nos CTs | Estudante |
| R07 | Vazamento de segredo (URL do banco, `SECRET_KEY`) no GitHub público | Segurança | 2 | 3 | **6 Alta** | Evitar | `.env` no `.gitignore`; `.env.example` sem valores; revisão antes de cada *push*; se ocorrer, **revogar e rotacionar imediatamente** (não basta apagar o commit) | CT057; alertas do GitHub *secret scanning* | Estudante |
| R08 | Exposição de dados pessoais (avaliadores ou estudante) no repositório | Privacidade / LGPD | 2 | 2 | 4 Média | Evitar | Dados fictícios nos testes; capturas com dados ocultos; `.gitignore` para o modelo preenchido; autorização dos avaliadores para citar o nome | Revisão do checklist [14](14-checklist-de-entrega.md) | Estudante |
| R09 | Documentação divergente do código ao final | Qualidade | 2 | 2 | 4 Média | Mitigar | DoD exige atualizar os documentos; matriz de rastreabilidade revisada a cada sprint; revisão final pelo checklist | Revisão de sprint | Estudante |
| R10 | Curva de aprendizado de Flask/SQLAlchemy maior que o previsto | Técnico | 2 | 2 | 4 Média | Mitigar | Começar pela fundação (S1) com tutoriais oficiais; manter a arquitetura simples; reduzir escopo B/C | Tarefas > 12 h | Estudante |
| R11 | Divergência entre o esquema SQL e os modelos ORM | Técnico | 2 | 2 | 4 Média | Mitigar | `schema.sql` como fonte única; testes de integração criam o banco a partir dele; CT060 na suíte | Falha de teste de integração | Estudante |
| R12 | Material da disciplina (PDF/DOCX) publicado no repositório sem autorização | Legal | 1 | 2 | 2 Baixa | Evitar | Arquivos listados no `.gitignore` ([RC09](00-exigencias-academicas.md)) | Revisão antes do primeiro *push* | Estudante |
| R13 | Perda de trabalho local (falha de disco) | Operacional | 1 | 3 | 3 Média | Mitigar | *Push* frequente para o GitHub após a criação do repositório (autorizado pelo estudante) | — | Estudante |
| R14 | Vídeos fora da duração exigida (D2 ≥ 5 min; D3 ≤ 5 min) | Acadêmico | 2 | 2 | 4 Média | Evitar | Roteiro cronometrado; checklist de entrega | Ensaio do roteiro | Estudante |
| R15 | Vulnerabilidade em dependência de terceiros | Segurança | 1 | 2 | 2 Baixa | Mitigar | Versões fixadas; `pip-audit` antes das entregas; Dependabot (gratuito) | Alerta do GitHub | Estudante |

## Mapa de calor

| P \ I | 1 (baixo) | 2 (médio) | 3 (alto) |
|---|---|---|---|
| **3 (alta)** | R05 | — | — |
| **2 (média)** | — | R04, R08, R09, R10, R11, R14 | **R01, R02, R03, R06, R07** |
| **1 (baixa)** | — | R12, R15 | R13 |

**Prioridades de acompanhamento:** R01 (consultar o tutor), R02 (confirmar os prazos), R03 (recrutar avaliadores cedo), R06 e R07 (controles técnicos obrigatórios).
