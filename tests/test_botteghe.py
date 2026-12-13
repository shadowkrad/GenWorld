"""La bottega artigiana rifatta a mano in gioco da Alessio (docs/concept/bottega, 2026-11-27).

La bottega 9 x 9 con la porta a NORD sta alle coordinate del suo mondo (x 7..15, z 7..15, pavimento a y = 4): i test
fissano i pezzi grandi. Gli altri controllano le quattro porte, i lotti piu' grandi e il banco del mestiere.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E

ARIA = "air"


class Registratore:
    id_aria = 0

    def __init__(self):
        self.voci = {ARIA: 0}
        self.inverso = {0: (ARIA, {})}

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in self.voci:
            self.voci[chiave] = len(self.voci)
            self.inverso[self.voci[chiave]] = (nome, dict(prop))
        return self.voci[chiave]


def costruisci(ed):
    s = Registratore()
    tav = E.TavolozzaEdilizia(s)
    blocchi = {}
    for cx in range(-2, 4):
        for cz in range(-2, 4):
            out = np.zeros((16, 90, 16), np.uint32)
            ox, oz = cx * 16, cz * 16
            E.costruisci(out, 0, ox, oz, ed, tav)
            for lx, gy, lz in zip(*np.nonzero(out)):
                blocchi[(ox + int(lx), int(gy), oz + int(lz))] = s.inverso[int(out[lx, gy, lz])]
    return blocchi


def bottega(porta=E.NORD, larghezza=9, profondita=9, x=7, z=7, mestiere=""):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=4, piani=2, seme=3, porta=porta,
                      tipologia="bottega", mestiere=mestiere)


class TestBottegaDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(bottega())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[0]

    def prop(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[1]

    def test_fondamenta_e_muri_di_pietra(self):
        for x in range(7, 16):
            for z in range(7, 16):
                self.assertEqual(self.nome(x, 3, z), "stone_bricks")
        for y in (4, 5, 6):
            self.assertEqual(self.nome(7, y, 12), "stone_bricks")        # il muro ovest, pieno
            self.assertEqual(self.nome(11, y, 15), "stone_bricks")       # e il muro di fondo

    def test_la_porta_doppia_e_la_vetrina(self):
        for x in (8, 9):
            self.assertEqual((self.nome(x, 4, 7), self.nome(x, 5, 7)), ("door", "door"))
        for x in range(11, 15):                                           # il banco di vendita e' aperto sulla strada
            self.assertEqual(self.nome(x, 5, 7), ARIA)
        self.assertEqual(self.prop(11, 4, 6)["material"], "spruce")       # i gradini del bancone fuori
        self.assertEqual(self.nome(12, 4, 6), "slab")

    def test_il_piano_alto_sporge_di_un_blocco_ed_e_di_legno(self):
        for x, z in ((6, 6), (11, 6), (16, 6), (6, 16), (16, 16)):
            self.assertEqual(self.nome(x, 8, z), "log")
        self.assertEqual(self.nome(7, 8, 6), "wood")
        self.assertEqual(self.nome(6, 8, 10), "wood")

    def test_il_tetto_e_di_ardesia_e_il_camino_esce_dal_colmo(self):
        for x in range(5, 18):
            n, p = self.b[(x, 13, 5)]
            self.assertEqual((n, p["material"]), ("stairs", "deepslate_tile"))
        self.assertEqual(self.nome(7, 20, 10), "cobblestone")
        self.assertEqual(self.nome(7, 21, 10), "campfire")
        self.assertEqual(self.nome(6, 21, 10), "trapdoor")

    def test_il_sottotetto_ha_i_letti_e_le_librerie(self):
        nomi = [v[0] for v in self.b.values()]
        self.assertEqual(nomi.count("bed"), 4)
        self.assertGreaterEqual(nomi.count("bookshelf"), 16)
        self.assertEqual(nomi.count("crafting_table"), 3)

    def test_il_pavimento_e_a_quota_base(self):
        self.assertEqual(E.punto_lavoro(bottega())[1], 4.0)


class TestPorteELotti(unittest.TestCase):

    def test_la_stessa_bottega_ruotata_per_ogni_porta(self):
        """I nomi dei blocchi, riportati nel riferimento della porta a NORD, sono gli stessi per le quattro porte."""
        def locale(ed, b):
            x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
            r = {}
            for (x, y, z), (n, _) in b.items():
                if ed.porta == E.NORD:
                    u, v = x - x0, z - z0
                elif ed.porta == E.EST:
                    u, v = z - z0, x1 - x
                elif ed.porta == E.SUD:
                    u, v = x1 - x, z1 - z
                else:
                    u, v = z1 - z, x - x0
                r[(u, v, y)] = n
            return r
        rif = locale(bottega(), costruisci(bottega()))
        for porta in (E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed = bottega(porta=porta)
                self.assertEqual(locale(ed, costruisci(ed)), rif)

    def test_un_lotto_piu_grande_ha_la_bottega_centrata_e_il_selciato(self):
        ed = bottega(larghezza=15, profondita=13)
        b = costruisci(ed)
        porte = sorted(k[0] for k, v in b.items() if v[0] == "door" and k[1] == 4)
        self.assertEqual(porte, [11, 12])                                 # 8, 9 spostati di (15 - 9) // 2 = 3
        self.assertEqual(b[(7, 3, 17)][0], "andesite")                    # il selciato dentro il lotto
        self.assertEqual(b[(10, 3, 9)][0], "stone_bricks")                # sotto la bottega restano le fondamenta

    def test_un_lotto_troppo_piccolo_usa_la_bottega_parametrica(self):
        ed = E.Edificio(x=4, z=4, larghezza=8, profondita=8, base=4, piani=2, seme=3, porta=E.NORD, tipologia="bottega")
        b = costruisci(ed)
        self.assertTrue(any(v[0] == "door" for v in b.values()))

    def test_il_banco_del_mestiere_prende_il_posto_del_tavolo(self):
        ed = bottega(mestiere="falegname")
        b = costruisci(ed)
        self.assertEqual(b[(8, 4, 12)][0], "fletching_table")
        self.assertNotEqual(costruisci(bottega())[(8, 4, 12)][0], "fletching_table")


class TestTraduzione(unittest.TestCase):

    def test_le_fioriere_hanno_la_terra_e_il_vaso_il_fiore(self):
        b = costruisci(bottega())
        fiori = [(x, y, z) for (x, y, z), (nome, _) in b.items() if nome.endswith("plant")]
        self.assertGreaterEqual(len(fiori), 8)
        for x, y, z in fiori:
            self.assertEqual(b[(x, y - 1, z)][0].split(":")[-1], "dirt", (x, y, z))
        vasi = [dict(p)["plant"] for nome, p in b.values() if nome.endswith("flower_pot")]
        self.assertTrue(vasi)
        self.assertNotIn("none", vasi)

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 2, 0))
        visti = set()
        for porta in (E.NORD, E.EST):
            for nome, prop in costruisci(bottega(porta=porta)).values():
                chiave = (nome, tuple(sorted(prop.items())))
                if chiave in visti:
                    continue
                visti.add(chiave)
                b = Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop.items()})
                r = v.block.from_universal(b)
                self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop, r))
                self.assertNotEqual(r[0].base_name, "air", (nome, prop))


if __name__ == "__main__":
    unittest.main()
