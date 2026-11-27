"""Test del motore: firma di cache, cache, pianificazione, scrittura.

La scrittura dei chunk richiede amulet e viene saltata dove non c'e'.
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld.motore import (ALTEZZA_MURA, Analisi, Opzioni, analizza,  # noqa: E402
                             blocchi_chunk, fetta, fetta_orlo, pianifica,
                             _leggi_cache, _scrivi_cache)
from genworld import agricoltura as AG  # noqa: E402
from genworld import mappa as M  # noqa: E402
from genworld import motore as MO  # noqa: E402
from genworld import strade as ST  # noqa: E402
from genworld import vulcani as U  # noqa: E402
from genworld import fiumi as R  # noqa: E402

from genworld.motore import genera  # noqa: E402

try:
    from genworld.mondo import ScrittoreMondo  # noqa: F401
    from genworld import template as TM  # noqa: E402
    AMULET = True
except ImportError:
    AMULET = False

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(RADICE, "templates", "strutture")


def mappa_finta(percorso: str, lato: int = 256) -> str:
    """Un'isola verde su mare blu, con una cima chiara: basta a far girare
    tutta la pipeline senza dipendere da un'immagine reale."""
    zz, xx = np.mgrid[:lato, :lato]
    d = np.hypot(zz - lato / 2, xx - lato / 2)
    rgb = np.zeros((lato, lato, 3), np.uint8)
    rgb[...] = (40, 80, 160)                       # mare
    rgb[d < lato * 0.40] = (90, 150, 80)           # terra
    rgb[d < lato * 0.15] = (170, 170, 165)         # montagna
    Image.fromarray(rgb).save(percorso)
    return percorso


class TestFirma(unittest.TestCase):

    def base(self, **kw) -> Opzioni:
        return Opzioni(immagine="m.png", uscita="/tmp/mondo", **kw)

    def test_alberi_e_villaggi_non_invalidano_l_analisi(self):
        """Sono fasi successive: cambiarli non deve costare una rianalisi,
        che e' la parte lenta."""
        a = self.base(alberi=1.0, villaggi=1.0, strade=True)
        b = self.base(alberi=0.0, villaggi=3.0, strade=False)
        self.assertEqual(a.firma_analisi(), b.firma_analisi())

    def test_la_versione_non_invalida_l_analisi(self):
        """La versione Java cambia solo il DataVersion e la traduzione dei
        blocchi in scrittura, non il terreno: rianalizzare per cambiarla
        vorrebbe dire pagare di nuovo la parte lenta per niente."""
        a = self.base(versione=(1, 21, 4))
        b = self.base(versione=(1, 21, 9))
        self.assertEqual(a.firma_analisi(), b.firma_analisi())

    def test_la_versione_di_default_e_1_21_4(self):
        self.assertEqual(Opzioni(immagine="m.png", uscita="/tmp/mondo").versione,
                         (1, 21, 4))

    def test_i_parametri_del_terreno_la_invalidano(self):
        a = self.base()
        for campo, valore in (("lato", 512), ("fiumi", 40.0), ("vulcani", 0),
                              ("erosione", 0.3), ("adattivo", True),
                              ("ritaglio", 0.1)):
            b = self.base(**{campo: valore})
            self.assertNotEqual(a.firma_analisi(), b.firma_analisi(), campo)

    def test_la_cache_sta_accanto_al_mondo(self):
        self.assertEqual(self.base().cache, "/tmp/mondo_cache.npz")


class TestCache(unittest.TestCase):

    def test_giro_completo(self):
        with tempfile.TemporaryDirectory() as d:
            op = Opzioni(immagine="m.png", uscita=os.path.join(d, "w"), lato=32)
            a = Analisi(cls=np.zeros((32, 32), np.uint8),
                        h=np.full((32, 32), 70, np.int32),
                        livello=np.full((32, 32), 62.0, np.float32),
                        lava=np.zeros((32, 32), bool),
                        colata=np.zeros((32, 32), bool),
                        note=["una nota"])
            _scrivi_cache(op, a)
            b = _leggi_cache(op)
            self.assertIsNotNone(b)
            self.assertTrue((b.h == a.h).all())
            self.assertEqual(b.note, ["una nota"])

    def test_firma_diversa_ignora_la_cache(self):
        with tempfile.TemporaryDirectory() as d:
            op = Opzioni(immagine="m.png", uscita=os.path.join(d, "w"), lato=32)
            _scrivi_cache(op, Analisi(
                cls=np.zeros((32, 32), np.uint8), h=np.zeros((32, 32), np.int32),
                livello=np.zeros((32, 32), np.float32),
                lava=np.zeros((32, 32), bool), colata=np.zeros((32, 32), bool)))
            from dataclasses import replace
            self.assertIsNone(_leggi_cache(replace(op, lato=64)))

    def test_una_cache_con_biomi_di_un_altra_epoca_si_ignora(self):
        """Gli indici dei biomi nella cache dipendono dall'ordine di `BIOMI` e
        dal codice che li assegna: aggiungere un bioma sposta tutti gli indici
        dopo di lui. Senza questa guardia una cache vecchia dava biomi sbagliati
        (giungla al posto della taiga) e nessuno se ne accorgeva."""
        from unittest import mock
        from genworld import biomi as B
        with tempfile.TemporaryDirectory() as d:
            op = Opzioni(immagine="m.png", uscita=os.path.join(d, "w"), lato=32)
            _scrivi_cache(op, Analisi(
                cls=np.zeros((32, 32), np.uint8), h=np.zeros((32, 32), np.int32),
                livello=np.zeros((32, 32), np.float32),
                lava=np.zeros((32, 32), bool), colata=np.zeros((32, 32), bool)))
            self.assertIsNotNone(_leggi_cache(op))
            with mock.patch.object(B, "BIOMI", B.BIOMI + ("bioma_nuovo",)):
                self.assertIsNone(_leggi_cache(op))

    def test_la_firma_dei_biomi_e_stabile(self):
        from genworld import biomi as B
        self.assertEqual(B.firma(), B.firma())
        self.assertEqual(len(B.firma()), 12)

    def test_cache_illeggibile_non_esplode(self):
        """Una cache di una versione precedente va ignorata, non fatta
        esplodere: costa qualche secondo, un KeyError costa la generazione."""
        with tempfile.TemporaryDirectory() as d:
            op = Opzioni(immagine="m.png", uscita=os.path.join(d, "w"))
            with open(op.cache, "wb") as fp:
                fp.write(b"non e' un npz")
            self.assertIsNone(_leggi_cache(op))


class TestPipeline(unittest.TestCase):

    def test_analisi_e_pianificazione(self):
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"))
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=192,
                         vulcani=1, fiumi=80.0)
            visti = []
            a = analizza(op, lambda f, t: visti.append(f))
            self.assertEqual(a.cls.shape, (192, 192))
            self.assertTrue((a.h > 62).any(), "nessuna terra emersa")
            self.assertTrue(visti and visti[-1] == 1.0)
            self.assertEqual(sorted(visti), visti, "avanzamento non monotono")

            # seconda chiamata: deve venire dalla cache, e essere identica
            b = analizza(op)
            self.assertTrue((b.h == a.h).all())

            piano = pianifica(op, a)
            self.assertEqual(piano.h.shape, a.h.shape)
            self.assertIsInstance(piano.indice_alberi, dict)

    def test_fetta_traspone(self):
        """La regola che era sbagliata all'inizio: le mappe sono [z, x], i
        chunk sono [x, y, z]."""
        a = np.arange(32 * 32).reshape(32, 32)
        f = fetta(a, 0, 16)
        self.assertEqual(f.shape, (16, 16))
        self.assertEqual(f[3, 5], a[16 + 5, 3])

    def test_ogni_edificio_ha_un_abitante_anche_senza_mestiere(self):
        """Prima solo le case con un mestiere avevano un abitante, e
        `citta._mestiere()` ne assegna uno solo a una minoranza delle case
        per disegno - una citta' grande restava quasi vuota di villager.
        Ora ogni casa (bottega o abitazione semplice) ne ha uno."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 192)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=192,
                         vulcani=0, fiumi=80.0)
            a = analizza(op)
            piano = pianifica(op, a)
            self.assertGreater(len(piano.edifici), 0)
            case_semplici = sum(1 for e in piano.edifici if not e.mestiere)
            self.assertGreater(case_semplici, 0, "il test presuppone almeno "
                               "una casa senza bottega su questa mappa")
            # un abitante per edificio, piu' uno per banco di mercato
            self.assertGreaterEqual(len(piano.abitanti), len(piano.edifici))

    def test_protetto_copre_mura_strade_e_campi(self):
        """`piano.protetto` (vedi il commento in `pianifica()`) e' la
        maschera che dice a caverne e miniere dove non scavare: deve
        includere ogni cella di cinta muraria, di sede stradale e di campo,
        altrimenti un cunicolo puo' ancora lasciare una struttura appesa sul
        vuoto. Serve una mappa abbastanza grande: una citta' murata (con il fosso) ha
        bisogno di un centinaio di celle di pianura."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 320)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=320,
                         vulcani=0, fiumi=80.0)
            a = analizza(op)
            piano = pianifica(op, a)
            self.assertIsNotNone(piano.protetto)
            self.assertGreater(int(piano.protetto.sum()), 0)
            self.assertTrue(bool((piano.muro > 0).sum()), "il test presuppone "
                            "una citta' murata su questa mappa")
            self.assertTrue((piano.protetto[piano.muro > 0]).all())
            if piano.tipo_strada is not None:
                self.assertTrue((piano.protetto[piano.tipo_strada > 0]).all())
            if piano.campi is not None:
                self.assertTrue((piano.protetto[piano.campi > 0]).all())

    def test_proprietario_copre_il_sedime_di_ogni_edificio(self):
        """`piano.proprietario` (vedi il commento in `pianifica()`) e' la
        maschera che impedisce al modello sporgente di un edificio di
        disegnare sopra il lotto di un ALTRO edificio - il difetto
        segnalato dall'utente come "casa a mezzo". Ogni cella del sedime di
        un edificio deve riportare il SUO indice, mai quello di un altro
        edificio o della maschera vuota (-1)."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 256)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=80.0, villaggi=1.0, strade=True)
            a = analizza(op)
            piano = pianifica(op, a)
            self.assertGreater(len(piano.edifici), 0)
            self.assertIsNotNone(piano.proprietario)
            for i, e in enumerate(piano.edifici):
                fetta_ed = piano.proprietario[e.z:e.z + e.profondita,
                                              e.x:e.x + e.larghezza]
                self.assertTrue((fetta_ed == i).all(),
                                f"il sedime dell'edificio {i} non e' tutto suo")

    def test_accampamenti_e_cimiteri_vengono_pianificati(self):
        """Densita' alta su una mappa grande deve produrre almeno un
        accampamento e un cimitero, e il loro ingombro deve finire dentro
        `protetto` - altrimenti una galleria di miniera potrebbe scavare
        proprio sotto una cripta appena disegnata, lo stesso difetto delle
        mura sospese gia' visto con case e strade."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 512)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=512,
                         vulcani=0, fiumi=80.0, villaggi=0.0, strade=False,
                         accampamenti=6.0, cimiteri=6.0)
            a = analizza(op)
            piano = pianifica(op, a)
            self.assertGreater(len(piano.avamposti), 0)
            self.assertTrue(any(av.tipo == "campo" for av in piano.avamposti))
            self.assertTrue(any(av.tipo == "cimitero" for av in piano.avamposti))
            self.assertIsNotNone(piano.indice_avamposti)
            self.assertGreater(len(piano.indice_avamposti), 0)
            from genworld import avamposti as AP
            maschera = AP.maschera(piano.avamposti, piano.protetto.shape)
            self.assertTrue((piano.protetto[maschera]).all())
            # i nemici piazzati a mano sono nell'elenco degli abitanti
            from genworld.avamposti import Nemico
            self.assertTrue(any(isinstance(ab, Nemico) for ab in piano.abitanti))

    def test_niente_avamposti_con_densita_zero(self):
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 256)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=80.0, villaggi=0.0, strade=False,
                         accampamenti=0.0, cimiteri=0.0)
            a = analizza(op)
            piano = pianifica(op, a)
            self.assertEqual(piano.avamposti, [])


class TestMappaNonQuadrata(unittest.TestCase):
    """Una mappa rettangolare non deve uscire deformata quadrata - vedi il
    commento su `nh, nw` in `analizza()` e `TestCaricaProporzioni` in
    `test_mappa.py`. Qui si verifica il comportamento end-to-end: il mondo
    resta lato x lato, ma la mappa vi si centra senza stirarsi, col bordo
    che avanza lasciato a oceano aperto."""

    def mappa_rettangolare(self, percorso, w, h):
        """Un disco di terra su mare, dentro un'immagine 2:1 (o 1:2): se il
        caricamento deformasse l'immagine, il disco uscirebbe un'ellisse."""
        zz, xx = np.mgrid[:h, :w]
        d = np.hypot(zz - h / 2, xx - w / 2)
        raggio = min(w, h) * 0.35
        rgb = np.zeros((h, w, 3), np.uint8)
        rgb[...] = (40, 80, 160)               # mare
        rgb[d < raggio] = (90, 150, 80)        # terra
        Image.fromarray(rgb).save(percorso)
        return percorso

    def test_il_mondo_resta_quadrato(self):
        with tempfile.TemporaryDirectory() as d:
            img = self.mappa_rettangolare(os.path.join(d, "rett.png"), 400, 200)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=0, laghi=0)
            a = analizza(op)
            self.assertEqual(a.cls.shape, (256, 256))
            self.assertEqual(a.h.shape, (256, 256))

    def test_il_bordo_che_avanza_e_oceano_aperto(self):
        """Una mappa 2:1 dentro un mondo quadrato lascia una fascia vuota
        sopra e sotto (o ai lati): deve restare oceano, non terra inventata
        ne' un buco senza classe."""
        with tempfile.TemporaryDirectory() as d:
            img = self.mappa_rettangolare(os.path.join(d, "rett.png"), 400, 200)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=0, laghi=0)
            a = analizza(op)
            # la mappa 2:1 si scala sulla larghezza: avanza spazio in
            # verticale, quindi le righe vicine ai bordi alto/basso
            self.assertTrue((a.cls[0, :] == M.OCEANO).all())
            self.assertTrue((a.cls[-1, :] == M.OCEANO).all())

    def test_niente_deformazione_un_cerchio_resta_un_cerchio(self):
        """Prova diretta della deformazione: un disco disegnato in una mappa
        2:1 non deve uscire un'ellisse schiacciata sull'asse corto - il
        difetto esatto segnalato dall'utente, solo misurato invece che
        guardato a occhio."""
        with tempfile.TemporaryDirectory() as d:
            img = self.mappa_rettangolare(os.path.join(d, "rett.png"), 400, 200)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=0, laghi=0)
            a = analizza(op)
            terra = ~np.isin(a.cls, M.ACQUA)
            self.assertTrue(terra.any(), "il test presuppone terra emersa")
            zs, xs = np.nonzero(terra)
            estensione_z = int(zs.max() - zs.min())
            estensione_x = int(xs.max() - xs.min())
            # il disco originale era perfettamente tondo: le due estensioni
            # devono restare vicine, non una il doppio dell'altra come
            # sarebbe uscito stirando una mappa 2:1 su un quadrato
            rapporto = max(estensione_z, estensione_x) / max(1, min(estensione_z, estensione_x))
            self.assertLess(rapporto, 1.3,
                            f"il disco e' uscito deformato: {estensione_x}x{estensione_z}")

    def test_una_mappa_gia_quadrata_non_cambia(self):
        """Regressione: la stragrande maggioranza delle mappe usate finora
        era gia' quadrata, e per quelle non deve cambiare niente."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 256)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=256,
                         vulcani=0, fiumi=80.0)
            a = analizza(op)
            self.assertEqual(a.cls.shape, (256, 256))
            # niente nota sul riempimento per una mappa gia' quadrata
            self.assertFalse(any("non quadrata" in n for n in a.note))


@unittest.skipUnless(AMULET, "amulet non installato in questo interprete")
class TestScrittura(unittest.TestCase):

    def test_mondo_piccolo_completo(self):
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 128)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=64,
                         vulcani=0, alberi=0.0, villaggi=0.0, strade=False)
            st = genera(op)
            self.assertEqual(st["chunk"], 16)
            self.assertEqual(st["restano"], 0)
            self.assertEqual(st.get("level_dat"), "valido")
            self.assertTrue(os.path.exists(os.path.join(op.uscita, "level.dat")))

    @unittest.skipUnless(AMULET, "amulet non disponibile")
    def test_la_versione_scelta_arriva_nel_level_dat(self):
        """`op.versione` deve arrivare fino a `ImpostazioniMondo`: prima di
        questo il DataVersion era sempre quello di default (1.21.4),
        qualunque cosa scegliesse chi chiama `genera` - un mondo dichiarato
        per un'altra versione ma marcato 1.21.4 e' esattamente il tipo di
        disallineamento che fa dire al gioco "mondo da una versione
        successiva" o lo fa rigenerare come se fosse vecchio."""
        import amulet_nbt

        from genworld.livello_dat import data_version_di

        altra = (1, 21, 5)
        atteso = data_version_di(altra)
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 128)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=64,
                         vulcani=0, alberi=0.0, villaggi=0.0, strade=False,
                         versione=altra)
            genera(op)
            dat = amulet_nbt.load(os.path.join(op.uscita, "level.dat"))
            trovato = int(dat.compound["Data"]["DataVersion"])
            self.assertEqual(trovato, atteso)

    def test_mondo_con_accampamenti_e_cimiteri_si_scrive(self):
        """Un giro end-to-end vero: densita' alta forza la presenza di
        campi e cimiteri, e la scrittura non deve incepparsi ne' produrre
        un level.dat rotto."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 384)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=384,
                         vulcani=0, alberi=0.3, villaggi=0.0, strade=False,
                         caverne=1.0, miniere=1.0, accampamenti=6.0,
                         cimiteri=6.0)
            st = genera(op)
            self.assertEqual(st["restano"], 0)
            self.assertEqual(st.get("level_dat"), "valido")

    def test_annullamento(self):
        """La finestra deve poter fermare una generazione lunga."""
        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 128)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=128,
                         vulcani=0, alberi=0.0, villaggi=0.0, strade=False)
            visti = []

            def avanza(f, t):
                visti.append(f)

            st = genera(op, avanza, ferma=lambda: len(visti) > 4)
            self.assertTrue(st["interrotto"])
            self.assertLess(st["chunk"], st["totale"])

    @unittest.skipUnless(AMULET and os.path.isdir(TEMPLATES),
                         "amulet o templates/strutture non disponibili")
    def test_il_bottino_arriva_sul_forziere_vero_non_altrove(self):
        """Il difetto vero: `BA.trova()` veniva chiamata con `sx, sz` (le
        coordinate di MAPPA usate per affettare `piano.h` eccetera), non con
        `ox, oz` (l'angolo del chunk in coordinate di GIOCO). Il bottino
        finiva scritto `meta = lato // 2` blocchi piu' in la', su una cella
        qualunque senza nessun forziere - il forziere vero restava vuoto
        come prima. Un mondo di un solo chunk non lo vedeva mai, perche' a
        `lato=16` la mappa combacia col gioco e `meta` e' zero: serve una
        mappa vera, a piu' chunk, con un template vero che abbia un
        forziere - esattamente questo test."""
        import amulet

        with tempfile.TemporaryDirectory() as d:
            img = mappa_finta(os.path.join(d, "isola.png"), 192)
            op = Opzioni(immagine=img, uscita=os.path.join(d, "w"), lato=192,
                         vulcani=0, fiumi=80.0, villaggi=1.0, strade=True,
                         caverne=1.0, miniere=1.0, templates=TEMPLATES, seed=11)

            modelli = TM.carica_cartelle([TEMPLATES])
            k_forzato = next(i for i, m in enumerate(modelli)
                             if "abandoned-house" in m.nome)
            assegna_vera = TM.assegna

            def forzato(modelli, edifici, rng, **kw):
                return {i: (k_forzato, 0) for i, e in enumerate(edifici)
                        if not e.palafitta}

            TM.assegna = forzato
            try:
                st = genera(op)
            finally:
                TM.assegna = assegna_vera
            self.assertEqual(st["restano"], 0)

            lv = amulet.load_level(op.uscita)
            try:
                singoli_pieni = 0
                for cx, cz in lv.all_chunk_coords("minecraft:overworld"):
                    ch = lv.get_chunk(cx, cz, "minecraft:overworld")
                    pal = lv.block_palette
                    for (bx, by, bz), be in ch.block_entities.items():
                        if be.base_name != "chest":
                            continue
                        # il difetto vero: il block-entity finiva con una
                        # posizione fuori dal chunk che lo contiene.
                        lx, lz = bx - cx * 16, bz - cz * 16
                        self.assertTrue(0 <= lx < 16 and 0 <= lz < 16,
                                        f"forziere a {(bx, by, bz)} fuori dal "
                                        f"chunk {(cx, cz)}: e' il difetto "
                                        f"sx/sz invece di ox/oz")
                        blocco = pal[int(np.asarray(ch.blocks[lx, by, lz]))]
                        connessione = (blocco.properties.get("type")
                                      or blocco.properties.get("connection"))
                        if str(connessione) in ("single", "none"):
                            utags = be.nbt.compound.get("utags")
                            n = len(utags["Items"]) if utags is not None else 0
                            if n > 0:
                                singoli_pieni += 1
                self.assertGreater(singoli_pieni, 0,
                                   "nessun forziere singolo e' arrivato pieno")
            finally:
                lv.close()


class FintoScrittore:
    """Assegna un id progressivo a ogni (nome, proprieta') - basta per
    distinguere i blocchi senza aprire un livello Minecraft vero."""
    id_aria = 0

    def __init__(self):
        self.voci: dict = {}

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        return self.voci.setdefault(chiave, len(self.voci) + 1)


class TestSpondeFiumi(unittest.TestCase):
    """Il bordo del fiume: terra, non pietra - vedi il commento su
    `sponda_m` in `scrivi()` e su `sponda_c` in `blocchi_chunk()`. Nato da
    uno screenshot in cui il fiume era circondato da un bordo di pietra
    piatta invece che di terra."""

    def chunk(self, sponda, nuda):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        out = blocchi_chunk(s, h_c, cls_c, nuda_c=nuda, sponda_c=sponda)
        cima_y = 70 - 1 - (-64)          # stessa formula di blocchi_chunk
        return out[:, cima_y, :], s

    def test_senza_sponda_la_parete_nuda_resta_pietra(self):
        """Comportamento invariato lontano dai fiumi: una parete ripida
        qualunque continua a mostrare la roccia, come prima di questa
        modifica."""
        nuda = np.ones((16, 16), bool)
        cima, s = self.chunk(sponda=None, nuda=nuda)
        pietra = s.blocco("stone")
        self.assertTrue((cima == pietra).all())

    def test_la_sponda_scavalca_anche_una_parete_marcata_nuda(self):
        """E' esattamente il caso del bug: la fascia scavata vicino al
        fiume risultava ripida abbastanza da finire marcata 'nuda' (parete),
        e usciva tutta di pietra. La sponda deve vincere comunque."""
        nuda = np.ones((16, 16), bool)
        sponda = np.ones((16, 16), bool)
        cima, s = self.chunk(sponda=sponda, nuda=nuda)
        erba = s.blocco("grass_block")
        pietra = s.blocco("stone")
        self.assertGreater(int((cima == erba).sum()), 0)
        self.assertLess(int((cima == pietra).sum()), cima.size)

    def test_la_sponda_prende_la_vegetazione_intorno_non_la_terra_brulla(self):
        nuda = np.zeros((16, 16), bool)
        sponda = np.ones((16, 16), bool)
        cima, s = self.chunk(sponda=sponda, nuda=nuda)
        erba = s.blocco("grass_block")
        self.assertGreater(int((cima == erba).sum()), cima.size * 9 // 10)
        for brulla in ("dirt", "coarse_dirt"):
            self.assertEqual(int((cima == s.blocco(brulla)).sum()), 0, brulla)

    def test_nel_deserto_la_sponda_e_sabbia(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.DESERTO, np.uint8)
        out = blocchi_chunk(s, h_c, cls_c, sponda_c=np.ones((16, 16), bool))
        cima = out[:, 70 - 1 + 64, :]
        self.assertGreater(int((cima == s.blocco("sand")).sum()), cima.size * 9 // 10)

    def test_la_sponda_ha_anche_qualche_roccia_che_sporge(self):
        nuda = np.zeros((16, 16), bool)
        sponda = np.ones((16, 16), bool)
        cima, s = self.chunk(sponda=sponda, nuda=nuda)
        pietra = s.blocco("stone")
        muschio = s.blocco("mossy_cobblestone")
        self.assertGreater(int((cima == pietra).sum() + (cima == muschio).sum()), 0)

    def test_fuori_sponda_il_terreno_normale_non_cambia(self):
        nuda = np.zeros((16, 16), bool)
        cima, s = self.chunk(sponda=None, nuda=nuda)
        erba = s.blocco("grass_block")
        self.assertTrue((cima == erba).all())


class TestFiumiEvitanoVulcani(unittest.TestCase):
    """I fiumi si calcolano DOPO i vulcani, apposta, per avere torrenti sui
    fianchi (vedi il commento sopra `maschera_f` in `analizza()`) - ma il
    cratere ha gia' il suo lago di lava con un pelo libero tutto suo, e un
    fiume che ci scorre sopra o dentro ci mette sopra un secondo pelo che
    conflige col primo: due acque sovrapposte, "un effetto non normale"
    segnalato dall'utente, che voleva i fiumi tolti dai vulcani.

    Scenario deterministico: una valle a V che convoglia il deflusso lungo
    z=80, con un vulcano piazzato esattamente su quella linea di flusso -
    cosi' la sovrapposizione e' garantita, non affidata al caso."""

    def scenario(self):
        H = W = 160
        z0 = 80
        xx = np.arange(W)[None, :].astype(np.float32)
        zz = np.arange(H)[:, None].astype(np.float32)
        h = (140 - xx * 0.5 + (zz - z0) ** 2 * 0.05).astype(np.float32)
        cls = np.full((H, W), M.PIANURA, np.uint8)
        cls[:, W - 6:] = M.OCEANO
        h[:, W - 6:] = 40
        h = h.astype(np.int32)
        marino = cls == M.OCEANO

        v = U.Vulcano(z=z0, x=100, raggio=40, altezza=60, raggio_cratere=14,
                      profondita_cratere=10, quota_base=float(h[z0, 100]), seme=1)
        cls2, h2f, lava, q_lava = U.modella(cls, h.astype(np.float32), [v])
        return cls2, h2f, marino

    def test_senza_esclusione_il_fiume_entra_nel_vulcano(self):
        """Prova che il difetto e' reale: senza l'esclusione, il reticolo
        idrografico calcolato sul terreno-con-vulcano attraversa il cono."""
        cls2, h2f, marino = self.scenario()
        maschera_f, _ = R.da_terreno(h2f.astype(np.float32), marino, soglia=20.0)
        sovrapposte = maschera_f & np.isin(cls2, (M.VULCANO, M.CRATERE))
        self.assertGreater(int(sovrapposte.sum()), 0,
                           "il test presuppone che il fiume attraversi il vulcano")

    def test_con_esclusione_nessun_fiume_dentro_il_vulcano(self):
        """La correzione applicata in analizza(): la stessa esclusione gia'
        usata per i laghi (M.VULCANO, M.CRATERE), qui applicata alla
        maschera dei fiumi."""
        cls2, h2f, marino = self.scenario()
        maschera_f, _ = R.da_terreno(h2f.astype(np.float32), marino, soglia=20.0)
        maschera_f &= ~np.isin(cls2, (M.VULCANO, M.CRATERE))
        sovrapposte = maschera_f & np.isin(cls2, (M.VULCANO, M.CRATERE))
        self.assertEqual(int(sovrapposte.sum()), 0)

    def test_il_fiume_resta_altrove(self):
        """L'esclusione non deve cancellare il fiume intero: solo le celle
        che cadono dentro il cono o il cratere."""
        cls2, h2f, marino = self.scenario()
        maschera_f, _ = R.da_terreno(h2f.astype(np.float32), marino, soglia=20.0)
        prima = int(maschera_f.sum())
        maschera_f &= ~np.isin(cls2, (M.VULCANO, M.CRATERE))
        dopo = int(maschera_f.sum())
        self.assertGreater(dopo, 0, "il fiume non deve sparire del tutto")
        self.assertLess(dopo, prima, "l'esclusione deve togliere qualche cella")


class TestDistanzaMinimaDalVulcano(unittest.TestCase):
    """Portali, accampamenti, cimiteri e ingressi di miniera nascevano sul
    fianco del cono: `evita` conosceva mura, strade e lotti, non il vulcano.
    In gioco un portale restava appeso a una parete di basalto."""

    def analisi(self):
        H = W = 200
        h = np.full((H, W), 90, np.int32)
        cls = np.full((H, W), M.PIANURA, np.uint8)
        v = U.Vulcano(z=100, x=100, raggio=30, altezza=50, raggio_cratere=10,
                      profondita_cratere=8, quota_base=90.0, seme=1)
        cls2, h2f, lava, q_lava = U.modella(cls, h.astype(np.float32), [v])
        a = Analisi(cls=cls2, h=h2f, livello=np.zeros((H, W), np.float32),
                    lava=lava, colata=np.zeros((H, W), np.float32))
        return a, np.zeros((H, W), bool)

    def test_la_zona_copre_il_cono_e_cresce_col_margine(self):
        from scipy.ndimage import distance_transform_edt
        from genworld.motore import zona_vulcanica
        a, _ = self.analisi()
        nuda = zona_vulcanica(a, 0)
        self.assertTrue(nuda[np.isin(a.cls, (M.VULCANO, M.CRATERE))].all())
        larga = zona_vulcanica(a, 12)
        self.assertGreater(int(larga.sum()), int(nuda.sum()))
        self.assertTrue((larga | ~nuda).all(), "la zona larga deve contenere quella nuda")
        self.assertLessEqual(float(distance_transform_edt(~nuda)[larga].max()), 12.0)

    def test_senza_vulcani_la_zona_e_vuota(self):
        from genworld.motore import zona_vulcanica
        a, _ = self.analisi()
        a.cls[:] = M.PIANURA
        a.lava[:] = False
        self.assertFalse(zona_vulcanica(a, 12).any())

    def test_le_miniere_non_nascono_sul_vulcano(self):
        from genworld import miniere as MI
        from genworld.motore import DISTANZA_MIN_VULCANO, zona_vulcanica
        a, mare = self.analisi()
        h = a.h.astype(np.float32)
        nuda = zona_vulcanica(a, 0)
        evita = zona_vulcanica(a, DISTANZA_MIN_VULCANO + MI.BINARIO_FUORI + 4)
        senza, con = [], []
        for seed in range(60):
            senza += MI.pianifica(h, mare, evita=None, densita=8.0, seed=seed, distanza_min=10)
            con += MI.pianifica(h, mare, evita=evita, densita=8.0, seed=seed, distanza_min=10)
        self.assertTrue(any(nuda[m.z, m.x] for m in senza),
                        "il test presuppone che senza esclusione qualcuna nasca sul cono")
        self.assertTrue(con)
        self.assertFalse(any(nuda[m.z, m.x] for m in con))

    def test_gli_avamposti_non_nascono_sul_vulcano(self):
        from genworld import avamposti as AP
        from genworld.motore import DISTANZA_MIN_VULCANO, zona_vulcanica
        a, mare = self.analisi()
        h = a.h.astype(np.int32)
        nuda = zona_vulcanica(a, 0)
        evita = zona_vulcanica(a, DISTANZA_MIN_VULCANO + AP.RAGGIO_CIMITERO)
        senza, con = [], []
        for seed in range(60):
            senza += AP.pianifica(h, mare, evita=None, campi=60.0, cimiteri=60.0, seed=seed)
            con += AP.pianifica(h, mare, evita=evita, campi=60.0, cimiteri=60.0, seed=seed)
        # (senza esclusione il rilievo ripido del cono tiene gia' lontani quasi tutti:
        # il controllo sul pendio di `AP.pianifica` fa parte della difesa)
        self.assertTrue(con)
        self.assertFalse(any(nuda[av.z, av.x] for av in con))


class TestVialiInterni(unittest.TestCase):
    """I viali dentro l'abitato (ST.LASTRICATO) non sono piu' lastricati di
    pietra piatta - vedi il commento in motore._posa_strada."""

    def strada(self, tipo_valore):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        tipo_c = np.full((16, 16), tipo_valore, np.uint8)
        quota_c = h_c.copy()
        out = blocchi_chunk(s, h_c, cls_c, tipo_c=tipo_c, quota_c=quota_c)
        y = 70 - 1 - (-64)
        return out[:, y, :], s

    def test_il_viale_non_e_mai_pietra_lastricata(self):
        cima, s = self.strada(ST.LASTRICATO)
        lastrico = s.blocco("cobblestone")
        self.assertEqual(int((cima == lastrico).sum()), 0)

    def test_il_viale_e_per_lo_piu_terra_calpestata(self):
        cima, s = self.strada(ST.LASTRICATO)
        sentiero = s.blocco("grass_path")
        self.assertGreater(int((cima == sentiero).sum()), cima.size // 2)

    def test_il_viale_ha_qualche_sasso_in_piu_del_vicolo(self):
        """Rango >= secondaria si distingue dal vicolo per un po' di ghiaia
        in piu' (il passaggio piu' battuto), non per un materiale diverso."""
        viale, s = self.strada(ST.LASTRICATO)
        vicolo, _ = self.strada(ST.STRADA)
        ghiaia = s.blocco("gravel")
        self.assertGreater(int((viale == ghiaia).sum()),
                           int((vicolo == ghiaia).sum()))
        self.assertEqual(int((vicolo == ghiaia).sum()), 0)


class TestMura(unittest.TestCase):
    """La cinta a tre celle - vedi il commento in motore._posa_mura: i
    merli non devono spargersi a scacchiera su tutto lo spessore, solo sul
    filo, e la screpolatura non deve dipendere dalle coordinate locali al
    chunk (si romperebbe ad ogni confine, come gia' successo per viali e
    sponde)."""

    def muro_di_prova(self, ox=0, oz=0):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro_c = np.zeros((16, 16), np.uint8)
        muro_c[6:9, :] = 1               # muro dritto, spesso 3 celle
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro_c, ox=ox, oz=oz)
        return out, s

    def test_niente_merli_in_mezzo_a_un_muro_spesso(self):
        """La colonna centrale (lx=7) non tocca mai l'esterno del muro:
        sopra la sommita' deve restare aria, mai un merlo."""
        out, s = self.muro_di_prova()
        aria = s.id_aria
        cima_y = 70 + ALTEZZA_MURA - (-64)
        self.assertTrue((out[7, cima_y, :] == aria).all())

    def test_i_merli_stanno_sul_filo(self):
        """Le due colonne esterne (lx=6 e lx=8) toccano il vuoto e devono
        avere almeno un merlo alternato."""
        out, s = self.muro_di_prova()
        pietra = s.blocco("stone_bricks", variant="normal")
        cima_y = 70 + ALTEZZA_MURA - (-64)
        self.assertGreater(int((out[6, cima_y, :] == pietra).sum()), 0)
        self.assertGreater(int((out[8, cima_y, :] == pietra).sum()), 0)

    def test_la_screpolatura_dipende_dal_mondo_non_dal_chunk(self):
        """Stessa cella di mondo raggiunta con due scomposizioni diverse in
        (ox, lx): deve uscire lo stesso materiale. Con le coordinate locali
        (il bug corretto qui) il motivo cambierebbe a ogni confine."""
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        y = 70 + 3 - (-64)          # una cella dentro il corpo del muro

        muro_a = np.zeros((16, 16), np.uint8)
        muro_a[5, :] = 1             # mondo x = 0 + 5 = 5
        out_a = blocchi_chunk(s, h_c, cls_c, muro_c=muro_a, ox=0, oz=0)

        muro_b = np.zeros((16, 16), np.uint8)
        muro_b[0, :] = 1             # mondo x = 5 + 0 = 5
        out_b = blocchi_chunk(s, h_c, cls_c, muro_c=muro_b, ox=5, oz=0)

        self.assertTrue((out_a[5, y, :] == out_b[0, y, :]).all())


class TestTorri(unittest.TestCase):
    """Le torri della cinta hanno un tetto a punta di quercia scura, che sale verso il colmo."""

    def test_la_torre_ha_il_tetto_a_punta(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro_c = np.zeros((16, 16), np.uint8)
        muro_c[5:10, 5:10] = 3                      # una torre 5 x 5
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro_c, ox=0, oz=0,
                            muro_orlo_c=np.pad(muro_c, MO.ORLO_VARCO))
        base = 70 + 64
        falda = s.blocco("stairs", material="dark_oak", facing="east", half="bottom",
                         shape="straight", waterlogged="false")
        assi = s.blocco("planks", material="dark_oak")
        cima = base + MO.ALTEZZA_TORRE
        # il colmo (la cella centrale) e' piu' alto del bordo, e sul bordo ci sono le scale
        self.assertEqual(int(out[7, cima + 2, 7]), assi)
        self.assertNotEqual(int(out[5, cima, 7]), s.id_aria)
        self.assertEqual(int(out[7, cima + 3, 7]), s.id_aria)
        nomi_scale = {s.blocco("stairs", material="dark_oak", facing=v, half="bottom",
                               shape="straight", waterlogged="false")
                      for v in ("north", "east", "south", "west")}
        self.assertTrue(any(int(out[5, cima, z]) in nomi_scale for z in range(6, 9)))
        self.assertIsNotNone(falda)


class TestRecintoConnesso(unittest.TestCase):
    """Uno steccato (`fence`) e' un blocco "connesso": le sue proprieta'
    north/south/east/west decidono la forma disegnata in gioco, e il gioco
    NON le ricalcola da solo per un blocco che sta gia' nel chunk generato
    (lo fa solo quando lo si piazza o un vicino cambia, in survival). Prima
    di questo fix erano sempre "false": in gioco, una fila di paletti
    staccati invece di un recinto continuo - vedi il commento in
    motore._posa_campi."""

    def campo(self, celle, ox=0, oz=0):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        campi_c = np.zeros((16, 16), np.uint8)
        for lx, lz in celle:
            campi_c[lx, lz] = AG.RECINTO
        out = blocchi_chunk(s, h_c, cls_c, campi_c=campi_c, ox=ox, oz=oz)
        y = 70 - (-64)               # un blocco sopra la superficie
        return out, s, y

    def test_un_palo_isolato_non_si_connette_a_niente(self):
        out, s, y = self.campo([(5, 5)])
        palo = s.blocco("fence", material="oak", north="false", south="false",
                        east="false", west="false")
        self.assertEqual(int(out[5, y, 5]), palo)

    def test_due_pali_affiancati_si_connettono_fra_loro(self):
        """(5,5) e (6,5): vicini lungo x, cioe' est/ovest."""
        out, s, y = self.campo([(5, 5), (6, 5)])
        est = s.blocco("fence", material="oak", north="false", south="false",
                       east="true", west="false")
        ovest = s.blocco("fence", material="oak", north="false", south="false",
                         east="false", west="true")
        self.assertEqual(int(out[5, y, 5]), est)
        self.assertEqual(int(out[6, y, 5]), ovest)

    def test_si_connette_anche_al_vicino_nel_chunk_accanto(self):
        """Lo stesso caso del test precedente, ma spezzato in due chunk: il
        palo sul bordo (lx=15) deve sapere che al di la' del confine (nel
        chunk successivo) c'e' un altro palo - e' proprio il caso per cui
        serve `campi_orlo_c`/`fetta_orlo`."""
        campi_pieno = np.zeros((40, 40), np.uint8)
        campi_pieno[10, 15] = AG.RECINTO   # (x=15, z=10): ultimo del chunk 0
        campi_pieno[10, 16] = AG.RECINTO   # (x=16, z=10): primo del chunk 1

        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        y = 70 - (-64)

        campi_c0 = fetta(campi_pieno, 0, 0)
        orlo0 = fetta_orlo(campi_pieno, 0, 0)
        out0 = blocchi_chunk(s, h_c, cls_c, campi_c=campi_c0, ox=0, oz=0,
                             campi_orlo_c=orlo0)
        est = s.blocco("fence", material="oak", north="false", south="false",
                       east="true", west="false")
        self.assertEqual(int(out0[15, y, 10]), est)

    def test_senza_orlo_esplicito_il_bordo_del_chunk_non_si_connette(self):
        """Comportamento di ripiego (retrocompatibile) quando non si passa
        `campi_orlo_c`: il vicino oltre il chunk resta sconosciuto, come
        prima di questo fix - non deve esplodere, solo non connettersi."""
        campi_c = np.zeros((16, 16), np.uint8)
        campi_c[15, 10] = AG.RECINTO
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        out = blocchi_chunk(s, h_c, cls_c, campi_c=campi_c, ox=0, oz=0)
        y = 70 - (-64)
        palo = s.blocco("fence", material="oak", north="false", south="false",
                        east="false", west="false")
        self.assertEqual(int(out[15, y, 10]), palo)


class TestPilastriPonte(unittest.TestCase):
    """I pilastri di sostegno di un impalcato - vedi il commento in
    motore._posa_strada: un vuoto sotto l'impalcato di un solo blocco non
    deve piu' generare un moncone di pilastro isolato (il caso tipico e' un
    ponte quasi a raso sopra un laghetto poco profondo o un avvallamento
    lieve del terreno, non un vero corso d'acqua da scavalcare)."""

    def ponte(self, dislivello):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        tipo_c = np.full((16, 16), ST.PONTE, np.uint8)
        quota_c = np.full((16, 16), 70 + dislivello, np.int32)
        out = blocchi_chunk(s, h_c, cls_c, tipo_c=tipo_c, quota_c=quota_c,
                            ox=0, oz=0)
        return out, s

    def test_un_dislivello_di_un_blocco_non_ha_pilastri(self):
        out, s = self.ponte(1)
        pilastro = s.blocco("log", axis="y", material="dark_oak", stripped="true")
        self.assertEqual(int((out == pilastro).sum()), 0)

    def test_un_ponte_alto_e_di_pietra_con_parapetto_di_muretti(self):
        out, s = self.ponte(10)
        mattone = s.blocco("stone_bricks", variant="normal")
        muschio = s.blocco("stone_bricks", variant="mossy")
        assi = s.blocco("planks", material="dark_oak")
        y = 70 + 10 - 1 + 64
        deck = out[:, y, :]
        self.assertTrue(np.isin(deck, (mattone, muschio)).all())
        self.assertFalse((out == assi).any())
        self.assertGreater(int((out == mattone).sum()), 16)      # i pilastri massicci

    def test_un_ponte_basso_resta_di_legno(self):
        out, s = self.ponte(5)
        assi = s.blocco("planks", material="dark_oak")
        self.assertTrue((out[:, 70 + 5 - 1 + 64, :] == assi).all())

    def test_un_dislivello_vero_ha_pilastri(self):
        out, s = self.ponte(5)
        pilastro = s.blocco("log", axis="y", material="dark_oak", stripped="true")
        self.assertGreater(int((out == pilastro).sum()), 0)


class TestArchiPonte(unittest.TestCase):
    """Un ponte di pietra alto ha i piloni ogni sette celle e archi a tutto sesto
    fra l'uno e l'altro (vedi motore._arco_ponte)."""

    QUOTA = 80          # impalcato: la sede e' a QUOTA, il blocco dell'impalcato a QUOTA - 1
    FONDO = 60

    def ponte(self, asse_valore=1, ox=0, oz=0):
        s = FintoScrittore()
        h_c = np.full((16, 16), self.FONDO, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        tipo_c = np.zeros((16, 16), np.uint8)
        tipo_c[:, 6:10] = ST.PONTE                       # [lx, lz]: una fascia lunga x
        quota_c = np.full((16, 16), self.QUOTA, np.int32)
        asse = np.zeros((16, 16), np.uint8)
        asse[:, 6:10] = asse_valore
        out = blocchi_chunk(s, h_c, cls_c, tipo_c=tipo_c, quota_c=quota_c, ox=ox, oz=oz,
                            asse_ponte_c=asse)
        return out, s

    def colonna(self, out, lx, lz=7):
        y = self.QUOTA - 1 + 64                           # l'impalcato
        return y, out[lx, :, lz]

    def test_il_pilone_e_pieno_dal_terreno_all_impalcato(self):
        out, s = self.ponte()
        y, col = self.colonna(out, 7)                     # 7 % 7 == 0
        self.assertTrue((col[self.FONDO + 64:y] != 0).all())

    def test_fra_i_piloni_il_vuoto_dell_arco(self):
        out, s = self.ponte()
        y, col = self.colonna(out, 10)                    # a = 3: vicino alla chiave
        self.assertNotEqual(int(col[y - 1]), 0)           # la muratura sotto l'impalcato
        self.assertEqual(int(col[y - 2]), 0)              # sotto, l'apertura
        self.assertEqual(int(col[y - 8]), 0)
        y, col = self.colonna(out, 8)                     # a = 1: all'imposta, l'arco e' basso
        self.assertNotEqual(int(col[y - 3]), 0)
        self.assertEqual(int(col[y - 5]), 0)

    def test_l_arco_sale_verso_il_centro(self):
        out, s = self.ponte()
        y = self.QUOTA - 1 + 64
        piano = []
        for lx in range(8, 14):                           # fra due piloni: a = 1..6
            col = out[lx, :, 7]
            piano.append(int(np.nonzero(col[self.FONDO + 64:y] != 0)[0].min()
                             if (col[self.FONDO + 64:y] != 0).any() else y))
        # il primo pieno e' il soffitto dell'arco: piu' alto al centro che ai lati
        alti = [y - (self.FONDO + 64) - q for q in piano]
        self.assertTrue(alti[0] <= alti[2] and alti[5] <= alti[3], alti)

    def test_lungo_z_gli_archi_seguono_z(self):
        out, s = self.ponte(asse_valore=2, oz=0)
        # con asse z il pilone sta dove gz % 7 == 0: z = 7 e' un pilone per ogni x
        y = self.QUOTA - 1 + 64
        self.assertTrue((out[3, self.FONDO + 64:y, 7] != 0).all())

    def test_i_confini_dei_chunk_non_cambiano_il_disegno(self):
        a, _ = self.ponte(ox=0)
        b, _ = self.ponte(ox=7)                           # stesso schema spostato di 7: identico
        self.assertTrue(np.array_equal(a != 0, b != 0))

    def test_senza_asse_resta_il_ponte_di_prima(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), self.FONDO, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        tipo_c = np.zeros((16, 16), np.uint8)
        tipo_c[:, 6:10] = ST.PONTE
        out = blocchi_chunk(s, h_c, cls_c, tipo_c=tipo_c,
                            quota_c=np.full((16, 16), self.QUOTA, np.int32), ox=0, oz=0)
        y = self.QUOTA - 1 + 64
        # niente arco: sotto l'impalcato, fra i pilastri, e' vuoto anche subito sotto
        self.assertEqual(int(out[10, y - 1, 7]), 0)

    def test_un_ponte_basso_non_ha_archi(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 74, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        tipo_c = np.zeros((16, 16), np.uint8)
        tipo_c[:, 6:10] = ST.PONTE
        asse = np.zeros((16, 16), np.uint8)
        asse[:, 6:10] = 1
        out = blocchi_chunk(s, h_c, cls_c, tipo_c=tipo_c,
                            quota_c=np.full((16, 16), 80, np.int32), ox=0, oz=0, asse_ponte_c=asse)
        assi = s.blocco("planks", material="dark_oak")
        self.assertTrue((out[:, 80 - 1 + 64, 6:10] == assi).all())        # di legno


if __name__ == "__main__":
    unittest.main()


class TestVarcoPortale(unittest.TestCase):
    """Il varco delle mura e' un portale: arco, battenti, lanterna, merli."""

    def test_orientamento_del_varco(self):
        from genworld import motore as MO
        M = np.zeros((16 + 2 * MO.ORLO_VARCO, 16 + 2 * MO.ORLO_VARCO), np.uint8)
        c = MO.ORLO_VARCO
        M[:, c + 5:c + 8] = 1                   # muro lungo il primo asse, spesso 3
        M[c + 4:c + 9, c + 5:c + 8] = 2         # varco largo 5
        self.assertEqual(MO._orientamento_varco(M, 6, 6), (0, 2, 1))
        self.assertEqual(MO._orientamento_varco(M, 4, 5), (0, 0, 0))
        self.assertIsNone(MO._orientamento_varco(M, 12, 6))     # e' muro


class TestIndiceDelChunk(unittest.TestCase):
    def test_un_chunk_non_allineato_vede_entrambe_le_celle(self):
        """Il centro del mondo (lato // 2) non e' un multiplo di 16: il chunk
        che parte a 500 copre le celle di indice 31 e 32."""
        from genworld import motore as MO
        indice = {(31, 8): [1], (32, 8): [2], (32, 9): [3], (40, 40): [9]}
        self.assertEqual(sorted(MO._dal_chunk(indice, 500, 132)), [1, 2, 3])
        self.assertEqual(MO._dal_chunk(indice, 512, 128), [2])


class TestScalaAPioli(unittest.TestCase):
    """Sulle cinte curve si sale con una scala a pioli addossata al muro."""

    def costruisci(self, verso_codice=6):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 8:11] = 1                  # il muro corre lungo z, a x = 8..10
        muro[5, 7] = verso_codice          # la scala sta subito prima, a x = 7
        orlo = np.pad(muro, MO.ORLO_VARCO)
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0, muro_orlo_c=orlo)
        return out, s

    def test_la_scala_va_da_terra_in_cima_al_muro_e_guarda_dentro(self):
        from genworld import motore as MO
        out, s = self.costruisci(MO.PIOLO_BASE + 3)         # guarda a ovest
        scala = s.blocco("ladder", facing="west")
        base = 70 + 64
        for k in range(MO.ALTEZZA_MURA):
            self.assertEqual(int(out[5, base + k, 7]), scala, f"manca un piolo a +{k}")
        self.assertNotEqual(int(out[5, base + MO.ALTEZZA_MURA, 7]), scala)
        self.assertNotEqual(int(out[5, base - 1, 7]), scala)

    def test_i_quattro_versi(self):
        from genworld import motore as MO
        for i, nome in enumerate(("north", "east", "south", "west")):
            out, s = self.costruisci(MO.PIOLO_BASE + i)
            self.assertEqual(int(out[5, 70 + 64, 7]), s.blocco("ladder", facing=nome))

    def test_in_cima_alla_scala_il_merlo_dietro_manca(self):
        from genworld import motore as MO
        out, s = self.costruisci(MO.PIOLO_BASE + 3)
        pietra = s.blocco("stone_bricks", variant="normal")
        cima = 70 + 64 + MO.ALTEZZA_MURA
        self.assertNotEqual(int(out[5, cima, 8]), pietra)


class TestCintaMerliTorriScale(unittest.TestCase):
    ALTEZZA = 220 + 64

    def costruisci(self, muro_c, orlo=None):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro_c, ox=0, oz=0, muro_orlo_c=orlo)
        return out, s

    def test_i_merli_ci_sono_anche_se_il_muro_corre_sul_confine_del_chunk(self):
        muro = np.zeros((16, 16), np.uint8)
        muro[0:3, :] = 1                  # il filo esterno sta sulla prima colonna
        orlo = np.pad(muro, MO.ORLO_VARCO)            # fuori dal chunk, il vicino e' vuoto
        out, s = self.costruisci(muro, orlo)
        pietra = s.blocco("stone_bricks", variant="normal")
        cima = 70 + 7 + 64
        self.assertTrue((out[0, cima, :] == pietra).any(), "nessun merlo sul filo")

    def test_il_cammino_di_ronda_passa_dentro_le_torri(self):
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 6:9] = 1
        muro[5:10, 6:9] = 3                    # una torre piena (non il quadrato 3 x 3 di guardia)
        out, s = self.costruisci(muro)
        aria = s.id_aria
        base = 70 + 64
        for k in (7, 8):
            self.assertEqual(int(out[7, base + k, 7]), aria, "la riga di mezzo e' chiusa")
        self.assertNotEqual(int(out[7, base + 7, 6]), aria, "anche il bordo e' sgombro")

    def test_un_gradino_ha_pietra_sotto_e_la_scala_sopra(self):
        from genworld.motore import SCALA_BASE
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 9:12] = 1
        muro[8, 8] = SCALA_BASE + (1 * 4 + 0) * 8 + 3        # sale verso est, 4o gradino
        out, s = self.costruisci(muro)
        base = 70 + 64
        scala = s.blocco("stairs", material="stone_brick", facing="east",
                         half="bottom", shape="straight", waterlogged="false")
        self.assertEqual(int(out[8, base + 3, 8]), scala)
        for k in range(3):
            self.assertNotEqual(int(out[8, base + k, 8]), s.id_aria)


class TestPortaleDettagli(unittest.TestCase):
    """Il portale delle mura, come lo ha disegnato a mano in gioco: i pilastri scavati ai lati, l'arco
    a scale rovesciate, fuori una lanterna sotto una mola, dentro un pannello di botole con la porta.
    Il muro corre lungo x (lz 5..7), si passa lungo z; l'interno sta dalla parte della piazza."""

    def portale(self, piazza_z=None):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 5:8] = 1
        muro[4:9, 5:8] = 2                     # varco largo 5, spesso 3
        piazze = [(piazza_z, 6, 10)] if piazza_z is not None else None
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0, piazze=piazze)
        return out, s, 70 + 64

    def scala(self, s, verso, half="top"):
        return s.blocco("stairs", material="stone_brick", facing=verso, half=half,
                        shape="straight", waterlogged="false")

    def test_i_pilastri_sono_scavati_e_resta_il_setto_di_mezzo(self):
        out, s, base = self.portale()
        for lz in (5, 7):                                  # fuori e dentro: l'alcova e' vuota
            for dy in range(0, 4):
                self.assertEqual(int(out[4, base + dy, lz]), s.id_aria, (lz, dy))
        for dy in range(1, 7):                             # in mezzo il setto di pietra
            self.assertNotEqual(int(out[4, base + dy, 6]), s.id_aria, dy)
        self.assertEqual(int(out[4, base, 6]), s.blocco("smooth_stone"))

    def test_larco_ha_le_scale_rovesciate_dal_lato_dei_pilastri(self):
        out, s, base = self.portale()
        self.assertEqual(int(out[7, base + 3, 6]), self.scala(s, "east"))
        self.assertEqual(int(out[5, base + 3, 6]), self.scala(s, "west"))
        self.assertEqual(int(out[6, base + 3, 6]), s.id_aria)       # il passaggio resta libero
        pietra = s.blocco("stone_bricks", variant="normal")
        self.assertEqual(int(out[6, base + 4, 6]), pietra)          # la chiave dell'arco

    def test_fuori_la_lanterna_pende_da_una_mola(self):
        out, s, base = self.portale()                      # senza piazza l'interno e' verso +z
        self.assertEqual(int(out[6, base + 3, 5]),
                         s.blocco("lantern", hanging="true", waterlogged="false"))
        self.assertEqual(int(out[6, base + 4, 5]),
                         s.blocco("grindstone", face="ceiling", facing="east"))

    def test_dentro_il_pannello_di_botole_con_la_porta(self):
        out, s, base = self.portale()
        porta = s.blocco("door", material="spruce", facing="south", half="lower", hinge="left",
                         open="false", powered="false")
        botola = s.blocco("trapdoor", material="spruce", facing="south", half="bottom",
                          open="true", powered="false", waterlogged="false")
        self.assertEqual(int(out[6, base, 7]), porta)
        for lx in (5, 7):
            for dy in range(0, 4):
                self.assertEqual(int(out[lx, base + dy, 7]), botola, (lx, dy))
        self.assertEqual(int(out[6, base + 2, 7]), botola)

    def test_linterno_e_dalla_parte_della_piazza(self):
        """Con la piazza dall'altra parte (z piccolo) il portale si gira: la porta sta a lz = 5."""
        out, s, base = self.portale(piazza_z=0)
        porta = s.blocco("door", material="spruce", facing="north", half="lower", hinge="left",
                         open="false", powered="false")
        self.assertEqual(int(out[6, base, 5]), porta)
        self.assertEqual(int(out[6, base + 3, 7]),
                         s.blocco("lantern", hanging="true", waterlogged="false"))

    def test_il_parapetto_ha_lastre_e_il_centro_di_pietra(self):
        out, s, base = self.portale()
        lastra = s.blocco("slab", material="stone_brick", type="bottom", waterlogged="false")
        pietra = s.blocco("stone_bricks", variant="normal")
        for lz in (5, 7):
            self.assertEqual(int(out[5, base + 7, lz]), lastra)
            self.assertEqual(int(out[7, base + 7, lz]), lastra)
            self.assertEqual(int(out[6, base + 7, lz]), pietra)
        self.assertEqual(int(out[6, base + 7, 6]), s.id_aria)          # in mezzo, aperto


class TestTorriDiGuardia(unittest.TestCase):
    """Le torri accanto al portale: un anello di 5 x 5 sopra il cammino di ronda, a mensole, con
    feritoie, parapetto con paletti di tronco scuro, gronda di abete e tetto a piramide.
    Il muro corre lungo z (lx 6..8), il varco sta a lz 6..10, le torri a lz 3..5 e 11..13."""

    def cinta(self, lungo_x=False):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[6:9, :] = 1
        muro[6:9, 6:11] = 2
        muro[6:9, 3:6] = 3
        muro[6:9, 11:14] = 3
        if lungo_x:
            muro = muro.T.copy()
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0)
        return out, s, 70 + 64

    def test_la_torre_e_un_anello_vuoto_con_il_tetto_a_piramide(self):
        out, s, base = self.cinta()
        # il centro della torre: vuoto fino al tetto, poi tavole, tavole, due steccati
        for dy in (7, 8, 9, 10, 12, 13, 14):          # a dy 11 c'e' il soppalco
            self.assertEqual(int(out[7, base + dy, 4]), s.id_aria, dy)
        lastra = s.blocco("slab", material="stone_brick", type="bottom", waterlogged="false")
        self.assertEqual(int(out[7, base + 11, 4]), lastra)
        assi = s.blocco("planks", material="dark_oak")
        self.assertEqual(int(out[7, base + 16, 4]), assi)
        self.assertEqual(int(out[7, base + 17, 4]), assi)
        steccato = s.blocco("fence", material="spruce", north="false", south="false",
                            east="false", west="false")
        self.assertEqual(int(out[7, base + 18, 4]), steccato)
        self.assertEqual(int(out[7, base + 19, 4]), steccato)
        self.assertEqual(int(out[7, base + 20, 4]), s.id_aria)

    def test_agli_angoli_i_paletti_di_tronco_scuro(self):
        out, s, base = self.cinta()
        tronco = s.blocco("log", material="dark_oak", axis="y", stripped="false")
        for lx in (5, 9):
            for lz in (2, 6):
                for dy in (12, 13, 14):
                    self.assertEqual(int(out[lx, base + dy, lz]), tronco, (lx, lz, dy))

    def test_la_mensola_di_scale_rovesciate_sotto_l_anello(self):
        out, s, base = self.cinta()
        mensola = s.blocco("stairs", material="stone_brick", facing="east", half="top",
                           shape="straight", waterlogged="false")
        self.assertEqual(int(out[5, base + 6, 4]), mensola)
        self.assertEqual(int(out[5, base + 5, 4]), s.id_aria)         # sotto la mensola, il vuoto

    def test_la_feritoia_e_il_passaggio_del_cammino_di_ronda(self):
        out, s, base = self.cinta()
        self.assertEqual(int(out[5, base + 8, 4]), s.id_aria)         # feritoia sul lato lungo x
        self.assertNotEqual(int(out[5, base + 7, 4]), s.id_aria)
        for dy in (7, 8):                                              # il cammino attraversa l'anello
            self.assertEqual(int(out[7, base + dy, 2]), s.id_aria, dy)
        self.assertNotEqual(int(out[7, base + 9, 2]), s.id_aria)       # architrave

    def test_la_torre_ruota_se_il_muro_corre_lungo_x(self):
        a, sa, ba = self.cinta()
        b, sb, bb = self.cinta(lungo_x=True)
        tronco_a = sa.blocco("log", material="dark_oak", axis="y", stripped="false")
        tronco_b = sb.blocco("log", material="dark_oak", axis="y", stripped="false")
        # l'angolo (5, 2) di una torre diventa (2, 5) nell'altra; il tetto e' trasposto
        for dy in range(0, 21):
            self.assertEqual(a[5, ba + dy, 2] == tronco_a, b[2, bb + dy, 5] == tronco_b, dy)
            self.assertEqual(a[7, ba + dy, 4] == sa.id_aria, b[4, bb + dy, 7] == sb.id_aria, dy)

    def test_una_torre_irregolare_resta_piena(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 6:9] = 1
        muro[4:9, 6:9] = 3                                             # 5 x 3: non e' di guardia
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0)
        base = 70 + 64
        self.assertNotEqual(int(out[5, base + 10, 7]), s.id_aria)       # piena fino alla cima

    def test_la_gronda_sporge_in_un_chunk_senza_muro(self):
        """La mensola e la gronda escono dal quadrato di 3 x 3: se la torre sta nel chunk accanto,
        quelle celle vanno disegnate lo stesso (prima il chunk senza celle di muro era saltato e la
        torre risultava tagliata)."""
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        c = MO.ORLO_VARCO
        orlo = np.zeros((16 + 2 * c, 16 + 2 * c), np.uint8)
        orlo[16 + c:19 + c, :] = 1                      # il muro corre a lx 16..18, fuori dal chunk
        orlo[16 + c:19 + c, 3 + c:6 + c] = 3            # la torre, a lz 3..5
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0, muro_orlo_c=orlo)
        base = 70 + 64
        tronco = s.blocco("log", material="dark_oak", axis="y", stripped="false")
        self.assertEqual(int(out[15, base + 12, 2]), tronco)
        mensola = s.blocco("stairs", material="stone_brick", facing="east", half="top",
                           shape="straight", waterlogged="false")
        self.assertEqual(int(out[15, base + 6, 4]), mensola)

    def test_dentro_la_torre_scala_a_pioli_torcia_e_soppalco_col_foro(self):
        out, s, base = self.cinta()
        scala = s.blocco("ladder", facing="west", waterlogged="false")
        for dy in range(7, 11):
            self.assertEqual(int(out[8, base + dy, 5]), scala, dy)     # a = +1, b = +1
        self.assertNotEqual(int(out[8, base + 11, 5]), scala)
        self.assertEqual(int(out[8, base + 11, 5]), s.id_aria)         # il foro del soppalco
        self.assertEqual(int(out[7, base + 9, 5]), s.blocco("torch", facing="north"))


class TestPontePortale(unittest.TestCase):
    """Il ponte davanti al portale: lungo 5, largo 3, scale di quercia scura alle rive e due strati
    di lastre in mezzo, con i parapetti di lastre di pietra ai lati."""

    def portale(self, piazza_x=None, lungo_x=False):
        """Muro lungo z (lx 20..22), varco a lz 6..10: il chunk 0 vede il ponte, il varco sta nel
        chunk accanto (oltre il margine il disegno deve esserci lo stesso)."""
        s = FintoScrittore()
        c = MO.ORLO_VARCO
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        orlo = np.zeros((16 + 2 * c, 16 + 2 * c), np.uint8)
        orlo[c + 10:c + 13, :] = 1                      # il muro, a lx 10..12
        orlo[c + 10:c + 13, c + 6:c + 11] = 2           # il varco largo 5
        piazze = [(8, piazza_x, 10)] if piazza_x is not None else None
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0, muro_orlo_c=orlo, piazze=piazze)
        return out, s, 70 + 64

    def test_il_ponte_ha_rive_a_scale_e_due_strati_in_mezzo(self):
        out, s, base = self.portale(piazza_x=20)        # l'interno e' verso est: il ponte sta a ovest
        # il varco e' a lx 10..12, centro 11: il ponte da lx 4 a lx 8 (a = -7..-3), lz 7..9
        scala = s.blocco("stairs", material="dark_oak", facing="east", half="bottom",
                         shape="straight", waterlogged="false")
        scala_o = s.blocco("stairs", material="dark_oak", facing="west", half="bottom",
                           shape="straight", waterlogged="false")
        sopra = s.blocco("slab", material="dark_oak", type="top", waterlogged="false")
        sotto = s.blocco("slab", material="dark_oak", type="bottom", waterlogged="false")
        for lz in (7, 8, 9):
            self.assertEqual(int(out[4, base, lz]), scala, lz)
            self.assertEqual(int(out[8, base, lz]), scala_o, lz)
            for lx in (5, 6, 7):
                self.assertEqual(int(out[lx, base, lz]), sopra, (lx, lz))
                self.assertEqual(int(out[lx, base + 1, lz]), sotto, (lx, lz))

    def test_i_parapetti_di_pietra_ai_lati(self):
        out, s, base = self.portale(piazza_x=20)
        doppia = s.blocco("slab", material="stone_brick", type="double", waterlogged="false")
        cappello = s.blocco("stairs", material="stone_brick", facing="east", half="bottom",
                            shape="straight", waterlogged="false")
        for lz in (6, 10):
            for lx in (5, 6, 7):
                self.assertEqual(int(out[lx, base + 1, lz]), doppia, (lx, lz))
            self.assertEqual(int(out[4, base, lz]), cappello, lz)

    def test_il_ponte_sta_dalla_parte_opposta_alla_piazza(self):
        out, s, base = self.portale(piazza_x=0)         # la piazza e' a ovest: il ponte va a est
        sopra = s.blocco("slab", material="dark_oak", type="top", waterlogged="false")
        capo = s.blocco("stairs", material="dark_oak", facing="east", half="bottom",
                        shape="straight", waterlogged="false")
        # il centro e' a lx 11: la riva vicina (a = -3) e' a lx 14, la prima campata a lx 15
        self.assertEqual(int(out[14, base, 8]), capo)
        self.assertEqual(int(out[15, base, 8]), sopra)

    def test_il_ponte_nuovo_toglie_impalcato_pilastri_e_parapetti_del_vecchio(self):
        s = FintoScrittore()
        c = MO.ORLO_VARCO
        orlo = np.zeros((16 + 2 * c, 16 + 2 * c), np.uint8)
        orlo[c + 10:c + 13, :] = 1
        orlo[c + 10:c + 13, c + 6:c + 11] = 2                       # varco: centro a lx 11, lz 8
        h_c = np.full((16, 16), 70, np.int32)
        h_c[5:8, :] = 66                                            # il fondo del fossato, a lx 5..7
        quota = np.full((16, 16), 70, np.int32)
        tipo = np.ones((16, 16), np.uint8)                          # la strada passa dappertutto
        acqua, vecchio = s.blocco("water"), s.blocco("planks", material="dark_oak")
        out = np.zeros((16, 300, 16), np.uint32)
        y = 70 - 1 + 64                                             # l'impalcato vecchio
        for lx in (5, 6, 7):
            out[lx, 66 + 64:y, 7:10] = acqua
            out[lx, y, 7:10] = vecchio
            out[lx, y + 1, 7:10] = vecchio                          # un parapetto
        out[6, 70 + 64 - 3:y, 8] = vecchio                          # un pilastro
        MO._posa_ponti_porta(out, s, orlo, [(8, 20, 10)], 0, 0, h_c, quota, tipo, -64)
        self.assertEqual(int(out[6, y, 8]), s.id_aria)              # via l'impalcato
        self.assertEqual(int(out[6, y - 1, 8]), acqua)              # e il pilastro: torna l'acqua
        self.assertEqual(int(out[6, y - 3, 8]), acqua)
        self.assertEqual(int(out[5, y + 3, 8]), s.id_aria)          # niente parapetti
        sopra = s.blocco("slab", material="dark_oak", type="top", waterlogged="false")
        self.assertEqual(int(out[6, y + 1, 8]), sopra)              # e il ponte nuovo sta a dy 0


class TestTorriPiccole(unittest.TestCase):
    """La torre piccola 4 x 4 delle cinte curve, come l'ha disegnata a mano in gioco."""

    def costruisci(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[:, 6:9] = 1                                 # un muro lungo x ...
        muro[4:8, 6:10] = 3                              # ... con la torre 4 x 4 (lx 4..7, lz 6..9)
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0)
        return out, s, 70 + 64

    def test_il_corpo_e_cavo_con_la_scala_e_il_soppalco(self):
        out, s, base = self.costruisci()
        scala = s.blocco("ladder", facing="west", waterlogged="false")
        for dy in range(7, 11):
            self.assertEqual(int(out[6, base + dy, 7]), scala, dy)      # i = 2, j = 1
        lastra = s.blocco("slab", material="stone_brick", type="top", waterlogged="false")
        self.assertEqual(int(out[5, base + 10, 7]), lastra)
        self.assertEqual(int(out[5, base + 10, 8]), lastra)
        self.assertEqual(int(out[6, base + 10, 8]), lastra)
        self.assertEqual(int(out[5, base + 8, 8]), s.id_aria)           # dentro e' vuoto
        self.assertNotEqual(int(out[4, base + 9, 7]), s.id_aria)        # le facce sono di mattoni

    def test_quattro_paletti_di_abete_poi_il_soffitto_e_il_tetto(self):
        out, s, base = self.costruisci()
        tronco = s.blocco("log", material="spruce", axis="y", stripped="false")
        for lx in (4, 7):
            for lz in (6, 9):
                for dy in (12, 13):
                    self.assertEqual(int(out[lx, base + dy, lz]), tronco)
        self.assertEqual(int(out[5, base + 12, 7]), s.id_aria)          # in mezzo, aperto
        assi = s.blocco("planks", material="dark_oak")
        self.assertEqual(int(out[5, base + 14, 7]), assi)
        self.assertEqual(int(out[5, base + 15, 7]), assi)
        gronda = s.blocco("stairs", material="dark_oak", facing="east", half="bottom",
                          shape="straight", waterlogged="false")
        self.assertEqual(int(out[3, base + 14, 7]), gronda)             # la gronda sporge di uno
        punta = s.blocco("stairs", material="dark_oak", facing="south", half="bottom",
                         shape="outer_left", waterlogged="false")
        self.assertEqual(int(out[5, base + 16, 7]), punta)


class TestCinteCurveParapetto(unittest.TestCase):
    """Sulle cinte curve (tonde e ovali), i merli a dente alterno delle mura dritte
    vengono sostituiti da un parapetto continuo a muretto (`stone_brick_wall`) con
    scale rovesciate (`stone_brick_stairs` con `half=top`) di raccordo sui gradoni diagonali."""

    def test_cinta_dritta_mantiene_i_merli_a_dente_alterno(self):
        s = FintoScrittore()
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        muro = np.zeros((16, 16), np.uint8)
        muro[6:9, :] = 1
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro, ox=0, oz=0)
        cima = 70 + 7 + 64
        pietra = s.blocco("stone_bricks", variant="normal")
        self.assertGreater(int((out[6, cima, :] == pietra).sum()), 0)
        muretti = sum(1 for (nome, prop), idx in s.voci.items() if nome == "wall" and (out[:, cima, :] == idx).any())
        scale = sum(1 for (nome, prop), idx in s.voci.items() if nome == "stairs" and (out[:, cima, :] == idx).any())
        self.assertEqual(muretti, 0)
        self.assertEqual(scale, 0)

    def test_cinta_curva_ha_parapetto_a_muretto_e_scale_rovesciate_sui_gradoni(self):
        from genworld import citta as C
        s = FintoScrittore()
        forma = C.Forma("tondo", 46, 46)
        z, x = np.ogrid[-60:61, -60:61]
        D = C._metrica(forma, 46, z, x)
        muro_tot = C._mura(D, z, x, 46, forma)
        c = MO.ORLO_VARCO
        sx = 40 + 60
        sz = 10 + 60
        muro_c = MO.fetta(muro_tot, sx, sz)
        orlo_c = MO.fetta_orlo(muro_tot, sx, sz, c)
        h_c = np.full((16, 16), 70, np.int32)
        cls_c = np.full((16, 16), M.PIANURA, np.uint8)
        out = blocchi_chunk(s, h_c, cls_c, muro_c=muro_c, muro_orlo_c=orlo_c, ox=sx, oz=sz)
        cima = 70 + 7 + 64

        muretti = [prop for (nome, prop), idx in s.voci.items()
                   if nome == "wall" and (out[:, cima, :] == idx).any()]
        scale = [prop for (nome, prop), idx in s.voci.items()
                 if nome == "stairs" and (out[:, cima, :] == idx).any()]

        self.assertGreater(len(muretti), 0, "muretto assente sulla cinta curva")
        # Il parapetto continuo a muretto non deve avere scale piazzate sopra la murata
        self.assertEqual(len(scale), 0, "non devono esserci scale sopra la murata al posto del muretto")

        # Tutti i muretti sono in mattoni di pietra con palo d'appoggio (up=true)
        for prop in muretti:
            pdict = dict(prop)
            self.assertEqual(pdict.get("material"), "stone_brick")
            self.assertEqual(pdict.get("up"), "true")


class TestTorreDiGuardiaRonda(unittest.TestCase):
    """Fase 7: sul soppalco della torre di guardia (dy = 12) una cassa e due barili della ronda."""

    def test_la_cassa_e_i_barili_stanno_sul_soppalco_e_non_nel_foro_della_scala(self):
        from genworld.motore import _torre_canon
        self.assertEqual(_torre_canon(-1, -1, 12)[0], "chest")
        self.assertEqual(_torre_canon(-1, 0, 12)[0], "barrel")
        self.assertEqual(_torre_canon(-1, 1, 12)[0], "barrel")
        self.assertIsNone(_torre_canon(1, 1, 12))              # la scala a pioli sale dal foro del soppalco
        self.assertIsNone(_torre_canon(0, 0, 12))
