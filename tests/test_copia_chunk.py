"""Il salvataggio di un chunk non deve copiare la tavolozza del mondo (`mondo._copia_chunk`), ne' cambiare i dati."""
import copy
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from amulet.api.block import Block  # noqa: E402
from amulet.api.chunk import Chunk  # noqa: E402

from genworld import mondo  # noqa: E402,F401  (monta la copia leggera)


class TestCopiaChunk(unittest.TestCase):

    def setUp(self):
        self.c = Chunk(3, -2)
        self.pietra = self.c.block_palette.get_add_block(Block("universal_minecraft", "stone"))
        self.c.blocks[:, 0:16, :] = np.full((16, 16, 16), self.pietra, np.uint32)
        self.c.misc["prova"] = [1, 2]

    def test_la_tavolozza_e_condivisa_e_il_resto_no(self):
        d = copy.deepcopy(self.c)
        self.assertIsInstance(d, Chunk)
        self.assertEqual(d.coordinates, (3, -2))
        self.assertIs(d.block_palette, self.c.block_palette)
        self.assertIsNot(d.blocks, self.c.blocks)
        self.assertEqual(d.misc, {"prova": [1, 2]})
        # chi lavora sulla copia non tocca l'originale
        d.blocks[0, 0, 0] = 0
        d.misc["prova"].append(3)
        self.assertEqual(int(self.c.blocks[0, 0, 0]), self.pietra)
        self.assertEqual(self.c.misc["prova"], [1, 2])


if __name__ == "__main__":
    unittest.main()
