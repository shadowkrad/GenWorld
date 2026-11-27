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
    ("planks", "spruce"), ("planks", "dark_oak"), ("log", "spruce"), ("log", "oak"), ("wood", "oak"),
    ("stairs", "cobblestone"), ("chest", "wood"), ("stairs", "dark_oak"), ("stairs", "spruce"), ("slab", "dark_oak"), ("slab", "spruce"),
    ("door", "spruce"), ("fence", "spruce"), ("fence_gate", "spruce"), ("trapdoor", "spruce"),
}
# Blocchi senza `material` ammessi: pietra del basamento, vetri, orto, luci, e l'arredo interno.
RURALE_ALTRI = {
    "cobblestone", "mossy_cobblestone", "glass_pane", "campfire", "farmland", "water", "wheat", "carrots",
    "lantern", "ladder", "bed", "furnace", "crafting_table", "chest", "bookshelf", "torch", "grindstone", "flower_pot",
    "brick_block", "campfire", "planks", "barrel", "carpet", "cauldron", "composter",
}


def blocchi_usati(ed, con_variante: bool = False) -> set:
    """Tutti i (nome, material) che la costruzione di `ed` posa, su una griglia di chunk attorno.
    Con `con_variante` sono (nome, material, variant)."""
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
                    trovati.add((nome, prop.get("material"), prop.get("variant")) if con_variante
                                else (nome, prop.get("material")))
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
        self.assertIn(("log", "oak"), usati)          # i pali d'angolo sono di quercia, come li ha rifatti Alessio in gioco
        self.assertIn(("stairs", "dark_oak"), usati)
        self.assertNotIn(("planks", "oak"), usati)

    def test_lo_zoccolo_e_di_ciottoli_anche_muschiosi(self):
        usati = blocchi_usati(self.casa(larghezza=12, profondita=11))
        self.assertIn(("cobblestone", None), usati)
        self.assertIn(("mossy_cobblestone", None), usati)

    def test_le_altre_tipologie_non_sono_toccate(self):
        """Una casa senza concept continua a seguire lo stile del luogo."""
        senza_concept = next(t for t in E.TIPOLOGIE if t not in E.PALETTE_CONCEPT)     # la prima ancora senza concept
        ed = E.Edificio(x=4, z=4, larghezza=9, profondita=9, base=20, seme=3, stile="deserto",
                        tipologia=senza_concept)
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
                fuochi = sorted((k for k, v in b.items() if v[0] == "campfire"), key=lambda k: k[1])
                self.assertEqual(len(fuochi), 2)                 # il focolare a terra e il cappello in cima
                x, y, z = fuochi[-1]
                for dx, dz in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                    nome, prop = b[(x + dx, y, z + dz)]
                    self.assertEqual((nome, prop["open"]), ("trapdoor", "true"))
                self.assertEqual(b[(x, y - 1, z)][0], "cobblestone")      # il fuoco sta sulla pietra

    def test_la_canna_sale_dal_focolare_di_terra_fino_al_cappello(self):
        ed, b = self.volume()
        (fx, fy, fz), (x, y, z) = sorted((k for k, v in b.items() if v[0] == "campfire"), key=lambda k: k[1])
        self.assertEqual((fx, fz), (x, z))                       # il fuoco di terra sta sotto lo stesso camino
        self.assertEqual(fy, ed.base)                            # nel pavimento di ciottoli
        self.assertEqual(b.get((x, fy + 1, z), ("air",))[0], "air")           # sopra al focolare il vano e' libero
        for gy in range(fy + 2, y):
            self.assertEqual(b[(x, gy, z)][0], "cobblestone", gy)

    def test_il_camino_sta_vicino_al_muro_di_fondo(self):
        for porta, atteso in ((E.NORD, lambda ed, x, z: z == ed.z1 - 2), (E.SUD, lambda ed, x, z: z == ed.z + 1),
                              (E.OVEST, lambda ed, x, z: x == ed.x1 - 2), (E.EST, lambda ed, x, z: x == ed.x + 1)):
            with self.subTest(porta=porta):
                ed, b = self.volume(porta=porta)
                x, y, z = next(k for k, v in b.items() if v[0] == "campfire")
                self.assertTrue(atteso(ed, x, z), (x, z))


# --- la bottega ----------------------------------------------------------------------------------
BOTTEGA_MATERIALI = {
    ("planks", "oak"), ("log", "oak"), ("stairs", "deepslate_tile"), ("stairs", "deepslate_brick"),
    ("slab", "deepslate_tile"), ("slab", "smooth_stone"), ("door", "oak"), ("fence", "oak"), ("bars", "iron"),
    ("trapdoor", "oak"), ("stairs", "oak"), ("slab", "oak"),
}
BOTTEGA_ALTRI = {
    "stone_bricks", "sandstone", "calcite", "deepslate_tiles", "wool", "dirt", "plant",
    "glass_pane", "lantern", "barrel",
    # l'arredo interno e il banco del mestiere non sono nella scheda: nessun vincolo
    "ladder", "bed", "furnace", "crafting_table", "chest", "bookshelf", "torch", "grindstone", "flower_pot",
    "brick_block", "campfire",
} | {n for banco, attorno in E.BOTTEGA.values() for n in (banco, *attorno)}
BOTTEGA_VARIANTI = {"stone_bricks": {"normal", "cracked", "chiseled"}, "sandstone": {"smooth"}}


class TestPaletteBottega(unittest.TestCase):

    def casa(self, stile="prato", porta=E.NORD, piani=2, mestiere="falegname", larghezza=9, profondita=9):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=piani, seme=3,
                          stile=stile, porta=porta, tipologia="bottega", mestiere=mestiere)

    def controlla(self, ed):
        for nome, materiale, variante in blocchi_usati(ed, con_variante=True):
            if materiale is None:
                self.assertIn(nome, BOTTEGA_ALTRI, f"{nome} non e' nella scheda della bottega")
                if nome in BOTTEGA_VARIANTI:
                    self.assertIn(variante, BOTTEGA_VARIANTI[nome], f"{nome} {variante}")
            else:
                self.assertIn((nome, materiale), BOTTEGA_MATERIALI,
                              f"{nome} di {materiale} non e' nella scheda della bottega")

    def test_la_palette_e_quella_del_concept_per_ogni_stile_e_porta(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    self.controlla(self.casa(stile=stile, porta=porta))

    def test_interni_di_gemini_fornace_bancone_scala_letto_e_camino(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                nomi = [v[0] for v in b.values()]
                for n in ("furnace", "grindstone", "crafting_table", "flower_pot", "campfire", "bed"):
                    self.assertIn(n, nomi, n)
                self.assertGreaterEqual(nomi.count("slab"), 4)            # il bancone con la lastra liscia
                scale = [k for k, v in b.items() if v[0] == "stairs" and v[1].get("material") == "oak"]
                self.assertGreaterEqual(len(scale), 4)                    # la scala al primo piano

    def test_piano_terra_di_pietra_e_piano_alto_a_intonaco(self):
        ed = self.casa()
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
        # sul montante del piano terra (x0 + 3) non c'e' legno ma pietra squadrata
        self.assertEqual(blocchi[(ed.x + 3, ed.base + 1, ed.z)][0], "stone_bricks")
        # al piano alto: montante di quercia e, in mezzo, intonaco liscio (a volte una macchia di calcite)
        # (il piano alto sporge di uno: la sua parete sta a z - 1)
        y, za = ed.base + 4, ed.z - ed.sbalzo
        self.assertEqual(blocchi[(ed.x + 3, y, za)][:1], ("log",))
        riga = {blocchi[(x, y, za)][0] for x in range(ed.x + 1, ed.x1 - 1) if (x - ed.x) % 3}
        self.assertTrue(riga <= {"sandstone", "calcite"} and "sandstone" in riga, riga)

    def test_il_tetto_e_di_ardesia_con_il_bordo_di_mattoni(self):
        usati = blocchi_usati(self.casa())
        self.assertIn(("stairs", "deepslate_tile"), usati)
        self.assertIn(("stairs", "deepslate_brick"), usati)
        self.assertNotIn(("stairs", "spruce"), usati)

    def test_inferriate_tendalino_e_fioriere(self):
        usati = blocchi_usati(self.casa())
        nomi = {n for n, _ in usati}
        self.assertIn("bars", nomi)           # le inferriate del piano terra
        self.assertIn("wool", nomi)           # il tendalino
        self.assertIn("plant", nomi)          # i fiori delle fioriere

    def test_il_primo_piano_sporge_su_mensole(self):
        ed = self.casa()
        self.assertEqual(ed.sbalzo, 1)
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
        solaio = ed.base + ed.altezza_piano - 1
        # la trave tutt'attorno, un blocco fuori dal piano terra, a livello del solaio
        self.assertEqual(blocchi[(ed.x + 1, solaio, ed.z - 1)][:1], ("log",))
        self.assertEqual(blocchi[(ed.x - 1, solaio, ed.z + 1)][:1], ("log",))
        # una mensola (scala rovesciata) sotto la trave, sul montante
        nome, prop = blocchi[(ed.x + 3, solaio - 1, ed.z - 1)]
        self.assertEqual((nome, prop["half"]), ("stairs", "top"))
        # il piano terra e' piu' piccolo: sul suo filo c'e' la pietra, e fuori, a quota del piano terra, niente
        self.assertEqual(blocchi[(ed.x + 3, ed.base + 1, ed.z)][0], "stone_bricks")
        self.assertNotIn((ed.x + 1, ed.base + 1, ed.z - 1), blocchi)
        # il tetto copre anche lo sbalzo
        x0, z0, x1, z1 = ed.ingombro_tetto()
        self.assertEqual(x0, ed.x - ed.gronda - ed.sbalzo)

    def test_una_bottega_a_un_piano_non_sporge(self):
        self.assertEqual(self.casa(piani=1).sbalzo, 0)

    def test_c_e_un_abbaino_nel_tetto(self):
        ed = self.casa(larghezza=11, profondita=9)
        usati = blocchi_usati(ed)
        self.assertIn(("slab", "deepslate_tile"), usati)       # la tettoia dell'abbaino


if __name__ == "__main__":
    unittest.main()


# --- il ranch ------------------------------------------------------------------------------------------
RANCH_MATERIALI = {
    ("planks", "oak"), ("log", "oak"), ("stairs", "oak"), ("stairs", "cobblestone"), ("slab", "oak"),
    ("fence", "oak"), ("fence_gate", "oak"), ("trapdoor", "oak"), ("door", "oak"),
}
RANCH_ALTRI = {"cobblestone", "glass_pane", "hay_block", "cauldron", "lantern", "chest",
               "ladder", "bed", "furnace", "crafting_table", "bookshelf", "torch", "barrel"}


def volume(ed):
    """Tutti i blocchi posati da `ed`: {(x, y, z): (nome, proprieta')}."""
    s = Registratore()
    tav = E.TavolozzaEdilizia(s)
    blocchi = {}
    for cx in range(-3, 4):
        for cz in range(-3, 4):
            out = np.zeros((16, 80, 16), np.uint32)
            ox, oz = ed.x + cx * 16 - 8, ed.z + cz * 16 - 8
            E.costruisci(out, 0, ox, oz, ed, tav)
            for lx, gy, lz in zip(*np.nonzero(out)):
                blocchi[(ox + int(lx), int(gy), oz + int(lz))] = s.inverso[int(out[lx, gy, lz])]
    return blocchi


class TestRanch(unittest.TestCase):

    def casa(self, stile="prato", porta=E.NORD, larghezza=11, profondita=9):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, seme=3, stile=stile,
                          porta=porta, tipologia="ranch")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, RANCH_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), RANCH_MATERIALI, f"{nome} {materiale}")

    def test_il_tetto_e_bicolore_ciottoli_sul_bordo_e_quercia_dentro(self):
        usati = blocchi_usati(self.casa())
        self.assertIn(("stairs", "cobblestone"), usati)
        self.assertIn(("stairs", "oak"), usati)

    def test_la_tettoia_ha_quattro_pali_alti_tre_e_la_copertura(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                rx0, rx1, rz0, rz1, lungo_x = E.recinto_ranch(ed)
                lungo = (rx1 - rx0 if lungo_x else rz1 - rz0) - 1
                pali = [(x, z) for (x, y, z), v in b.items()
                        if y == ed.base + 2 and v[0] == "fence" and rx0 < x < rx1 and rz0 < z < rz1]
                self.assertEqual(len(pali), 4)
                # la copertura: lastre di quercia dentro, staccionata sul perimetro, a base + 3
                coperte = [k for k, v in b.items() if k[1] == ed.base + 3 and v[0] == "slab"
                           and rx0 < k[0] < rx1 and rz0 < k[2] < rz1]
                self.assertEqual(len(coperte), (lungo - 2) * 1)
                # sotto la copertura c'e' la luce libera di tre blocchi tranne i pali
                self.assertNotIn(("fence"), [b.get((rx0 + 2, ed.base + 1, rz0 + 2), ("",))[0]])

    def test_dentro_fieno_baule_abbeveratoio_e_lanterna(self):
        ed = self.casa()
        nomi = [v[0] for v in volume(ed).values()]
        self.assertEqual(nomi.count("hay_block"), 2)
        for n in ("chest", "cauldron", "lantern"):
            self.assertIn(n, nomi)

    def test_i_cavalli_stanno_dentro_la_tettoia(self):
        from genworld import fauna as F
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            for larghezza, profondita in ((11, 9), (9, 11)):
                with self.subTest(porta=porta, larghezza=larghezza):
                    ed = self.casa(porta=porta, larghezza=larghezza, profondita=profondita)
                    rx0, rx1, rz0, rz1, _ = E.recinto_ranch(ed)
                    b = volume(ed)
                    for a in F.per_ranch([ed], seed=5):
                        self.assertTrue(rx0 + 1 <= a.x <= rx1 and rz0 + 1 <= a.z <= rz1, (a.x, a.z))
                        cella = (int(np.floor(a.x)), int(ed.base), int(np.floor(a.z)))
                        self.assertNotIn(cella, b, "un cavallo nato dentro un blocco")


MULINO_MATERIALI = {("planks", "dark_oak"), ("log", "dark_oak"), ("stairs", "dark_oak"), ("door", "dark_oak"),
                    ("planks", "spruce"), ("log", "spruce"), ("stairs", "spruce"), ("slab", "spruce"),
                    ("fence", "spruce"), ("fence_gate", "spruce")}
MULINO_ALTRI = {"cobblestone", "stone_bricks", "glass_pane", "hay_block", "chest", "barrel", "ladder", "water",
                "farmland", "wheat", "lantern", "wool"}


class TestMulino(unittest.TestCase):

    def mulino(self, porta=E.NORD, larghezza=14, profondita=12):
        if porta in (E.EST, E.OVEST):
            larghezza, profondita = profondita, larghezza
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=2, seme=3,
                          porta=porta, tipologia="mulino")

    def test_materiali_del_concept(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            for larghezza, profondita in ((9, 9), (14, 12)):
                with self.subTest(porta=porta, larghezza=larghezza):
                    for nome, materiale in blocchi_usati(self.mulino(porta, larghezza, profondita)):
                        if materiale is None:
                            self.assertIn(nome, MULINO_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), MULINO_MATERIALI, f"{nome} {materiale}")

    def test_le_pale_stanno_fuori_dal_lotto_e_sono_grandi_raggio_cinque(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.mulino(porta)
                b = volume(ed)
                fuori = lambda k: not (ed.x <= k[0] < ed.x1 and ed.z <= k[2] < ed.z1)
                lana = [k for k, v in b.items() if v[0] == "wool" and k[1] < ed.base + 12]
                self.assertGreater(len(lana), 8)
                self.assertTrue(all(fuori(k) for k in lana), "vele dentro il lotto")
                croce = [k for k, v in b.items() if v[0] == "fence" and fuori(k) and k[1] < ed.base + 12]
                self.assertEqual(max(k[1] for k in croce) - min(k[1] for k in croce), 10)
                piano_x = len({k[0] for k in croce}) == 1
                orizz = (lambda k: k[2]) if piano_x else (lambda k: k[0])
                self.assertEqual(max(orizz(k) for k in croce) - min(orizz(k) for k in croce), 10)

    def test_granaio_e_campicello_solo_se_il_lotto_e_grande(self):
        grande = volume(self.mulino())
        nomi = {v[0] for v in grande.values()}
        self.assertTrue({"hay_block", "wheat", "farmland", "water"} <= nomi)
        piccolo = {v[0] for v in volume(self.mulino(larghezza=9, profondita=9)).values()}
        self.assertNotIn("hay_block", piccolo)

    def test_torre_di_pietra_sotto_e_quercia_scura_sopra(self):
        ed = self.mulino()
        b = volume(ed)
        piano_terra = {v[0] for (x, y, z), v in b.items() if ed.base <= y < ed.base + 4 and "stone" in v[0] + "stone"}
        self.assertIn("stone_bricks", piano_terra)
        alto = {(v[0], v[1].get("material")) for (x, y, z), v in b.items() if y == ed.base + 5}
        self.assertIn(("planks", "dark_oak"), alto)


# --- il graticcio --------------------------------------------------------------------------------------
GRATICCIO_MATERIALI = {
    ("log", "dark_oak"), ("planks", "dark_oak"), ("stairs", "dark_oak"), ("trapdoor", "dark_oak"),
    ("door", "dark_oak"), ("fence", "dark_oak"), ("stairs", "spruce"), ("slab", "spruce"),
    ("stairs", "stone_brick"), ("stairs", "brick"), ("fence", "spruce"),
}
GRATICCIO_ALTRI = {"cobblestone", "stone_bricks", "calcite", "brick_block", "campfire", "glass_pane", "water",
                   "ladder", "bed", "furnace", "crafting_table", "chest", "bookshelf", "torch", "barrel"}


class TestGraticcio(unittest.TestCase):

    def casa(self, stile="bosco", porta=E.NORD, piani=2, larghezza=11, profondita=9):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=piani, seme=3,
                          stile=stile, porta=porta, tipologia="graticcio")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, GRATICCIO_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), GRATICCIO_MATERIALI, f"{nome} {materiale}")

    def test_piano_terra_di_ciottoli_e_piano_alto_a_graticcio_bianco(self):
        ed = self.casa()
        b = volume(ed)
        self.assertEqual(b[(ed.x + 1, ed.base + 1, ed.z)][0], "cobblestone")          # il piano terra
        self.assertEqual(b[(ed.x, ed.base + 1, ed.z)][0], "stone_bricks")            # il cantonale
        za = ed.z - ed.sbalzo
        y = ed.base + ed.altezza_piano
        self.assertEqual(b[(ed.x - 1, y, za)][:1], ("log",))                          # il montante d'angolo
        riga = {b[(x, y + 2, za)][0] for x in range(ed.x, ed.x1) if (x, y + 2, za) in b}
        self.assertIn("calcite", riga)                                               # il tamponamento bianco

    def test_la_croce_di_sant_andrea_ha_cinque_pezzi(self):
        ed = self.casa()
        b = volume(ed)
        za, xa = ed.z - ed.sbalzo, ed.x - ed.sbalzo
        y0 = ed.base + ed.altezza_piano
        # il primo modulo della parete nord del piano alto: colonne 1..3 dopo il montante d'angolo
        pezzi = {(c, k): b.get((xa + c, y0 + k, za)) for c in (1, 2, 3) for k in (0, 1, 2)}
        self.assertEqual(pezzi[(2, 1)][:1], ("planks",))
        for c, verso, meta in ((1, "east", "bottom"), (3, "west", "bottom")):
            nome, prop = pezzi[(c, 0)]
            self.assertEqual((nome, prop["facing"], prop["half"]), ("stairs", verso, meta))
        for c, verso in ((1, "east"), (3, "west")):
            nome, prop = pezzi[(c, 2)]
            self.assertEqual((nome, prop["facing"], prop["half"]), ("stairs", verso, "top"))
        for c, k in ((2, 0), (2, 2), (1, 1), (3, 1)):
            self.assertEqual(pezzi[(c, k)][0], "calcite")

    def test_il_camino_e_di_mattoni_rossi_con_il_cappello_di_scale(self):
        ed = self.casa()
        b = volume(ed)
        fuochi = [k for k, v in b.items() if v[0] == "campfire"]
        self.assertEqual(len(fuochi), 1)
        x, y, z = fuochi[0]
        self.assertEqual(b[(x, y - 1, z)][0], "brick_block")
        scale = [b.get((x + dx, y, z + dz), ("",))[0] for dx, dz in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        self.assertEqual(scale, ["stairs"] * 4)

    def test_il_portale_e_ad_arco_in_pietra(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                cx, cz = (ed.x + ed.x1 - 1) // 2, (ed.z + ed.z1 - 1) // 2
                px, pz = {E.NORD: (cx, ed.z), E.SUD: (cx, ed.z1 - 1), E.OVEST: (ed.x, cz),
                          E.EST: (ed.x1 - 1, cz)}[porta]
                self.assertEqual(b[(px, ed.base + 2, pz)][0], "stone_bricks")
                spalle = [b[(px + dx, ed.base + 2, pz + dz)] for dx, dz in
                          (((-1, 0), (1, 0)) if porta in (E.NORD, E.SUD) else ((0, -1), (0, 1)))]
                self.assertTrue(all(n == "stairs" and p["half"] == "top" and p["material"] == "stone_brick"
                                    for n, p in spalle))

    def test_il_primo_piano_sporge(self):
        ed = self.casa()
        self.assertEqual(ed.sbalzo, 1)
        self.assertEqual(self.casa(piani=1).sbalzo, 0)

    def test_il_pozzo_ha_anello_acqua_pali_e_cupolino(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                acque = [k for k, v in b.items() if v[0] == "water"]
                self.assertEqual(len(acque), 1)
                x, y, z = acque[0]
                self.assertEqual(y, ed.base)
                anello = [(x + dx, y, z + dz) for dx in (-1, 0, 1) for dz in (-1, 0, 1) if (dx, dz) != (0, 0)]
                self.assertTrue(all(b[c][0] == "cobblestone" for c in anello))
                for dx, dz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                    self.assertEqual(b[(x + dx, y + 1, z + dz)][0], "fence")
                    self.assertEqual(b[(x + dx, y + 2, z + dz)][0], "fence")
                self.assertEqual(b[(x, y + 3, z)][0], "slab")
                self.assertEqual(b[(x, y + 2, z)][0], "fence")                      # la catena
                # staccato di due blocchi dal muro: fra il pozzo e il piano terra restano due celle libere
                x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
                if porta in (E.NORD, E.SUD):
                    self.assertEqual(x0 - (x + 1), 3)
                else:
                    self.assertEqual(z0 - (z + 1), 3)


# --- la locanda ----------------------------------------------------------------------------------------
LOCANDA_MATERIALI = {
    ("planks", "spruce"), ("log", "dark_oak"), ("stairs", "dark_oak"), ("planks", "dark_oak"),
    ("slab", "dark_oak"), ("door", "oak"), ("trapdoor", "spruce"), ("fence", "spruce"), ("fence", "oak"),
    ("stairs", "spruce"), ("slab", "spruce"),
}
LOCANDA_ALTRI = {"cobblestone", "stone_bricks", "glass_pane", "lantern", "campfire", "barrel", "carpet", "dirt",
                 "plant", "ladder", "bed", "furnace", "crafting_table", "chest", "bookshelf", "torch", "candle"}


class TestLocanda(unittest.TestCase):

    def casa(self, stile="prato", porta=E.NORD, piani=2, larghezza=12, profondita=12):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=piani, seme=3,
                          stile=stile, porta=porta, tipologia="locanda")

    def test_gli_interni_hanno_camino_bancone_tavoli_scala_e_tre_camere(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                nomi = [v[0] for v in b.values()]
                self.assertIn("campfire", nomi)                                   # il camino acceso
                self.assertGreaterEqual(sum(1 for v in b.values() if v[0] == "bed"), 6)  # almeno tre letti da due blocchi
                self.assertGreaterEqual(nomi.count("barrel"), 8)                  # lo scaffale di botti
                self.assertIn("candle", nomi)
                # la scala: quattro gradini d'abete che salgono al solaio, il primo a livello del vano
                gradini = sorted(y for (x, y, z), v in b.items()
                                 if v[0] == "stairs" and v[1].get("material") == "spruce"
                                 and x in range(ed.x + 1, ed.x + 5) and z == ed.z + 1)
                self.assertEqual(gradini, [ed.base, ed.base + 1, ed.base + 2, ed.base + 3])
                # la testa passa: sopra i gradini il solaio e' aperto
                for i in (1, 2):
                    self.assertNotIn((ed.x + 1 + i, ed.base + ed.altezza_piano - 1, ed.z + 1), b)

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, LOCANDA_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), LOCANDA_MATERIALI, f"{nome} {materiale}")

    def test_piano_terra_di_pietra_piano_alto_d_abete_con_travi_scure(self):
        ed = self.casa()
        b = volume(ed)
        self.assertEqual(b[(ed.x + 1, ed.base + 1, ed.z)][0], "cobblestone")
        self.assertEqual(b[(ed.x, ed.base + 1, ed.z)][0], "stone_bricks")
        y = ed.base + ed.altezza_piano
        self.assertEqual(b[(ed.x + 1, y, ed.z)][:1], ("planks",))            # abete
        self.assertEqual(b[(ed.x + 4, y, ed.z)][1]["material"], "dark_oak")   # il montante scuro
        self.assertEqual(b[(ed.x + 1, y + 3, ed.z)][1]["material"], "dark_oak")   # e la trave del solaio

    def test_il_portone_ha_due_battenti_con_le_cerniere_opposte(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                porte = [(k, v) for k, v in b.items() if v[0] == "door" and k[1] == ed.base]
                self.assertEqual(len(porte), 2)
                self.assertEqual({v[1]["hinge"] for _, v in porte}, {"left", "right"})
                self.assertTrue(all(v[1]["material"] == "oak" for _, v in porte))

    def test_due_abbaini_a_capanna_sullo_spiovente(self):
        ed = self.casa()
        b = volume(ed)
        lastre = [k for k, v in b.items() if v[0] == "slab" and v[1]["material"] == "dark_oak"]
        self.assertGreaterEqual(len(lastre), 6)          # due tettoie di tre lastre
        vetri = [k for k, v in b.items() if v[0] == "glass_pane" and k[1] > ed.base + 2 * ed.altezza_piano]
        self.assertEqual(len(vetri), 2)

    def test_insegna_tavoli_fioriere_e_camino_con_fuoco(self):
        ed = self.casa()
        nomi = [v[0] for v in volume(ed).values()]
        for n in ("lantern", "carpet", "plant", "campfire"):
            self.assertIn(n, nomi)
        self.assertIn("barrel", nomi)


# --- la fucina -----------------------------------------------------------------------------------------
FUCINA_MATERIALI = {("log", "dark_oak"), ("stairs", "deepslate_tile"), ("stairs", "deepslate_brick"),
                    ("stairs", "brick")}
FUCINA_ALTRI = {"stone_bricks", "cobblestone", "coarse_dirt", "gravel", "deepslate_tiles", "brick_block",
                "campfire", "blast_furnace", "anvil", "grindstone", "cauldron", "barrel", "chest", "lantern",
                "crafting_table", "lava"}


class TestFucina(unittest.TestCase):

    def casa(self, stile="montagna", porta=E.NORD, larghezza=10, profondita=10):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile=stile, porta=porta, tipologia="fucina", mestiere="fabbro")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, FUCINA_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), FUCINA_MATERIALI, f"{nome} {materiale}")

    def test_quattro_pilastri_massicci_e_il_davanti_aperto(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                x1, z1 = ed.x1 - 1, ed.z1 - 1
                for gx, gz in ((ed.x, ed.z), (x1, ed.z), (ed.x, z1), (x1, z1)):
                    for k in range(ed.altezza_piano):
                        self.assertEqual(b[(gx, ed.base + k, gz)][:2], ("log", {"axis": "y", "material": "dark_oak",
                                                                               "stripped": "false"}) if k < 3
                                         else b[(gx, ed.base + k, gz)][:2])
                # il davanti: tra i pilastri, a livello del suolo, niente muro
                fronte = {E.NORD: (ed.x + 2, ed.z), E.SUD: (ed.x + 2, z1), E.OVEST: (ed.x, ed.z + 2),
                          E.EST: (x1, ed.z + 2)}[porta]
                self.assertNotIn((fronte[0], ed.base + 1, fronte[1]), b)
                retro = {E.NORD: (ed.x + 2, z1), E.SUD: (ed.x + 2, ed.z), E.OVEST: (x1, ed.z + 2),
                         E.EST: (ed.x, ed.z + 2)}[porta]
                self.assertEqual(b[(retro[0], ed.base + 1, retro[1])][0], "stone_bricks")      # il retro e' di pietra

    def test_la_forgia_ha_altoforno_acceso_incudine_su_ceppo_e_vasca(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                b = volume(self.casa(porta=porta))
                forni = [(k, v) for k, v in b.items() if v[0] == "blast_furnace"]
                self.assertEqual(len(forni), 1)
                self.assertEqual(forni[0][1][1]["lit"], "true")
                incudini = [k for k, v in b.items() if v[0] == "anvil"]
                self.assertEqual(len(incudini), 1)
                x, y, z = incudini[0]
                self.assertEqual(b[(x, y - 1, z)][0], "log")                 # sul ceppo
                for n in ("cauldron", "grindstone", "barrel", "chest", "lantern"):
                    self.assertIn(n, [v[0] for v in b.values()])

    def test_arredi_di_gemini_banco_barili_lava_con_orlo(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                b = volume(self.casa(porta=porta))
                nomi = [v[0] for v in b.values()]
                self.assertGreaterEqual(nomi.count("barrel"), 4)
                self.assertGreaterEqual(nomi.count("chest"), 2)
                self.assertGreaterEqual(nomi.count("grindstone"), 2)
                self.assertIn("crafting_table", nomi)
                lave = [k for k, v in b.items() if v[0] == "lava"]
                self.assertEqual(len(lave), 1)
                x, y, z = lave[0]
                for dx_, dz_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    self.assertEqual(b[(x + dx_, y, z + dz_)][0], "stone_bricks")      # l'orlo, a filo del pavimento

    def test_il_camino_e_di_mattoni_rossi_con_il_cappello_di_scale(self):
        b = volume(self.casa())
        fuochi = [k for k, v in b.items() if v[0] == "campfire"]
        self.assertEqual(len(fuochi), 1)
        x, y, z = fuochi[0]
        self.assertEqual(b[(x, y - 1, z)][0], "brick_block")

    def test_tetto_d_ardesia_e_pavimento_di_terra_battuta(self):
        ed = self.casa()
        b = volume(ed)
        nomi = {v[0] for v in b.values()}
        self.assertIn("deepslate_tiles", nomi)
        pavimento = {b[(x, ed.base - 1, z)][0] for x in range(ed.x + 1, ed.x1 - 1) for z in range(ed.z + 1, ed.z1 - 1)}
        self.assertTrue(pavimento <= {"coarse_dirt", "gravel", "cobblestone", "lava", "stone_bricks"} and "coarse_dirt" in pavimento, pavimento)


# --- il palazzo patrizio -------------------------------------------------------------------------------
PATRIZIO_MATERIALI = {("stairs", "stone_brick"), ("stairs", "deepslate_tile"), ("slab", "stone_brick"),
                      ("door", "dark_oak"), ("trapdoor", "dark_oak"), ("bars", "iron"), ("wall", "stone_brick"),
                      ("fence", "dark_oak")}
PATRIZIO_ALTRI = {"calcite", "sandstone", "stone_bricks", "smooth_stone", "stained_terracotta", "campfire",
                  "glass_pane", "lantern", "ladder", "dirt", "plant", "barrel", "chest", "cauldron", "carpet", "bookshelf", "bed",
                  "lectern"}


class TestPatrizio(unittest.TestCase):

    def casa(self, stile="nobile", porta=E.NORD, larghezza=13, profondita=13):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=3, seme=3,
                          stile=stile, porta=porta, tipologia="patrizio")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, PATRIZIO_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), PATRIZIO_MATERIALI, f"{nome} {materiale}")

    def test_loggiato_con_cinque_pilastri_e_portone_doppio_rientrato(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                for y in range(4):
                    colonne = {(x, z) for (x, yy, z), v in b.items() if yy == ed.base + y and v[0] == "smooth_stone"}
                    self.assertEqual(len(colonne), 10, y)                          # 5 pilastri, ciascuno 1 x 2
                porte = [k for k, v in b.items() if v[0] == "door" and k[1] == ed.base]
                self.assertEqual(len(porte), 2)
                self.assertEqual({b[k][1]["hinge"] for k in porte}, {"left", "right"})

    def test_il_piano_nobile_e_di_intonaco_con_fasce_e_quattro_balconcini(self):
        ed = self.casa()
        b = volume(ed)
        nomi = [v[0] for k, v in b.items() if k[1] in range(ed.base + 5, ed.base + 9)]
        self.assertIn("calcite", nomi)
        self.assertIn("sandstone", nomi)
        ringhiere = [k for k, v in b.items() if v[0] == "bars"]
        self.assertEqual(len(ringhiere), 4)
        piastre = [k for k, v in b.items() if v[0] == "slab" and k[1] == ed.base + 4]
        self.assertEqual(len(piastre), 8)

    def test_i_merli_corrono_tutt_attorno_sopra_la_cornice(self):
        ed = self.casa()
        b = volume(ed)
        cornice = [k for k, v in b.items() if k[1] == ed.base + 9 and v[0] == "sandstone"]
        merli = [k for k, v in b.items() if k[1] == ed.base + 10 and v[0] == "stone_bricks"]
        self.assertEqual(len(cornice), 4 * 12)
        self.assertGreaterEqual(len(merli), 24)

    def test_tetto_a_padiglione_con_sommita_piatta_di_terracotta_e_due_abbaini(self):
        ed = self.casa()
        b = volume(ed)
        piatta = [k for k, v in b.items() if v[0] == "stained_terracotta"]
        self.assertEqual({y for _, y, _ in piatta}, {ed.base + 13})
        self.assertEqual(len(piatta), 9)                       # il quadrato 3 x 3 dentro l'ultimo giro
        tegole = [k for k, v in b.items() if v[0] == "stairs" and v[1]["material"] == "deepslate_tile"]
        self.assertEqual({y for _, y, _ in tegole}, set(range(ed.base + 10, ed.base + 14)))
        abbaini = [k for k, v in b.items() if v[0] == "glass_pane" and k[1] == ed.base + 11]
        self.assertEqual(len(abbaini), 2)

    def test_interni_di_gemini_atrio_scalone_salone_e_camera(self):
        b = volume(self.casa())
        nomi = [v[0] for v in b.values()]
        for n in ("cauldron", "carpet", "bookshelf", "lectern", "bed", "barrel", "chest"):
            self.assertIn(n, nomi, n)
        self.assertGreaterEqual(len([1 for k, v in b.items() if v[0] == "stairs" and v[1].get("material") == "stone_brick"
                                     and k[1] < 25]), 8)             # lo scalone

    def test_un_solo_comignolo_con_fuoco(self):
        b = volume(self.casa())
        self.assertEqual(len([1 for k, v in b.items() if v[0] == "campfire" and k[1] >= 30]), 1)      # sul tetto; dentro c'e' il fuoco del salone


class TestFontanaPatrizio(unittest.TestCase):
    """La fontana sta dentro il lotto: il lotto e' 13 di fronte e 20 di profondita', il palazzo in fondo."""

    def casa(self, porta=E.NORD, larghezza=13, profondita=20):
        if porta in (E.EST, E.OVEST):
            larghezza, profondita = profondita, larghezza
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=3, seme=3,
                          stile="nobile", porta=porta, tipologia="patrizio")

    def test_la_fontana_ha_vasca_5x5_acqua_pilastrino_e_getto(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                acque = [k for k, v in b.items() if v[0] == "water"]
                self.assertEqual(len(acque), 9)                           # 8 di specchio + il getto
                self.assertEqual({y for _, y, _ in acque}, {ed.base, ed.base + 2})
                pilastrini = [k for k, v in b.items() if v[0] == "smooth_stone" and k[1] in (ed.base, ed.base + 1)
                              and k[1] >= ed.base]
                # i pilastri del loggiato (10 colonne x 2 quote) piu' i due blocchi del pilastrino
                self.assertEqual(len(pilastrini), 10 * 2 + 2)
                vasca = [k for k, v in b.items() if k[1] == ed.base and v[0] == "stone_bricks"
                         and any(abs(k[0] - a[0]) + abs(k[2] - a[2]) == 1 for a in acque if a[1] == ed.base)]
                self.assertGreaterEqual(len(vasca), 12)

    def test_la_fontana_resta_dentro_il_lotto(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                for (x, y, z), v in b.items():
                    if y >= ed.base - 1 and v[0] in ("water", "smooth_stone", "stone_bricks"):
                        self.assertTrue(ed.x <= x < ed.x1 and ed.z <= z < ed.z1, (x, y, z, v[0]))

    def test_il_palazzo_sta_in_fondo_al_lotto_con_la_piazza_davanti(self):
        ed = self.casa(porta=E.NORD)
        b = volume(ed)
        # il fronte del palazzo e' a z = ed.z + 7: nella piazza davanti non ci sono muri ma lastre di pietra
        self.assertNotIn((ed.x + 6, ed.base + 1, ed.z + 3), b)
        self.assertIn(b[(ed.x + 6, ed.base - 1, ed.z + 3)][0], ("smooth_stone", "stone_bricks"))
        self.assertEqual(b[(ed.x + 6, ed.base + 4, ed.z + 7)][0], "stone_bricks")        # il solaio sul fronte

    def test_il_tetto_copre_solo_il_palazzo_non_la_piazzetta(self):
        """Il tetto e' sospeso sopra la fontana se si calcola sul lotto invece che sul palazzo."""
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
                if porta == E.NORD:
                    palazzo = (x0, z0 + 7, x1, z1)
                elif porta == E.SUD:
                    palazzo = (x0, z0, x1, z1 - 7)
                elif porta == E.OVEST:
                    palazzo = (x0 + 7, z0, x1, z1)
                else:
                    palazzo = (x0, z0, x1 - 7, z1)
                alti = [k for k, v in b.items() if k[1] >= ed.base + 9 and v[0] != "campfire"]
                self.assertTrue(alti)
                for x, y, z in alti:
                    self.assertTrue(palazzo[0] <= x <= palazzo[2] and palazzo[1] <= z <= palazzo[3], (x, y, z))
                # sopra la fontana (la piazzetta) non c'e' niente oltre il terreno
                # (i balconcini sporgono di uno dal fronte: si lascia un margine di un blocco)
                piazzetta = [(x, y, z) for (x, y, z) in b if y >= ed.base + 2 and not
                             (palazzo[0] - 1 <= x <= palazzo[2] + 1 and palazzo[1] - 1 <= z <= palazzo[3] + 1)]
                self.assertEqual(piazzetta, [(x, y, z) for (x, y, z) in piazzetta if y == ed.base + 2])


# --- la baita ------------------------------------------------------------------------------------------
BAITA_MATERIALI = {("log", "spruce"), ("stairs", "spruce"), ("slab", "spruce"), ("planks", "spruce"),
                   ("door", "spruce"), ("trapdoor", "spruce"), ("fence", "spruce")}
BAITA_ALTRI = {"cobblestone", "glass_pane", "snow", "campfire", "lantern", "ladder", "bed", "furnace",
               "crafting_table", "chest", "bookshelf", "torch", "barrel"}


class TestBaita(unittest.TestCase):

    def casa(self, stile="montagna", porta=E.NORD, larghezza=9, profondita=10):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile=stile, porta=porta, tipologia="baita")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, BAITA_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), BAITA_MATERIALI, f"{nome} {materiale}")

    def test_pareti_a_tronchi_orizzontali_cantonali_in_piedi_zoccolo_di_ciottoli(self):
        ed = self.casa()
        b = volume(ed)
        x1, z1 = ed.x1 - 1, ed.z1 - 1
        # il filo nord: tronchi lungo x scortecciati; il filo est: tronchi lungo z
        self.assertEqual(b[(ed.x + 1, ed.base + 2, ed.z)][1], {"axis": "x", "material": "spruce", "stripped": "true"})
        self.assertEqual(b[(x1, ed.base + 2, ed.z + 1)][1], {"axis": "z", "material": "spruce", "stripped": "true"})
        for k in range(3):                                                # il cantonale: tronco in piedi
            self.assertEqual(b[(ed.x, ed.base + k, ed.z)][1]["axis"], "y")
        for k in (0, 1):                                                  # lo zoccolo di due corsi
            self.assertEqual(b[(ed.x + 1, ed.base + k, ed.z)][0], "cobblestone")

    def test_la_neve_sta_a_strisce_sugli_spioventi(self):
        ed = self.casa()
        b = volume(ed)
        nevi = [k for k, v in b.items() if v[0] == "snow"]
        self.assertGreater(len(nevi), 10)
        livelli = {y for _, y, _ in nevi}
        self.assertGreaterEqual(len(livelli), 2)
        self.assertTrue(all(b[k][1]["layers"] == "2" for k in nevi))

    def test_camino_di_ciottoli_oltre_il_colmo(self):
        b = volume(self.casa())
        fuochi = [k for k, v in b.items() if v[0] == "campfire"]
        self.assertEqual(len(fuochi), 1)
        x, y, z = fuochi[0]
        self.assertEqual(b[(x, y - 1, z)][0], "cobblestone")
        colmo = max(yy for (_, yy, _), v in b.items() if v[0] in ("slab", "stairs"))
        self.assertGreaterEqual(y, colmo)

    def test_il_portico_ha_legnaia_ringhiera_lanterna_e_tettoia(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                tronchi = [k for k, v in b.items() if v[0] == "log" and v[1]["stripped"] == "true"
                           and k[1] in (ed.base, ed.base + 1)]
                self.assertGreaterEqual(len([k for k in tronchi]), 6)
                nomi = [v[0] for v in b.values()]
                self.assertIn("lantern", nomi)
                lastre = [k for k, v in b.items() if v[0] == "slab" and k[1] == ed.base + 3]
                self.assertEqual(len(lastre), 6)

    def test_le_falde_scendono_fin_quasi_a_terra(self):
        for porta in (E.NORD, E.EST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                self.assertEqual(ed.gronda_tetto, 3)
                b = volume(ed)
                scale = [k for k, v in b.items() if v[0] == "stairs" and v[1]["material"] == "spruce"
                         and k[1] > ed.base]
                self.assertEqual(min(y for _, y, _ in scale), ed.base + 1)      # la gronda: a un blocco da terra
                x0, z0, x1, z1 = E.ingombro(ed, margine=0)
                self.assertEqual((x0, z0), (ed.x - 3, ed.z - 3))


# --- la dimora del deserto -----------------------------------------------------------------------------
DESERTO_MATERIALI = {("stairs", "sandstone"), ("slab", "sandstone"), ("slab", "birch"), ("fence", "birch"),
                     ("door", "birch"), ("trapdoor", "birch")}
DESERTO_ALTRI = {"sandstone", "wool", "carpet", "flower_pot", "torch", "glass_pane", "lantern", "ladder", "bed",
                 "furnace", "crafting_table", "chest", "bookshelf", "barrel"}


class TestDeserto(unittest.TestCase):

    def casa(self, stile="deserto", porta=E.NORD, larghezza=9, profondita=10):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile=stile, porta=porta, tipologia="deserto")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, DESERTO_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), DESERTO_MATERIALI, f"{nome} {materiale}")

    def test_cubo_d_arenaria_con_terrazza_praticabile_e_parapetto_a_gradoni(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                area = ed.larghezza * ed.profondita
                pavimento = [k for k, v in b.items() if k[1] == ed.base + 4 and v[0] == "sandstone"]
                self.assertEqual(len(pavimento), area)                       # la terrazza copre tutta la pianta
                self.assertFalse([k for k, v in b.items() if v[0] == "stairs" and v[1]["material"] == "deepslate_tile"])
                parapetto = [k for k, v in b.items() if k[1] == ed.base + 5 and v[0] in ("stairs", "slab")]
                self.assertGreater(len(parapetto), 20)
                torce = [k for k, v in b.items() if v[0] == "torch" and k[1] == ed.base + 6]
                self.assertEqual(len(torce), 4)                              # una a ogni cantonale della terrazza

    def test_la_scaletta_esterna_sale_dal_suolo_alla_terrazza_in_cinque_gradini(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                gradini = sorted(k[1] - ed.base for k, v in b.items() if v[0] == "stairs" and k[1] <= ed.base + 4
                                 and v[1]["material"] == "sandstone" and v[1]["half"] == "bottom"
                                 and not (ed.x <= k[0] < ed.x1 and ed.z <= k[2] < ed.z1))
                self.assertEqual(gradini, [0, 1, 2, 3, 4])

    def test_il_baldacchino_ha_quattro_pali_e_il_tendalino_a_strisce_rosse_e_gialle(self):
        ed = self.casa()
        b = volume(ed)
        lane = {(v[1]["color"]) for k, v in b.items() if v[0] == "wool" and k[1] == ed.base + 7}
        self.assertEqual(lane, {"red", "yellow"})
        self.assertEqual(len([1 for k, v in b.items() if v[0] == "wool" and k[1] == ed.base + 7]), 12)    # 3 x 4
        pali = [k for k, v in b.items() if v[0] == "fence" and k[1] in (ed.base + 5, ed.base + 6)]
        self.assertEqual(len(pali), 8)                                                # 4 pali alti 2

    def test_portale_con_tettoia_e_lanterna_vasi_di_cactus_e_persiane(self):
        ed = self.casa()
        b = volume(ed)
        nomi = [v[0] for v in b.values()]
        self.assertIn("lantern", nomi)
        self.assertGreaterEqual(nomi.count("flower_pot"), 4)
        self.assertGreaterEqual(len([1 for v in b.values() if v[0] == "trapdoor"]), 8)
        self.assertEqual(len([1 for k, v in b.items() if v[0] == "door" and k[1] == ed.base]), 1)


# --- la dimora della savana ----------------------------------------------------------------------------
SAVANA_MATERIALI = {("planks", "acacia"), ("log", "acacia"), ("fence", "acacia"), ("fence_gate", "acacia"),
                    ("door", "acacia"), ("trapdoor", "acacia"), ("slab", "smooth_stone")}
SAVANA_ALTRI = {"packed_mud", "wool", "glass_pane", "ladder", "farmland", "water", "melon", "hay_block",
                "coarse_dirt", "barrel", "lantern"}


class TestSavana(unittest.TestCase):

    def casa(self, stile="savana", porta=E.NORD, larghezza=9, profondita=11):
        if porta in (E.EST, E.OVEST):
            larghezza, profondita = profondita, larghezza
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile=stile, porta=porta, tipologia="savana")

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, SAVANA_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), SAVANA_MATERIALI, f"{nome} {materiale}")

    def test_cubo_d_assi_con_cantonali_di_tronco_zoccolo_di_fango_e_terrazza(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                piani_assi = [k for k, v in b.items() if k[1] == ed.base + 4 and v[0] in ("planks", "farmland", "water")]
                self.assertEqual(len(piani_assi), 9 * 7)                       # la terrazza copre il corpo 9 x 7
                fango = [k for k, v in b.items() if v[0] == "packed_mud" and k[1] == ed.base]
                self.assertGreaterEqual(len(fango), 20)                         # lo zoccolo del muro
                cantonali = [k for k, v in b.items() if v[0] == "log" and v[1]["axis"] == "y" and k[1] == ed.base + 1]
                self.assertEqual(len(cantonali), 4)
                alti = [k for k, v in b.items() if v[0] == "log" and k[1] == ed.base + 6]
                self.assertEqual(len(alti), 4)                                  # i cantonali salgono sopra la terrazza

    def test_scala_a_pioli_dal_suolo_alla_terrazza(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                pioli = sorted(k[1] - ed.base for k, v in b.items() if v[0] == "ladder")
                self.assertEqual(pioli, [0, 1, 2, 3, 4, 5])

    def test_tenda_arancione_e_gialla_orto_di_meloni_e_recinto(self):
        ed = self.casa()
        b = volume(ed)
        lane = {v[1]["color"] for k, v in b.items() if v[0] == "wool" and k[1] == ed.base + 7}
        self.assertEqual(lane, {"orange", "yellow"})
        self.assertEqual(len([1 for k, v in b.items() if v[0] == "wool" and k[1] == ed.base + 7]), 12)
        self.assertEqual(len([1 for k, v in b.items() if v[0] == "farmland"]), 8)
        meloni = [k for k, v in b.items() if v[0] == "melon"]
        self.assertEqual(len(meloni), 3)                                        # due sul tetto e uno nel recinto
        self.assertEqual(len([1 for v in b.values() if v[0] == "hay_block"]), 2)
        self.assertEqual(len([1 for v in b.values() if v[0] == "fence_gate"]), 1)

    def test_senza_lotto_profondo_non_c_e_recinto(self):
        ed = self.casa(profondita=9)
        nomi = [v[0] for v in volume(ed).values()]
        self.assertNotIn("fence_gate", nomi)
        self.assertNotIn("hay_block", nomi)


class TestBaitaPorta(unittest.TestCase):

    def casa(self, porta=E.NORD, larghezza=9, profondita=10):
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile="montagna", porta=porta, tipologia="baita")

    def test_la_porta_non_e_coperta_dal_tetto(self):
        """La porta sta sotto la testata (il colmo e' perpendicolare alla facciata): davanti alla porta, per tre blocchi
        e fino all'architrave, non c'e' tetto (era nascosta dalla falda quando il colmo correva lungo la facciata)."""
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            for larghezza, profondita in ((9, 9), (9, 10), (10, 9)):
                with self.subTest(porta=porta, larghezza=larghezza, profondita=profondita):
                    ed = self.casa(porta=porta, larghezza=larghezza, profondita=profondita)
                    b = volume(ed)
                    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
                    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
                    dx, dz = {E.NORD: (0, -1), E.SUD: (0, 1), E.OVEST: (-1, 0), E.EST: (1, 0)}[porta]
                    px, pz = {E.NORD: (cx, z0), E.SUD: (cx, z1), E.OVEST: (x0, cz), E.EST: (x1, cz)}[porta]
                    for d in (1, 2, 3):
                        for y in range(ed.base, ed.base + 3):
                            blocco = b.get((px + dx * d, y, pz + dz * d))
                            self.assertTrue(blocco is None or blocco[0] in ("lantern", "fence"), (d, y, blocco))
                    # e il colmo corre perpendicolare alla facciata: lo spiovente scende sui fianchi
                    scale = [k for k, v in b.items() if v[0] == "stairs" and v[1]["material"] == "spruce"
                             and k[1] == ed.base + 1]
                    self.assertTrue(scale)


# --- il capanno del pescatore ---------------------------------------------------------------------------
PESCATORE_MATERIALI = {("planks", "spruce"), ("log", "spruce"), ("stairs", "spruce"), ("slab", "spruce"),
                       ("door", "spruce"), ("trapdoor", "spruce"), ("fence", "spruce")}
PESCATORE_ALTRI = {"barrel", "cauldron", "chest", "lantern", "glass_pane", "ladder", "bed", "furnace",
                   "crafting_table", "bookshelf", "torch"}


class TestPescatore(unittest.TestCase):

    def casa(self, stile="prato", porta=E.NORD, larghezza=9, profondita=13):
        if porta in (E.EST, E.OVEST):
            larghezza, profondita = profondita, larghezza
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile=stile, porta=porta, tipologia="pescatore", palafitta=True, fondale=14)

    def test_la_palette_e_quella_del_concept(self):
        for stile in E.PALETTE:
            if stile.startswith("concept_"):
                continue
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                with self.subTest(stile=stile, porta=porta):
                    for nome, materiale in blocchi_usati(self.casa(stile=stile, porta=porta)):
                        if materiale is None:
                            self.assertIn(nome, PESCATORE_ALTRI, nome)
                        else:
                            self.assertIn((nome, materiale), PESCATORE_MATERIALI, f"{nome} {materiale}")

    def test_pali_grossi_di_tronco_dal_fondale_alla_piattaforma(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                colonne = {}
                for (x, y, z), v in b.items():
                    if v[0] == "log" and v[1]["axis"] == "y" and y <= ed.base:
                        colonne.setdefault((x, z), []).append(y)
                profonde = [c for c, ys in colonne.items() if min(ys) == ed.fondale]
                self.assertGreaterEqual(len(profonde), 11)                  # i pali della piattaforma e del molo
                for c in profonde:
                    ys = sorted(colonne[c])
                    self.assertEqual(ys, list(range(ys[0], ys[-1] + 1)))    # senza buchi

    def test_il_tavolato_copre_piattaforma_e_molo(self):
        ed = self.casa()
        b = volume(ed)
        tavole = [k for k, v in b.items() if v[0] == "planks" and k[1] == ed.base - 1]
        self.assertGreaterEqual(len(tavole), 9 * 9 + 5 * 4)                    # la piattaforma 9 x 9 e il molo 5 x 4

    def test_il_capanno_ha_il_tetto_a_capanna_con_la_porta_sotto_la_testata(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                porte = [k for k, v in b.items() if v[0] == "door" and k[1] == ed.base]
                self.assertEqual(len(porte), 1)
                px, _, pz = porte[0]
                dx, dz = {E.NORD: (0, -1), E.SUD: (0, 1), E.OVEST: (-1, 0), E.EST: (1, 0)}[porta]
                for d in (1, 2):
                    for y in (ed.base, ed.base + 1):
                        self.assertNotIn((px + dx * d, y, pz + dz * d), [k for k, v in b.items()
                                                                         if v[0] in ("stairs", "slab")
                                                                         and k[1] == y], (d, y))
                self.assertTrue([k for k, v in b.items() if v[0] == "stairs"])

    def test_molo_con_ringhiera_palo_di_testa_e_lanterna_barili_baule_e_calderone(self):
        ed = self.casa()
        b = volume(ed)
        nomi = [v[0] for v in b.values()]
        self.assertEqual(nomi.count("barrel"), 3)
        for n in ("chest", "cauldron", "lantern"):
            self.assertIn(n, nomi)
        self.assertGreaterEqual(len([1 for k, v in b.items() if v[0] == "fence" and k[1] == ed.base]), 15)
        lanterna = [k for k, v in b.items() if v[0] == "lantern" and v[1]["hanging"] == "false"]
        self.assertEqual(len(lanterna), 1)
        x, y, z = lanterna[0]
        self.assertEqual([b[(x, y - i, z)][0] for i in (1, 2, 3)], ["fence"] * 3)       # il palo alto tre


# --- la palafitta della palude ---------------------------------------------------------------------------
PALUDE_MATERIALI = {("planks", "dark_oak"), ("log", "dark_oak"), ("stairs", "dark_oak"), ("slab", "dark_oak"),
                    ("door", "dark_oak"), ("trapdoor", "dark_oak"), ("fence", "dark_oak")}
PALUDE_ALTRI = {"mossy_cobblestone", "cobblestone", "glass_pane", "cauldron", "brewing_stand", "barrel", "lantern",
                "moss_block", "moss_carpet", "red_mushroom", "brown_mushroom", "ladder", "campfire", "bed", "furnace",
                "crafting_table", "bookshelf", "torch", "chest", "brick_block", "stone_bricks", "flower_pot"}


class TestPalude(unittest.TestCase):

    def casa(self, porta=E.NORD, larghezza=9, profondita=10):
        if porta in (E.EST, E.OVEST):
            larghezza, profondita = profondita, larghezza
        return E.Edificio(x=4, z=4, larghezza=larghezza, profondita=profondita, base=20, piani=1, seme=3,
                          stile="prato", porta=porta, tipologia="palude", palafitta=True, fondale=14)

    def test_materiali_del_concept(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                for nome, materiale in blocchi_usati(self.casa(porta=porta)):
                    if materiale is None:
                        self.assertIn(nome, PALUDE_ALTRI, nome)
                    else:
                        self.assertIn((nome, materiale), PALUDE_MATERIALI, f"{nome} {materiale}")

    def test_pali_dal_fondale_e_calderone_sulla_veranda(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                profondi = {(x, z) for (x, y, z), v in b.items()
                            if v[0] == "log" and v[1]["axis"] == "y" and y == ed.fondale}
                self.assertGreaterEqual(len(profondi), 8)
                self.assertTrue(any(v[0] == "cauldron" for v in b.values()))
                self.assertTrue(any(v[0] == "brewing_stand" for v in b.values()))
                self.assertTrue(any(v[0] == "ladder" for v in b.values()))
                self.assertTrue(any(v[0] == "moss_block" for v in b.values()))


# --- la capanna della giungla ----------------------------------------------------------------------------
GIUNGLA_MATERIALI = {("planks", "jungle"), ("planks", "bamboo"), ("log", "jungle"), ("slab", "bamboo"),
                     ("door", "jungle"), ("fence", "bamboo"), ("leaves", "jungle"), ("stairs", "bamboo")}
GIUNGLA_ALTRI = {"bamboo_mosaic", "glass_pane", "lantern", "ladder", "vine", "chest", "barrel", "flower_pot",
                 "crafting_table", "cocoa", "bed", "furnace", "bookshelf", "torch", "campfire", "cobblestone",
                 "mossy_cobblestone", "brick_block"}


class TestGiungla(unittest.TestCase):

    def casa(self, porta=E.NORD):
        return E.Edificio(x=4, z=4, larghezza=9, profondita=9, base=20, piani=1, seme=3,
                          stile="giungla", porta=porta, tipologia="giungla")

    def test_materiali_del_concept(self):
        for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
            with self.subTest(porta=porta):
                for nome, materiale in blocchi_usati(self.casa(porta=porta)):
                    if materiale is None:
                        self.assertIn(nome, GIUNGLA_ALTRI, nome)
                    else:
                        self.assertIn((nome, materiale), GIUNGLA_MATERIALI, f"{nome} {materiale}")

    def test_piattaforma_sui_tronchi_con_scala_e_chioma(self):
        for porta in (E.NORD, E.SUD, E.EST, E.OVEST):
            with self.subTest(porta=porta):
                ed = self.casa(porta=porta)
                b = volume(ed)
                ponte = [c for c, v in b.items() if v[0] == "planks" and v[1].get("material") == "jungle"
                         and c[1] == ed.base + 4]
                self.assertGreaterEqual(len(ponte), 60)
                tronchi = {(x, z) for (x, y, z), v in b.items() if v[0] == "log" and y == ed.base + 1}
                self.assertGreaterEqual(len(tronchi), 17)                     # 4 tronchi 2x2 + il montante
                self.assertTrue(any(v[0] == "ladder" for v in b.values()))
                self.assertTrue(any(v[0] == "leaves" and y >= ed.base + 9 for (x, y, z), v in b.items()))
