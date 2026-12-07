"""Il palazzo patrizio rifatto a mano in gioco da Alessio (docs/concept/patrizio, 2026-12-07).

Con la porta a SUD e il lotto 15 x 13 il palazzo sta alle coordinate del suo mondo (x 5..19, z 14..26, pavimento a
y 4 nel catalogo)."""

import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_botteghe import costruisci  # noqa: E402

from genworld import edifici as E  # noqa: E402
from genworld import palazzi as PA  # noqa: E402


def palazzo(porta=E.SUD, larghezza=15, profondita=13, x=1, z=2):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=20, piani=2, seme=3,
                      stile="nobile", porta=porta, tipologia="patrizio")


def sopra(b, ed):
    return Counter(v[0] for k, v in b.items() if k[1] >= ed.base)


class TestPalazzo(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.ed = palazzo()
        cls.b = costruisci(cls.ed)

    def test_i_pezzi_del_disegno(self):
        n = sopra(self.b, self.ed)
        self.assertEqual(n["quartz_block"], 80)
        self.assertEqual(n["bars"], 30)
        self.assertEqual(n["bed"], 4)
        self.assertEqual(n["door"], 2)
        self.assertEqual(n["campfire"], 2)
        self.assertEqual(n["chain"], 9)

    def test_la_fontana_non_c_e_piu(self):
        self.assertNotIn("water", {v[0] for v in self.b.values()})

    def test_l_ingresso_e_il_vialetto_guardano_la_strada(self):
        porta = [k for k, v in self.b.items() if v[0] == "door" and k[1] == self.ed.base + 1]
        self.assertEqual(len(porta), 1)
        self.assertEqual(porta[0][2], self.ed.z1 - 1 - 5)                 # rientrata di cinque dal bordo sud
        for z in (self.ed.z1 - 1, self.ed.z1 - 2):
            self.assertEqual(self.b[(porta[0][0], self.ed.base - 1, z)][0], "stone_bricks")

    def test_gira_con_la_porta_senza_uscire_dal_lotto(self):
        rif = sopra(self.b, self.ed)
        for porta, lato in ((E.NORD, (15, 13)), (E.EST, (13, 15)), (E.OVEST, (13, 15))):
            with self.subTest(porta=porta):
                ed = palazzo(porta=porta, larghezza=lato[0], profondita=lato[1])
                b = costruisci(ed)
                self.assertEqual(sopra(b, ed), rif)
                for (x, y, z) in b:
                    self.assertTrue(ed.x <= x < ed.x1 and ed.z <= z < ed.z1, (x, y, z))

    def test_un_lotto_piu_piccolo_resta_il_palazzo_parametrico(self):
        self.assertTrue(PA.disegno_palazzo(palazzo()))
        piccolo = palazzo(porta=E.NORD, larghezza=13, profondita=20)
        self.assertFalse(PA.disegno_palazzo(piccolo))
        self.assertIn("calcite", {v[0] for v in costruisci(piccolo).values()})


if __name__ == "__main__":
    unittest.main()
