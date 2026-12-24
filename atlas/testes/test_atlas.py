"""Testes das regras do atlas (só biblioteca padrão).

Uso: python -m unittest atlas/testes/test_atlas.py   (ou: uv run python -m unittest ...)
"""
import copy
import sys
import unittest
from pathlib import Path

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("atlas_build", Path(__file__).resolve().parents[1] / "atlas.py")
atlas = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(atlas)
_pacote = sys.modules.get("atlas")
sys.modules["atlas"] = atlas  # o marcar.py faz "import atlas"
_spec_m = importlib.util.spec_from_file_location("marcar", Path(__file__).resolve().parents[1] / "marcar.py")
marcar = importlib.util.module_from_spec(_spec_m)
_spec_m.loader.exec_module(marcar)
if _pacote:
    sys.modules["atlas"] = _pacote
else:
    del sys.modules["atlas"]


def mundo():
    """Atlas mínimo: uma disciplina (C3), um módulo 3.1 com dois vídeos de teoria e um exercício."""
    mod = {"id": "10.1", "name": "Campos", "novo": False, "disp": "3.1", "f": {},
           "topics": ["campos vetoriais;", "rotacional;", "divergente."]}
    data = {"discs": [{"key": "d10", "num": 3, "name": "Cálculo III", "intro": [], "ordem": "",
                       "blocks": [{"name": "B", "ids": ["10.1"]}], "mods": [mod]}],
            "vids": [{"id": "yt_0026", "t": "Campos", "m": "10.1", "s": "entregue", "n": "", "serie": "Cálculo III",
                      "k": "longo", "c": ["#0"], "a": "C3-3.1-T1"}]}
    plans = {"d10": {"3.1": {"t": [{"t": "Campos", "d": ["Campos vetoriais"], "a": "C3-3.1-T1", "ok": "yt_0026"},
                                   {"t": "Rotacional", "d": ["Rotacional"], "a": "C3-3.1-T2"}],
                             "e": 1, "n": "", "ea": ["C3-3.1-E1"], "ed": [["tudo"]]}}}
    return data, plans


def unidade(id_, a=None, s="producao", pub=None, divulga=None):
    return {"id": id_, "pasta": f"{id_}_teste", "ficha": Path("x"), "a": a, "s": s, "pub": pub,
            "divulga": divulga, "fonte": "teste", "d": None, "fase": None}


class Repo(unittest.TestCase):
    def test_ficha_nova_cria_video_e_liga_ao_plano(self):
        data, plans = mundo()
        log, erros = atlas.aplicar_repo(data, plans, [unidade("yt_0027", "C3-3.1-T2")])
        self.assertFalse(erros)
        v = next(v for v in data["vids"] if v["id"] == "yt_0027")
        self.assertEqual((v["s"], v["m"], v["a"], v["c"]), ("producao", "10.1", "C3-3.1-T2", ["#1"]))
        self.assertEqual(plans["d10"]["3.1"]["t"][1]["ok"], "yt_0027")

    def test_nunca_rebaixa(self):
        data, plans = mundo()
        atlas.aplicar_repo(data, plans, [unidade("yt_0026", "C3-3.1-T1", s="producao")])
        self.assertEqual(data["vids"][0]["s"], "entregue")

    def test_registro_promove_para_entregue(self):
        data, plans = mundo()
        data["vids"][0]["s"] = "producao"
        log, _ = atlas.aplicar_repo(data, plans, [unidade("yt_0026", "C3-3.1-T1", s="entregue")])
        self.assertEqual(data["vids"][0]["s"], "entregue")
        self.assertTrue(any("producao → entregue" in x for x in log))

    def test_data_da_ficha_substitui_aproximada(self):
        data, plans = mundo()
        data["vids"][0].update(d="2026-11-14", da=True)
        u = unidade("yt_0026", "C3-3.1-T1", s="entregue")
        u["d"] = "2026-11-12"
        atlas.aplicar_repo(data, plans, [u])
        self.assertEqual(data["vids"][0]["d"], "2026-11-12")
        self.assertNotIn("da", data["vids"][0])

    def test_fase_so_em_producao(self):
        data, plans = mundo()
        u = unidade("yt_0027", "C3-3.1-T2")
        u["fase"] = atlas._fase("Preview v2 em avaliação")
        atlas.aplicar_repo(data, plans, [u])
        self.assertEqual(next(v for v in data["vids"] if v["id"] == "yt_0027")["fase"], "preview")
        self.assertEqual(atlas._fase("narração"), "voz")
        self.assertIsNone(atlas._fase("qualquer"))

    def test_publicado(self):
        data, plans = mundo()
        pub = {"d": "2026-11-20", "url": "https://youtu.be/abc"}
        atlas.aplicar_repo(data, plans, [unidade("yt_0026", "C3-3.1-T1", s="entregue", pub=pub)])
        self.assertEqual(data["vids"][0]["pub"], pub)
        erros, avisos = atlas.validar(data, plans)
        self.assertIn("longo yt_0026 está no ar sem curto de divulgação", avisos)

    def test_exercicio_so_cria_lista_x_quando_ligado(self):
        data, plans = mundo()
        atlas.aplicar_repo(data, plans, [])
        self.assertNotIn("x", plans["d10"]["3.1"])
        atlas.aplicar_repo(data, plans, [unidade("yt_0030", "C3-3.1-E1")])
        self.assertEqual(plans["d10"]["3.1"]["x"][0]["ok"], "yt_0030")

    def test_conflito_de_atlas_id(self):
        data, plans = mundo()
        _, erros = atlas.aplicar_repo(data, plans, [unidade("yt_0099", "C3-3.1-T1")])
        self.assertTrue(erros)

    def test_curto_de_divulgacao(self):
        data, plans = mundo()
        data["vids"].append({"id": "vid_0039", "t": "c", "m": "10.1", "s": "entregue", "n": "", "serie": "",
                             "k": "curto"})
        atlas.aplicar_repo(data, plans, [unidade("vid_0039", divulga="yt_0026 (Cálculo III EP. 01)")])
        self.assertEqual(data["vids"][-1]["dv"], "yt_0026")


class Ids(unittest.TestCase):
    def test_item_novo_no_meio_recebe_proximo_numero(self):
        data, plans = mundo()
        plans["d10"]["3.1"]["t"].insert(1, {"t": "Novo", "d": []})
        novos = atlas.emitir_ids(data, plans)
        self.assertEqual(novos, ["C3-3.1-T3"])
        self.assertEqual(plans["d10"]["3.1"]["t"][2]["a"], "C3-3.1-T2")  # o antigo não muda

    def test_primeira_emissao_usa_a_posicao(self):
        data, plans = mundo()
        for it in plans["d10"]["3.1"]["t"]:
            it.pop("a")
        plans["d10"]["3.1"].pop("ea")
        atlas.emitir_ids(data, plans)
        self.assertEqual([it["a"] for it in plans["d10"]["3.1"]["t"]], ["C3-3.1-T1", "C3-3.1-T2"])
        self.assertEqual(plans["d10"]["3.1"]["ea"], ["C3-3.1-E1"])

    def test_validador_acusa_repetido(self):
        data, plans = mundo()
        plans["d10"]["3.1"]["t"][1]["a"] = "C3-3.1-T1"
        erros, _ = atlas.validar(data, plans)
        self.assertTrue(any("repetido" in e for e in erros))


class Campos(unittest.TestCase):
    def test_estilos_de_ficha(self):
        for txt in ("atlas_id: C3-3.1-T1", "- atlas_id: C3-3.1-T1", "- **atlas_id:** `C3-3.1-T1`"):
            self.assertEqual(atlas._campo(txt + "\n", "atlas_id"), "C3-3.1-T1")


class Marcacoes(unittest.TestCase):
    def test_incorporar_com_link(self):
        data, plans = mundo()
        m = [{"slot": "d10|3.1|T2", "s": "entregue", "id": "yt_0027", "t": "Rotacional",
              "at": "2026-11-28T10:00:00Z", "url": "https://youtu.be/x"}]
        atlas.incorporar(data, plans, copy.deepcopy(m))
        v = next(v for v in data["vids"] if v["id"] == "yt_0027")
        self.assertEqual(v["pub"], {"d": "2026-11-28", "url": "https://youtu.be/x"})


class MarcarEntrega(unittest.TestCase):
    PLANO = {"d4": {"1.2": {"t": [{"t": "Vetores"}, {"t": "Reuso", "r": "1.1-T1"}, {"t": "Projéteis", "ok": "yt_0009"}],
                            "e": 1, "yts": ["yt_0001", "yt_0002", "yt_0003", "yt_0004"]}}}

    def test_posicao(self):
        self.assertEqual(marcar.posicao("yt_0001", self.PLANO), ("d4|1.2|T1", "Vetores"))
        self.assertEqual(marcar.posicao("yt_0009", self.PLANO), ("d4|1.2|T3", "Projéteis"))
        self.assertEqual(marcar.posicao("yt_0004", self.PLANO), ("d4|1.2|E1", "Integrador do módulo"))
        self.assertIsNone(marcar.posicao("yt_0002", self.PLANO))
        self.assertIsNone(marcar.posicao("yt_9999", self.PLANO))

    def test_operacao(self):
        op = marcar.operacao("yt_0004", self.PLANO)
        self.assertEqual(op["path"], "status/d4_1_2_E1")
        self.assertEqual((op["data"]["s"], op["data"]["id"]), ("entregue", "yt_0004"))


if __name__ == "__main__":
    unittest.main()


class Topicos(unittest.TestCase):
    MOD = {"topics": ["pequenas oscilações;", "pêndulo;", "pequenas oscilações em torno de um mínimo de `U(x)`;",
                      "superposição de MHS e figuras de Lissajous;", "sons musicais; ultra-som e aplicações."]}

    def idx(self, d):
        return atlas._topic_idx(self.MOD, [d])

    def test_igual_vence_o_comeco_parecido(self):
        self.assertEqual(self.idx("Pequenas oscilações"), ["#0"])
        self.assertEqual(self.idx("Pequenas oscilações em torno de um mínimo de `U(x)`"), ["#2"])

    def test_descricao_mais_longa_que_o_topico_casa_pelo_comeco(self):
        self.assertEqual(self.idx("Superposição de MHS e figuras de Lissajous: mesma direção e batimentos"), ["#3"])

    def test_clausula_do_topico(self):
        self.assertEqual(self.idx("Ultra-som e aplicações"), ["#4"])
        self.assertEqual(self.idx("Sons musicais"), ["#4"])
