import json
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from interpretabilidade.cli import grafico_svg
from interpretabilidade.core import (ATRIBUTOS, COEF_VERDADEIROS, PESSOA_DEMO,
                                     RegressaoLinear, acuracia_arvore,
                                     caminho_arvore, dividir, executar_demo,
                                     gerar_dados, importancia_permutacao, r2,
                                     treinar_arvore)
from interpretabilidade.server import Manipulador, explicar


class TestDemo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.demo = executar_demo()

    def test_valores_chave(self):
        d = self.demo
        self.assertEqual((d["amostras"], d["treino"], d["teste"]), (240, 180, 60))
        self.assertAlmostEqual(d["r2_teste"], 0.9881, places=4)
        self.assertAlmostEqual(d["acuracia_arvore_teste"], 0.8667, places=4)
        self.assertAlmostEqual(d["explicacao_local"]["previsao"], 85.7961, places=4)
        self.assertTrue(d["explicacao_local"]["aprovado_brinquedo"])

    def test_coeficientes_recuperam_formula(self):
        for atributo in ATRIBUTOS:
            self.assertAlmostEqual(
                self.demo["coeficientes"][atributo],
                COEF_VERDADEIROS[atributo], delta=0.6, msg=atributo)

    def test_importancia_ordenada_pela_formula(self):
        imp = self.demo["importancia_permutacao"]
        self.assertGreater(imp["renda_mensal_k"], imp["anos_emprego"])
        self.assertGreater(imp["anos_emprego"], imp["divida_ratio"])
        self.assertGreater(imp["divida_ratio"], imp["idade"])
        self.assertAlmostEqual(imp["renda_mensal_k"], 1.4998, places=4)

    def test_contribuicoes_somam_a_previsao(self):
        e = self.demo["explicacao_local"]
        self.assertTrue(e["soma_confere"])
        self.assertAlmostEqual(
            e["base_media"] + sum(e["contribuicoes"].values()),
            e["previsao"], places=3)

    def test_trilha_arvore(self):
        self.assertEqual(len(self.demo["arvore_trilha"]), 4)
        self.assertIn("renda_mensal_k", self.demo["arvore_trilha"][0])
        self.assertTrue(self.demo["arvore_rotulo"])


class TestNucleo(unittest.TestCase):
    def test_dados_deterministicos(self):
        a, b = gerar_dados(), gerar_dados()
        self.assertEqual([x.alvo for x in a], [x.alvo for x in b])

    def test_regressao_exata_sem_ruido(self):
        dados = gerar_dados(60)
        modelo = RegressaoLinear().treinar(dados)
        self.assertGreater(r2(modelo, dados), 0.98)

    def test_permutacao_deterministica(self):
        treino, teste = dividir(gerar_dados())
        modelo = RegressaoLinear().treinar(treino)
        self.assertEqual(importancia_permutacao(modelo, teste),
                         importancia_permutacao(modelo, teste))

    def test_arvore_explica_e_acerta_melhor_que_chute(self):
        treino, teste = dividir(gerar_dados())
        arvore = treinar_arvore(treino)
        rotulo, trilha = caminho_arvore(arvore, PESSOA_DEMO)
        self.assertIsInstance(rotulo, bool)
        self.assertGreater(acuracia_arvore(arvore, teste), 0.75)
        self.assertIn("folha", trilha[-1])

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("1.4998", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manipulador)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return json.loads(r.read())

    def test_health_e_demo(self):
        health = self._get("/api/health")
        self.assertTrue(health["ok"])
        self.assertEqual(health["porta"], 9140)
        demo = self._get("/api/demo")
        self.assertAlmostEqual(demo["r2_teste"], 0.9881, places=4)

    def test_explicar_via_post(self):
        corpo = json.dumps({"atributos": PESSOA_DEMO}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/explicar", data=corpo,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            resposta = json.loads(r.read())
        self.assertAlmostEqual(
            resposta["explicacao_local"]["previsao"], 85.7961, places=4)
        self.assertEqual(resposta, explicar(PESSOA_DEMO))


if __name__ == "__main__":
    unittest.main()
