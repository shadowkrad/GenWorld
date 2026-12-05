"""La locanda del borgo rifatta a mano in gioco da Alessio (docs/concept/locanda, 2026-12-05).

La locanda 18 x 18 con la facciata a NORD sta alle coordinate del suo mondo (x 3..20, z -1..16, pavimento a y = 4):
i test fissano i pezzi grandi, le quattro porte, i lotti piccoli e il lotto dei villaggi.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E  # noqa: E402
from genworld import insediamenti as I  # noqa: E402
from genworld import locande as LO  # noqa: E402
from test_botteghe import costruisci  # noqa: E402


def locanda(porta=E.NORD, larghezza=18, profondita=18, x=3, z=-1):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=2, seme=3, porta=porta,
                      tipologia="locanda")


def conta(b, nome):
    return sum(1 for v in b.values() if v[0] == nome)


class TestLocandaDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(locanda(x=3, z=1))      # due blocchi piu' in la' del suo mondo: il test lavora da z = 0

    def nome(self, x, y, z):
        return self.b.get((x, y, z + 2), ("air", {}))[0]

    def test_la_porta_d_ingresso_e_il_cortile_di_ghiaia(self):
        self.assertEqual(self.nome(12, 4, 7), "door")
        self.assertEqual(self.nome(13, 4, 7), "door")
        self.assertEqual(self.nome(12, 3, 3), "gravel")

    def test_le_stanze_e_la_sala(self):
        self.assertEqual(conta(self.b, "bed"), 12)
        self.assertEqual(conta(self.b, "chest"), 6)
        self.assertEqual(conta(self.b, "brewing_stand"), 2)
        self.assertEqual(conta(self.b, "decorated_pot"), 3)
        self.assertEqual(self.nome(18, 4, 6), "cauldron")

    def test_il_camino_finisce_coi_fuochi_sul_tetto(self):
        self.assertEqual(self.nome(18, 20, 10), "campfire")
        self.assertEqual(self.nome(18, 20, 11), "campfire")

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(3 <= x <= 20 and 1 <= z <= 18, (x, y, z))

    def test_i_due_manichini_spogli(self):
        m = LO.manichini(locanda())
        self.assertEqual([(a.x, a.y, a.z, a.rotazione) for a in m],
                         [(14.5, 9.0, 14.5, 135.0), (18.5, 14.0, 13.5, 135.0)])
        self.assertEqual(len(m[0].nbt_tag()["equipment"]), 0)


class TestLocandaOrientata(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = sorted(v[0] for k, v in costruisci(locanda(z=1)).items() if k[1] >= 4)
        for porta in (E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                b = costruisci(locanda(porta=porta, z=1))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), rif)

    def test_un_lotto_piu_piccolo_resta_la_locanda_parametrica(self):
        ed = locanda(larghezza=12, profondita=12, z=1)
        self.assertFalse(LO.disegno_locanda(ed))
        self.assertEqual(LO.manichini(ed), [])
        self.assertNotEqual(conta(costruisci(ed), "bed"), 12)


class TestLottoDelVillaggio(unittest.TestCase):

    def test_la_locanda_di_un_villaggio_ha_il_lotto_del_disegno(self):
        from genworld.mappa import PIANURA
        cls = np.full((120, 120), PIANURA, np.uint8)
        h = np.full((120, 120), 75, np.int32)
        liv = np.full((120, 120), 62.0, np.float32)
        trovate = 0
        for seme in range(200):
            ed = I._progetta_lotto(cls, h, liv, 60, 60, 62, np.random.default_rng(seme))
            if ed is not None and ed.tipologia == "locanda":
                trovate += 1
                self.assertEqual((ed.larghezza, ed.profondita), (LO.LATO, LO.LATO))
        self.assertGreater(trovate, 0)


if __name__ == "__main__":
    unittest.main()
