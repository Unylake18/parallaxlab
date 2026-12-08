"""Fundo oficial da Física II · Oscilações e Ondas (opção 43 "fio de luz").

Azul-petróleo com retícula de osciloscópio (passo 1 u do Manim = 120 px em 1080p, origem no centro),
parado na câmera. Nada animado: é só `camera.background_image`.

Uso, no construct() da cena:
    from assets.fisica2.fundo import aplicar_fundo_fisica2   (ou com sys.path apontando para assets/fisica2)
    aplicar_fundo_fisica2(self)
"""
from pathlib import Path

from manim import config

AQUI = Path(__file__).resolve().parent


def arquivo_fundo_fisica2():
    """PNG da resolução do render: 1920×1080 para ≥ 1080p, 960×540 para o preview."""
    nome = "fundo_fisica2_1920x1080.png" if config.pixel_height >= 1080 else "fundo_fisica2_960x540.png"
    return AQUI / nome


def aplicar_fundo_fisica2(scene):
    scene.camera.background_image = str(arquivo_fundo_fisica2())
    scene.camera.init_background()
