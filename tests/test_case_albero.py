"""La casa sull'albero rifatta a mano in gioco da Alessio (docs/concept/casa_albero, 2026-12-01).

Il sito sta al centro (12, 12) del suo mondo con il suolo a y = 2: i test fissano i pezzi grandi. Si controllano anche il
baule con il bottino, l'ingombro del sito e la traduzione dei blocchi.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import siti as SI
from genworld import case_albero as CA


def blocchi(d):
    r = {}
    for p in d.prim:
        if p[0] != "B":
            continue
        _, x0, y0, z0, x1, y1, z1, k, _v = p
        info = SI.BLOCCHI.get(k)
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    r[(x, y, z)] = info
    return r


class TestCasaAlbero(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.s = SI.Sito("casa_albero", 12, 12, 2, 1, "A")
        cls.d = SI.disegna(cls.s)
        cls.b = {k: v for k, v in blocchi(cls.d).items() if v is not None and v[0] != "air"}

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def conta(self, nome):
        return sum(1 for v in self.b.values() if v[0] == nome)

    def test_il_tronco_di_quercia_3x3_sale_fino_alla_piattaforma_e_poi_da_solo_nella_chioma(self):
        for y in range(2, 8):
            for x in (11, 12, 13):
                for z in (11, 12, 13):
                    self.assertEqual(self.b[(x, y, z)][0], "log", (x, y, z))
        for y in (15, 16, 17):
            self.assertEqual(self.b[(12, y, 12)][1]["material"], "oak")

    def test_la_chioma_e_una_nuvola_di_foglie_che_non_cade(self):
        foglie = [v for v in self.b.values() if v[0] == "leaves"]
        self.assertEqual(len(foglie), 514)
        self.assertTrue(all(v[1]["persistent"] == "true" for v in foglie))
        quote = {k[1] for k, v in self.b.items() if v[0] == "leaves"}
        self.assertEqual((min(quote), max(quote)), (14, 20))

    def test_la_piattaforma_la_capanna_e_la_scala(self):
        self.assertEqual(self.nome(10, 8, 10), "slab")                    # la piattaforma, a y + 6
        self.assertEqual(self.conta("ladder"), 7)
        self.assertEqual(self.conta("door"), 2)
        self.assertEqual(self.conta("bed"), 2)
        self.assertEqual(self.conta("hay_block"), 4)
        self.assertEqual(self.conta("barrel"), 2)
        self.assertEqual(self.conta("crafting_table"), 1)
        self.assertEqual(self.conta("lantern"), 1)

    def test_i_due_bauli_uno_nella_capanna_col_bottino_e_uno_a_terra(self):
        self.assertEqual([(x, y, z, t) for x, y, z, t in self.d.forzieri], [(12, 9, 12, "casa_albero")])
        self.assertEqual(self.b[(12, 9, 12)][1]["facing"], "south")
        self.assertEqual(self.nome(15, 2, 15), "chest")
        self.assertEqual(self.conta("chest"), 2)

    def test_sta_nel_suo_ingombro(self):
        m = SI.TIPI["casa_albero"]["mezzo"]
        for (x, y, z) in self.b:
            self.assertLessEqual(abs(x - 12), m)
            self.assertLessEqual(abs(z - 12), m)
            self.assertLessEqual(y, 2 + 18)

    def test_i_blocchi_ci_sono_in_una_tavola_nuova_e_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        for i in range(len(CA._BLOCCHI)):
            self.assertIn(f"alb:{i}", SI.BLOCCHI)
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 3, 0))
        for nome, prop in CA._BLOCCHI:
            r = v.block.from_universal(Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop.items()}))
            self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop, r))
            self.assertNotEqual(r[0].base_name, "air", (nome, prop))


if __name__ == "__main__":
    unittest.main()
