"""CLI do ARA 914 — demo, explicar, grafico, serve."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from . import __version__
from .core import ATRIBUTOS, executar_demo
from .server import explicar, servir

AJUDA = """ARA 914 — Interpretabilidade (local e privado)
Modelo de brinquedo com dados sintéticos — não decide sobre pessoas.

Uso:
  ara914 demo                      treina e explica a pessoa da demo
  ara914 explicar <pessoa.json>    explica atributos {renda_mensal_k, anos_emprego, divida_ratio, idade}
  ara914 grafico [arquivo.svg]     importância por permutação em SVG
  ara914 serve                     interface web em http://127.0.0.1:9140
  ara914 --version | --help"""


def grafico_svg() -> str:
    demo = executar_demo()
    imp = demo["importancia_permutacao"]
    maximo = max(imp.values()) or 1.0
    linhas = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="820" height="360" viewBox="0 0 820 360">',
        '<rect width="820" height="360" fill="#f7f1e3"/>',
        '<text x="410" y="38" text-anchor="middle" font-family="Georgia,serif" '
        'font-size="21" fill="#3a2c18">ARA 914 — importância por permutação (queda do R²)</text>',
        '<text x="410" y="62" text-anchor="middle" font-family="Georgia,serif" '
        'font-size="13" fill="#6b5836">modelo de brinquedo, dados sintéticos, seed fixa</text>',
    ]
    for i, atributo in enumerate(ATRIBUTOS):
        y = 96 + i * 58
        largura = int(imp[atributo] / maximo * 470)
        linhas.append(f'<text x="238" y="{y + 19}" text-anchor="end" '
                      f'font-family="Georgia,serif" font-size="15" fill="#3a2c18">{atributo}</text>')
        linhas.append(f'<rect x="250" y="{y}" width="{largura}" height="26" fill="#8a6a2f"/>')
        linhas.append(f'<text x="{258 + largura}" y="{y + 19}" '
                      f'font-family="Georgia,serif" font-size="15" fill="#3a2c18">{imp[atributo]:.4f}</text>')
    linhas.append('<text x="410" y="340" text-anchor="middle" font-family="Georgia,serif" '
                  'font-size="12" fill="#6b5836">embaralhar renda_mensal_k derruba o R² em '
                  f'{imp["renda_mensal_k"]:.4f} — é o atributo que o brinquedo mais usa</text>')
    linhas.append("</svg>")
    return "\n".join(linhas) + "\n"


def cmd_demo() -> int:
    d = executar_demo()
    print("ARA 914 — Interpretabilidade · demo (modelo de brinquedo, dados sintéticos)")
    print(f"amostras: {d['amostras']} ({d['treino']} treino / {d['teste']} teste)")
    print(f"regressão: intercepto {d['intercepto']} · R² no teste {d['r2_teste']}")
    for atributo in ATRIBUTOS:
        print(f"  {atributo}: coeficiente {d['coeficientes'][atributo]} "
              f"(verdadeiro {d['coeficientes_verdadeiros'][atributo]}) · "
              f"importância {d['importancia_permutacao'][atributo]}")
    print(f"árvore de decisão: acurácia no teste {d['acuracia_arvore_teste']}")
    e = d["explicacao_local"]
    print(f"\npessoa da demo {d['pessoa_demo']}")
    print(f"  previsão {e['previsao']} (base média {e['base_media']}, limiar {e['limiar']}) "
          f"→ {'aprovado' if e['aprovado_brinquedo'] else 'não aprovado'} (brinquedo)")
    for atributo, contribuicao in e["contribuicoes"].items():
        print(f"  contribuição de {atributo}: {contribuicao:+.4f}")
    print("  trilha da árvore:")
    for passo in d["arvore_trilha"]:
        print(f"    {passo}")
    print("\n" + d["aviso"])
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("--help", "-h", "ajuda"):
        print(AJUDA)
        return 0
    comando = args[0]
    if comando == "--version":
        print("ara914", __version__)
        return 0
    if comando == "demo":
        return cmd_demo()
    if comando == "explicar":
        if len(args) < 2:
            print("uso: ara914 explicar <pessoa.json>", file=sys.stderr)
            return 1
        atributos = json.loads(Path(args[1]).read_text(encoding="utf-8"))
        print(json.dumps(explicar(atributos), indent=2, ensure_ascii=False))
        return 0
    if comando == "grafico":
        destino = args[1] if len(args) > 1 else "assets/grafico.svg"
        Path(destino).write_text(grafico_svg(), encoding="utf-8")
        print("gráfico escrito em", destino)
        return 0
    if comando == "serve":
        servir()
        return 0
    print(f'comando desconhecido "{comando}" (veja --help)', file=sys.stderr)
    return 1
