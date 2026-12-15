#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (820x460) — microscópio de latão
com dados reais da demo (previsão 85,8; R² 0,9881)."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def fonte(tam, negrito=False):
    return ImageFont.truetype(SERIF_B if negrito else SERIF, tam)


def cena(fase):
    img = Image.new("RGB", (820, 460), (230, 220, 192))
    d = ImageDraw.Draw(img)
    for y in range(460):
        t = y / 460
        d.line([(0, y), (820, y)], fill=(int(244 - 26 * t), int(238 - 34 * t), int(221 - 56 * t)))
    d.rectangle([0, 404, 820, 460], fill=(122, 90, 52))
    d.line([(0, 404), (820, 404)], fill=(90, 64, 34), width=3)
    d.text((410, 32), "ARA 914 — Interpretabilidade", font=fonte(27, True),
           fill=(58, 44, 24), anchor="mm")
    d.text((410, 62), "modelo de brinquedo rotulado · dados sintéticos",
           font=fonte(15), fill=(107, 88, 54), anchor="mm")
    # microscópio (esquerda)
    d.rounded_rectangle([96, 84, 168, 112], 8, fill=(40, 36, 28))          # ocular
    d.polygon([(118, 110), (162, 110), (196, 238), (152, 238)],
              fill=(201, 161, 59), outline=(109, 83, 32))                  # tubo
    d.polygon([(156, 238), (196, 238), (188, 276), (164, 276)],
              fill=(169, 134, 62), outline=(109, 83, 32))                  # objetiva
    d.rounded_rectangle([232, 120, 258, 330], 12, fill=(169, 134, 62),
                        outline=(109, 83, 32), width=2)                    # braço
    foco_y = 168 + int(7 * math.sin(fase))
    d.ellipse([258, foco_y - 27, 312, foco_y + 27], fill=(217, 180, 92),
              outline=(109, 83, 32), width=3)                              # botão de foco
    a = fase
    d.line([(285, foco_y), (285 + 20 * math.cos(a), foco_y + 20 * math.sin(a))],
           fill=(109, 83, 32), width=4)
    d.rectangle([70, 292, 300, 314], fill=(44, 40, 32))                    # mesa
    d.rounded_rectangle([108, 280, 268, 294], 3, fill=(205, 230, 236),
                        outline=(143, 179, 189), width=2)                  # lâmina
    d.ellipse([168, 282, 208, 292], fill=(176, 58, 46))                    # amostra
    d.ellipse([146, 330, 218, 388], fill=(240, 244, 238),
              outline=(138, 106, 47), width=4)                             # espelho
    d.rounded_rectangle([76, 388, 300, 420], 9, fill=(109, 83, 32),
                        outline=(74, 58, 20), width=3)                     # base
    # campo de visão (direita)
    cx, cy, r = 572, 238, 148
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(253, 246, 221),
              outline=(109, 83, 32), width=10)
    d.ellipse([cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16],
              outline=(203, 184, 127), width=3)
    # células decorativas determinísticas
    for i in range(14):
        ang = i * 2.39996
        dist = 34 + (i * 53) % 92
        x, y = cx + dist * math.cos(ang), cy + dist * math.sin(ang)
        raio = 7 + (i * 7) % 9
        d.ellipse([x - raio, y - raio, x + raio, y + raio],
                  outline=(228, 210, 168), width=2)
    d.text((cx, cy - 44), "85,8", font=fonte(56, True), fill=(74, 58, 20), anchor="mm")
    d.text((cx, cy + 2), "APROVADO (BRINQUEDO)", font=fonte(14, True),
           fill=(46, 125, 79), anchor="mm")
    d.text((cx, cy + 34), "base média 83,1 · limiar 70", font=fonte(14),
           fill=(107, 88, 54), anchor="mm")
    d.text((cx, cy + 64), "renda +4,2 · dívida +7,5", font=fonte(13),
           fill=(107, 88, 54), anchor="mm")
    d.text((cx, cy + 86), "emprego −8,2 · idade −0,9", font=fonte(13),
           fill=(107, 88, 54), anchor="mm")
    d.text((410, 442), "R² no teste 0,9881 · importância: renda 1,4998 · 127.0.0.1:9140",
           font=fonte(14), fill=(243, 227, 186), anchor="mm")
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(0.6).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(i / 11 * 2 * math.pi) for i in range(12)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("print.png e demo.gif gerados")


if __name__ == "__main__":
    main()
