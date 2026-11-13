"""Le abitazioni con un concept approvato (docs/concept/<tipo>/scheda.md) usano solo i materiali della scheda.

L'immagine e' il contratto: se il codice mette un blocco che la scheda non prevede, questo test fallisce.
Per cambiare un materiale si aggiorna PRIMA la scheda (e si ha l'ok dell'utente), poi questa lista.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E

ARIA = "air"


class Registratore:
    """Uno scrittore finto che si ricorda cosa e' stato chiesto (nome e proprieta') per ogni id."""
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


# Materiali ammessi dalla scheda, come (nome universale, material).
RURALE_MATERIALI = {
    ("planks", "spruce"), ("planks", "dark_oak"), ("log", "spruce"),
    ("stairs", "dark_oak"), ("stairs", "spruce"), ("slab", "dark_oak"), ("slab", "spruce"),
    ("door", "spruce"), ("fence", "spruce"), ("fence_gate", "spruce"), ("trapdoor", "spruce"),
}
# Blocchi senza `material` ammessi: pietra del basamento, vetri, orto, luci, e l'arredo interno.
RURALE_ALTRI = {
    "cobblestone", "mossy_cobblestone", "glass_pane", "campfire", "farmland", "water", "wheat", "carrots",
    "lantern", "ladder", "bed", "furnace", "crafting_table", "chest", "bookshelf", "torch", "barrel",
}


def blocchi_usati(ed) -> set:
    """Tutti i (nome, material) che la costruzione di `ed` posa, su una griglia di chunk attorno."""
    s = Registratore()
    tav = E.TavolozzaEdilizia(s)
    trovati = set()
    for cx in range(-2, 3):
        for cz in range(-2, 3):
            out = np.zeros((16, 80, 16), np.uint32)
            E.costruisci(out, 0, ed.x + cx * 16 - 8, ed.z + cz * 16 - 8, ed, tav)
            for i in np.unique(out):
                nome, prop = s.inverso[int(i)]
                if nome != ARIA:
                    trovati.add((nome, prop.get("material")))
    return trovati


class TestPaletteRurale(unittest.TestCase):

    def casa(self, stile="prato", porta=E.NORD, larghezza=9, profondita=9, piani=1):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=piani,
                          seme=3, stile=stile, porta=porta, tipologia="rurale")

    def controlla(self, ed):
        for nome, materiale in blocchi_usati(ed):
            if materiale is None:
                self.assertIn(nome, RURALE_ALTRI, f"{nome} non e' nella scheda della rurale")
            else:
                self.assertIn((nome, materiale), RURALE_MATERIALI,
                              f"{nome} di {materiale} non e' nella scheda della rurale")

    def test_la_palette_e_quella_del_concept(self):
        self.controlla(self.casa())

    def test_il_bioma_non_cambia_i_materiali(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            with self.subTest(stile=stile):
                self.controlla(self.casa(stile=stile))

    def test_tutte_le_porte_e_due_piani(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                self.controlla(self.casa(porta=porta, piani=2, larghezza=11, profondita=8))

    def test_muri_e_telaio_sono_d_abete_e_il_tetto_di_quercia_scura(self):
        usati = blocchi_usati(self.casa())
        self.assertIn(("planks", "spruce"), usati)
        self.assertIn(("log", "spruce"), usati)
        self.assertIn(("stairs", "dark_oak"), usati)
        self.assertNotIn(("planks", "oak"), usati)

    def test_lo_zoccolo_e_di_ciottoli_anche_muschiosi(self):
        usati = blocchi_usati(self.casa(larghezza=12, profondita=11))
        self.assertIn(("cobblestone", None), usati)
        self.assertIn(("mossy_cobblestone", None), usati)

    def test_le_altre_tipologie_non_sono_toccate(self):
        """Una casa senza concept continua a seguire lo stile del luogo."""
        ed = E.Edificio(x=4, z=4, larghezza=9, profondita=9, base=20, seme=3, stile="deserto",
                        tipologia="bottega")
        self.assertEqual(E.stile_effettivo(ed), "deserto")
        self.assertEqual(E.stile_effettivo(self.casa(stile="deserto")), "concept_rurale")


class TestCaminoRurale(unittest.TestCase):
    """Il camino del concept: canna di ciottoli vicino al colmo, larga 2 sopra la falda, cappello con fuoco e
    quattro botole in piedi."""

    def volume(self, porta=E.NORD, larghezza=11, profondita=9):
        ed = E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, seme=3,
                        tipologia="rurale", porta=porta)
        s = Registratore()
        tav = E.TavolozzaEdilizia(s)
        blocchi = {}
        for cx in range(-2, 3):
            for cz in range(-2, 3):
                out = np.zeros((16, 80, 16), np.uint32)
                ox, oz = ed.x + cx * 16 - 8, ed.z + cz * 16 - 8
                E.costruisci(out, 0, ox, oz, ed, tav)
                for lx, gy, lz in zip(*np.nonzero(out)):
                    blocchi[(ox + int(lx), int(gy), oz + int(lz))] = s.inverso[int(out[lx, gy, lz])]
        return ed, blocchi

    def test_per_ogni_porta_il_cappello_ha_il_fuoco_e_quattro_botole_in_piedi(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed, b = self.volume(porta=porta)
                fuochi = [k for k, v in b.items() if v[0] == "campfire"]
                self.assertEqual(len(fuochi), 1)
                x, y, z = fuochi[0]
                for dx, dz in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                    nome, prop = b[(x + dx, y, z + dz)]
                    self.assertEqual((nome, prop["open"]), ("trapdoor", "true"))
                self.assertEqual(b[(x, y - 1, z)][0], "cobblestone")      # il fuoco sta sulla pietra

    def test_la_canna_parte_dal_pavimento_ed_e_larga_due_sopra_la_falda(self):
        ed, b = self.volume()
        x, y, z = next(k for k, v in b.items() if v[0] == "campfire")
        for gy in range(ed.base, y):
            self.assertEqual(b[(x, gy, z)][0], "cobblestone", gy)
        # un livello sotto il restringimento il corpo e' un quadrato di 2 x 2
        livello = [k for k, v in b.items() if k[1] == y - 2 and v[0] == "cobblestone"]
        self.assertEqual(len(livello), 4)

    def test_il_camino_sta_vicino_al_muro_di_testata(self):
        ed, b = self.volume(porta=E.NORD)             # lungo x: le testate sono a x = 4 e x = 14
        x, y, z = next(k for k, v in b.items() if v[0] == "campfire")
        self.assertIn(x, (ed.x + 1, ed.x1 - 2))


if __name__ == "__main__":
    unittest.main()
