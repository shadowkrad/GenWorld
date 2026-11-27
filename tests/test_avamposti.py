"""Test di campi, cimiteri e portali: pianificazione, indice per chunk, posa."""

from __future__ import annotations

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import avamposti as AV  # noqa: E402
from genworld import template as TM  # noqa: E402

try:
    import amulet  # noqa: F401
    AMULET = True
except ImportError:
    AMULET = False

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_CIMITERO = os.path.join(RADICE, "templates", "cimiteri")
TEMPLATES_PORTALE = os.path.join(RADICE, "templates", "portali")
STRUTTURE = os.path.join(RADICE, "templates", "strutture")


class FintoScrittore:
    """Stesso aiuto di test_miniere.py: un id progressivo per ogni
    (nome, proprieta')."""
    id_aria = 0

    def __init__(self):
        self.voci: dict = {}

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        return self.voci.setdefault(chiave, len(self.voci) + 1)


class TestAvamposto(unittest.TestCase):

    def test_il_raggio_dipende_dal_tipo(self):
        campo = AV.Avamposto(x=0, z=0, y=70, tipo="campo")
        cimitero = AV.Avamposto(x=0, z=0, y=70, tipo="cimitero")
        self.assertEqual(campo.raggio, AV.RAGGIO_CAMPO)
        self.assertEqual(cimitero.raggio, AV.RAGGIO_CIMITERO)


class TestPianifica(unittest.TestCase):

    def scena(self, n=300):
        h = np.full((n, n), 90.0, np.float32)
        mare = np.zeros((n, n), bool)
        mare[:6, :] = True
        return h, mare

    def test_ne_pianifica_almeno_uno_di_ciascun_tipo(self):
        h, mare = self.scena()
        av = AV.pianifica(h, mare, campi=3.0, cimiteri=3.0, seed=3)
        tipi = {a.tipo for a in av}
        self.assertEqual(tipi, {"campo", "cimitero"})

    def test_niente_campi_con_densita_zero(self):
        h, mare = self.scena()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=3.0, seed=3)
        self.assertFalse(any(a.tipo == "campo" for a in av))
        self.assertTrue(any(a.tipo == "cimitero" for a in av))

    def test_niente_cimiteri_con_densita_zero(self):
        h, mare = self.scena()
        av = AV.pianifica(h, mare, campi=3.0, cimiteri=0.0, seed=3)
        self.assertFalse(any(a.tipo == "cimitero" for a in av))
        self.assertTrue(any(a.tipo == "campo" for a in av))

    def test_niente_del_tutto_con_densita_zero(self):
        h, mare = self.scena()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=0.0, seed=3)
        self.assertEqual(av, [])

    def test_niente_ingressi_nell_acqua(self):
        h, mare = self.scena()
        for a in AV.pianifica(h, mare, campi=3.0, cimiteri=3.0, seed=17):
            self.assertFalse(mare[a.z, a.x])

    def test_evita_tiene_fuori_gli_avamposti(self):
        h, mare = self.scena()
        evita = np.ones(h.shape, bool)
        av = AV.pianifica(h, mare, evita=evita, campi=3.0, cimiteri=3.0, seed=19)
        self.assertEqual(av, [])

    def test_due_avamposti_non_si_toccano(self):
        h, mare = self.scena()
        av = AV.pianifica(h, mare, campi=5.0, cimiteri=5.0, seed=23)
        for i, a in enumerate(av):
            for b in av[i + 1:]:
                distanza = max(abs(a.x - b.x), abs(a.z - b.z))
                self.assertGreaterEqual(distanza, a.raggio + b.raggio,
                                        "due avamposti si sovrappongono")


class TestIndicePerChunk(unittest.TestCase):

    def test_il_campo_e_nel_suo_chunk(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        idx = AV.indice_per_chunk([av])
        self.assertIn(0, idx.get((1, 1), []))

    def test_un_cimitero_grande_tocca_piu_chunk(self):
        """Il cimitero e' largo 11 blocchi: vicino a un bordo di chunk deve
        registrarsi anche in quello accanto, in OGNI chunk che il suo
        ingombro tocca, non solo ai due angoli - a differenza del piccolo
        castelletto delle miniere, qui il raggio e' abbastanza grande da
        poter attraversare un chunk intero di mezzo."""
        av = AV.Avamposto(x=15, z=40, y=90, tipo="cimitero")
        idx = AV.indice_per_chunk([av])
        # da x=15-5=10 a x=15+5=20 attraversa i chunk 0 e 1
        for cx in (0, 1):
            self.assertIn(0, idx.get((cx, 2), []), f"manca il chunk ({cx}, 2)")


class TestMaschera(unittest.TestCase):

    def test_la_maschera_copre_l_ingombro(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        m = AV.maschera([av], (40, 40))
        self.assertTrue(m[20, 20])
        self.assertTrue(m[20 - AV.RAGGIO_CAMPO, 20])
        self.assertFalse(m[20 - AV.RAGGIO_CAMPO - 2, 20])


class TestNemici(unittest.TestCase):

    def test_ogni_campo_ha_dei_nemici(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        nem = AV.nemici([av], seed=1)
        self.assertGreater(len(nem), 0)
        self.assertTrue(all(n.specie in ("zombie", "scheletro", "cavallo", "predone") for n in nem))

    def test_il_campo_ha_due_cavalli(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        nem = AV.nemici([av], seed=1)
        self.assertEqual(sum(n.specie == "cavallo" for n in nem), 2)

    def test_il_cimitero_ha_almeno_uno_scheletro(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="cimitero")
        nem = AV.nemici([av], seed=1)
        self.assertTrue(any(n.specie == "scheletro" for n in nem))

    def biomi(self, nome):
        import numpy as np
        from genworld import biomi as B
        return np.full((40, 40), B.INDICE[nome], np.uint8)

    def test_nel_deserto_gli_zombie_sono_husk(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        nem = AV.nemici([av], seed=1, biomi=self.biomi("desert"))
        specie = {n.specie for n in nem}
        self.assertIn("husk", specie)
        self.assertNotIn("zombie", specie)

    def test_sulla_neve_gli_scheletri_sono_stray(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="cimitero")
        nem = AV.nemici([av], seed=1, biomi=self.biomi("snowy_tundra"))
        specie = {n.specie for n in nem}
        self.assertIn("stray", specie)
        self.assertNotIn("scheletro", specie)

    def test_il_campo_ha_un_predone_con_la_balestra(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="campo")
        nem = AV.nemici([av], seed=1)
        self.assertIn("predone", {n.specie for n in nem})
        p = next(n for n in nem if n.specie == "predone")
        self.assertEqual(str(p.nbt_tag()["id"]), "minecraft:pillager")

    def test_gli_id_di_gioco_dei_nemici(self):
        for nostro, gioco in AV.NEMICI_GIOCO.items():
            n = AV.Nemico(x=1.0, y=2.0, z=3.0, specie=nostro, seme=1)
            self.assertEqual(str(n.nbt_tag()["id"]), f"minecraft:{gioco}")

    def test_niente_nemici_senza_avamposti(self):
        self.assertEqual(AV.nemici([], seed=1), [])


class TestPosaCampo(unittest.TestCase):

    Y0 = -64
    ALTEZZA = 284
    SOLIDO = 9999

    def colonna_piena(self, quota_terreno=100):
        out = np.zeros((16, self.ALTEZZA, 16), np.uint32)
        out[:, :quota_terreno - self.Y0, :] = self.SOLIDO
        return out

    def test_il_fuoco_e_al_centro(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="campo")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        self.assertEqual(int(out[8, base, 8]), tav.falo)

    def campo(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="campo")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        return out, tav, 90 - self.Y0

    def test_il_campo_del_concept_ha_torretta_panche_strisce_e_palizzata(self):
        out, tav, base = self.campo()
        for dx, dz, dy, attr in AV.TORRETTA_CAMPO:
            self.assertEqual(int(out[8 + dx, base + dy, 8 + dz]), getattr(tav, attr), (dx, dz, dy))
        for dx, dz, dy, attr in AV.PANCHE_CAMPO:
            self.assertEqual(int(out[8 + dx, base + dy, 8 + dz]), getattr(tav, attr), (dx, dz, dy))
        for dx, dz, dy, attr in AV.PALIZZATA_CAMPO:
            self.assertEqual(int(out[8 + dx, base + dy, 8 + dz]), tav.stacc_abete, (dx, dz, dy))
        lana = {int(out[8 + dx, base + dy, 8 + dz]) for dx, dz, dy, a in AV.TENDA_CAMPO if a == "tenda_lana"}
        self.assertEqual(lana, {tav.tenda_lana, tav.tenda_lana_marrone})      # strisce bianche e marroni
        # la scala a pioli e' appoggiata a un montante pieno, dal suolo alla piattaforma
        for y in range(4):
            self.assertEqual(int(out[8 + 5, base + y, 8 - 4]), tav.scala_a_pioli)
        for y in range(3):
            self.assertEqual(int(out[8 + 5, base + y, 8 - 5]), tav.palo_abete)

    def test_i_barili_stanno_in_giro_attorno_al_fuoco(self):
        out, tav, base = self.campo()
        for dx, dz in AV.BARILI_CAMPO:
            self.assertEqual(int(out[8 + dx, base, 8 + dz]), tav.barile)

    def test_il_terreno_calpestato_e_un_cerchio(self):
        out, tav, base = self.campo()
        calpestato = set(tav.calpestato)
        self.assertIn(int(out[8 + 5, base - 1, 8]), calpestato)
        self.assertIn(int(out[8, base - 1, 8 - 5]), calpestato)
        # l'angolo del quadrato e' fuori dal cerchio (raggio 6,4): terreno vergine
        self.assertNotIn(int(out[8 + 6, base - 1, 8 + 6]), calpestato)

    def test_niente_panche_attorno_al_fuoco(self):
        out, tav, base = self.campo()
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            self.assertNotIn(int(out[8 + dx, base, 8 + dz]), (tav.panca_x, tav.panca_z))
            self.assertEqual(int(out[8 + dx, base, 8 + dz]), tav.aria)

    def test_solo_pochi_paletti_fuori_dal_cerchio(self):
        out, tav, base = self.campo()
        paletti = int((out[:, base, :] == tav.staccionata).sum())
        self.assertEqual(paletti, len(AV.PALETTI_CAMPO))
        self.assertLessEqual(paletti, 8)

    def test_il_forziere_e_il_fieno_ci_sono(self):
        out, tav, base = self.campo()
        dx, dz = AV.FORZIERE_CAMPO
        self.assertIn(int(out[8 + dx, base, 8 + dz]), set(tav.forziere.values()))
        fieno = sum(int(out[8 + fx, base + st, 8 + fz]) == tav.fieno
                    for fx, fz, st in AV.FIENO_CAMPO)
        self.assertEqual(fieno, len(AV.FIENO_CAMPO))

    def test_il_campo_segue_il_terreno_in_pendenza(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="campo")
        h_c = np.full((16, 16), 90, np.int32)
        h_c[:, 12:] = 92                              # il lato est e' piu' alto
        ys = np.arange(self.Y0, self.Y0 + out.shape[1])[None, :, None]
        out[:] = s.id_aria
        out[np.broadcast_to(ys < h_c[:, None, :], out.shape)] = 9999
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0], h_c=h_c)
        calpestato = set(tav.calpestato)
        self.assertIn(int(out[8, 90 - 1 - self.Y0, 8 + 3]), calpestato)      # lato basso (z=11)
        self.assertIn(int(out[8, 92 - 1 - self.Y0, 8 + 5]), calpestato)      # lato alto (z=13)

    def test_protetto_c_blocca_il_campo(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="campo")
        protetto_c = np.zeros((16, 16), bool)
        protetto_c[8, 8] = True
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0], protetto_c=protetto_c)
        base = 90 - self.Y0
        self.assertNotEqual(int(out[8, base, 8]), tav.falo)

    def test_falo_ha_fieno_sotto_per_segnale_di_fumo(self):
        out, tav, base = self.campo()
        self.assertEqual(int(out[8, base - 1, 8]), tav.fieno)
        self.assertEqual(int(out[8, base, 8]), tav.falo)

    def test_campo_ha_tenda_e_decori_da_bivacco(self):
        out, tav, base = self.campo()
        # presenza del letto nella tenda
        self.assertEqual(int(out[8 - 4, base, 8 + 1]), tav.letto)
        self.assertEqual(int(out[8 - 4, base, 8 + 0]), tav.letto_piedi)
        # presenza della copertura della tenda in lana
        self.assertEqual(int(out[8 - 4, base + 2, 8 + 2]), tav.tenda_lana)
        # presenza del calderone e del bersaglio
        self.assertEqual(int(out[8 + 1, base, 8 - 2]), tav.calderone)
        self.assertEqual(int(out[8 + 3, base, 8 - 2]), tav.bersaglio)


class TestPosaCimitero(unittest.TestCase):

    Y0 = -64
    ALTEZZA = 284
    SOLIDO = 9999

    def colonna_piena(self, quota_terreno=100):
        out = np.zeros((16, self.ALTEZZA, 16), np.uint32)
        out[:, :quota_terreno - self.Y0, :] = self.SOLIDO
        return out

    def test_la_cripta_ha_un_ragnatela_al_centro(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        self.assertEqual(int(out[8, base, 8]), tav.ragnatela)

    def test_la_cripta_ha_un_tetto(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        self.assertEqual(int(out[8, base + 3, 8]), tav.cripta_a)

    def test_il_varco_della_cripta_resta_libero(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        colonna = out[8, base:base + 2, 10]                     # il varco e' sul lato sud, a dz = 2
        self.assertTrue((colonna != tav.cripta_a).all())
        self.assertTrue((colonna != tav.cripta_b).all())
        self.assertEqual(int(out[8, base + 2, 10]), tav.cripta_a if (0 + 2 + 2) % 3 == 0 else tav.cripta_b)

    def test_la_cripta_e_5x5_con_tetto_a_gradoni(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        muri = (tav.cripta_a, tav.cripta_b)
        self.assertIn(int(out[6, base, 8]), muri)              # la parete ovest, a dx = -2
        self.assertIn(int(out[10, base + 2, 8]), muri)         # e quella est
        self.assertEqual(int(out[9, base, 9]), tav.aria)       # dentro e' vuota
        self.assertEqual(int(out[6, base + 3, 6]), tav.cripta_a)    # tetto 5 x 5
        self.assertEqual(int(out[7, base + 4, 7]), tav.cripta_a)    # gradino 3 x 3
        self.assertEqual(int(out[8, base + 5, 8]), tav.cripta_a)    # cuspide
        self.assertEqual(int(out[6, base + 4, 6]), 0)               # fuori dal gradino: vuoto

    def test_la_cripta_ha_il_forziere_sepolcrale_dietro_la_ragnatela_un_vaso_e_un_teschio(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        self.assertEqual(int(out[8, base, 8]), tav.ragnatela)
        self.assertEqual(int(out[8, base, 7]), tav.forziere["south"])       # dietro la ragnatela, a nord
        self.assertEqual(int(out[7, base, 7]), tav.vaso_antico)
        self.assertEqual(int(out[9, base, 7]), tav.teschio)

    def test_il_muro_di_cinta_ha_un_cancello_a_sud(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        r = AV.RAGGIO_CIMITERO
        self.assertEqual(int(out[8, base, 8 + r]), tav.cancello)
        self.assertEqual(int(out[8, base, 8 - r]), tav.muro)

    def test_nessuna_lapide_sul_vialetto_centrale(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        colonna = out[8, base, 6:11]
        self.assertTrue((colonna != tav.lapide).all())

    def test_ci_sono_lapidi_nella_griglia(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0])
        self.assertTrue((out == tav.lapide).any())

    def test_protetto_c_blocca_il_cimitero(self):
        out = self.colonna_piena(90)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero")
        protetto_c = np.zeros((16, 16), bool)
        protetto_c[8, 8] = True
        AV.posa(out, tav, 0, 0, self.Y0, [av], [0], protetto_c=protetto_c)
        base = 90 - self.Y0
        self.assertNotEqual(int(out[8, base, 8]), tav.ragnatela)


class TestConfineChunk(unittest.TestCase):
    """Stessa idea di TestIngresso in test_miniere.py: una struttura vicina
    al bordo del chunk deve comparire per intero, non "smezzata"."""

    Y0 = -64
    ALTEZZA = 284
    SOLIDO = 9999

    def colonna_piena(self, quota_terreno=100):
        out = np.zeros((16, self.ALTEZZA, 16), np.uint32)
        out[:, :quota_terreno - self.Y0, :] = self.SOLIDO
        return out

    def test_il_cimitero_attraversa_davvero_il_confine_del_chunk(self):
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        av = AV.Avamposto(x=15, z=8, y=90, tipo="cimitero")
        out1 = self.colonna_piena(90)
        out2 = self.colonna_piena(90)
        AV.posa(out1, tav, 0, 0, self.Y0, [av], [0])
        AV.posa(out2, tav, 16, 0, self.Y0, [av], [0])
        base = 90 - self.Y0
        # il lato vicino del muro (x=15-5=10) sta nel PRIMO chunk
        self.assertEqual(int(out1[10, base, 12]), tav.muro)
        # il lato lontano (x=15+5=20) sta nel SECONDO chunk (locale x=4) -
        # senza il margine giusto in `indice_per_chunk` non verrebbe mai
        # disegnato, esattamente come il castelletto "smezzato" delle
        # miniere prima della correzione
        self.assertEqual(int(out2[4, base, 12]), tav.muro)


class TestAvampostoNonQuadrato(unittest.TestCase):
    """Un cimitero da template puo' non essere quadrato (mezzo_x != mezzo_z)
    - a differenza del ripiego procedurale, sempre 11x11. `raggio` (usato
    solo per la spaziatura) e i vecchi test sopra non devono cambiare
    comportamento; `indice_per_chunk`/`maschera` invece devono rispettare i
    due assi separatamente."""

    def test_di_default_resta_quadrato_come_prima(self):
        av = AV.Avamposto(x=0, z=0, y=70, tipo="cimitero")
        self.assertEqual(av.mezzo_x, AV.RAGGIO_CIMITERO)
        self.assertEqual(av.mezzo_z, AV.RAGGIO_CIMITERO)
        self.assertEqual(av.raggio, AV.RAGGIO_CIMITERO)
        self.assertEqual(av.modello, -1)

    def test_raggio_e_il_massimo_dei_due_assi(self):
        av = AV.Avamposto(x=0, z=0, y=70, tipo="cimitero", mezzo_x=9, mezzo_z=20)
        self.assertEqual(av.raggio, 20)

    def test_indice_per_chunk_rispetta_gli_assi_separati(self):
        # mezzo_x piccolo, mezzo_z grande: attraversa piu' chunk in z, non in x
        av = AV.Avamposto(x=8, z=8, y=90, tipo="cimitero", mezzo_x=3, mezzo_z=30)
        idx = AV.indice_per_chunk([av])
        chunk_x = {cx for cx, cz in idx}
        chunk_z = {cz for cx, cz in idx}
        self.assertEqual(chunk_x, {0}, "mezzo_x=3 non deve uscire dal chunk 0 in x")
        self.assertGreater(len(chunk_z), 1, "mezzo_z=30 deve attraversare piu' chunk in z")

    def test_maschera_rispetta_gli_assi_separati(self):
        av = AV.Avamposto(x=20, z=20, y=90, tipo="cimitero", mezzo_x=3, mezzo_z=10)
        m = AV.maschera([av], (60, 60))
        self.assertTrue(m[20, 20 + 3])
        self.assertFalse(m[20, 20 + 5])
        self.assertTrue(m[20 + 10, 20])
        self.assertFalse(m[20 + 12, 20])


@unittest.skipUnless(AMULET and os.path.isdir(TEMPLATES_CIMITERO),
                     "amulet o templates/cimiteri non disponibili")
class TestCimiteroDaTemplate(unittest.TestCase):
    """Il cimitero dell'utente (vedi `carica_cimiteri`), non piu' quello
    disegnato da codice - "sostituisci quello che hai creato tu"."""

    def modelli(self):
        return AV.carica_cimiteri([TEMPLATES_CIMITERO])

    def test_carica_almeno_un_modello(self):
        modelli = self.modelli()
        self.assertGreater(len(modelli), 0)

    def test_nessun_blocco_non_tradotto_resta_nella_tavolozza(self):
        """La trappola documentata in `template.py`: un nome non tradotto si
        scrive benissimo e in gioco non c'e'. `_BLOCCHI_RECENTI` copre i
        blocchi noti non tradotti sotto la 1.21.9 - verificato scrivendo e
        rileggendo un mondo vero (vedi il doc di progetto), qui si verifica
        solo che la sostituzione sia stata applicata."""
        modelli = self.modelli()
        for m in modelli:
            nomi = {n for n, _ in m.tavolozza}
            comuni = nomi & set(AV._BLOCCHI_RECENTI)
            self.assertEqual(comuni, set(),
                             f"{m.nome}: blocchi non sostituiti: {comuni}")

    def test_pianifica_sceglie_un_modello_e_le_dimensioni_vere(self):
        h = np.full((300, 300), 90.0, np.float32)
        mare = np.zeros((300, 300), bool)
        modelli = self.modelli()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=5.0, seed=7,
                          modelli_cimitero=modelli)
        self.assertTrue(av, "il test presuppone almeno un cimitero piazzato")
        m = modelli[0]
        for a in av:
            self.assertGreaterEqual(a.modello, 0)
            self.assertEqual(a.mezzo_x, (m.dx + 1) // 2)
            self.assertEqual(a.mezzo_z, (m.dz + 1) // 2)

    def test_posa_disegna_il_modello_non_il_ripiego(self):
        """Un blocco che esiste solo nel template (la porta) deve comparire
        nel punto giusto; il ripiego procedurale non ha porte.

        `costruisci()`/`posa()` lavorano su UN chunk (16, H, 16) alla volta,
        con `ox`/`oz` l'angolo del chunk in coordinate di mappa - esattamente
        come le chiama `motore.scrivi()` (vedi `TestPosa` in
        test_template.py, stessa convenzione). Il cimitero e' piu' grande di
        un chunk, quindi il test sceglie il chunk che contiene la porta
        invece di inventarsi un array grande quanto tutto il modello, cosa
        che `costruisci()` non supporta (il ritaglio e' sempre largo 16)."""
        modelli = self.modelli()
        m = modelli[0]
        s = FintoScrittore()
        cat = TM.Catalogo(modelli, s)
        aria = s.id_aria
        basamento = s.blocco("cobblestone")

        id_porta = {i for i, (n, _) in enumerate(m.tavolozza) if n == "door"}
        self.assertTrue(id_porta, "il test presuppone un template con una porta")
        dove = np.argwhere(np.isin(m.celle, list(id_porta)))
        self.assertTrue(len(dove), "la porta non compare nelle celle del modello")
        dlx, dly, dlz = (int(v) for v in dove[0])
        # `out` contiene gli ID RISOLTI da `cat.id_palette` (vedi
        # `template.costruisci`: `ids[pezzo]`), non gli indici grezzi della
        # tavolozza - il confronto va fatto sugli ID risolti, non sugli
        # indici, altrimenti il test puo' risultare vero per coincidenza
        # (un altro blocco con lo stesso ID di un indice di porta).
        ids_risolti = cat.id_palette(0, 0)
        id_porta_risolti = {int(ids_risolti[i]) for i in id_porta}

        base = 0
        x0, z0 = 1000, 2000          # angolo del modello, lontano da 0
        wx, wz = x0 + dlx, z0 + dlz  # dove finisce la porta in coordinate di mappa
        ox, oz = (wx // 16) * 16, (wz // 16) * 16   # il chunk che la contiene

        y0 = base - 5
        H = base - y0 + dly + 5
        out = np.full((16, H, 16), aria, np.uint32)
        av = AV.Avamposto(x=x0 + m.dx // 2, z=z0 + m.dz // 2, y=base,
                          tipo="cimitero", modello=0,
                          mezzo_x=(m.dx + 1) // 2, mezzo_z=(m.dz + 1) // 2)
        AV.posa(out, AV.Tavolozza(s), ox, oz, y0, [av], [0], cat_cimitero=cat,
               aria_cimitero=aria, basamento_cimitero=basamento)
        self.assertTrue(np.isin(out, list(id_porta_risolti)).any(),
                        "la porta del template non e' stata disegnata")

    def test_nemici_trova_un_punto_vicino_alla_ragnatela(self):
        modelli = self.modelli()
        m = modelli[0]
        av = AV.Avamposto(x=100, z=100, y=90, tipo="cimitero", modello=0,
                          mezzo_x=(m.dx + 1) // 2, mezzo_z=(m.dz + 1) // 2)
        nem = AV.nemici([av], seed=1, modelli_cimitero=modelli)
        self.assertTrue(any(n.specie == "scheletro" for n in nem),
                        "il template ha una ragnatela: ci si aspetta uno scheletro")


class TestPortaleProcedurale(unittest.TestCase):
    """Senza template di terzi il portale e' quello del concept (docs/concept/portale): niente amulet."""

    def test_senza_modelli_si_piazza_il_portale_procedurale(self):
        h = np.full((300, 300), 90.0, np.float32)
        mare = np.zeros((300, 300), bool)
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=0.0, portali=1000.0,
                          seed=7, modelli_portale=None)
        self.assertTrue(any(a.tipo == "portale" and a.modello == -1 for a in av))

    def posa(self):
        out = np.zeros((16, 284, 16), np.uint32)
        s = FintoScrittore()
        tav = AV.Tavolozza(s)
        out[:, :90 + 64, :] = 9999
        av = AV.Avamposto(x=8, z=8, y=90, tipo="portale")
        AV.posa(out, tav, 0, 0, -64, [av], [0])
        return out, tav, 90 + 64

    def test_cornice_d_ossidiana_oro_e_forziere(self):
        out, tav, base = self.posa()
        cornice = (out == tav.ossidiana) | (out == tav.ossidiana_piange)
        self.assertGreaterEqual(int(cornice.sum()), 14)
        self.assertTrue((out == tav.ossidiana_piange).any())
        # i due pilastri a dx = -2 e 2, sul piano dz = -2, fino alla quota 4
        for dx in (-2, 2):
            for y in range(0, 5):
                self.assertTrue(cornice[8 + dx, base + y, 6])
        self.assertEqual(int(out[7, base - 1, 8]), tav.blocco_oro)
        self.assertEqual(int(out[10, base, 9]), tav.forziere["north"])
        self.assertTrue((out[:, base - 1, :] == tav.netherrack).any())
        self.assertTrue((out[:, base - 1, :] == tav.magma).any())


@unittest.skipUnless(AMULET and os.path.isdir(TEMPLATES_PORTALE),
                     "amulet o templates/portali non disponibili")
class TestPortaleDaTemplate(unittest.TestCase):
    """Il portale ("dislocare in maniera casuale sulla mappa") - stesso
    meccanismo del cimitero da template, ma senza ripiego procedurale."""

    def modelli(self):
        return AV.carica_portali([TEMPLATES_PORTALE])

    def test_carica_almeno_un_modello(self):
        modelli = self.modelli()
        self.assertGreater(len(modelli), 0)

    def test_pianifica_sceglie_un_modello_e_le_dimensioni_vere(self):
        h = np.full((400, 400), 90.0, np.float32)
        mare = np.zeros((400, 400), bool)
        modelli = self.modelli()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=0.0, portali=1000.0,
                          seed=7, modelli_portale=modelli)
        self.assertTrue(av, "il test presuppone almeno un portale piazzato")
        m = modelli[0]
        for a in av:
            self.assertEqual(a.tipo, "portale")
            self.assertGreaterEqual(a.modello, 0)
            self.assertEqual(a.mezzo_x, (m.dx + 1) // 2)
            self.assertEqual(a.mezzo_z, (m.dz + 1) // 2)

    def test_posa_disegna_il_modello(self):
        """Stesso schema di `TestCimiteroDaTemplate.test_posa_disegna_il_
        modello_non_il_ripiego`: un chunk (16, H, 16), l'angolo scelto in
        modo che il blocco cercato ci cada dentro."""
        modelli = self.modelli()
        m = modelli[0]
        s = FintoScrittore()
        cat = TM.Catalogo(modelli, s)
        aria = s.id_aria
        basamento = s.blocco("cobblestone")

        id_frame = {i for i, (n, _) in enumerate(m.tavolozza)
                   if n in ("obsidian", "nether_portal", "nether_bricks")}
        self.assertTrue(id_frame, "il test presuppone un portale con una cornice")
        dove = np.argwhere(np.isin(m.celle, list(id_frame)))
        self.assertTrue(len(dove), "la cornice non compare nelle celle del modello")
        dlx, dly, dlz = (int(v) for v in dove[0])
        # confronto sugli ID RISOLTI, non sugli indici grezzi di tavolozza -
        # vedi il commento gemello in test_posa_disegna_il_modello_non_il_
        # ripiego (TestCimiteroDaTemplate)
        ids_risolti = cat.id_palette(0, 0)
        id_frame_risolti = {int(ids_risolti[i]) for i in id_frame}

        base = 0
        x0, z0 = 3000, 4000
        wx, wz = x0 + dlx, z0 + dlz
        ox, oz = (wx // 16) * 16, (wz // 16) * 16

        y0 = base - 5
        H = base - y0 + dly + 5
        out = np.full((16, H, 16), aria, np.uint32)
        av = AV.Avamposto(x=x0 + m.dx // 2, z=z0 + m.dz // 2, y=base,
                          tipo="portale", modello=0,
                          mezzo_x=(m.dx + 1) // 2, mezzo_z=(m.dz + 1) // 2)
        AV.posa(out, AV.Tavolozza(s), ox, oz, y0, [av], [0], cat_portale=cat,
               aria_portale=aria, basamento_portale=basamento)
        self.assertTrue(np.isin(out, list(id_frame_risolti)).any(),
                        "la cornice del portale non e' stata disegnata")

    def test_nessun_nemico_piazzato_a_mano_per_un_portale(self):
        modelli = self.modelli()
        m = modelli[0]
        av = AV.Avamposto(x=100, z=100, y=90, tipo="portale", modello=0,
                          mezzo_x=(m.dx + 1) // 2, mezzo_z=(m.dz + 1) // 2)
        nem = AV.nemici([av], seed=1, modelli_cimitero=None)
        self.assertEqual(nem, [])


class TestStatistichePerTipo(unittest.TestCase):
    """Regressione: `statistiche()` contava 'cimitero' tutto cio' che non
    era 'campo', il che avrebbe contato un portale come cimitero appena
    aggiunto un terzo tipo."""

    def test_i_tre_tipi_si_contano_separatamente(self):
        av = [AV.Avamposto(x=0, z=0, y=0, tipo="campo"),
             AV.Avamposto(x=50, z=50, y=0, tipo="cimitero"),
             AV.Avamposto(x=100, z=100, y=0, tipo="portale"),
             AV.Avamposto(x=150, z=150, y=0, tipo="portale")]
        st = AV.statistiche(av)
        self.assertEqual(st, {"avamposti": 4, "campi": 1, "cimiteri": 1, "portali": 2})


class TestDensitaEDistanze(unittest.TestCase):
    """Misurato in gioco: i cimiteri spuntavano ovunque (18 su una mappa da
    1000). Ora sono pochi e lontani fra loro."""

    def mondo(self, n=1000):
        return np.full((n, n), 90.0, np.float32), np.zeros((n, n), bool)

    def test_i_cimiteri_sono_pochi(self):
        h, mare = self.mondo()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=1.0, portali=0.0, seed=3)
        cim = [a for a in av if a.tipo == "cimitero"]
        self.assertLessEqual(len(cim), 1000 * 1000 // 300_000 + 1)
        self.assertGreater(len(cim), 0)

    def test_i_campi_sono_pochi(self):
        h, mare = self.mondo()
        av = AV.pianifica(h, mare, campi=1.0, cimiteri=0.0, portali=0.0, seed=3)
        self.assertLessEqual(len([a for a in av if a.tipo == "campo"]),
                             1000 * 1000 // 150_000 + 1)

    def test_due_avamposti_dello_stesso_tipo_non_stanno_a_portata_d_occhio(self):
        h, mare = self.mondo()
        av = AV.pianifica(h, mare, campi=4.0, cimiteri=4.0, portali=0.0, seed=5)
        for tipo, lontano in AV.DISTANZA_FRA_SIMILI.items():
            gruppo = [a for a in av if a.tipo == tipo]
            for i, a in enumerate(gruppo):
                for b in gruppo[i + 1:]:
                    self.assertGreaterEqual((a.x - b.x) ** 2 + (a.z - b.z) ** 2, lontano ** 2,
                                            f"due {tipo} troppo vicini")

    def test_piu_densita_non_riempie_la_mappa(self):
        """Anche con la densita' alta la distanza fra simili fa da tetto."""
        h, mare = self.mondo()
        av = AV.pianifica(h, mare, campi=0.0, cimiteri=20.0, portali=0.0, seed=7)
        self.assertLessEqual(len(av), (1000 // AV.DISTANZA_FRA_SIMILI["cimitero"] + 1) ** 2)


class TestSicurezzaFileEstranei(unittest.TestCase):
    """I file che l'utente ha buttato in `templates/strutture/` insieme alle
    case vere (il cimitero, il portale, e un cactus/pozzo decorativi non
    ancora usati da nessuna parte) non devono MAI essere scelti come casa -
    sarebbe un lotto con un cimitero al posto dell'abitazione.
    `templates/cimiteri`, `templates/portali` e `templates/altro` sono la
    sistemazione vera; questo test protegge la rete di sicurezza per le
    copie che restano in `templates/strutture` finche' non vengono tolte a
    mano (questa sessione non ha potuto cancellarle sul PC dell'utente -
    vedi il doc di progetto)."""

    ESTRANEI = ("cementerio-grav-9ggj8p63", "decorated-cactu-b079aqr8",
               "pozo-rstico-hydk8c1z", "portal-del-neth-54ojw1ng")

    @unittest.skipUnless(os.path.isfile(os.path.join(STRUTTURE, "stili.json")),
                         "templates/strutture/stili.json non disponibile")
    def test_i_file_estranei_hanno_uno_stile_escluso(self):
        stili = TM.carica_stili(STRUTTURE)
        for nome in self.ESTRANEI:
            self.assertEqual(stili.get(nome), frozenset({"_escluso"}),
                             f"{nome} non e' marcato escluso in stili.json")

    def test_uno_stile_escluso_non_viene_mai_scelto(self):
        """Prova diretta su `template.candidati_lotto()`: un modello con
        `stili={'_escluso'}` non deve mai comparire fra i candidati per
        nessuno dei quattro stili veri."""
        finto = TM.Modello(nome="finto-escluso",
                           celle=np.zeros((3, 3, 3), np.int32),
                           tavolozza=[("air", {})], stili=frozenset({"_escluso"}))
        for stile in ("bosco", "montagna", "deserto", "prato"):
            self.assertEqual(TM.candidati_lotto([finto], 10, 10, 0, stile=stile), [],
                             f"il modello escluso e' stato scelto per {stile}")


if __name__ == "__main__":
    unittest.main()


class TestSpianaCampi(unittest.TestCase):
    def test_il_terreno_sotto_il_campo_diventa_piano(self):
        h = (80 + (np.arange(100)[None, :] // 2) % 4 + np.zeros((100, 1))).astype(np.int32)
        av = AV.Avamposto(x=50, z=50, y=int(h[50, 50]), tipo="campo")
        self.assertEqual(AV.spiana_campi([av], h, seme=1), 1)
        r = AV.RAGGIO_CAMPO
        zona = h[50 - r:50 + r + 1, 50 - r:50 + r + 1]
        self.assertEqual(len(np.unique(zona)), 1)
        self.assertEqual(av.y, int(zona[0, 0]))

    def test_un_pendio_ripido_non_ospita_un_campo(self):
        h = np.tile((60 + np.arange(300) // 2).astype(np.int32), (300, 1))   # una rampa
        mare = np.zeros(h.shape, bool)
        campi = [a for a in AV.pianifica(h, mare, campi=3.0, cimiteri=0, portali=0, seed=3)
                 if a.tipo == "campo"]
        self.assertEqual(campi, [])


class TestCimiteriEPortaliSuPianoro(unittest.TestCase):
    def test_un_pendio_ripido_non_ospita_un_cimitero_ne_un_portale(self):
        h = np.tile((60 + np.arange(400)).astype(np.int32), (400, 1))      # un blocco per cella
        mare = np.zeros(h.shape, bool)
        trovati = AV.pianifica(h, mare, campi=0, cimiteri=4.0, portali=4.0, seed=3)
        self.assertEqual([a for a in trovati if a.tipo in ("cimitero", "portale")], [])

    def test_il_terreno_sotto_un_cimitero_si_spiana(self):
        h = (80 + (np.arange(120)[None, :] // 3) % 3 + np.zeros((120, 1))).astype(np.int32)
        av = AV.Avamposto(x=60, z=60, y=int(h[60, 60]), tipo="cimitero")
        self.assertEqual(AV.spiana_avamposti([av], h, seme=1), 1)
        mx, mz = av.mezzo_x, av.mezzo_z
        zona = h[60 - mz:60 + mz + 1, 60 - mx:60 + mx + 1]
        self.assertEqual(len(np.unique(zona)), 1)
        self.assertEqual(av.y, int(zona[0, 0]))

    def test_il_nome_di_prima_funziona_ancora(self):
        self.assertIs(AV.spiana_campi, AV.spiana_avamposti)
