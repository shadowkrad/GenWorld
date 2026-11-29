"""La fucina del fabbro rifatta a mano in gioco da Alessio (docs/concept/fucina, 2026-11-29).

La fucina 12 x 12 con la facciata a NORD sta alle coordinate del suo mondo (x 6..17, z 7..18, pavimento a y = 4): i test
fissano i pezzi grandi. Gli altri controllano le quattro porte, i lotti piu' grandi e quelli piu' piccoli.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E
from test_botteghe import costruisci


def fucina(porta=E.NORD, larghezza=12, profondita=12, x=6, z=7):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=1, seme=3, porta=porta,
                      tipologia="fucina", mestiere="fabbro")


class TestFucinaDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(fucina())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def conta(self, nome):
        return sum(1 for v in self.b.values() if v[0] == nome)

    def test_la_forgia_e_i_suoi_attrezzi(self):
        self.assertEqual(self.nome(11, 4, 12), "anvil")
        self.assertEqual(self.conta("blast_furnace"), 1)
        self.assertEqual(self.conta("furnace"), 1)
        self.assertEqual(self.conta("grindstone"), 1)
        self.assertEqual(self.conta("cauldron"), 1)
        self.assertEqual(self.conta("crafting_table"), 1)
        self.assertEqual(self.conta("chest"), 2)
        self.assertEqual(self.conta("barrel"), 4)

    def test_il_camino_di_mattoni_rossi_finisce_in_un_fuoco_con_le_botole(self):
        self.assertEqual(self.nome(15, 14, 12), "campfire")
        for y in range(6, 14):
            self.assertEqual(self.nome(15, y, 12), "brick_block", y)
        botole = [k for k, v in self.b.items() if v[0] == "trapdoor"]
        self.assertEqual(len(botole), 6)
        self.assertTrue(all(k[1] == 14 for k in botole))

    def test_il_tetto_e_d_ardesia_a_due_falde_che_si_incrociano(self):
        scale = {k for k, v in self.b.items() if v[0] == "stairs" and v[1].get("material") == "deepslate_brick"}
        self.assertEqual(len(scale), 188 - len([1 for k, v in self.b.items() if v[0] == "stairs"
                                                 and v[1].get("material") != "deepslate_brick"]))
        quote = {k[1] for k in scale}
        self.assertEqual((min(quote), max(quote)), (10, 12))

    def test_quattro_pali_d_angolo_di_abete_e_il_cortile_di_terra_e_ghiaia(self):
        for y in range(5, 9):
            for x, z in ((7, 17), (16, 17), (7, 14), (13, 8)):
                v = self.b.get((x, y, z))
                self.assertIsNotNone(v, (x, y, z))
        suolo = {self.nome(x, 3, z) for x in range(7, 17) for z in range(7, 18)}
        self.assertTrue({"coarse_dirt", "dirt", "gravel", "grass_block"} <= suolo, suolo)

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(6 <= x <= 17 and 7 <= z <= 18, (x, y, z))


class TestFucinaOrientata(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = costruisci(fucina())
        nomi = sorted(v[0] for k, v in rif.items() if k[1] >= 4)
        for porta in (E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                b = costruisci(fucina(porta=porta))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), nomi)
                incudini = [k for k, v in b.items() if v[0] == "anvil"]
                self.assertEqual(len(incudini), 1)

    def test_l_incudine_gira_con_la_facciata(self):
        # l'incudine sta a u = 5, v = 5 del disegno; ogni porta lo porta in un angolo diverso del lotto
        attesi = {E.NORD: (11, 12), E.EST: (12, 12), E.SUD: (12, 13), E.OVEST: (11, 13)}
        for porta, (gx, gz) in attesi.items():
            with self.subTest(porta=porta):
                b = costruisci(fucina(porta=porta))
                self.assertEqual([k[::2] for k, v in b.items() if v[0] == "anvil"], [(gx, gz)])

    def test_un_lotto_piu_grande_la_centra_sulla_facciata(self):
        b = costruisci(fucina(larghezza=16, profondita=14, x=4, z=7))
        incudini = [k for k, v in b.items() if v[0] == "anvil"]
        self.assertEqual(len(incudini), 1)
        self.assertEqual(incudini[0][0], 4 + 2 + 5)          # il lotto parte a x = 4 e il disegno ha due blocchi di margine

    def test_un_lotto_piu_piccolo_resta_la_fucina_parametrica(self):
        b = costruisci(fucina(larghezza=10, profondita=10))
        self.assertEqual(sum(1 for v in b.values() if v[0] == "lava"), 1)          # il pozzetto di lava e' solo di quella
        self.assertFalse(any(v[0] == "lava" for v in costruisci(fucina()).values()))


if __name__ == "__main__":
    unittest.main()
