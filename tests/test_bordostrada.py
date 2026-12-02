"""Vita lungo le strade: pietre miliari, santelle, carovane."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import arredi as AR  # noqa: E402
from genworld import bordostrada as BS  # noqa: E402
from genworld import mappa as M  # noqa: E402
from genworld import template as TM  # noqa: E402
from genworld.citta import Citta  # noqa: E402

VER = TM.traduttore((26, 2, 0))


def nome_a(m, x, y, z):
    i = int(m.celle[x, y, z])
    return None if i < 0 else m.tavolozza[i][0]


class TestDisegni(unittest.TestCase):
    def _proprio(self, m, x, y, z):
        i = int(m.celle[x, y, z])
        return {} if i < 0 else dict(m.tavolozza[i][1])

    def test_il_miliare(self):
        """Il miliare di Alessio (2026-12-02): pilastrino di due, lanterna in cima, cartello dalla parte della strada."""
        for verso, (fx, fz) in BS.DIREZIONI.items():
            m = BS.miliare(verso).modello(VER)
            self.assertEqual(m.celle.shape, (2, 3, 1) if fx else (1, 3, 2), verso)
            cartello = [(x, z) for x in range(m.dx) for z in range(m.dz) if nome_a(m, x, 1, z) == "wall_sign"]
            pilastro = [(x, z) for x in range(m.dx) for z in range(m.dz) if nome_a(m, x, 0, z) == "stone_bricks"]
            self.assertEqual(len(cartello), 1)
            (sx, sz), (px, pz) = cartello[0], pilastro[0]
            self.assertEqual((sx - px, sz - pz), (fx, fz), verso)                  # il cartello sta verso la strada
            self.assertEqual(self._proprio(m, sx, 1, sz)["facing"],
                             {"+x": "east", "-x": "west", "+z": "south", "-z": "north"}[verso])
            self.assertEqual(nome_a(m, px, 2, pz), "lantern")

    def test_la_santella_e_aperta_verso_la_strada(self):
        """La santella di Alessio: 5 lungo la strada e 3 di profondita', i gradini davanti salgono dalla strada,
        la candela nella nicchia, la lastra d'abete in cima."""
        dietro = {"+x": "west", "-x": "east", "+z": "north", "-z": "south"}
        for verso, (fx, fz) in BS.DIREZIONI.items():
            m = BS.santella(verso).modello(VER)
            self.assertEqual(m.celle.shape, (3, 5, 5) if fx else (5, 5, 3), verso)
            cx, cz = m.dx // 2, m.dz // 2                         # il centro: la candela
            self.assertEqual(nome_a(m, cx, 1, cz), "candle", verso)
            self.assertEqual(nome_a(m, cx, 4, cz), "slab", verso)
            ax, az = cx + fx, cz + fz                             # davanti: un gradino che guarda indietro
            self.assertEqual(nome_a(m, ax, 0, az), "stairs", verso)
            self.assertEqual(self._proprio(m, ax, 0, az)["facing"], dietro[verso])
            self.assertEqual(int(m.celle[ax, 1, az]), -1)        # aperta
            self.assertEqual(nome_a(m, cx - fx, 1, cz - fz), "stone_bricks", verso)   # il fondo e' chiuso

    def test_la_carovana_ha_carro_tendone_e_dimensioni_girate(self):
        """La carovana di Alessio: carro con ruote di botole, pianale di lastre, carico, tendone di lana a righe e la
        lanterna appesa davanti, dalla parte della strada."""
        for verso in BS.DIREZIONI:
            m = BS.carovana(verso).modello(VER)
            dx, dz = BS.dimensioni_carovana(verso)
            self.assertEqual(m.celle.shape, (dx, 4, dz))
            nomi = {n for n, _ in m.tavolozza}
            self.assertTrue({"slab", "hay_block", "barrel", "chest", "stairs", "trapdoor", "fence", "lantern"} <= nomi,
                            verso)
            self.assertNotIn("campfire", nomi)
            lana = {dict(p).get("material") for n, p in m.tavolozza if n in ("stairs", "slab")}
            self.assertTrue({"white_wool", "yellow_wool"} <= lana)
            fx, fz = BS.DIREZIONI[verso]
            f = [(x, z) for x in range(dx) for z in range(dz) if nome_a(m, x, 1, z) == "lantern"][0]
            c = [(x, z) for x in range(dx) for z in range(dz) if nome_a(m, x, 1, z) == "slab"]
            cx, cz = np.mean([p[0] for p in c]), np.mean([p[1] for p in c])
            self.assertGreater((f[0] - cx) * fx + (f[1] - cz) * fz, 0, verso)
    def test_i_posti_degli_animali_sono_dentro_o_accanto(self):
        for verso in BS.DIREZIONI:
            dx, dz = BS.dimensioni_carovana(verso)
            for x, z in BS.posti_carovana(verso, 100, 200):
                self.assertTrue(98 <= x <= 100 + dx + 2 and 198 <= z <= 200 + dz + 2, (verso, x, z))


def mondo(lato=600):
    cls = np.full((lato, lato), M.PRATERIA, np.uint8)
    h = np.full((lato, lato), 70, np.int32)
    strade = np.zeros((lato, lato), np.uint8)
    strade[300, 20:580] = 1                          # una strada dritta est-ovest
    strade[20:580, 450] = 1                          # e una nord-sud
    citta = [Citta(z=300, x=60, raggio=20, piazza=(300, 60), murata=True, lato=24)]
    return cls, h, strade, citta


class TestPianifica(unittest.TestCase):
    def esegui(self, **kw):
        cls, h, strade, citta = mondo()
        ris = AR.Risultato()
        # come nel motore: `protetto` contiene gia' le strade
        occ = strade > 0
        c = BS.pianifica(ris, strade, citta, h, cls, occ, VER, seed=kw.get("seed", 1))
        return ris, c, strade, citta

    def test_mette_miliari_santelle_e_carovane(self):
        ris, c, *_ = self.esegui()
        self.assertGreater(c["miliare"], 5)
        self.assertGreaterEqual(c["santella"], 2)
        self.assertGreaterEqual(c["carovana"], 1)
        tipi = [a.tipo for a in ris.arredi]
        self.assertEqual(tipi.count("miliare"), c["miliare"])

    def test_determinismo(self):
        a = self.esegui(seed=4)[0]
        b = self.esegui(seed=4)[0]
        self.assertEqual([(x.tipo, x.x, x.z) for x in a.arredi], [(x.tipo, x.x, x.z) for x in b.arredi])

    def test_mai_sulla_strada_ne_vicino_al_paese(self):
        ris, c, strade, citta = self.esegui()
        for a in ris.arredi:
            self.assertFalse(strade[a.z:a.z + a.profondita, a.x:a.x + a.larghezza].any(), a)
            # fuori dal quadrato della citta' (centro x=60, z=300, mezza estensione 24 + margine)
            r = 24 + BS.MARGINE_PAESE
            self.assertFalse(abs(a.x - 60) <= r and abs(a.z - 300) <= r, a)

    def test_distanze_minime(self):
        ris, *_ = self.esegui()
        for tipo, dist in (("miliare", BS.DISTANZA_MILIARI - 6), ("santella", BS.DISTANZA_SANTELLE - 6)):
            pos = [(a.x, a.z) for a in ris.arredi if a.tipo == tipo]
            for i, p in enumerate(pos):
                for q in pos[i + 1:]:
                    self.assertGreaterEqual(np.hypot(p[0] - q[0], p[1] - q[1]), dist, tipo)

    def test_i_mercanti_vanno_con_le_carovane(self):
        ris, c, *_ = self.esegui()
        specie = [a.specie for a in ris.animali]
        self.assertEqual(specie.count("mercante"), c["carovana"])
        self.assertEqual(specie.count("lama_mercante"), 2 * c["carovana"])

    def test_i_modelli_si_riusano(self):
        ris, c, *_ = self.esegui()
        self.assertLessEqual(len(ris.modelli), 4 + 4 + 4)          # miliari, santelle e carovane: una per verso
        for a in ris.arredi:
            self.assertTrue(0 <= a.modello < len(ris.modelli))

    def test_senza_strade_o_a_densita_zero_niente(self):
        cls, h, strade, citta = mondo()
        ris = AR.Risultato()
        self.assertEqual(sum(BS.pianifica(ris, None, citta, h, cls, None, VER).values()), 0)
        self.assertEqual(sum(BS.pianifica(ris, strade, citta, h, cls, None, VER, densita=0).values()), 0)
        self.assertEqual(ris.arredi, [])

    def test_non_sull_acqua(self):
        cls, h, strade, citta = mondo()
        cls[:, 150:260] = M.FIUME
        ris = AR.Risultato()
        BS.pianifica(ris, strade, citta, h, cls, np.zeros(cls.shape, bool), VER, seed=2)
        for a in ris.arredi:
            self.assertFalse(np.isin(cls[a.z:a.z + a.profondita, a.x:a.x + a.larghezza], M.ACQUA).any())


class TestMercante(unittest.TestCase):
    def test_nbt_del_mercante_e_dei_lama(self):
        from genworld.fauna import Animale
        m = Animale(x=1.5, y=70.0, z=1.5, specie="mercante", seme=1).nbt_tag()
        self.assertEqual(str(m["id"]), "minecraft:wandering_trader")
        self.assertGreater(int(m["DespawnDelay"]), 10 ** 8)
        l = Animale(x=1.5, y=70.0, z=1.5, specie="lama_mercante", seme=2).nbt_tag()
        self.assertEqual(str(l["id"]), "minecraft:trader_llama")
        self.assertNotIn("DespawnDelay", l)


if __name__ == "__main__":
    unittest.main()
