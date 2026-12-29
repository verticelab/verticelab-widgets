# verticelab-widgets

Definições dos widgets da loja do VerticeLab. Este repositório guarda só o que cada widget é e como configurá-lo. O código que desenha os widgets fica no próprio VerticeLab.

Endereço público do projeto: https://www.hadestech.com.br/verticelab

## Como funciona

1. Cada widget é uma pasta em `fontes/widgets/<id>/` com um arquivo `widget.yaml`.
2. Um script (`gerar.py`) valida os arquivos e gera `catalogo-widgets.json`, que o VerticeLab lê.
3. Não entra HTML, JavaScript nem iframe de terceiros. Chaves e tokens não ficam aqui: o widget só lista o nome da credencial, e o valor fica no módulo de chaves e credenciais do VerticeLab.

Regras completas: [loja.md](loja.md).

## Widgets incluídos

| Widget | O que faz | Precisa de |
|---|---|---|
| Previsão do tempo | Clima atual e previsão para a cidade escolhida. | Dados do Open-Meteo, sem chave (atribuição obrigatória) |
| Bloco de notas | Notas de texto com título, guardadas por conta. | Nada |
| Status dos serviços | Estado dos serviços e apps do servidor. | Nada |
| Relógio e data | Mostra hora, data e fuso do servidor, com opção de 24 horas. | Nada |
| Contagem regressiva | Mostra quantos dias faltam até uma data marcada, com o nome do evento. | Nada |
| Links rápidos | Atalhos para endereços que a pessoa escolhe. | Nada |
| Imagem | Mostra uma imagem enviada pela pessoa, com legenda opcional. | Nada |
| Lista de tarefas | Checklist simples, guardado por conta. | Nada |
| Temporizador Pomodoro | Timer simples ou sequência de foco e pausa (padrão 25 e 5 minutos). | Nada |
| Alertas recentes | Últimos alertas do histórico e do ntfy (padrão 5). | Nada |

Fotos dos widgets ainda não foram incluídas. Serão tiradas da tela real com uma API simulada, sem IP, domínio ou dados do servidor.

## Formato do arquivo `widget.yaml`

```yaml
id: relogio                 # igual ao nome da pasta, em kebab-case
nome: Relógio e data
descricao: Hora, data e fuso do servidor.
categoria: tempo            # tempo, navegacao, midia, produtividade, sistema, outro
origem: Homarr              # Homarr, Elfsight ou próprio
licenca_inspiracao: Apache-2.0
tipo: clock                  # um dos tipos que o VerticeLab desenha (lista em gerar.py)
tamanho:
  largura: 2
  altura: 1
parametros:                 # campo, tipo (texto, numero, booleano, data, lista, arquivo), padrao, obrigatorio
  - campo: formato24h
    tipo: booleano
    padrao: true
    obrigatorio: false
credenciais: []             # só os nomes, nunca os valores
atualizacao_segundos: 1     # intervalo, quando houver dado externo
fonte_externa: null         # url e atribuicao, quando a fonte exigir
```

Campos obrigatórios: `id`, `nome`, `descricao`, `categoria`, `origem`, `tipo` e `tamanho`.

## Como criar um widget novo

1. Copie `fontes/widgets/modelo.yaml` para `fontes/widgets/<id>/widget.yaml` e preencha os campos.
2. Confira que a pasta tem o mesmo nome do `id`.
3. Rode o validador:

   ```bash
   python3 gerar.py
   ```

   Ele aponta campos faltando, `id` repetido e `origem` inválida. Se tudo estiver certo, gera `catalogo-widgets.json`.
4. O `tipo` precisa ser um dos tipos que o VerticeLab desenha. O validador confere a lista. Um tipo novo exige código no VerticeLab (componente em `frontend/src/components/widgets`, tipo em `app/home_widgets.py`, entrada em `KINDS`).
5. Abra um PR com o título começando por `[Widget]`.

## Versões

`catalogo-widgets.json` é gerado. Não edite à mão.
