"""La tenuta con ranch rifatta a mano in gioco da Alessio (docs/concept/ranch, 2026-12-01).

La tenuta 17 x 17 con la facciata a NORD sta alle coordinate del suo mondo (x 5..21, z 3..19, pavimento a y = 4): i test
fissano i pezzi grandi. Gli altri controllano le quattro porte, i lotti piu' grandi e quelli piu' piccoli, il recinto
dei cavalli e le due cornici a terra.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E
from genworld import fauna as FA
from genworld import tenute as T
from test_botteghe import costruisci


def ranch(porta=E.NORD, larghezza=17, profondita=17, x=5, z=3):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=1, seme=3, porta=porta,
                      tipologia="ranch")


class TestRanchDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(ranch())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def conta(self, nome):
        return sum(1 for v in self.b.values() if v[0] == nome)

    def test_la_casa_ha_la_porta_sul_fronte_il_tetto_a_ciottoli_e_il_camino(self):
        self.assertEqual(self.nome(17, 5, 12), "door")
        self.assertEqual(self.conta("door"), 2)
        self.assertEqual(self.conta("bed"), 4)
        self.assertEqual(self.conta("campfire"), 2)
        self.assertEqual(self.conta("trapdoor"), 4)
        cime = {k[1] for k, v in self.b.items() if v[0] == "stairs" and v[1].get("material") == "cobblestone" and k[1] >= 7}
        self.assertEqual((min(cime), max(cime)), (8, 11))

    def test_arredi_della_sala_e_del_fienile(self):
        self.assertEqual(self.conta("barrel"), 12)
        self.assertEqual(self.conta("hay_block"), 10)
        self.assertEqual(self.conta("chiseled_bookshelf"), 3)
        self.assertEqual(self.conta("shelf"), 2)
        self.assertEqual(self.conta("trapped_chest"), 2)
        self.assertEqual(self.conta("composter"), 1)
        self.assertEqual(self.conta("cauldron"), 1)
        self.assertEqual(self.conta("crafting_table"), 1)
        self.assertEqual(self.conta("flower_pot"), 2)

    def test_il_recinto_e_di_staccionate_con_il_cancelletto(self):
        for u in range(5, 15):
            for z in (3, 9):
                self.assertEqual(self.nome(u, 4, z), "fence", (u, z))
        self.assertEqual(self.conta("fence_gate"), 1)

    def test_il_suolo_ha_terra_battuta_ghiaia_e_il_basamento_della_casa(self):
        suolo = {self.nome(x, 3, z) for x in range(5, 22) for z in range(3, 20)}
        self.assertTrue({"coarse_dirt", "gravel", "dirt", "cobblestone", "grass_block"} <= suolo, suolo)

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            if y >= 4:
                self.assertTrue(5 <= x <= 21 and 3 <= z <= 19, (x, y, z))


class TestRanchOrientato(unittest.TestCase):

    def test_le_quattro_porte_ruotano_lo_stesso_disegno(self):
        rif = costruisci(ranch())
        nomi = sorted(v[0] for k, v in rif.items() if k[1] >= 4)
        for porta in (E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                b = costruisci(ranch(porta=porta))
                self.assertEqual(sorted(v[0] for k, v in b.items() if k[1] >= 4), nomi)

    def test_un_lotto_piu_grande_la_centra_sulla_facciata(self):
        b = costruisci(ranch(larghezza=21, profondita=19, x=3, z=3))
        porte = sorted(k for k, v in b.items() if v[0] == "door" and k[1] == 5)
        self.assertEqual(porte[0], (17 - 5 + 3 + 2, 5, 12))      # il disegno parte a x = 3 + 2

    def test_un_lotto_piu_piccolo_resta_il_ranch_parametrico(self):
        b = costruisci(ranch(larghezza=14, profondita=12))
        self.assertEqual(sum(1 for v in b.values() if v[0] == "shelf"), 0)
        self.assertEqual(sum(1 for v in b.values() if v[0] == "hay_block"), 2)

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 3, 0))
        for nome, prop in T._BLOCCHI:
            r = v.block.from_universal(Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop.items()}))
            self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop, r))
            self.assertNotEqual(r[0].base_name, "air", (nome, prop))


class TestRecintoECornici(unittest.TestCase):

    def test_il_recinto_dei_cavalli_e_quello_del_disegno(self):
        self.assertEqual(E.recinto_ranch(ranch()), (5, 14, 3, 9, True))
        cavalli = FA.per_ranch([ranch()], seed=1)
        self.assertTrue(cavalli)
        for a in cavalli:
            self.assertTrue(6 <= a.x <= 14 and 4 <= a.z <= 9, (a.x, a.z))

    def test_il_recinto_del_ranch_vecchio_resta_per_i_lotti_piccoli(self):
        self.assertEqual(E.recinto_ranch(ranch(larghezza=14, profondita=12, x=4, z=4)), (4, 11, 16, 20, True))

    def test_due_cornici_a_terra_sulle_scale_con_campana_e_spiga(self):
        c = T.cornici(ranch())
        self.assertEqual([(k.x, k.y, k.z, k.oggetto) for k in c],
                         [(14.5, 6.03125, 17.5, "bell"), (15.5, 6.03125, 17.5, "wheat")])
        t = c[0].nbt_tag()
        self.assertEqual(int(t["Facing"]), 1)
        self.assertEqual([int(v) for v in t["block_pos"]], [14, 6, 17])
        self.assertEqual(float(t["Rotation"][1]), -90.0)
        self.assertEqual(T.cornici(ranch(larghezza=14, profondita=12)), [])


if __name__ == "__main__":
    unittest.main()
