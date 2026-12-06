"""Teste mínimo do Wil3D em modo vídeo (540p15): reproduz a imagem duplicada?"""
import sys
from p83 import *  # noqa: F401,F403
from sec_b4 import Wil3D


class TW(C83):
    CANTO = False

    def corpo(self):
        rel = Rel(self)
        w3 = Wil3D("principal", rel, 901)
        w3.set_z_index(-5)
        self.add(w3)
        rel.liga()
        self.wait(4.0)
