"""Núcleo do ARA 914 — Interpretabilidade.

Modelo de BRINQUEDO rotulado: dados sintéticos gerados por fórmula conhecida,
regressão linear e árvore de decisão treinadas só com a stdlib. Serve para
mostrar COMO explicar um modelo simples (coeficientes, importância por
permutação, contribuição local por atributo) — não prevê nada do mundo real
e não deve ser usado para decidir sobre pessoas.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

ATRIBUTOS = ["renda_mensal_k", "anos_emprego", "divida_ratio", "idade"]
# Coeficientes "verdadeiros" da fórmula que gera os dados sintéticos.
COEF_VERDADEIROS = {"renda_mensal_k": 6.0, "anos_emprego": 2.5,
                    "divida_ratio": -35.0, "idade": 0.15}
INTERCEPTO_VERDADEIRO = 20.0
LIMIAR_APROVACAO = 70.0


@dataclass
class Amostra:
    atributos: dict[str, float]
    alvo: float  # "pontuação" sintética 0..~130


def gerar_dados(n: int = 240, seed: int = 914) -> list[Amostra]:
    """Dados sintéticos determinísticos (seed fixa), fórmula conhecida."""
    rng = random.Random(seed)
    dados = []
    for _ in range(n):
        x = {
            "renda_mensal_k": round(rng.uniform(1.5, 15.0), 3),
            "anos_emprego": round(rng.uniform(0.0, 20.0), 3),
            "divida_ratio": round(rng.uniform(0.0, 0.9), 3),
            "idade": float(rng.randint(21, 65)),
        }
        ruido = rng.gauss(0.0, 3.0)
        alvo = INTERCEPTO_VERDADEIRO + sum(
            COEF_VERDADEIROS[a] * x[a] for a in ATRIBUTOS) + ruido
        dados.append(Amostra(x, round(alvo, 4)))
    return dados


def dividir(dados: list[Amostra], fracao_teste: float = 0.25,
            seed: int = 7) -> tuple[list[Amostra], list[Amostra]]:
    indices = list(range(len(dados)))
    random.Random(seed).shuffle(indices)
    corte = int(len(dados) * (1 - fracao_teste))
    treino = [dados[i] for i in indices[:corte]]
    teste = [dados[i] for i in indices[corte:]]
    return treino, teste


# --- Regressão linear por equações normais (eliminação gaussiana) ---

def _resolver_sistema(matriz: list[list[float]], vetor: list[float]) -> list[float]:
    n = len(vetor)
    aug = [linha[:] + [vetor[i]] for i, linha in enumerate(matriz)]
    for col in range(n):
        pivo = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivo][col]) < 1e-12:
            raise ValueError("sistema singular")
        aug[col], aug[pivo] = aug[pivo], aug[col]
        for r in range(n):
            if r != col:
                fator = aug[r][col] / aug[col][col]
                for c in range(col, n + 1):
                    aug[r][c] -= fator * aug[col][c]
    return [aug[i][n] / aug[i][i] for i in range(n)]


@dataclass
class RegressaoLinear:
    intercepto: float = 0.0
    coeficientes: dict[str, float] = field(default_factory=dict)
    medias: dict[str, float] = field(default_factory=dict)

    def treinar(self, dados: list[Amostra]) -> "RegressaoLinear":
        p = len(ATRIBUTOS) + 1
        xtx = [[0.0] * p for _ in range(p)]
        xty = [0.0] * p
        for am in dados:
            linha = [1.0] + [am.atributos[a] for a in ATRIBUTOS]
            for i in range(p):
                xty[i] += linha[i] * am.alvo
                for j in range(p):
                    xtx[i][j] += linha[i] * linha[j]
        beta = _resolver_sistema(xtx, xty)
        self.intercepto = beta[0]
        self.coeficientes = {a: beta[i + 1] for i, a in enumerate(ATRIBUTOS)}
        self.medias = {a: sum(am.atributos[a] for am in dados) / len(dados)
                       for a in ATRIBUTOS}
        return self

    def prever(self, atributos: dict[str, float]) -> float:
        return self.intercepto + sum(
            self.coeficientes[a] * atributos[a] for a in ATRIBUTOS)

    def explicar_local(self, atributos: dict[str, float]) -> dict:
        """Decompõe a previsão: base (pessoa média) + contribuição de cada
        atributo em relação à média do treino. Soma exata = previsão."""
        base = self.prever(self.medias)
        contribuicoes = {
            a: self.coeficientes[a] * (atributos[a] - self.medias[a])
            for a in ATRIBUTOS
        }
        previsao = self.prever(atributos)
        return {
            "previsao": round(previsao, 4),
            "base_media": round(base, 4),
            "contribuicoes": {a: round(c, 4) for a, c in contribuicoes.items()},
            "soma_confere": abs(base + sum(contribuicoes.values()) - previsao) < 1e-9,
            "aprovado_brinquedo": previsao >= LIMIAR_APROVACAO,
            "limiar": LIMIAR_APROVACAO,
        }


def r2(modelo: RegressaoLinear, dados: list[Amostra]) -> float:
    media = sum(am.alvo for am in dados) / len(dados)
    ss_tot = sum((am.alvo - media) ** 2 for am in dados)
    ss_res = sum((am.alvo - modelo.prever(am.atributos)) ** 2 for am in dados)
    return 1.0 - ss_res / ss_tot


def importancia_permutacao(modelo: RegressaoLinear, dados: list[Amostra],
                           repeticoes: int = 8, seed: int = 42) -> dict[str, float]:
    """Queda média do R² ao embaralhar cada atributo (seed fixa)."""
    base = r2(modelo, dados)
    rng = random.Random(seed)
    importancia = {}
    for atributo in ATRIBUTOS:
        quedas = []
        for _ in range(repeticoes):
            valores = [am.atributos[atributo] for am in dados]
            rng.shuffle(valores)
            embaralhados = [
                Amostra({**am.atributos, atributo: valores[i]}, am.alvo)
                for i, am in enumerate(dados)
            ]
            quedas.append(base - r2(modelo, embaralhados))
        importancia[atributo] = round(sum(quedas) / len(quedas), 4)
    return importancia


# --- Árvore de decisão (classificação aprovado/não, profundidade ≤ 3) ---

@dataclass
class No:
    atributo: str | None = None
    limiar: float = 0.0
    esquerda: "No | None" = None
    direita: "No | None" = None
    rotulo: bool = False
    amostras: int = 0


def _impureza_gini(rotulos: list[bool]) -> float:
    if not rotulos:
        return 0.0
    p = sum(rotulos) / len(rotulos)
    return 2 * p * (1 - p)


def treinar_arvore(dados: list[Amostra], profundidade_max: int = 3,
                   min_amostras: int = 12) -> No:
    rotulos = [am.alvo >= LIMIAR_APROVACAO for am in dados]
    no = No(rotulo=sum(rotulos) * 2 >= len(rotulos), amostras=len(dados))
    if (profundidade_max == 0 or len(dados) < 2 * min_amostras
            or all(r == rotulos[0] for r in rotulos)):
        return no
    melhor: tuple[float, str, float] | None = None
    for atributo in ATRIBUTOS:
        valores = sorted({am.atributos[atributo] for am in dados})
        candidatos = [(valores[i] + valores[i + 1]) / 2
                      for i in range(0, len(valores) - 1, max(1, len(valores) // 24))]
        for limiar in candidatos:
            esq = [r for am, r in zip(dados, rotulos) if am.atributos[atributo] <= limiar]
            dir_ = [r for am, r in zip(dados, rotulos) if am.atributos[atributo] > limiar]
            if len(esq) < min_amostras or len(dir_) < min_amostras:
                continue
            imp = (len(esq) * _impureza_gini(esq) + len(dir_) * _impureza_gini(dir_)) / len(dados)
            if melhor is None or imp < melhor[0]:
                melhor = (imp, atributo, limiar)
    if melhor is None:
        return no
    _, atributo, limiar = melhor
    esq = [am for am in dados if am.atributos[atributo] <= limiar]
    dir_ = [am for am in dados if am.atributos[atributo] > limiar]
    no.atributo, no.limiar = atributo, round(limiar, 4)
    no.esquerda = treinar_arvore(esq, profundidade_max - 1, min_amostras)
    no.direita = treinar_arvore(dir_, profundidade_max - 1, min_amostras)
    return no


def caminho_arvore(no: No, atributos: dict[str, float]) -> tuple[bool, list[str]]:
    """Devolve o rótulo e a trilha de decisões (a explicação da árvore)."""
    trilha: list[str] = []
    atual = no
    while atual.atributo is not None:
        valor = atributos[atual.atributo]
        if valor <= atual.limiar:
            trilha.append(f"{atual.atributo} = {valor:g} ≤ {atual.limiar:g} → esquerda")
            atual = atual.esquerda  # type: ignore[assignment]
        else:
            trilha.append(f"{atual.atributo} = {valor:g} > {atual.limiar:g} → direita")
            atual = atual.direita  # type: ignore[assignment]
    trilha.append(f"folha com {atual.amostras} amostras → "
                  f"{'aprovado' if atual.rotulo else 'não aprovado'} (brinquedo)")
    return atual.rotulo, trilha


def acuracia_arvore(no: No, dados: list[Amostra]) -> float:
    acertos = sum(
        caminho_arvore(no, am.atributos)[0] == (am.alvo >= LIMIAR_APROVACAO)
        for am in dados)
    return round(acertos / len(dados), 4)


PESSOA_DEMO = {"renda_mensal_k": 9.0, "anos_emprego": 6.0,
               "divida_ratio": 0.25, "idade": 38.0}


def executar_demo() -> dict:
    dados = gerar_dados()
    treino, teste = dividir(dados)
    modelo = RegressaoLinear().treinar(treino)
    arvore = treinar_arvore(treino)
    rotulo, trilha = caminho_arvore(arvore, PESSOA_DEMO)
    return {
        "amostras": len(dados), "treino": len(treino), "teste": len(teste),
        "intercepto": round(modelo.intercepto, 4),
        "coeficientes": {a: round(modelo.coeficientes[a], 4) for a in ATRIBUTOS},
        "coeficientes_verdadeiros": COEF_VERDADEIROS,
        "r2_teste": round(r2(modelo, teste), 4),
        "importancia_permutacao": importancia_permutacao(modelo, teste),
        "acuracia_arvore_teste": acuracia_arvore(arvore, teste),
        "pessoa_demo": PESSOA_DEMO,
        "explicacao_local": modelo.explicar_local(PESSOA_DEMO),
        "arvore_rotulo": rotulo,
        "arvore_trilha": trilha,
        "aviso": ("Modelo de brinquedo com dados sintéticos de fórmula conhecida; "
                  "não prevê nada do mundo real nem deve decidir sobre pessoas."),
    }
