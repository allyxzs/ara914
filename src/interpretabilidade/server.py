"""Servidor local do ARA 914 — só 127.0.0.1:9140, stdlib."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import __version__
from .core import (ATRIBUTOS, RegressaoLinear, caminho_arvore, dividir,
                   executar_demo, gerar_dados, treinar_arvore)
from .web import PAGINA

PORTA = 9140

_dados = gerar_dados()
_treino, _teste = dividir(_dados)
_MODELO = RegressaoLinear().treinar(_treino)
_ARVORE = treinar_arvore(_treino)


def explicar(atributos: dict) -> dict:
    limpos = {a: float(atributos[a]) for a in ATRIBUTOS}
    rotulo, trilha = caminho_arvore(_ARVORE, limpos)
    return {
        "atributos": limpos,
        "explicacao_local": _MODELO.explicar_local(limpos),
        "arvore_rotulo": rotulo,
        "arvore_trilha": trilha,
        "aviso": "Modelo de brinquedo com dados sintéticos; não decide sobre pessoas.",
    }


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, valor: dict, status: int = 200) -> None:
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self) -> None:  # noqa: N802 (API do http.server)
        if self.path == "/":
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/api/health":
            self._json({"ok": True, "agente": "ara914",
                        "versao": __version__, "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(executar_demo())
        else:
            self._json({"erro": "não encontrado"}, 404)

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/api/explicar":
            self._json({"erro": "não encontrado"}, 404)
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
            self._json(explicar(corpo["atributos"]))
        except (ValueError, KeyError, TypeError) as exc:
            self._json({"erro": f"atributos inválidos: {exc}"}, 400)

    def log_message(self, *args) -> None:  # silêncio no terminal
        pass


def servir(porta: int = PORTA) -> None:
    servidor = ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)
    print(f"ARA 914 — microscópio em http://127.0.0.1:{porta} (só localhost)")
    servidor.serve_forever()
