"""La casetta rurale rifatta a mano in gioco da Alessio (docs/concept/rurale, 2026-11-27).

Il primo test fissa ogni pezzo della casa 9 x 9 con la porta a OVEST alle coordinate del mondo costruito a mano
(x 4..12, z 2..10, pavimento a y = 4); gli altri controllano le quattro porte e le misure che il mondo usa.
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E
from genworld import casette as CA

ARIA = "air"


class Registratore:
    """Uno scrittore finto che si ricorda nome e proprieta' di ogni blocco."""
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


def costruisci(ed, quota=0):
    """{(x, y, z): (nome, proprieta')} di tutto cio' che `ed` posa (griglia di chunk attorno alla casa)."""
    s = Registratore()
    tav = E.TavolozzaEdilizia(s)
    blocchi = {}
    for cx in range(-2, 4):
        for cz in range(-2, 4):
            out = np.zeros((16, 90, 16), np.uint32)
            ox, oz = cx * 16, cz * 16
            E.costruisci(out, quota, ox, oz, ed, tav)
            for lx, gy, lz in zip(*np.nonzero(out)):
                blocchi[(ox + int(lx), int(gy) + quota, oz + int(lz))] = s.inverso[int(out[lx, gy, lz])]
    return blocchi


def casa(porta=E.OVEST, larghezza=9, profondita=9, x=4, z=2, base=4):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=base, seme=3, porta=porta,
                      tipologia="rurale")


class TestCasaDiRiferimento(unittest.TestCase):
    """La casa del mondo di Alessio, blocco per blocco."""

    @classmethod
    def setUpClass(cls):
        cls.b = costruisci(casa())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[0]

    def prop(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[1]

    def test_il_pavimento_e_un_podio_di_ciottoli(self):
        for x in range(4, 13):
            for z in range(2, 11):
                if (x, z) != (11, 8) and (x, z) not in ((4, 2), (12, 2), (4, 10), (12, 10)):     # focolare e pali
                    self.assertEqual(self.nome(x, 4, z), "cobblestone" if (x, z) != (12, 4) else "mossy_cobblestone")

    def test_i_pali_d_angolo_sono_di_quercia_e_i_muri_cinque_blocchi(self):
        for x, z in ((4, 2), (12, 2), (4, 10), (12, 10)):
            for y in range(4, 9):
                self.assertEqual((self.nome(x, y, z), self.prop(x, y, z)["material"]), ("log", "oak"))
        for y, atteso in ((4, "cobblestone"), (5, "cobblestone"), (6, "planks"), (7, "planks"), (8, "planks")):
            self.assertEqual(self.nome(8, y, 2), atteso if (8, y) != (8, 4) else "cobblestone")

    def test_la_porta_e_il_gradino(self):
        self.assertEqual(self.nome(4, 5, 6), "door")
        self.assertEqual(self.prop(4, 5, 6)["half"], "lower")
        self.assertEqual(self.prop(4, 5, 6)["facing"], "east")
        self.assertEqual(self.prop(4, 6, 6)["half"], "upper")
        for z in (5, 6, 7):
            n, p = self.b[(3, 4, z)]
            self.assertEqual((n, p["material"], p["facing"]), ("stairs", "cobblestone", "east"))

    def test_le_finestre(self):
        for x, z in ((6, 2), (10, 2), (6, 10), (10, 10)):
            self.assertEqual((self.nome(x, 6, z), self.nome(x, 7, z)), ("glass_pane", "glass_pane"))
        for z in (4, 5):
            self.assertEqual((self.nome(12, 6, z), self.nome(12, 7, z)), ("glass_pane", "glass_pane"))
        self.assertEqual(self.nome(4, 11, 6), "glass_pane")                  # la finestrella del loft

    def test_il_tetto_a_falde_piene_con_il_colmo_di_lastre(self):
        for k in range(4):
            for x in range(3, 14):
                n, p = self.b[(x, 9 + k, 2 + k)]
                self.assertEqual((n, p["material"], p["facing"]), ("stairs", "dark_oak", "south"), (x, k))
                if (x, k) == (11, 2):                                                  # la canna del camino
                    continue
                n, p = self.b[(x, 9 + k, 10 - k)]
                self.assertEqual((n, p["material"], p["facing"]), ("stairs", "dark_oak", "north"), (x, k))
        for x in range(3, 14):
            n, p = self.b[(x, 13, 6)]
            self.assertEqual((n, p["material"], p["type"]), ("slab", "dark_oak", "bottom"))
        for x in (3, 13):
            self.assertEqual(self.prop(x, 12, 6)["type"], "top")
        for x in range(5, 12):
            self.assertEqual(self.prop(x, 12, 6)["material"], "dark_oak")
        # il sottotetto: assi di quercia scura dentro, di abete sulle testate
        self.assertEqual(self.prop(8, 10, 4)["material"], "dark_oak")
        self.assertEqual(self.prop(4, 10, 4)["material"], "spruce")

    def test_il_solaio_il_loft_e_la_scala_a_pioli(self):
        for x in range(4, 13):
            for z in range(3, 10):
                if (x, z) != (11, 6) and not (x == 11 and z in (7, 8, 9)):        # la scala e la canna del camino
                    self.assertEqual(self.nome(x, 9, z), "planks", (x, z))
        for y in range(5, 10):
            self.assertEqual((self.nome(11, y, 6), self.prop(11, y, 6)["facing"]), ("ladder", "west"))
        for z in (5, 7):
            n, p = self.b[(5, 10, z)]
            self.assertEqual((n, p["part"], p["facing"]), ("bed", "head", "west"))
            self.assertEqual(self.prop(6, 10, z)["part"], "foot")
        self.assertEqual(self.nome(5, 10, 6), "wood")
        self.assertEqual(self.prop(5, 11, 6)["plant"], "blue_orchid")

    def test_il_piano_terra(self):
        self.assertEqual(self.nome(5, 5, 3), "barrel")
        self.assertEqual(self.nome(5, 6, 3), "barrel")
        self.assertEqual(self.nome(8, 5, 3), "furnace")
        self.assertEqual(self.prop(7, 5, 3)["half"], "top")
        self.assertEqual(self.nome(8, 5, 9), "cauldron")
        self.assertEqual(self.nome(5, 6, 9), "bookshelf")
        self.assertEqual((self.prop(11, 5, 4)["connection"], self.prop(11, 5, 5)["connection"]), ("right", "left"))
        self.assertEqual(self.prop(11, 5, 4)["facing"], "west")
        for x in range(6, 10):
            for z in (5, 6, 7):
                self.assertEqual(self.nome(x, 5, z), "carpet")
        self.assertEqual(self.prop(7, 8, 6)["hanging"], "true")                    # la lanterna al soffitto

    def test_il_camino(self):
        self.assertEqual(self.nome(11, 4, 8), "campfire")                           # il focolare, a terra
        self.assertEqual(self.nome(11, 5, 8), ARIA)                                 # e sopra la canna e' vuota
        for y in range(6, 14):
            self.assertEqual(self.nome(11, y, 8), "cobblestone", y)
        for z in (7, 9):
            self.assertEqual(self.nome(11, 5, z), "cobblestone")
        self.assertEqual(self.nome(11, 14, 8), "campfire")
        for (x, z, verso) in ((11, 7, "north"), (11, 9, "south"), (10, 8, "west"), (12, 8, "east")):
            n, p = self.b[(x, 14, z)]
            self.assertEqual((n, p["facing"], p["open"]), ("trapdoor", verso, "true"))
        for x in (10, 11):
            for z in (7, 8):
                self.assertEqual(self.nome(x, 10, z), "cobblestone")

    def test_il_portico(self):
        for z in range(3, 10):
            n, p = self.b[(3, 8, z)]
            self.assertEqual((n, p["material"], p["facing"]), ("stairs", "dark_oak", "east"))
        for z in (3, 9):
            for y in (5, 6, 7):
                self.assertEqual(self.nome(3, y, z), "fence")
        self.assertEqual(self.nome(3, 7, 6), "lantern")
        self.assertEqual((self.prop(3, 5, 4)["plant"], self.prop(3, 5, 8)["plant"]), ("dandelion", "poppy"))

    def test_legnaia_compostiera_e_orto(self):
        self.assertEqual(self.prop(4, 4, 11)["axis"], "z")
        self.assertEqual(self.prop(5, 4, 11)["axis"], "x")
        self.assertEqual(self.nome(6, 5, 11), "log")
        self.assertEqual(self.nome(12, 4, 11), "composter")
        self.assertEqual(self.nome(9, 4, 15), "fence_gate")
        self.assertEqual(self.prop(9, 4, 15)["facing"], "south")
        for z in (12, 13, 14):
            self.assertEqual(self.nome(9, 3, z), "water")
            self.assertEqual((self.nome(8, 3, z), self.nome(8, 4, z)), ("farmland", "wheat"))
            self.assertEqual((self.nome(10, 3, z), self.nome(10, 4, z)), ("farmland", "carrots"))
        for x in range(7, 12):
            self.assertEqual(self.nome(x, 4, 11), "fence")


class TestMisureEPorte(unittest.TestCase):

    def test_ogni_porta_ha_la_porta_al_centro_del_proprio_muro(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            for larg, prof in ((9, 9), (7, 7), (10, 8), (8, 10), (10, 10), (11, 9)):
                with self.subTest(porta=porta, larg=larg, prof=prof):
                    ed = casa(porta=porta, larghezza=larg, profondita=prof)
                    b = costruisci(ed)
                    porte = [k for k, v in b.items() if v[0] == "door"]
                    self.assertEqual(len(porte), 2, porte)
                    x, _, z = porte[0]
                    cx, cz = (ed.x + ed.x1 - 1) // 2, (ed.z + ed.z1 - 1) // 2
                    if porta == E.OVEST:
                        self.assertEqual(x, ed.x)
                    elif porta == E.EST:
                        self.assertEqual(x, ed.x1 - 1)
                    elif porta == E.NORD:
                        self.assertEqual(z, ed.z)
                    else:
                        self.assertEqual(z, ed.z1 - 1)
                    self.assertEqual(sorted(k[1] for k in porte), [ed.base + 1, ed.base + 2])
                    centro = (x if porta in (E.NORD, E.SUD) else z)
                    larghezza_lato = larg if porta in (E.NORD, E.SUD) else prof
                    inizio = ed.x if porta in (E.NORD, E.SUD) else ed.z
                    self.assertLessEqual(abs(centro - (inizio + (larghezza_lato - 1) / 2)), 1)

    def test_l_interno_e_libero_e_il_tetto_chiude_i_muri(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            for larg, prof in ((9, 9), (7, 8), (10, 10)):
                with self.subTest(porta=porta, larg=larg, prof=prof):
                    ed = casa(porta=porta, larghezza=larg, profondita=prof)
                    b = costruisci(ed)
                    # sul filo dei muri, a quota base + 4, c'e' sempre un blocco (nessuna feritoia sotto la gronda)
                    for x in range(ed.x, ed.x1):
                        for z in range(ed.z, ed.z1):
                            if x in (ed.x, ed.x1 - 1) or z in (ed.z, ed.z1 - 1):
                                self.assertIn((x, ed.base + 4, z), b, (x, z))
                    # il pavimento: tutto ciottoli (salvo il focolare), e ci si cammina da base + 1
                    for x in range(ed.x, ed.x1):
                        for z in range(ed.z, ed.z1):
                            self.assertIn(b[(x, ed.base, z)][0], ("cobblestone", "mossy_cobblestone", "campfire", "log"))

    def test_il_loft_c_e_solo_nelle_case_larghe_almeno_nove(self):
        for larg, prof, loft in ((9, 9, True), (10, 9, True), (7, 7, False), (10, 7, False), (7, 10, True)):
            ed = casa(porta=E.OVEST, larghezza=larg, profondita=prof)
            nomi = [v[0] for v in costruisci(ed).values()]
            self.assertEqual("bed" in nomi, loft, (larg, prof))
            self.assertEqual("ladder" in nomi, loft, (larg, prof))

    def test_le_quattro_porte_sono_la_stessa_casa_ruotata(self):
        """I nomi dei blocchi (non i versi) a ogni cella locale (u, v, yy) sono quelli della casa a OVEST."""
        def locale(ed, b):
            L, W = CA.misure_rurale(ed)
            vmin = -((W - 1) // 2)
            if ed.porta == E.OVEST:
                ox, oz, du, dv = ed.x, ed.z + (W - 1) // 2, (1, 0), (0, 1)
            elif ed.porta == E.EST:
                ox, oz, du, dv = ed.x1 - 1, ed.z1 - 1 - (W - 1) // 2, (-1, 0), (0, -1)
            elif ed.porta == E.NORD:
                ox, oz, du, dv = ed.x1 - 1 - (W - 1) // 2, ed.z, (0, 1), (-1, 0)
            else:
                ox, oz, du, dv = ed.x + (W - 1) // 2, ed.z1 - 1, (0, -1), (1, 0)
            r = {}
            for (x, y, z), (n, p) in b.items():
                dx, dz = x - ox, z - oz
                u = dx * du[0] + dz * du[1]
                v = dx * dv[0] + dz * dv[1]
                r[(u, v, y - ed.base)] = (n, p.get("material"))
            return r
        rif = locale(casa(E.OVEST, 9, 9), costruisci(casa(E.OVEST, 9, 9)))
        for porta in (E.NORD, E.EST, E.SUD):
            with self.subTest(porta=porta):
                ed = casa(porta, 9, 9)
                self.assertEqual(locale(ed, costruisci(ed)), rif)

    def test_il_pavimento_rialzato_sposta_il_punto_di_lavoro(self):
        ed = casa()
        self.assertEqual(E.punto_lavoro(ed)[1], ed.base + 1)
        altra = E.Edificio(x=4, z=2, larghezza=9, profondita=9, base=4, tipologia="graticcio")
        self.assertEqual(E.punto_lavoro(altra)[1], altra.base)


class TestTraduzione(unittest.TestCase):

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        tr = PyMCTranslate.new_translation_manager()
        v = tr.get_version("java", (26, 2, 0))
        visti = set()
        for ed in (casa(porta=E.NORD), casa(porta=E.OVEST), casa(porta=E.OVEST, larghezza=7, profondita=7),
                   casa(porta=E.SUD, larghezza=8, profondita=10)):
            for (nome, prop) in costruisci(ed).values():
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
