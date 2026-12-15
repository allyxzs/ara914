# ARA 914 — Interpretabilidade

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo do ARA 914 — microscópio de latão">

> **Coloque a decisão na lâmina e veja, atributo por atributo, por que o modelo decidiu o que decidiu.**

Ferramenta **local e privada** (Python 3.12, só stdlib) que treina dois
modelos simples e interpretáveis — **regressão linear** (equações normais com
eliminação gaussiana própria) e **árvore de decisão** (Gini, profundidade ≤ 3)
— e explica as decisões de três jeitos: **coeficientes**, **importância por
permutação** (queda do R² ao embaralhar cada atributo, seed fixa) e
**explicação local** (base da pessoa média + contribuição de cada atributo,
somando exatamente a previsão), além da **trilha de decisões da árvore**.

> 🔬 **Honestidade:** é um **modelo de brinquedo rotulado**. Os dados são
> sintéticos, gerados por fórmula conhecida (renda, anos de emprego, dívida
> e idade → uma "pontuação" inventada, com ruído). Ele mostra *como*
> explicar um modelo simples — **não prevê nada do mundo real e não deve ser
> usado para decidir sobre pessoas**.

![print do microscópio](assets/print.png)

## A demo, com valores conferidos

`./bin/ara914 demo` — 240 amostras sintéticas (180 treino / 60 teste):

- Regressão: intercepto **18,2938**, **R² no teste 0,9881**; coeficientes
  recuperados ≈ fórmula verdadeira (renda 5,9609 ≈ 6,0; emprego 2,4926 ≈ 2,5;
  dívida −35,3725 ≈ −35,0; idade 0,2037 ≈ 0,15).
- Importância por permutação: **renda_mensal_k 1,4998** > anos_emprego
  0,4874 > divida_ratio 0,1782 > idade 0,0154.
- Árvore de decisão: acurácia no teste **0,8667**.
- Pessoa da demo (renda 9 mil, 6 anos de emprego, dívida 0,25, 38 anos):
  previsão **85,7961** = base média 83,0917 + renda **+4,2437** + emprego
  **−8,1817** + dívida **+7,4980** + idade **−0,8557** → aprovado no
  brinquedo (limiar 70). Trilha da árvore: `renda > 6,5315 → emprego > 5,096
  → dívida ≤ 0,753 → folha com 66 amostras`.

![gráfico de importância por permutação](assets/grafico.svg)

## Como rodar

Requer Python 3.12+. Sem dependências externas.

```sh
./bin/ara914 demo                        # treina e explica a pessoa da demo
./bin/ara914 explicar exemplo/pessoa.json
./bin/ara914 grafico assets/grafico.svg  # regenera o gráfico (determinístico)
./bin/ara914 serve                       # http://127.0.0.1:9140
```

## Interface web — o microscópio de latão

`./bin/ara914 serve` sobe em **http://127.0.0.1:9140** (só localhost):
microscópio de latão com tubo, objetiva, botão de foco que gira, lâmina com a
amostra e campo de visão circular mostrando a previsão; sliders de atributos
reexaminam na hora, com barras de contribuição, trilha da árvore e
importância global. HTML/CSS/JS inline, sem CDN nem fonte externa.

## API JSON local

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara914","versao":"1.0.0","porta":9140}` |
| `GET /api/demo` | métricas, coeficientes, importância, explicação e trilha |
| `POST /api/explicar` | `{"atributos": {...}}` → explicação local + trilha da árvore |

## Testes

```sh
make test    # python3 -m unittest discover -s tests (12 testes)
make check   # testes + gráfico byte a byte + demo
```

Cobrem valores-chave da demo, recuperação dos coeficientes verdadeiros,
ordem da importância, soma exata das contribuições, determinismo (seeds
fixas) e a API local.

## Privacidade

Tudo roda na sua máquina, com dados sintéticos gerados localmente: sem
nuvem, sem rede externa; servidor apenas em `127.0.0.1:9140`.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
