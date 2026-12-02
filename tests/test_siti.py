"""Luoghi da scoprire (`siti.py`)."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from genworld import bauli as BA
from genworld import mappa as M
from genworld import siti as SI
from genworld.citta import Citta

MARE = 62
LATO = 1000


class Finto:
    def __init__(self):
        self.ids = {("air", ()): 0}
        self.id_aria = 0

    def blocco(self, nome, **pr):
        return self.ids.setdefault((nome, tuple(sorted(pr.items()))), len(self.ids))

    def nome(self, i):
        return next((n for (n, _), v in self.ids.items() if v == i), "?")


def mondo():
    """Un quarto di mare profondo, una foresta con un lago, pianure e una collina."""
    cls = np.full((LATO, LATO), M.PIANURA, np.uint8)
    h = np.full((LATO, LATO), 70, np.int32)
    cls[:, :300] = M.OCEANO
    h[:, :300] = 40
    cls[:, 300:310] = M.SPIAGGIA
    h[:, 300:310] = 64
    cls[600:1000, 310:700] = M.FORESTA
    cls[700:740, 400:440] = M.MARE
    h[700:740, 400:440] = 58
    cls[:300, 600:] = M.MONTAGNA
    h[:300, 600:] = 110
    cls[300:600, 400:900] = M.PRATERIA
    return cls, h


def siti(seed=1):
    cls, h = mondo()
    citta = [Citta(z=450, x=500, raggio=40, piazza=(450, 500), murata=True)]
    return SI.pianifica(cls, h, MARE, None, citta, seed=seed, tipi_spenti=frozenset()), cls, h


class TestPianifica(unittest.TestCase):
    def test_tutti_i_tipi_con_una_mappa_adatta(self):
        s, _, _ = siti()
        tipi = {x.tipo for x in s}
        for t in ("sommersa", "labirinto", "arena", "santuario", "segnale", "pesca", "museo"):
            self.assertIn(t, tipi, t)

    def test_il_santuario_e_una_cappella_chiusa_col_baule_dove_lo_cerca_il_libro(self):
        x = SI.Sito("santuario", 100, 100, 70, 1, "S")
        d = SI.disegna(x)
        self.assertEqual([(a, b, c, t) for a, b, c, t in d.forzieri], [(96, 71, 96, "santuario")])
        blocchi = self.blocchi(d)
        # la cappella di Alessio: porta doppia sulla facciata a sud, due campane, tappeto rosso, due leggii, tetto d'ardesia
        for dx in (-1, 0):
            self.assertEqual((blocchi[(100 + dx, 71, 103)][0], blocchi[(100 + dx, 72, 103)][0]), ("door", "door"))
        self.assertEqual([blocchi[(100 + dx, 80, 103)][0] for dx in (-1, 0)], ["bell", "bell"])
        self.assertEqual([blocchi[(100 + dx, 71, 97)][0] for dx in (-1, 0)], ["lectern", "lectern"])
        self.assertEqual(blocchi[(99, 71, 100)], ("carpet", {"color": "red"}))
        self.assertEqual(blocchi[(95, 75, 100)][1]["material"], "deepslate_tile")
        self.assertEqual(blocchi[(96, 71, 96)][0], "chest")
        # il pozzo nel cortile ha l'acqua, fra i quattro gradini di ciottoli muschiosi
        self.assertEqual(blocchi[(104, 70, 106)][0], "water")
        for x, z in ((103, 106), (105, 106), (104, 105), (104, 107)):
            self.assertEqual(blocchi[(x, 70, z)][1].get("material"), "mossy_cobblestone", (x, z))
        # le pareti sono chiuse: dietro e sui fianchi non c'e' un varco a parte le finestre e le inferriate
        for dx in range(-4, 4):
            self.assertIn(blocchi[(100 + dx, 73, 95)][0], ("stone_bricks", "stained_glass_pane", "bars"), dx)
        for dz in range(-4, 4):
            for lato in (-5, 4):
                self.assertNotEqual(blocchi.get((100 + lato, 72, 100 + dz), ("air",))[0], "air", (lato, dz))

    @staticmethod
    def blocchi(d):
        """Le primitive di un disegno come {(x, y, z): (nome, proprieta')}, l'ultima vince."""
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

    def test_il_santuario_si_traduce_e_sta_nel_suo_ingombro(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 3, 0))
        x = SI.Sito("santuario", 100, 100, 70, 1, "S")
        blocchi = self.blocchi(SI.disegna(x))
        m = SI.TIPI["santuario"]["mezzo"]
        for (bx, by, bz), (nome, prop) in blocchi.items():
            self.assertLessEqual(abs(bx - 100), m)
            self.assertLessEqual(abs(bz - 100), m)
        for nome, prop in {(n, tuple(sorted(p.items()))) for n, p in blocchi.values() if n != "air"}:
            r = v.block.from_universal(Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop}))
            self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop))
            self.assertNotEqual(r[0].base_name, "air", (nome, prop))

    def test_le_case_isolate_del_concept_si_disegnano_con_i_loro_elementi(self):
        attesi = {
            "casa_fungo": {"fungo_gambo", "fungo_rosso", "porta_ab:south:lower", "pioli:south", "alambicco",
                           "affumicatore:west", "letto:north:head", "libreria", "leggio:south", "fuoco", "tappeto"},
            "fattoria": {"terreno_arato", "grano", "acqua", "cancello", "calderone", "fieno", "fornace:east"},
            "maniero": {"tegole", "scala_tegole:south", "mattoni_rossi", "porta_ds:south:lower",
                        "porta_ds_r:south:lower", "muretto", "sbarre", "leggio:south"},
        }
        for tipo, nomi_attesi in attesi.items():
            with self.subTest(tipo=tipo):
                d = SI.disegna(SI.Sito(tipo, 100, 100, 70, 1, "X"))
                nomi = {p[7] for p in d.prim if p[0] in ("B", "E")}
                self.assertTrue(nomi_attesi <= nomi, nomi_attesi - nomi)
                # tutto cio' che si disegna ha un blocco noto (e traducibile): nessun nome inventato
                self.assertTrue(nomi <= set(SI.BLOCCHI) | {"aria"}, nomi - set(SI.BLOCCHI))

    def test_le_case_isolate_si_pianificano_sul_terreno_giusto(self):
        for tipo, classi in (("casa_albero", (SI.M.FORESTA,)), ("fattoria", (SI.M.PIANURA, SI.M.PRATERIA)),
                             ("maniero", (SI.M.PRATERIA, SI.M.MONTAGNA)), ("casa_fungo", (SI.M.FORESTA,))):
            self.assertIn(tipo, SI.TIPI)
            self.assertIsNotNone(SI.TIPI[tipo]["maschera"], tipo)
            self.assertIn(tipo, SI.NOMI)

    def test_la_casa_fungo_ha_due_forzieri_la_cappella_rossa_e_il_vano_vuoto(self):
        d = SI.disegna(SI.Sito("casa_fungo", 100, 100, 70, 1, "X"))
        self.assertEqual(sorted((a, b, c) for a, b, c, t in d.forzieri if t == "casa_fungo"),
                         [(98, 70, 101), (102, 75, 98)])
        # 12 blocchi d'altezza dalla superficie del muschio (g = 69): comignolo con il falo' a g + 11
        alti = [p for p in d.prim if p[0] == "B" and p[7] == "fuoco"]
        self.assertEqual(alti[0][2], 69 + 11)
        # il vano 5 x 5 e' svuotato (aria) e il gambo e' un anello ottagonale
        self.assertTrue(any(p[0] == "B" and p[7] == "aria" and p[1] == 98 and p[4] == 102 for p in d.prim))

    def test_la_piramide_ha_cinque_forzieri_la_trappola_di_tnt_e_i_guardiani(self):
        d = SI.disegna(SI.Sito("piramide", 100, 100, 70, 1, "X"))
        self.assertEqual(len(d.forzieri), 5)
        self.assertTrue(all(t == "piramide" for *_, t in d.forzieri))
        self.assertEqual(sorted(c.specie for c in d.creature), ["husk", "husk", "scheletro", "scheletro"])
        self.assertEqual(len(d.distributori), 2)
        nomi = {p[7] for p in d.prim if p[0] in ("B", "E")}
        for n in ("tnt", "piastra", "filo:x", "gancio:east", "distributore:west", "scala_arenaria:north",
                  "terra_arancio", "terra_blu", "teschio", "vaso_antico", "blocco_oro"):
            self.assertIn(n, nomi, n)
        # la piastra sta proprio sopra il TNT, al centro della cripta (g = 69)
        piastra = [p for p in d.prim if p[7] == "piastra"][0]
        tnt = [p for p in d.prim if p[7] == "tnt"][0]
        self.assertEqual((piastra[1], piastra[2], piastra[3]), (100, 69 - 8, 100))
        self.assertTrue(tnt[1] <= 100 <= tnt[4] and tnt[3] <= 100 <= tnt[6] and tnt[2] == 69 - 10)
        # alta 13: dal pavimento (g) alla cima d'oro (g + 12)
        self.assertEqual(max(p[5] for p in d.prim if p[0] == "B" and p[7] != "aria"), 69 + 12)

    def test_il_tempio_della_giungla_ha_quattro_forzieri_le_trappole_e_l_enigma(self):
        d = SI.disegna(SI.Sito("tempio_giungla", 100, 100, 70, 1, "X"))
        self.assertEqual(len(d.forzieri), 4)
        self.assertEqual(sorted(c.specie for c in d.creature), ["ragno_grotta", "scheletro", "scheletro"])
        self.assertEqual(len(d.distributori), 4)
        nomi = {p[7] for p in d.prim if p[0] in ("B", "E")}
        for n in ("filo:x", "gancio:east", "gancio:west", "leva:south", "porta_ferro:south:lower", "smeraldo",
                  "blocco_oro", "liana:north", "pioli:west", "scala_mattoni_m:north", "vaso_antico", "teschio"):
            self.assertIn(n, nomi, n)
        self.assertEqual(sum(1 for p in d.prim if p[7] == "leva:south"), 3)
        # il fastigio: g + 12 al massimo (g = 69), il fondo del sotterraneo a g - 5
        alti = [p[5] for p in d.prim if p[0] == "B" and p[7] not in ("aria", "foglie_gl")]
        self.assertLessEqual(max(alti), 69 + 12)
        self.assertEqual(min(p[2] for p in d.prim if p[0] == "B" and p[7] == "mattoni_m"), 69 - 5)

    def test_i_siti_del_fondale_hanno_tre_forzieri_e_gli_annegati(self):
        r = SI.disegna(SI.Sito("relitto", 100, 100, 40, 1, "X"))
        self.assertEqual(sorted(t for *_, t in r.forzieri), ["relitto_mappe", "relitto_provviste", "relitto_tesoro"])
        v = SI.disegna(SI.Sito("rovine_sommerse", 100, 100, 40, 1, "X"))
        self.assertEqual([t for *_, t in v.forzieri], ["rovine_sommerse"] * 3)
        for d in (r, v):
            self.assertEqual([c.specie for c in d.creature], ["annegato"] * 3)
            # niente aria: e' tutto sott'acqua, si disegnano solo i solidi (e le alghe, dove c'e' acqua)
            self.assertFalse(any(p[7] == "aria" for p in d.prim))
            nomi = {p[7] for p in d.prim if p[0] in ("B", "E")}
            self.assertTrue(nomi <= set(SI.BLOCCHI), nomi - set(SI.BLOCCHI))
        nr = {p[7] for p in r.prim}
        for n in ("assi_ds", "tronco_ds_s", "tronco_ab", "oro_grezzo", "barile", "leggio:south", "teschio", "catena"):
            self.assertIn(n, nr, n)
        # il relitto: lungo 23 (u da -11 a 11) e largo 9 sul fondale, 11 d'altezza al massimo (g = 39)
        solidi = [p for p in r.prim if p[7] in ("assi_ds", "assi_ab", "tronco_ab")]
        self.assertLessEqual(max(p[5] for p in solidi) - 39, 10)
        self.assertGreaterEqual(min(p[1] for p in solidi), 100 - 11)
        self.assertLessEqual(max(p[4] for p in solidi), 100 + 11)
        nv = {p[7] for p in v.prim}
        for n in ("granito_l", "lanterna_mare", "magma", "vaso_antico", "mattoni_s", "scala_pietra_alta:south"):
            self.assertIn(n, nv, n)
        self.assertIn("annegato", __import__("genworld.torri", fromlist=["SPECIE"]).SPECIE)

    def test_lo_stonehenge_ha_l_anello_i_triliti_l_altare_e_la_camera_con_due_forzieri(self):
        d = SI.disegna(SI.Sito("stonehenge", 100, 100, 70, 1, "X"))
        self.assertEqual(len(d.forzieri), 2)
        self.assertTrue(all(t == "stonehenge" for *_, t in d.forzieri))
        nomi = {p[7] for p in d.prim if p[0] in ("B", "E")}
        for n in ("andesite_l", "candela", "teschio", "fuoco", "pioli:north", "botola_ab_chiusa", "lanterna_anima",
                  "vaso_antico", "muschio", "terra_ruvida"):
            self.assertIn(n, nomi, n)
        # fuori terra al massimo 8 sopra il suolo (g = 69): il trilite piu' alto ha l'architrave a g + 8
        pietra = [p for p in d.prim if p[7] in ("pietra", "andesite", "ciottoli", "ciottoli_m", "mattoni_m")
                  and p[2] > 69]
        self.assertEqual(max(p[5] for p in pietra), 69 + 8)
        # l'ingombro e' 25 x 25: niente oltre 12 dal centro (a parte lo scavo del terreno)
        for p in pietra:
            self.assertTrue(100 - 12 <= p[1] and p[4] <= 100 + 12 and 100 - 12 <= p[3] and p[6] <= 100 + 12, p)

    def test_deterministico(self):
        a, _, _ = siti(3)
        b, _, _ = siti(3)
        self.assertEqual([(x.tipo, x.x, x.z, x.nome) for x in a], [(x.tipo, x.x, x.z, x.nome) for x in b])

    def test_distanti_dentro_la_mappa_e_con_nome(self):
        s, _, _ = siti()
        for i, a in enumerate(s):
            self.assertTrue(a.nome)
            x0, z0, x1, z1 = a.bbox()
            self.assertTrue(0 <= x0 and x1 < LATO and 0 <= z0 and z1 < LATO, a)
            for b in s[i + 1:]:
                if "museo" in (a.tipo, b.tipo):
                    continue
                self.assertGreater((a.x - b.x) ** 2 + (a.z - b.z) ** 2, (a.mezzo + b.mezzo) ** 2, (a, b))

    def test_le_maschere_rispettano_il_terreno(self):
        s, cls, h = siti()
        for x in s:
            if x.tipo in ("sommersa", "relitto", "rovine_sommerse"):
                self.assertTrue(np.isin(cls[x.z, x.x], M.MARINO))
                self.assertLessEqual(x.y, MARE - 10)
            elif x.tipo == "strega":
                self.assertEqual(cls[x.z, x.x], M.FORESTA)
            elif x.tipo == "museo":
                self.assertFalse(np.isin(cls[x.z, x.x], M.ACQUA))
            else:
                self.assertFalse(np.isin(cls[x.z, x.x], M.ACQUA), x.tipo)

    def test_museo_vicino_alla_citta(self):
        s, _, _ = siti()
        m = next(x for x in s if x.tipo == "museo")
        d = ((m.x - 500) ** 2 + (m.z - 450) ** 2) ** 0.5
        self.assertTrue(50 <= d <= 85, d)

    def test_evita_le_zone_protette(self):
        cls, h = mondo()
        evita = np.zeros(cls.shape, bool)
        evita[:, 300:] = True
        s = SI.pianifica(cls, h, MARE, evita, [], seed=1)
        for x in s:
            self.assertLess(x.x + x.mezzo, 300 + 1, x)

    def test_densita_zero_niente(self):
        cls, h = mondo()
        self.assertEqual(SI.pianifica(cls, h, MARE, None, [], densita=0), [])


class TestDisegni(unittest.TestCase):
    def setUp(self):
        self.s, self.cls, self.h = siti()

    def test_ogni_tipo_ha_un_disegno_nei_limiti_con_bottino_noto(self):
        visti = set()
        for x in self.s:
            visti.add(x.tipo)
            d = SI.disegna(x)
            bx0, bz0, bx1, bz1 = x.bbox()
            self.assertTrue(d.prim, x.tipo)
            for p in d.prim:
                if p[0] == "B":
                    _, a0, y0, c0, a1, y1, c1, k, _v = p
                    self.assertIn(k, SI.BLOCCHI)
                    self.assertTrue(bx0 - 3 <= a0 and a1 <= bx1 + 3 and bz0 - 3 <= c0 and c1 <= bz1 + 3,
                                    (x.tipo, p))
                    self.assertTrue(-64 < y0 and y1 < 300, (x.tipo, p))
            for (fx, fy, fz, tipo) in d.forzieri:
                self.assertTrue(tipo in BA.BOTTINO_DIMENSIONI or tipo.startswith("mago"), tipo)
                self.assertTrue(bx0 <= fx <= bx1 and bz0 <= fz <= bz1)
            for c in d.creature:
                self.assertTrue(bx0 <= c.x <= bx1 and bz0 <= c.z <= bz1, (x.tipo, c))
        self.assertGreaterEqual(len(visti), 7)

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        tr = PyMCTranslate.new_translation_manager()
        v = tr.get_version("java", (26, 2, 0))
        for k, (n, pr) in SI.BLOCCHI.items():
            b = Block("universal_minecraft", n, {a: StringTag(c) for a, c in pr.items()})
            r = v.block.from_universal(b)
            self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (k, r))
            self.assertNotEqual(r[0].base_name, "air" if k != "aria" else "x", k)

    def test_labirinto_connesso_dall_ingresso_al_centro(self):
        for seme in range(5):
            g = SI._labirinto(SI.N_LABIRINTO, np.random.default_rng(seme))
            lato = g.shape[0]
            libere = {(i, j) for i in range(lato) for j in range(lato) if not g[i, j]}
            self.assertIn((1, 1), libere)
            visti, pila = {(1, 1)}, [(1, 1)]
            while pila:
                i, j = pila.pop()
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (i + di, j + dj)
                    if q in libere and q not in visti:
                        visti.add(q)
                        pila.append(q)
            celle = {(1 + 2 * a, 1 + 2 * b) for a in range(SI.N_LABIRINTO) for b in range(SI.N_LABIRINTO)}
            self.assertTrue(celle <= visti)

    def test_ci_sono_creature_boss_con_nome(self):
        nomi = {}
        for x in self.s:
            for c in SI.disegna(x).creature:
                if c.capo:
                    nomi[x.tipo] = (c.specie, c.nome)
        self.assertEqual(nomi["sommersa"][0], "guardiano_anziano")
        self.assertEqual(nomi["arena"][0], "devastatore")
        for t, (sp, n) in nomi.items():
            self.assertTrue(n, t)
        from genworld.torri import SPECIE
        for x in self.s:
            for c in SI.disegna(x).creature:
                self.assertIn(c.specie, SPECIE)
                self.assertTrue(str(c.nbt_tag()["id"]).startswith("minecraft:"))

    def test_luoghi_in_coordinate_di_gioco(self):
        lu = SI.luoghi(self.s, LATO // 2)
        self.assertEqual(len(lu), len(self.s))
        self.assertEqual(lu[0].x, self.s[0].x - LATO // 2)


class TestAltro(unittest.TestCase):
    def test_pellegrini_catena_di_libri_fra_i_santuari(self):
        s, _, _ = siti()
        sant = [x for x in s if x.tipo == "santuario"]
        self.assertGreaterEqual(len(sant), 2)
        libri = SI.libri_pellegrini(s, LATO // 2)
        self.assertEqual(len(libri), len(sant))
        for pos, l in libri.items():
            self.assertLessEqual(len(l.titolo), 32)
            self.assertTrue(all(len(p) < 250 for p in l.pagine))
        ultimi = [l for l in libri.values() if "ultima" in l.pagine[0]]
        self.assertEqual(len(ultimi), 1)
        # le posizioni sono quelle del forziere del santuario
        for x in sant:
            self.assertIn((x.x - 4 - LATO // 2, x.y + 1, x.z - 4 - LATO // 2), libri)

    def test_nessun_libro_con_un_solo_santuario(self):
        cls, h = mondo()
        s = [SI.Sito("santuario", 500, 500, 70, 1, "S")]
        self.assertEqual(SI.libri_pellegrini(s, 500), {})

    def test_il_curatore_compra_reperti(self):
        from genworld import commissioni as CM
        x = SI.Sito("museo", 500, 500, 70, 1, "Museo")
        c = CM.curatore(x, seed=3)
        self.assertEqual(c.nome, "Curatore del museo")
        self.assertEqual(c.x, 500.5)
        self.assertGreaterEqual(len(c.offerte), 6)
        self.assertLessEqual(len(c.offerte), 12)
        for o in c.offerte:
            self.assertEqual(o["vende"][0], "emerald")
        from genworld import entita as EN
        EN._scambio(c.offerte[0])

    def test_mulino_ha_le_pale_a_nord_e_il_forziere(self):
        x = SI.Sito("mulino", 100, 100, 70, 1, "M")
        d = SI.disegna(x)
        self.assertEqual([t for *_, t in d.forzieri], ["mulino"])
        # le vele stanno a z - 6: il piano delle pale e' staccato dal tetto, che arriva a z - 3
        self.assertTrue(any(p[0] == "B" and p[7] == "lana" and p[3] == 94 for p in d.prim))
        tetto_z = min(p[3] for p in d.prim if p[0] == "B" and p[7] == "assi_ds")
        vele_z = max(p[6] for p in d.prim if p[0] == "B" and p[7] == "lana")
        self.assertLessEqual(vele_z, tetto_z - 3)


class TestTavolaNeiProcessi(unittest.TestCase):
    def test_i_blocchi_del_santuario_ci_sono_in_una_tavolozza_nuova(self):
        """Chi scrive il mondo in parallelo costruisce la tavolozza da zero, senza aver disegnato nessun sito: i blocchi
        `san:k` devono esserci gia' (prima il piano li aggiungeva a meta' strada e i processi davano KeyError)."""
        from genworld import santuari
        tav = SI.Tavolozza(Finto())
        for i in range(len(santuari._BLOCCHI)):
            self.assertIn(f"san:{i}", tav.id)


class TestPosa(unittest.TestCase):
    def posa(self, x, quota=60):
        s = Finto()
        tav = SI.Tavolozza(s)
        x0, z0, x1, z1 = x.bbox()
        res = {}
        for cz in range(z0 // 16, z1 // 16 + 1):
            for cx in range(x0 // 16, x1 // 16 + 1):
                out = np.zeros((16, 384, 16), np.uint32)
                ys = np.arange(-64, 320)[None, :, None]
                out[np.broadcast_to(ys < quota, out.shape)] = s.blocco("stone")
                SI.posa(out, tav, cx * 16, cz * 16, -64, [x], [0], meta=0)
                res[(cx, cz)] = out

        def blocco(px, py, pz):
            o = res.get((px // 16, pz // 16))
            return None if o is None else s.nome(int(o[px % 16, py + 64, pz % 16]))
        return s, tav, blocco

    def test_segnale_torre_con_scala_e_forziere(self):
        x = SI.Sito("segnale", 100, 100, 70, seme=1, nome="T")
        s, tav, b = self.posa(x, 69)
        self.assertEqual(b(100, 71, 98), "air")                   # la porta
        self.assertEqual(b(99, 80, 101), "ladder")
        self.assertEqual(b(100, 87, 100), "lantern")
        self.assertEqual(len(tav.bauli), 2)

    def test_sommersa_riempie_di_acqua_dove_c_e_aria(self):
        x = SI.Sito("sommersa", 200, 200, 40, seme=1, nome="S")
        s = Finto()
        tav = SI.Tavolozza(s)
        out = np.full((16, 384, 16), tav.acqua, np.uint32)
        out[:, :(40 + 64), :] = s.blocco("stone")
        for cz in range(11, 15):
            for cx in range(11, 15):
                SI.posa(out, tav, cx * 16, cz * 16, -64, [x], [0], meta=0)
        interno = out[202 - 192, 40 + 64 + 3, 202 - 192]
        self.assertEqual(interno, tav.acqua)
        self.assertTrue(((out == tav.id["prism_mattoni"]).sum()) > 100)

    def test_labirinto_ha_siepe_e_forziere_al_centro(self):
        x = SI.Sito("labirinto", 300, 300, 70, seme=2, nome="L")
        s, tav, b = self.posa(x, 69)
        self.assertEqual(b(300, 70, 300), "chest")
        self.assertEqual(len(tav.bauli), 1)
        siepi = sum(1 for dx in range(-8, 9) for dz in range(-8, 9) if b(300 + dx, 70, 300 + dz) == "leaves")
        self.assertGreater(siepi, 60)

    def test_labirinto_radura_5x5_con_selciato_e_lanterne_sui_paletti(self):
        x = SI.Sito("labirinto", 300, 300, 70, seme=2, nome="L")
        s, tav, b = self.posa(x, 69)
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                self.assertNotEqual(b(300 + dx, 70, 300 + dz), "leaves", (dx, dz))
                self.assertEqual(b(300 + dx, 69, 300 + dz), "stone_bricks", (dx, dz))   # mattoni muschiosi
        for dx, dz in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            self.assertEqual(b(300 + dx, 70, 300 + dz), "fence", (dx, dz))
            self.assertEqual(b(300 + dx, 71, 300 + dz), "lantern", (dx, dz))

    def test_arena_modifiche_dal_gioco_merli_ingresso_colonne_e_forzieri_doppi(self):
        d = SI.disegna(SI.Sito("arena", 100, 100, 70, 1, "X"))
        prim = {}
        for p in d.prim:                                    # ogni scatola si espande cella per cella, l'ultima vince
            if p[0] == "B":
                for xx in range(p[1], p[4] + 1):
                    for yy in range(p[2], p[5] + 1):
                        for zz in range(p[3], p[6] + 1):
                            prim[(xx, yy, zz)] = p[7]
        # i merli sul filo del muro (y + 4), non sopra i pilastri ne' all'ingresso
        self.assertEqual(prim[(100 + 2, 74, 100 + 12)], "lastra_pietra")
        self.assertNotIn((100, 74, 100 - 12), [k for k, v in prim.items() if v == "lastra_pietra"])
        # i pilastri: cinque alti con la lanterna a +5, quello a sud e' l'architrave (mattoni + lastra)
        self.assertEqual(prim[(100 - 12, 75, 100 - 12)], "lanterna")
        self.assertEqual(prim[(100, 73, 100 + 12)], "mattoni")
        # l'ingresso: sbarre sui lati e sopra, torce fuori
        self.assertEqual(prim[(100 - 1, 70, 100 + 12)], "sbarre_w")
        self.assertEqual(prim[(100, 72, 100 + 12)], "sbarre_ew")
        self.assertEqual(prim[(100 - 2, 71, 100 + 13)], "torcia:south")
        # colonne: stendardo in cima e catena fra loro; due forzieri doppi (quattro) a nord
        self.assertEqual(prim[(100 - 6, 75, 100 - 6)], "banner_b:6")
        self.assertEqual(prim[(100, 74, 100 - 6)], "catena_x")
        self.assertEqual(len(d.forzieri), 4)
        self.assertEqual(sorted(x for x, *_ in d.forzieri), [98, 99, 101, 102])
        self.assertEqual(len(SI._SCALE_ARENA), 56)

    def test_grotta_scavata_con_acqua_e_pozzo(self):
        x = SI.Sito("grotta", 400, 400, 90, seme=3, nome="G", extra={"fondo": 44})
        s, tav, b = self.posa(x, 89)
        self.assertEqual(b(400, 52, 400), "air")
        self.assertEqual(b(400, 44, 400), "water")
        self.assertEqual(b(412, 60, 400), "ladder")
        self.assertEqual(b(412, 89, 400), "ladder")

    def test_arena_chiusa_con_un_solo_ingresso(self):
        x = SI.Sito("arena", 500, 500, 70, seme=4, nome="A")
        s, tav, b = self.posa(x, 69)
        self.assertEqual(b(500, 71, 512), "air")
        self.assertNotEqual(b(505, 71, 512), "air")
        self.assertNotEqual(b(500, 71, 488), "air")

    def test_strega_su_palafitte_con_scalini(self):
        x = SI.Sito("strega", 600, 600, 70, seme=5, nome="Capanna di Nonna")
        s, tav, b = self.posa(x, 69)
        self.assertEqual(b(600, 74, 600), "carpet")
        self.assertEqual(b(604, 73, 600), "stairs")
        self.assertEqual(b(605, 72, 600), "stairs")
        self.assertEqual(b(605, 71, 600), "planks")
        self.assertEqual(b(600, 72, 600), "air")                  # il pavimento sta a 73


if __name__ == "__main__":
    unittest.main()
