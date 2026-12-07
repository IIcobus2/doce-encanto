# ADR-003 — Separação física `frontend/` (View) e `backend/` (Model/Controller)

- **Status:** Aceito — **Data:** 2026-12-07

## Contexto
O enunciado pede "códigos fontes front-end e back-end" e a estrutura de diretórios definida pelo estudante tem as pastas `frontend/` e `backend/`. No Flask, templates e estáticos costumam ficar dentro do pacote da aplicação.

## Decisão
Os templates Jinja2 e os arquivos estáticos ficam em `frontend/templates` e `frontend/static`; o pacote Python fica em `backend/app`. A *application factory* configura `Flask(__name__, template_folder=<raiz>/frontend/templates, static_folder=<raiz>/frontend/static)`.

## Consequências
- (+) A separação entre front-end e back-end fica visível para avaliadores e recrutadores.
- (+) Os protótipos HTML de `prototypes/` podem evoluir naturalmente para `frontend/templates`.
- (−) Pequeno desvio da convenção do Flask, documentado aqui e no README.
