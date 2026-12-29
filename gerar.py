#!/usr/bin/env python3
"""Valida fontes/widgets/*/widget.yaml e gera catalogo-widgets.json."""
import json, pathlib, sys
import yaml

RAIZ = pathlib.Path(__file__).resolve().parent
OBRIGATORIOS = ["id", "nome", "descricao", "categoria", "origem", "tipo", "tamanho"]
ORIGENS = {"Homarr", "Elfsight", "próprio"}
# Tipos que o VerticeLab sabe desenhar (KINDS em HomeWidgets.svelte).
TIPOS = {"weather", "notes", "clock", "countdown", "feed", "minecraft", "trello", "uptime-kuma",
         "calendar", "github", "link", "tasks", "pomodoro", "image", "alerts", "rates", "qrcode",
         "vikunja", "status"}

def main():
    widgets, erros, ids = [], [], set()
    for arquivo in sorted((RAIZ / "fontes" / "widgets").glob("*/widget.yaml")):
        dados = yaml.safe_load(arquivo.read_text(encoding="utf-8")) or {}
        pasta = arquivo.parent.name
        for campo in OBRIGATORIOS:
            if campo not in dados:
                erros.append(f"{pasta}: falta '{campo}'")
        if dados.get("id") != pasta:
            erros.append(f"{pasta}: id não bate com a pasta")
        if dados.get("id") in ids:
            erros.append(f"{pasta}: id repetido")
        if dados.get("origem") not in ORIGENS:
            erros.append(f"{pasta}: origem inválida")
        if dados.get("tipo") not in TIPOS:
            erros.append(f"{pasta}: tipo {dados.get('tipo')!r} não existe no VerticeLab")
        ids.add(dados.get("id"))
        widgets.append(dados)
    if erros:
        print("\n".join(erros))
        return 1
    saida = {"versao": 1, "widgets": widgets}
    (RAIZ / "catalogo-widgets.json").write_text(
        json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(widgets)} widgets válidos")
    return 0

if __name__ == "__main__":
    sys.exit(main())
