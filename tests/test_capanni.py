"""Le case che non uscivano mai: palafitte del pescatore sulle rive, e il carattere di ogni bioma negli abitati."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import capanni as CP  # noqa: E402
from genworld import citta as C  # noqa: E402
from genworld import edifici as E  # noqa: E402
from genworld import motore as MO  # noqa: E402
from genworld import biomi as B  # noqa: E402
from genworld.mappa import DESERTO, FIUME, NEVE, OCEANO, PIANURA, PRATERIA  # noqa: E402

MARE = 62


class TestPalafitte(unittest.TestCase):

    def lago(self, classe=FIUME, raggio=60):
        n = 300
        cls = np.full((n, n), PRATERIA, np.uint8)
        h = np.full((n, n), 72, np.int32)
        liv = np.full((n, n), float(MARE), np.float32)
        zz, xx = np.ogrid[:n, :n]
        d = np.hypot(zz - 150, xx - 150)
        cls[d <= raggio] = classe
        h[d <= raggio] = 66
        liv[d <= raggio] = 70
        return cls, h, liv

    def test_sul_lago_ce_la_palafitta(self):
        cls, h, liv = self.lago()
        case = CP.pianifica(cls, h, liv, np.zeros(cls.shape, bool), MARE, seed=1)
        self.assertEqual(len(case), 1)                       # una ogni 90 000 celle
        e = case[0]
        self.assertEqual((e.tipologia, e.palafitta, e.mestiere), ("pescatore", True, "pescatore"))
        a, b, c, d = e.riserva
        self.assertTrue((cls[b:d, a:c] == FIUME).mean() > 0.4)

    def test_niente_palafitte_nel_mare_ne_sui_ruscelli_ne_dove_e_vietato(self):
        for kw in ({"classe": OCEANO}, {"raggio": 4}):
            cls, h, liv = self.lago(**kw)
            self.assertEqual(CP.pianifica(cls, h, liv, np.zeros(cls.shape, bool), MARE, seed=1), [])
        cls, h, liv = self.lago()
        self.assertEqual(CP.pianifica(cls, h, liv, np.ones(cls.shape, bool), MARE, seed=1), [])


class TestCarattereDelPosto(unittest.TestCase):

    def abitato(self, classe=PRATERIA, bioma="", raggio=28, forme="quadrato"):
        cls = np.full((240, 240), classe, np.uint8)
        h = np.full((240, 240), 75, np.int32)
        r = C.pianifica(cls, h, h.astype(np.float32), [(120, 120, raggio)], MARE, seed=2, forme=forme,
                        bioma_di=lambda z, x, lato: bioma)
        self.assertEqual(len(r[4]), 1)
        return r

    def test_ogni_bioma_ha_la_sua_casa(self):
        for bioma, tipo in C.CARATTERE.items():
            tipi = [e.tipologia for e in self.abitato(bioma=bioma)[0]]
            self.assertIn(tipo, tipi, bioma)

    def test_senza_biomi_decide_il_terreno_di_prima_dello_spianamento(self):
        for classe, tipo, suolo in ((NEVE, "baita", PIANURA), (DESERTO, "deserto", DESERTO)):
            r = self.abitato(classe=classe)
            self.assertIn(tipo, {e.tipologia for e in r[0]})
            self.assertEqual(int(r[7][120, 120]), suolo)

    def test_la_famiglia_si_legge_dalla_mappa_dei_biomi(self):
        bio = np.full((100, 100), B.INDICE["plains"], np.uint8)
        di = MO._famiglia_di_bioma(bio)
        self.assertEqual(di(50, 50, 30), "")
        bio[:, 50:] = B.INDICE["snowy_slopes"]
        self.assertEqual(di(50, 50, 30), "montagna")
        self.assertIsNone(MO._famiglia_di_bioma(None))

    def test_ogni_porta_ha_la_sua_strada(self):
        """Chi abita dentro l'isolato arriva in strada: davanti a ogni porta c'e' una via o un vialetto."""
        for raggio, forme in ((28, "quadrato"), (55, "tondo")):
            ed, _, vie, *_ = self.abitato(raggio=raggio, forme=forme)
            for e in ed:
                p, (a, b, c, d) = C.IG.passo_porta(e), e.riserva
                z, x = {E.NORD: (b - 1, p), E.SUD: (d, p), E.OVEST: (p, a - 1), E.EST: (p, c)}[e.porta]
                self.assertGreater(int(vie[z, x]), 0, (forme, e.tipologia, e.porta))

    def test_le_citta_tonde_sono_piene(self):
        from genworld import collaudo as K
        r = self.abitato(raggio=55, forme="tondo")
        self.assertEqual(r[4][0].forma, "tondo")
        self.assertGreater(K.riempimento(r[4][0], r[0]), 0.40)


if __name__ == "__main__":
    unittest.main()
