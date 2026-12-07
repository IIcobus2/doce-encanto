# 00 — Exigências Acadêmicas e Matriz de Conformidade

> **Disciplina:** Projeto Integrador Transdisciplinar em Engenharia de Software II (PIT II)
> **Instituição:** Universidade Cruzeiro do Sul (Cruzeiro do Sul Virtual)
> **Fontes primárias:** `PITESoftwareII.pdf` (material da disciplina) e `PIT_atividade (8).docx` (modelo oficial de entrega).
> **Fonte complementar:** `PITESoftwareI.pdf` (material do PIT I, utilizado para contextualizar o tema).
> **Última revisão:** 2026-12-07

Este documento consolida as exigências extraídas dos documentos oficiais. Ele separa o que é **obrigatório** (exigido pela faculdade) do que é **recomendação técnica complementar** (boa prática adotada pelo projeto) e registra o estado de cada item.

---

## 1. Situação do projeto em relação ao PIT I

| Aspecto | Situação |
|---|---|
| Entrega do PIT I do estudante | **Não disponível** nos arquivos do projeto. O arquivo `PIT_atividade.docx` do PIT I encontrado está em branco. |
| Tema do PIT I (material da disciplina) | Loja virtual de cupcakes gourmet: vitrine virtual, pedido eletrônico, pagamento e entrega. |
| Tema adotado no PIT II | **Doce Encanto — loja virtual de doces artesanais** (empresa fictícia). É uma ampliação do cenário de cupcakes para doces em geral, definida pelo estudante em 2026-12-07. |
| Consequência | A base de planejamento (histórias de usuário, UML e protótipos) foi **reconstruída no PIT II**. Isso deve ser declarado com transparência na entrega (ver [ADR-008](decisoes-arquiteturais/ADR-008-tema-e-base-reconstruida.md)). |

## 2. Exigências obrigatórias por desafio

Legenda de estado: **Concluído** = artefato produzido nesta etapa; **Parcial** = produzido, mas depende de ação futura; **Pendente** = etapa futura; **Estudante** = depende exclusivamente de ação do estudante.

### 2.1. Desafio 1 — Documentação (Situação-Problema 1)

| ID | Exigência (fonte) | Artefato | Estado |
|---|---|---|---|
| EX01 | Revisar o planejamento e o escopo/ideia do PIT I e prepará-los para execução (PDF, SP1; Problema em Foco, Situação 1) | [01-visao-geral.md](01-visao-geral.md), [02-escopo.md](02-escopo.md), [ADR-008](decisoes-arquiteturais/ADR-008-tema-e-base-reconstruida.md) | Concluído (base reconstruída) |
| EX02 | Verificar e adequar a modelagem UML: classes, casos de uso, sequência, atividades etc. (PDF, SP1) | [diagrams/](../diagrams/README.md) | Concluído |
| EX03 | Verificar e adequar a IHC: telas, mensagens de erro, mapas conceituais e protótipo incrementado (PDF, SP1) | [09-ux-ui.md](09-ux-ui.md), [prototypes/](../prototypes/README.md) | Concluído (protótipos documentais) |
| EX04 | Projeto de dados a partir do diagrama de classes de persistência: conceitual e lógico normalizado (PDF, SP1) | [07-modelagem-de-dados.md](07-modelagem-de-dados.md) | Concluído |
| EX05 | Projeto físico do banco de dados documentado (PDF, SP1) | [database/schema.sql](../database/schema.sql), [07-modelagem-de-dados.md](07-modelagem-de-dados.md) | Concluído |
| EX06 | Dicionário de dados (PDF, SP1) | [08-dicionario-de-dados.md](08-dicionario-de-dados.md) | Concluído |
| EX07 | SGBD popular e de fácil manutenção, sem SGBDs obscuros (Problema em Foco, Situação 1) | PostgreSQL ([ADR-002](decisoes-arquiteturais/ADR-002-banco-postgresql.md)) | Concluído |
| EX08 | Documentação versionada em repositório Git, com o link informado no modelo de entrega (PDF; DOCX, "Documentação") | Repositório GitHub | **Estudante** — repositório ainda não criado |
| EX09 | Solicitar críticas de colegas sobre a solução planejada (Problema em Foco, Situação 1) | [11-gerenciamento-do-projeto.md](11-gerenciamento-do-projeto.md) §8 | Pendente (atividade do estudante) |

### 2.2. Desafio 2 — Codificação (Situação-Problema 2)

| ID | Exigência (fonte) | Artefato | Estado |
|---|---|---|---|
| EX10 | Criar usuário no GitHub e publicar o projeto (PDF, SP2) | Conta e repositório GitHub | **Estudante** |
| EX11 | Front-end em HTML, CSS e JavaScript (PDF, SP2) | `frontend/` | Pendente — planejado em [06-arquitetura.md](06-arquitetura.md) |
| EX12 | Back-end com o padrão de projeto indicado: MVC (PDF, SP2) | `backend/` | Pendente — planejado ([ADR-001](decisoes-arquiteturais/ADR-001-stack-python-flask-mvc.md)) |
| EX13 | Linguagem: Java, PHP, C#, .NET ou Python (PDF, SP2) | Python 3.12 + Flask | Concluído (decisão) |
| EX14 | Front-end e back-end testados (JUnit, PHPUnit etc.), funcionais, com erros tratados e completos (PDF, SP2) | `tests/` (pytest), [10-plano-de-testes.md](10-plano-de-testes.md) | Pendente — plano concluído |
| EX15 | Banco de dados funcional (Problema em Foco; DOCX, "Banco de Dados") | PostgreSQL hospedado | Pendente |
| EX16 | Hospedagem e link da solução em funcionamento (DOCX, "Hospedagem", "Link da solução") | [ADR-006](decisoes-arquiteturais/ADR-006-hospedagem-gratuita.md) | Pendente |
| EX17 | Manual de uso (Problema em Foco, Situação 2) | `docs/15-manual-do-usuario.md` (a criar) | Pendente |
| EX18 | Vídeo narrado pelo estudante, com **no mínimo 5 minutos**, demonstrando o funcionamento (Problema em Foco; DOCX) | Link do vídeo | Pendente / **Estudante** |
| EX19 | Informar no modelo: linguagem, banco, hospedagem, plataforma e modo de codificação (Tradicional/Low-code/No-code) (DOCX) | [14-checklist-de-entrega.md](14-checklist-de-entrega.md) | Parcial — valores definidos; preenchimento pelo estudante |
| EX20 | Concentrar tudo no Git e manter o Git em qualquer situação (Problema em Foco, Situação 2) | Repositório | **Estudante** |

### 2.3. Desafio 3 — Qualidade (Situação-Problema 3)

| ID | Exigência (fonte) | Artefato | Estado |
|---|---|---|---|
| EX21 | Realizar e documentar testes de verificação e validação (PDF, SP3) | [10-plano-de-testes.md](10-plano-de-testes.md) | Parcial — plano pronto; execução futura |
| EX22 | Disponibilizar a solução para **cinco** colegas ou profissionais testarem (PDF, SP3) | `entregas/desafio-03/avaliacoes/` | Pendente / **Estudante** |
| EX23 | Formulário para registro de bugs, sugestões e capturas de tela (PDF, SP3) | [Formulário de avaliação](../entregas/desafio-03/avaliacoes/MODELO-formulario-de-avaliacao.md) | Concluído (modelo) |
| EX24 | Formulário com, no mínimo: nome de quem testou; data; o que testou e funcionou; o que testou e não funcionou (e o que corrigir); funcionalidade não testada e motivo (Problema em Foco, Situação 3; DOCX) | Mesmo modelo de EX23 | Concluído (modelo) |
| EX25 | Coletar sugestões, corrigir/melhorar quando pertinente e incorporar à documentação (PDF, SP3) | [Registro de correções](../entregas/desafio-03/correcoes/MODELO-registro-de-correcoes.md) | Concluído (modelo) |
| EX26 | Laudo de qualidade com erros, correções e evidências (DOCX) | [Laudo](../entregas/desafio-03/laudo-de-qualidade/MODELO-laudo-de-qualidade.md), [Evidências](../entregas/desafio-03/evidencias/MODELO-registro-de-evidencias.md) | Concluído (modelo) |
| EX27 | **PDF** com as cinco avaliações (Problema em Foco, Situação 3) | `entregas/desafio-03/avaliacoes/avaliacoes.pdf` | Pendente |
| EX28 | Vídeo de **até 5 minutos** apresentando as modificações realizadas (PDF, SP3; DOCX) | Link do vídeo | Pendente / **Estudante** |
| EX29 | Estrutura de diretórios no Git para todas as situações de desafio, além do código (PDF, SP3) | `entregas/desafio-01..03/` | Concluído (estrutura criada) |
| EX30 | Não esconder falhas encontradas (Problema em Foco, Situação 3) | Regra em [10-plano-de-testes.md](10-plano-de-testes.md) §9 | Concluído (diretriz) |

### 2.4. Exigências transversais

| ID | Exigência (fonte) | Artefato | Estado |
|---|---|---|---|
| EX31 | Ciclo de melhoria contínua (Kaizen) (PDF, SP1; Problema em Foco) | [11-gerenciamento-do-projeto.md](11-gerenciamento-do-projeto.md) §9 | Concluído (estratégia) |
| EX32 | Arquitetura em camadas, padrão MVC (Material Teórico) | [06-arquitetura.md](06-arquitetura.md) | Concluído |
| EX33 | Princípios de IHC: clareza, consistência, simplicidade, controle do usuário, feedback, reversibilidade, estética (Material Teórico) | [09-ux-ui.md](09-ux-ui.md) §1 | Concluído |
| EX34 | Modelo em V: relacionar verificação e validação aos níveis de teste (Material Teórico, Figura 1) | [10-plano-de-testes.md](10-plano-de-testes.md) §2 | Concluído |

## 3. Recomendações técnicas complementares (não exigidas pela faculdade)

| ID | Recomendação | Justificativa | Onde |
|---|---|---|---|
| RC01 | Requisitos com identificadores únicos (RF, RNF, RN, HU) e matriz de rastreabilidade | Facilita a verificação de cobertura e a manutenção | [12-matriz-de-rastreabilidade.md](12-matriz-de-rastreabilidade.md) |
| RC02 | Registros de decisão arquitetural (ADRs) | Preserva o raciocínio das escolhas | [decisoes-arquiteturais/](decisoes-arquiteturais/README.md) |
| RC03 | Matriz de riscos | Antecipa problemas de prazo, hospedagem e avaliações | [13-matriz-de-riscos.md](13-matriz-de-riscos.md) |
| RC04 | Diagramas em texto (Mermaid/PlantUML) | Versionáveis e comparáveis no Git | [diagrams/](../diagrams/README.md) |
| RC05 | Diagrama de estados do pedido | Formaliza a regra RN010 | [diagrams/estados/](../diagrams/estados/estado-pedido.md) |
| RC06 | Questionário SUS (System Usability Scale) no formulário de avaliação | Mede a usabilidade de forma padronizada, como complemento ao formulário mínimo exigido | [Formulário](../entregas/desafio-03/avaliacoes/MODELO-formulario-de-avaliacao.md) |
| RC07 | Conformidade com a LGPD (Lei nº 13.709/2018) e coleta mínima de dados | O sistema trata dados pessoais de clientes | [06-arquitetura.md](06-arquitetura.md) §10 |
| RC08 | Diretrizes WCAG 2.1, nível AA, nos itens aplicáveis | Acessibilidade | [09-ux-ui.md](09-ux-ui.md) §10 |
| RC09 | Não versionar no GitHub público os arquivos da disciplina nem o modelo de entrega preenchido com nome e RGM | Direitos autorais do material e privacidade | [.gitignore](../.gitignore) |

## 4. Ambiguidades, inconsistências e informações faltantes

| ID | Descrição | Tratamento adotado | Validação |
|---|---|---|---|
| AM01 | O PIT II exige revisar o PIT I, mas a entrega do PIT I não está disponível. | A base foi reconstruída e a situação será declarada na entrega. | **Estudante** deve confirmar com o tutor se é aceitável |
| AM02 | O PIT I fala em "APP mobile"; o PIT II admite aplicação "web ou mobile". | Aplicação **web responsiva, mobile-first** (decisão do estudante). | Decidido |
| AM03 | Ao mencionar "pagamento", o enunciado não especifica se deve ser real. | Pagamento **simulado**, sem gateway e sem dados de cartão ([ADR-004](decisoes-arquiteturais/ADR-004-pagamento-simulado.md)). | Validar com o tutor, se desejado |
| AM04 | O vídeo do Desafio 2 tem **no mínimo** 5 minutos; o do Desafio 3, **no máximo** 5 minutos. | Ambos registrados no checklist. Não é inconsistência, mas é fácil confundir. | — |
| AM05 | O PDF cita "Projeto Integrador Transdisciplinar de **Sistemas de Informação** I". | Tratado como erro de digitação do material; o curso é Engenharia de Software. | — |
| AM06 | Os documentos não informam prazos (datas) de entrega. | O cronograma usa semanas relativas; as datas reais devem vir do AVA. | **Estudante** |
| AM07 | A forma de entrega do PDF das avaliações não está detalhada (AVA ou repositório). | O PDF será gerado e guardado no repositório e também anexado onde o tutor indicar. | **Estudante** |
| AM08 | O modelo `.docx` pede nome e RGM. | Esses dados não serão incluídos no repositório público. | **Estudante** |
| AM09 | O material sugere ferramentas no-code/low-code, mas a SP2 pede código em linguagem de programação. | Codificação **tradicional** (Python/Flask + HTML/CSS/JS). | Decidido |

## 5. Referências

- UNIVERSIDADE CRUZEIRO DO SUL. *Projeto Integrador Transdisciplinar em Engenharia de Software II*. Conteudista: Prof. Me. Artur Marques. Material da disciplina (`PITESoftwareII.pdf`).
- UNIVERSIDADE CRUZEIRO DO SUL. *Projeto Integrador Transdisciplinar em Engenharia de Software I*. Material da disciplina (`PITESoftwareI.pdf`).
- USABILITY.GOV. *User interface design basics*. 2020. Disponível em: <https://www.usability.gov/what-and-why/user-interface-design.html>. (Referência citada no material da disciplina.)
- WEBFLOW. *What is no-code development?* c2022. Disponível em: <https://webflow.com/no-code>. (Referência citada no material da disciplina.)
- BRASIL. *Lei nº 13.709, de 14 de agosto de 2018*. Lei Geral de Proteção de Dados Pessoais (LGPD).
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.1*. 2018.
- BROOKE, J. SUS: a "quick and dirty" usability scale. In: *Usability Evaluation in Industry*. London: Taylor & Francis, 1996.
- NIELSEN, J. *10 Usability Heuristics for User Interface Design*. Nielsen Norman Group, 1994 (atualizado em 2020).
- SOMMERVILLE, I. *Engenharia de Software*. 10. ed. São Paulo: Pearson, 2018.
- ELMASRI, R.; NAVATHE, S. B. *Sistemas de Banco de Dados*. 7. ed. São Paulo: Pearson, 2018.

> Os detalhes bibliográficos (edição, editora e ano) das obras não fornecidas pela disciplina devem ser conferidos pelo estudante na biblioteca virtual antes da entrega final.
