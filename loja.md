# Loja de widgets: regras

- Cada widget é uma pasta em `fontes/widgets/<id>/` com `widget.yaml` e, opcionalmente, `previa.png`.
- Formato YAML, para o mesmo padrão dos apps no GitOps. Copiar `modelo.yaml` para criar um widget novo.
- Versionado no GitOps junto com os apps: o VerticeLab lê a pasta `widgets/` do repositório de GitOps e aplica pelo mesmo fluxo dos apps (a combinar com a W1).
- Este repositório só guarda definições. Código de widget fica no VerticeLab (componente, backend e entrada em `KINDS`).
- Nada de HTML, JavaScript, iframe ou código de terceiros nas definições.
- Chave ou token nunca entra aqui. Ficam no módulo de chaves e credenciais do VerticeLab, pelo nome listado em `credenciais`.
- Dado externo é buscado pelo backend do VerticeLab. Quando a fonte exigir atribuição, preencher `fonte_externa.atribuicao`.
- `catalogo-widgets.json` é gerado por `gerar.py`. Não editar à mão.
- Origem obrigatória em cada widget: "Homarr", "Elfsight" ou "próprio", com a licença da inspiração.
