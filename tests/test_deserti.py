"""La dimora del deserto del concept: il Riad / Casbah 14 x 12 (docs/concept/deserto, 2026-12-06).

Con la porta a SUD e il lotto 14 x 12 il disegno sta nel lotto: x 0..13 da `ed.x`, z 0..11 da `ed.z`, pavimento a
`ed.base`. I test fissano i pezzi grandi (le tre ali, la torretta, il cortile), le quattro porte, la traduzione dei
blocchi, il ripiego sulla dimora compatta nei lotti piccoli e il lotto dei villaggi.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import deserti as DE  # noqa: E402
from genworld import edifici as E  # noqa: E402
from genworld import insediamenti as I  # noqa: E402
from test_botteghe import costruisci  # noqa: E402

BASE = 4


def riad(porta=E.SUD, larghezza=14, profondita=12, x=2, z=3):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=BASE, piani=1, seme=3, porta=porta,
                      tipologia="deserto", stile="deserto")


def conta(b, nome):
    return sum(1 for v in b.values() if v[0] == nome)


class TestRiadDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(riad())

    def nome(self, x, y, z):
        """Il blocco alle coordinate del disegno (x 0..13, z 0..11, y sopra il pavimento)."""
        return self.b.get((2 + x, BASE + y, 3 + z), ("air", {}))[0]

    def test_l_ingresso_e_la_sala(self):
        self.assertEqual(self.nome(3, 0, 11), "door")
        self.assertEqual(self.nome(3, 1, 11), "door")
        self.assertEqual(conta(self.b, "bed"), 2)
        self.assertEqual(self.nome(5, 0, 1), "lectern")
        self.assertEqual(self.nome(6, 0, 1), "bookshelf")

    def test_la_torretta_del_vento_finisce_col_pinnacolo(self):
        self.assertEqual(self.nome(3, 14, 2), "stained_terracotta")
        self.assertEqual(self.nome(3, 15, 2), "wall")
        for y in range(5, 11):
            self.assertEqual(self.nome(1, y, 0), "sandstone")          # il cantonale sale fino alla cornice

    def test_la_cupola_e_a_gradoni_d_abete(self):
        stairs = [k for k, v in self.b.items() if v[0] == "stairs" and v[1]["material"] == "spruce"]
        self.assertEqual({k[1] - BASE for k in stairs}, {12, 13})
        self.assertEqual(len(stairs), 12 + 4)

    def test_il_cortile_ha_la_vasca_con_la_colonnina(self):
        self.assertEqual(conta(self.b, "water"), 8)
        self.assertEqual(self.nome(11, -1, 8), "sandstone")
        self.assertEqual(self.nome(11, 0, 8), "sandstone")

    def test_la_cucina_dell_ala_est(self):
        for nome, x in (("smoker", 9), ("furnace", 10), ("crafting_table", 11), ("cauldron", 12)):
            self.assertEqual(self.nome(x, 0, 1), nome)
        self.assertEqual(conta(self.b, "barrel"), 4)

    def test_il_portale_e_nel_muro_est_vicino_all_angolo_sud_est(self):
        self.assertEqual(self.nome(13, 0, 9), "air")
        self.assertEqual(self.nome(13, 1, 10), "air")
        self.assertEqual(self.nome(13, 0, 8), "sandstone")
        self.assertEqual(self.nome(13, 0, 11), "sandstone")
        self.assertEqual(self.nome(12, 0, 11), "mud_bricks")           # il muro sud e' chiuso

    def test_la_terrazza_ha_la_pergola_e_il_tappeto_turchese(self):
        self.assertEqual(conta(self.b, "carpet"), 7 + 4)               # davanti alla torretta (un vaso al posto di uno) e nella loggia
        botole = [k for k, v in self.b.items() if v[0] == "trapdoor" and k[1] == BASE + 7]
        self.assertEqual(len(botole), 16)                              # la copertura 4 x 4

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= BASE:
                self.assertTrue(2 <= x <= 15 and 3 <= z <= 14, (x, y, z))


class TestRiadOrientato(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = sorted(v[0] for k, v in costruisci(riad()).items() if k[1] >= BASE)
        for porta in (E.NORD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                lato = (14, 12) if porta in (E.NORD, E.SUD) else (12, 14)
                b = costruisci(riad(porta=porta, larghezza=lato[0], profondita=lato[1]))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= BASE), rif)

    def test_un_lotto_piu_piccolo_resta_la_dimora_compatta(self):
        ed = riad(larghezza=9, profondita=10)
        self.assertFalse(DE.disegno_riad(ed))
        b = costruisci(ed)
        self.assertEqual(conta(b, "lectern"), 0)
        self.assertEqual(conta(b, "stained_terracotta"), 0)

    def test_un_lotto_piu_grande_centra_il_disegno(self):
        ed = riad(larghezza=18, profondita=14, x=2)
        b = costruisci(ed)
        xs = [k[0] for k in b if k[1] >= BASE]
        self.assertEqual((min(xs), max(xs)), (2 + 2, 2 + 2 + 13))


class TestTraduzione(unittest.TestCase):

    def test_ogni_blocco_si_traduce_in_java(self):
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        from genworld import template as TM
        ver = TM.traduttore((1, 21, 4))
        pal, _ = DE._locale()
        for nome, prop in pal:
            b = Block("universal_minecraft", nome, {k: StringTag(v) for k, v in prop.items()})
            fuori = ver.block.from_universal(b)[0]
            self.assertEqual(fuori.namespace, "minecraft", f"{nome} {prop}")
        # le due trappole di nome: la terracotta turchese e il vaso d'azalea
        ok = ver.block.from_universal(Block("universal_minecraft", "stained_terracotta",
                                            {"color": StringTag("cyan")}))[0]
        self.assertEqual(ok.base_name, "cyan_terracotta")


class TestLottoDelVillaggio(unittest.TestCase):

    def test_il_riad_di_un_villaggio_ha_il_lotto_del_disegno(self):
        from genworld.mappa import DESERTO
        cls = np.full((120, 120), DESERTO, np.uint8)
        h = np.full((120, 120), 75, np.int32)
        liv = np.full((120, 120), 62.0, np.float32)
        trovate = 0
        for seme in range(60):
            ed = I._progetta_lotto(cls, h, liv, 60, 60, 62, np.random.default_rng(seme))
            if ed is not None and ed.tipologia == "deserto":
                trovate += 1
                self.assertTrue(DE.disegno_riad(ed))
        self.assertGreater(trovate, 0)


if __name__ == "__main__":
    unittest.main()
