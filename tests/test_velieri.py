"""Il veliero del concept (docs/concept/navi), disegnato da codice."""

from __future__ import annotations

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import monumenti as MN  # noqa: E402
from genworld import template as TM  # noqa: E402
from genworld import velieri as VE  # noqa: E402
from genworld.mappa import MARE, PIANURA  # noqa: E402

try:
    VER = TM.traduttore((1, 21, 4))
except Exception:                                        # noqa: BLE001
    VER = None


def nome(m, x, y, z):
    i = int(m.celle[x, y, z])
    return None if i < 0 else m.tavolozza[i][0].replace("universal_minecraft:", "")


@unittest.skipUnless(VER, "PyMCTranslate non disponibile")
class TestVeliero(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.m = VE.modello_veliero(VER)

    def test_misure_e_linea_d_acqua(self):
        m = self.m
        self.assertEqual((m.dx, m.dy, m.dz), (25, VE.ALTEZZA, 7))
        self.assertEqual(m.linea_acqua, VE.PESCAGGIO - 1)
        self.assertIn("_escluso", m.stili)

    def test_scafo_ponte_e_stiva_cava(self):
        m = self.m
        self.assertEqual(nome(m, 10, VE.PONTE, 1), "planks")             # il ponte d'abete
        self.assertEqual(nome(m, 10, 0, 3) in ("log", "planks"), True)  # il fondo c'e'
        # la stiva e' aria esplicita (non acqua): lo scafo la scava nel mare
        self.assertEqual(nome(m, 9, 2, 2), "air")
        self.assertEqual(nome(m, 4, 1, 3), "barrel")
        self.assertEqual(nome(m, 17, 1, 4) in ("air", "hay_block"), True)

    def test_boccaporto_e_scala(self):
        m = self.m
        for x in VE.X_BOCCAPORTO:
            for z in (3, 4):
                self.assertEqual(nome(m, x, VE.PONTE, z), "trapdoor")
        self.assertEqual(nome(m, VE.X_PARATIA + 1, 1, 3), "ladder")

    def test_cabina_del_capitano(self):
        m = self.m
        y = VE.PONTE + 1
        nomi = {nome(m, x, y, z) for x in range(VE.X_CASSERO, 25) for z in range(7)}
        self.assertTrue({"bed", "cartography_table", "lectern", "chest", "door"} <= nomi, nomi)

    def test_alberi_vele_e_sartie(self):
        m = self.m
        for x, alt in ((VE.X_TRINCHETTO, VE.PONTE + 11), (VE.X_MAESTRA, VE.PONTE + 14)):
            for y in range(VE.PONTE, alt + 1):
                self.assertEqual(nome(m, x, y, 3), "log")
        lane = sum(1 for x in range(25) for y in range(19) for z in range(7) if nome(m, x, y, z) == "wool")
        self.assertGreaterEqual(lane, 60)
        self.assertTrue(any(nome(m, x, y, z) == "chain"
                            for x in range(25) for y in range(19) for z in range(7)))

    def test_il_veliero_si_pianifica_in_mare_aperto(self):
        cls = np.full((400, 400), PIANURA, np.uint8)
        cls[:, 100:] = MARE
        h = np.full((400, 400), 40, np.int32)
        navi = MN.pianifica_navi([self.m], 10, h, cls, (MARE,), 63, seed=3)
        self.assertTrue(navi)
        for c in navi:
            self.assertEqual(c.base, 63 - self.m.linea_acqua)


if __name__ == "__main__":
    unittest.main()
