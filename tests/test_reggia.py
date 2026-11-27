"""Il castello monumentale del concept (docs/concept/castello_monumentale), disegnato da codice."""

from __future__ import annotations

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import monumenti as MN  # noqa: E402
from genworld import reggia as RE  # noqa: E402
from genworld import template as TM  # noqa: E402
from genworld.mappa import PIANURA  # noqa: E402

try:
    VER = TM.traduttore((1, 21, 4))
except Exception:                                        # noqa: BLE001
    VER = None


def nome(m, x, y, z):
    i = int(m.celle[x, y, z])
    return None if i < 0 else m.tavolozza[i][0].replace("universal_minecraft:", "")


@unittest.skipUnless(VER, "PyMCTranslate non disponibile")
class TestReggia(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.m = RE.modello_reggia(VER)

    def test_misure_e_affondo(self):
        m = self.m
        self.assertEqual((m.dx, m.dz), (45, 45))
        self.assertGreaterEqual(m.dy, 28)
        self.assertEqual(m.affondo, 1)

    def test_cinta_spessa_tre_alta_dieci_con_merli(self):
        m = self.m
        for x in (0, 1, 2):
            self.assertIn(nome(m, x, 5, 20), ("stone_bricks", "chiseled_stone_bricks"))
        self.assertNotIn(nome(m, 4, 5, 20), ("stone_bricks",))       # dentro il cortile: aria
        merli = sum(1 for x in range(8, 38) if nome(m, x, RE.MURA, 0) == "stone_bricks")
        self.assertTrue(10 <= merli <= 20, merli)                      # dente alterno

    def test_portale_con_saracinesca_e_battenti_di_quercia_scura(self):
        m = self.m
        z = RE.L - 1
        self.assertEqual(nome(m, RE.CX, 5, z), "bars")
        self.assertEqual(nome(m, RE.CX, 1, z - 1), "door")

    def test_quattro_torrioni_con_cono_d_ardesia(self):
        m = self.m
        for x, z in ((3, 3), (41, 3), (3, 41), (41, 41)):
            self.assertEqual(nome(m, x, RE.ALTEZZA_TORRIONE, z), "deepslate_tiles")

    def test_mastio_quattro_livelli(self):
        m = self.m
        x0, x1, z0, z1 = RE.MASTIO
        self.assertEqual((x1 - x0 + 1, z1 - z0 + 1), (19, 19))
        mx = (x0 + x1) // 2
        # atrio a scacchi, salone con trono d'oro e passatoia, alloggi con letto e caveau, campanile
        self.assertIn(nome(m, x0 + 3, 0, z0 + 3), ("calcite", "polished_deepslate"))
        self.assertEqual(nome(m, mx, RE.PIANI[0] + 1, z0 + 8), "carpet")
        nomi = {nome(m, x, y, z) for x in range(x0, x1 + 1) for y in range(RE.PIANI[1] + 1, RE.PIANI[2])
                for z in range(z0, z1 + 1)}
        self.assertTrue({"bed", "bookshelf", "lectern", "chest", "gold_block", "emerald_block"} <= nomi, nomi)
        alto = {nome(m, x, y, z) for x in range(x0, x1 + 1) for y in range(19, m.dy) for z in range(z0, z1 + 1)}
        self.assertTrue({"bell", "stairs", "deepslate_tiles"} <= alto, alto)

    def test_arricchimenti_forzieri_di_servizio_barili_e_vasi(self):
        d = RE.reggia()
        chest = [pos for pos, v in d.blocchi.items() if v[0] == "chest"]
        self.assertEqual(len(chest), 5)                       # i 2 della corona, atrio, dispensa, torrione
        self.assertEqual(d.blocchi[(14, 1, 10)][0], "chest")  # l'atrio d'armi
        self.assertEqual(d.blocchi[(3, 1, 30)][0], "chest")   # la dispensa del chiostro
        self.assertEqual(d.blocchi[(4, 10, 3)][0], "chest")   # la camera del capitano
        self.assertEqual(d.blocchi[(30, 1, 10)][0], "decorated_pot")
        self.assertEqual(d.blocchi[(3, 10, 5)][0], "lectern")
        self.assertEqual(d.blocchi[(3, 10, 2)][0], "bookshelf")

    def test_fontana_con_acqua_nel_cortile(self):
        m = self.m
        fx, fz = RE.FONTANA
        self.assertEqual(nome(m, fx - 1, 0, fz - 1), "water")

    def test_si_pianifica_su_un_terreno_piano(self):
        cls = np.full((300, 300), PIANURA, np.uint8)
        h = np.full((300, 300), 70, np.int32)
        evita = np.zeros((300, 300), bool)
        c = MN.pianifica_castello([self.m], 5, h, cls, evita, (PIANURA,), 63, seed=2)
        self.assertIsNotNone(c)
        self.assertEqual(c.base, 70)


if __name__ == "__main__":
    unittest.main()
