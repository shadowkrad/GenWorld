"""La capanna del pescatore rifatta a mano in gioco da Alessio (docs/concept/pescatore, 2026-12-01).

La palafitta 17 x 12 con la riva a NORD sta alle coordinate del suo mondo (x 1..17, z 10..21, la base a y = 5, il pelo
dell'acqua a y = 3): i test fissano i pezzi grandi. Gli altri controllano le quattro rive, i pali che seguono il fondale
e il pianificatore, che sceglie l'orientamento verso la terraferma.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E
from genworld import insediamenti as I
from genworld import mappa as M
from genworld import pescatori as P
from test_botteghe import costruisci


def pescatore(porta=E.NORD, larghezza=17, profondita=12, x=1, z=10, fondale=1, palafitta=True, base=5):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=base, piani=1, seme=3, porta=porta,
                      tipologia="pescatore", palafitta=palafitta, fondale=fondale, stile="prato")


class TestPescatoreDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(pescatore())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), ("air", {}))[0]

    def conta(self, nome):
        return sum(1 for v in self.b.values() if v[0] == nome)

    def test_il_tavolato_alto_e_il_molo_basso(self):
        self.assertEqual(self.nome(11, 6, 13), "slab")                 # la piattaforma alta
        self.assertEqual(self.nome(2, 4, 12), "slab")                  # il molo basso, un blocco sopra il pelo dell'acqua
        self.assertEqual(self.conta("scaffolding"), 6)

    def test_la_capanna_ha_il_tetto_di_quercia_scura_e_gli_arredi(self):
        for n, q in (("door", 2), ("barrel", 4), ("cauldron", 1), ("cartography_table", 1), ("crafting_table", 1),
                     ("chiseled_bookshelf", 1), ("chest", 1), ("trapped_chest", 1), ("lantern", 2), ("torch", 2)):
            self.assertEqual(self.conta(n), q, n)
        tetto = {k[1] for k, v in self.b.items() if v[0] == "stairs" and v[1].get("material") == "dark_oak"}
        self.assertEqual(max(tetto), 13)
        self.assertTrue({10, 11, 12, 13} <= tetto, tetto)

    def test_diciannove_pali_di_tronco_scendono_nel_lago(self):
        pali = [k for k, v in self.b.items() if v[0] == "log" and k[1] == 2]
        self.assertEqual(len(pali), len(P._PALI))
        self.assertEqual(len(P._PALI), 19)

    def test_nessun_blocco_fuori_dal_lotto(self):
        for (x, y, z) in self.b:
            self.assertTrue(1 <= x <= 17 and 10 <= z <= 21, (x, y, z))


class TestPescatoreOrientato(unittest.TestCase):

    def test_le_quattro_rive_ruotano_lo_stesso_disegno(self):
        rif = costruisci(pescatore())
        nomi = sorted(v[0] for v in rif.values())
        for porta, (larg, prof) in ((E.EST, (12, 17)), (E.SUD, (17, 12)), (E.OVEST, (12, 17))):
            with self.subTest(porta=porta):
                b = costruisci(pescatore(porta=porta, larghezza=larg, profondita=prof))
                self.assertEqual(sorted(v[0] for v in b.values()), nomi)

    def test_i_pali_scendono_fino_al_fondale_del_lago(self):
        # (base, fondale, primo blocco di palo): nel disegno il pelo dell'acqua e' a base - 2 e i pali fissi finiscono a base - 3
        for base, fondale, primo in ((5, 1, 2), (9, 3, 4), (9, 5, 6)):
            with self.subTest(base=base, fondale=fondale):
                b = costruisci(pescatore(base=base, fondale=fondale))
                for u, v in P._PALI:
                    colonna = [y for (x, y, z), val in b.items() if (x, z) == (1 + u, 10 + v) and val[0] == "log"
                               and y <= base - 3]
                    self.assertEqual((min(colonna), max(colonna)), (primo, base - 3), (u, v))

    def test_senza_palafitta_o_in_un_lotto_piccolo_resta_il_capanno_di_prima(self):
        for ed in (pescatore(palafitta=False), pescatore(larghezza=9, profondita=13, x=1, z=10)):
            b = costruisci(ed)
            self.assertEqual(sum(1 for v in b.values() if v[0] == "cartography_table"), 0)

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 3, 0))
        for nome, prop in P._BLOCCHI:
            r = v.block.from_universal(Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop.items()}))
            self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop, r))
            self.assertNotEqual(r[0].base_name, "air", (nome, prop))


class TestPianificaPalafitte(unittest.TestCase):

    def test_la_capanna_guarda_la_terraferma(self):
        cls = np.full((300, 300), M.PIANURA, np.uint8)
        cls[100:180, 60:180] = M.MARE if M.MARE not in (M.OCEANO,) else 9
        h = np.full((300, 300), 70, np.int32)
        h[100:180, 60:180] = 58
        livello = np.zeros((300, 300), np.int32)
        livello[100:180, 60:180] = 62
        trovate = 0
        for seme in range(4):
            edifici, _, _ = I.pianifica(cls, h, livello, 62, seed=seme)
            for ed in edifici:
                if ed.tipologia != "pescatore":
                    continue
                trovate += 1
                self.assertTrue(ed.palafitta)
                self.assertEqual((ed.base, ed.fondale), (64, 58))
                self.assertEqual(sorted((ed.larghezza, ed.profondita)), [12, 17])
                self.assertEqual((ed.larghezza, ed.profondita), (17, 12) if ed.porta in (E.NORD, E.SUD) else (12, 17))
                # la riva (il lato della porta) ha terra subito oltre
                z0, z1, x0, x1 = ed.z, ed.z1, ed.x, ed.x1
                banda = {E.NORD: cls[z0 - 4:z0, x0:x1], E.SUD: cls[z1:z1 + 4, x0:x1],
                         E.EST: cls[z0:z1, x1:x1 + 4], E.OVEST: cls[z0:z1, x0 - 4:x0]}[ed.porta]
                self.assertGreaterEqual(float((banda == M.PIANURA).mean()), 0.5)
        self.assertGreater(trovate, 0)


if __name__ == "__main__":
    unittest.main()
