"""La casa a graticcio rifatta a mano in gioco da Alessio (docs/concept/graticcio, 2026-12-05).

Nella misura intera (lotto 18 x 19, porta a SUD) la casa sta alle coordinate del suo mondo: x 2..19, z 3..21,
pavimento a y = 4, pozzo a ovest. I test fissano i pezzi grandi, le quattro porte, la misura senza pozzo, il
ripiego sulla casa parametrica e i lotti grandi delle citta' che la ospitano.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import citta as C  # noqa: E402
from genworld import edifici as E  # noqa: E402
from genworld import graticci as G  # noqa: E402
from test_botteghe import costruisci  # noqa: E402


def casa(porta=E.SUD, larghezza=18, profondita=19, x=2, z=3):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=2, seme=3, porta=porta,
                      tipologia="graticcio")


def conta(b, nome):
    return sum(1 for v in b.values() if v[0] == nome)


class TestCasaDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(casa())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def test_il_pozzo_ha_l_acqua_e_la_lanterna(self):
        self.assertEqual(self.nome(3, 4, 9), "water")
        self.assertEqual(self.nome(3, 6, 9), "lantern")

    def test_il_piano_alto_e_a_graticcio_di_quarzo_e_legno(self):
        self.assertEqual(conta(self.b, "quartz_block"), 168)
        self.assertEqual(conta(self.b, "wood"), 160)
        self.assertEqual(conta(self.b, "glass_pane"), 52)

    def test_gli_interni(self):
        for nome in ("jukebox", "brewing_stand", "crafting_table", "chest", "grindstone"):
            self.assertEqual(conta(self.b, nome), 1, nome)
        self.assertEqual(conta(self.b, "bookshelf"), 18)
        self.assertEqual(conta(self.b, "bed"), 4)

    def test_le_fioriere_sui_quattro_lati(self):
        terra = [k for k, v in self.b.items() if v[0] == "dirt" and k[1] == 10]
        self.assertEqual({k[0] for k in terra} & {5, 18}, {5, 18})
        self.assertEqual({k[2] for k in terra} & {4, 18}, {4, 18})

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(2 <= x <= 19 and 3 <= z <= 21, (x, y, z))

    def test_il_manichino_con_l_armatura_d_oro(self):
        m = G.manichini(casa())
        self.assertEqual(len(m), 1)
        self.assertEqual((m[0].x, m[0].y, m[0].z, m[0].rotazione), (16.5, 10.0, 16.5, 135.0))
        tag = m[0].nbt_tag()
        self.assertEqual(sorted(tag["equipment"].keys()), ["chest", "feet", "legs"])


class TestMisure(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = sorted(v[0] for k, v in costruisci(casa()).items() if k[1] >= 4)
        for porta in (E.NORD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                lato = (18, 19) if porta in (E.NORD, E.SUD) else (19, 18)
                b = costruisci(casa(porta=porta, larghezza=lato[0], profondita=lato[1]))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), rif)

    def test_senza_spazio_per_il_pozzo_resta_la_sola_casa(self):
        ed = casa(larghezza=16, profondita=17)
        self.assertEqual(G.misura(ed), "casa")
        b = costruisci(ed)
        self.assertEqual(conta(b, "water"), 0)
        self.assertEqual(conta(b, "quartz_block"), 168)
        for (x, y, z) in b:
            if y >= 4:
                self.assertTrue(2 <= x <= 17 and 3 <= z <= 19, (x, y, z))

    def test_in_un_lotto_piccolo_resta_la_casa_parametrica(self):
        ed = casa(larghezza=12, profondita=12)
        self.assertEqual(G.misura(ed), "")
        self.assertEqual(conta(costruisci(ed), "quartz_block"), 0)
        self.assertEqual(G.manichini(ed), [])


class TestLottiGrandi(unittest.TestCase):

    def test_l_ultimo_lotto_della_fila_e_grande_se_ci_sta(self):
        rng = np.random.default_rng(1)
        for estensione in (40, 46, 60):
            div = C._dividi(estensione, C.LOTTO_MIN, rng)
            self.assertGreaterEqual(div[-1][1], C.LOTTO_GRANDE[0], div)
            self.assertLessEqual(div[-1][1], C.LOTTO_GRANDE[1], div)
            self.assertEqual(div[-1][0] + div[-1][1], estensione)

    def test_un_lotto_grande_di_citta_sceglie_il_graticcio(self):
        self.assertEqual(E.scegli_tipologia(classe=0, piani=1, larghezza=17, profondita=18, in_citta=True,
                                            rng=np.random.default_rng(1)), "graticcio")

    def test_una_citta_murata_ha_case_a_graticcio_disegnate(self):
        from genworld.mappa import PIANURA
        cls = np.full((400, 400), PIANURA, np.uint8)
        h = np.full((400, 400), 75, np.int32)
        liv = np.full((400, 400), 62.0, np.float32)
        ed = C.pianifica(cls, h, liv, [(200, 200, 55)], 62, seed=3)[0]
        self.assertGreaterEqual(sum(1 for e in ed if e.tipologia == "graticcio" and G.misura(e)), 2)


if __name__ == "__main__":
    unittest.main()
