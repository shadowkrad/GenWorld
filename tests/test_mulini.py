"""Il mulino abitativo rifatto a mano in gioco da Alessio (docs/concept/mulino, 2026-12-07).

Con la porta a NORD e il lotto 20 x 17 il mulino sta alle coordinate del suo mondo (x -1..18, z 3..19, pavimento a
y = 4); i test lo posano un blocco piu' a est e controllano i pezzi grandi, le quattro porte, i lotti piccoli, la
traduzione dei blocchi e il lotto dei villaggi.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E  # noqa: E402
from genworld import insediamenti as I  # noqa: E402
from genworld import mulini as MU  # noqa: E402
from test_botteghe import costruisci  # noqa: E402


def mulino(porta=E.NORD, larghezza=20, profondita=17, x=2, z=3):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=2, seme=3, porta=porta,
                      tipologia="mulino")


def conta(b, nome):
    return sum(1 for v in b.values() if v[0] == nome)


class TestMulinoDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(mulino())

    def nome(self, x, y, z):
        """Il blocco alle coordinate del suo mondo."""
        return self.b.get((x + 3, y, z), ("air", {}))[0]

    def test_la_porta_il_campo_e_il_lampione(self):
        self.assertEqual(self.nome(10, 4, 10), "door")
        self.assertEqual(self.nome(11, 4, 10), "door")
        self.assertEqual(self.nome(13, 3, 5), "water")
        self.assertEqual(conta(self.b, "wheat"), 10)
        self.assertEqual(self.nome(4, 4, 4), "wall")
        self.assertEqual(self.nome(5, 6, 4), "lantern")

    def test_gli_interni(self):
        self.assertEqual(conta(self.b, "chest"), 4)
        self.assertEqual(conta(self.b, "barrel"), 9)
        self.assertEqual(self.nome(10, 4, 18), "smoker")
        self.assertEqual(self.nome(11, 4, 18), "smithing_table")

    def test_le_pale_salgono_fino_a_venti_blocchi(self):
        self.assertEqual(conta(self.b, "wool"), 25)
        self.assertEqual(max(y for _, y, _ in self.b), 24)

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(2 <= x <= 21 and 3 <= z <= 19, (x, y, z))


class TestMulinoOrientato(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = sorted(v[0] for k, v in costruisci(mulino()).items() if k[1] >= 4)
        for porta in (E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                lato = (20, 17) if porta == E.SUD else (17, 20)
                b = costruisci(mulino(porta=porta, larghezza=lato[0], profondita=lato[1]))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), rif)

    def test_un_lotto_piu_piccolo_resta_il_mulino_parametrico(self):
        ed = mulino(larghezza=14, profondita=12)
        self.assertFalse(MU.disegno_mulino_abitativo(ed))
        self.assertNotEqual(conta(costruisci(ed), "smithing_table"), 1)


class TestTraduzione(unittest.TestCase):

    def test_ogni_blocco_si_traduce_in_java(self):
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        from genworld import template as TM
        ver = TM.traduttore((1, 21, 4))
        for nome, prop in MU._BLOCCHI:
            b = Block("universal_minecraft", nome, {k: StringTag(v) for k, v in prop.items()})
            self.assertEqual(ver.block.from_universal(b)[0].namespace, "minecraft", f"{nome} {prop}")


class TestLottoDelVillaggio(unittest.TestCase):

    def test_il_mulino_di_un_villaggio_ha_il_lotto_del_disegno(self):
        from genworld.mappa import PIANURA
        cls = np.full((120, 120), PIANURA, np.uint8)
        h = np.full((120, 120), 75, np.int32)
        liv = np.full((120, 120), 62.0, np.float32)
        trovati = 0
        for seme in range(120):
            ed = I._progetta_lotto(cls, h, liv, 60, 60, 62, np.random.default_rng(seme))
            if ed is not None and ed.tipologia == "mulino":
                trovati += 1
                self.assertTrue(MU.disegno_mulino_abitativo(ed))
        self.assertGreater(trovati, 0)


if __name__ == "__main__":
    unittest.main()
