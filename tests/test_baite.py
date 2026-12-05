"""La baita montana rifatta a mano in gioco da Alessio (docs/concept/baita, 2026-12-05).

Con la porta a SUD e il lotto 12 x 11 la baita sta alle coordinate del suo mondo (x 4..15, z 6..16, base a y = 4): i
test fissano i pezzi grandi, le quattro porte, i lotti piccoli e il lotto dei villaggi.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import baite as BA  # noqa: E402
from genworld import edifici as E  # noqa: E402
from genworld import insediamenti as I  # noqa: E402
from test_botteghe import costruisci  # noqa: E402


def baita(porta=E.SUD, larghezza=12, profondita=11, x=4, z=6):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=1, seme=3, porta=porta,
                      tipologia="baita", stile="montagna")


def conta(b, nome):
    return sum(1 for v in b.values() if v[0] == nome)


class TestBaitaDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(baita())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def test_la_porta_e_gli_interni(self):
        self.assertEqual(self.nome(9, 5, 14), "door")
        self.assertEqual(self.nome(7, 5, 8), "smoker")
        self.assertEqual(self.nome(12, 5, 8), "crafting_table")
        self.assertEqual(conta(self.b, "bed"), 4)
        self.assertEqual(conta(self.b, "chest"), 3)

    def test_il_camino_finisce_coi_fuochi(self):
        self.assertEqual(self.nome(10, 16, 8), "campfire")
        self.assertEqual(self.nome(11, 16, 8), "campfire")

    def test_niente_neve_nel_disegno(self):
        self.assertEqual(conta(self.b, "snow"), 0)

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(4 <= x <= 15 and 6 <= z <= 16, (x, y, z))


class TestBaitaOrientata(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = sorted(v[0] for k, v in costruisci(baita()).items() if k[1] >= 4)
        for porta in (E.NORD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                lato = (12, 11) if porta in (E.NORD, E.SUD) else (11, 12)
                b = costruisci(baita(porta=porta, larghezza=lato[0], profondita=lato[1]))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), rif)

    def test_un_lotto_piu_piccolo_resta_la_baita_parametrica(self):
        ed = baita(larghezza=9, profondita=9)
        self.assertFalse(BA.disegno_baita(ed))
        self.assertNotEqual(conta(costruisci(ed), "smoker"), 1)


class TestLottoDelVillaggio(unittest.TestCase):

    def test_la_baita_di_un_villaggio_ha_il_lotto_del_disegno(self):
        from genworld.mappa import MONTAGNA
        cls = np.full((120, 120), MONTAGNA, np.uint8)
        h = np.full((120, 120), 110, np.int32)
        liv = np.full((120, 120), 62.0, np.float32)
        trovate = 0
        for seme in range(60):
            ed = I._progetta_lotto(cls, h, liv, 60, 60, 62, np.random.default_rng(seme))
            if ed is not None and ed.tipologia == "baita":
                trovate += 1
                self.assertTrue(BA.disegno_baita(ed))
        self.assertGreater(trovate, 0)


if __name__ == "__main__":
    unittest.main()
