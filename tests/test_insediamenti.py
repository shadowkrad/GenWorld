"""Test dell'indice per-chunk degli edifici.

Un edificio va registrato in TUTTI i chunk che il suo ingombro tocca: un chunk
che non sa di doverlo disegnare lo lascia tagliato di netto sul confine.
"""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld.insediamenti import indice_per_chunk  # noqa: E402
from genworld import edifici as E  # noqa: E402


class TestIndicePerChunk(unittest.TestCase):

    def edificio(self, x, z, larghezza, profondita, gronda=1) -> E.Edificio:
        return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita,
                          base=70, piani=1, altezza_piano=3, gronda=gronda)

    def test_un_edificio_ben_dentro_un_chunk_sta_in_uno_solo(self):
        indice = indice_per_chunk([self.edificio(x=5, z=5, larghezza=6, profondita=6)])
        self.assertEqual(set(indice), {(0, 0)})
        self.assertEqual(indice[(0, 0)], [0])

    def test_un_edificio_sul_confine_sta_in_tutti_i_chunk_toccati(self):
        indice = indice_per_chunk([self.edificio(x=12, z=12, larghezza=8, profondita=8)])
        self.assertEqual(set(indice), {(0, 0), (1, 0), (0, 1), (1, 1)})

    def test_piu_edifici_nello_stesso_chunk_non_si_pestano(self):
        indice = indice_per_chunk([self.edificio(2, 2, 5, 5), self.edificio(9, 9, 5, 5)])
        self.assertEqual(indice[(0, 0)], [0, 1])

    def test_nessun_edificio_indice_vuoto(self):
        self.assertEqual(indice_per_chunk([]), {})


class TestPianificaTenute(unittest.TestCase):

    def test_le_tenute_hanno_il_lotto_del_disegno_e_nessun_lotto_si_sovrappone(self):
        import numpy as np
        from genworld.insediamenti import pianifica
        from genworld.mappa import PIANURA
        cls = np.full((400, 400), PIANURA, np.uint8)
        h = np.full((400, 400), 70, np.int32)
        livello = np.zeros((400, 400), np.int32)
        visti = 0
        for seme in range(4):
            edifici, _, _ = pianifica(cls, h, livello, 62, seed=seme)
            occ = np.zeros((400, 400), int)
            for ed in edifici:
                occ[ed.z:ed.z1, ed.x:ed.x1] += 1
                if ed.tipologia == "ranch":
                    visti += 1
                    self.assertEqual((ed.larghezza, ed.profondita), (17, 17))
            self.assertLessEqual(int(occ.max()), 1)
        self.assertGreater(visti, 0)


if __name__ == "__main__":
    unittest.main()
