"""La casa del fornaio del concept (docs/concept/fornaio, 2026-12-12), in `genworld/fornai.py`."""

import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_botteghe import costruisci  # noqa: E402

from genworld import edifici as E  # noqa: E402
from genworld import fornai as FO  # noqa: E402


def fornaio(porta=E.SUD, larghezza=11, profondita=10, x=2, z=3):
    return E.Edificio(x=x, z=z, larghezza=larghezza, profondita=profondita, base=20, piani=2, seme=3,
                      stile="prato", porta=porta, tipologia="fornaio")


def sopra(b, ed):
    return Counter(v[0] for k, v in b.items() if k[1] >= ed.base)


class TestFornaio(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.ed = fornaio()
        cls.b = costruisci(cls.ed)

    def test_i_pezzi_del_concept(self):
        n = sopra(self.b, self.ed)
        self.assertEqual(n["cake"], 3)                 # due sul banco, una sul tavolo dell'impasto
        self.assertEqual(n["bed"], 4)                  # due letti
        self.assertEqual(n["door"], 4)                 # il doppio portone
        self.assertEqual(n["smoker"], 3)               # due dentro e la bocca del forno
        self.assertEqual(n["furnace"], 1)
        self.assertEqual(n["composter"], 1)
        self.assertEqual(n["campfire"], 2)             # la bocca e il comignolo
        self.assertEqual(n["wool"], 8)                 # il tendalino

    def test_il_banco_e_il_portone_guardano_la_strada(self):
        ed, b = self.ed, self.b
        torte = [k for k, v in b.items() if v[0] == "cake" and k[2] == ed.z1 - 1 - 2]
        self.assertEqual(len(torte), 2)
        porte = [k for k, v in b.items() if v[0] == "door" and k[1] == ed.base]
        self.assertEqual({z for _, _, z in porte}, {ed.z1 - 1 - 3})

    def test_la_canna_fumaria_supera_il_tetto(self):
        falo = max(k[1] for k, v in self.b.items() if v[0] == "campfire")
        tetto = max(k[1] for k, v in self.b.items() if v[0] == "stairs" and v[1]["material"] in ("spruce", "dark_oak"))
        self.assertEqual(falo, self.ed.base + 11)
        self.assertGreater(falo, tetto)

    def test_gira_con_la_porta_senza_uscire_dal_lotto(self):
        rif = sopra(self.b, self.ed)
        for porta, lato in ((E.NORD, (11, 10)), (E.EST, (10, 11)), (E.OVEST, (10, 11))):
            with self.subTest(porta=porta):
                ed = fornaio(porta=porta, larghezza=lato[0], profondita=lato[1])
                b = costruisci(ed)
                self.assertEqual(sopra(b, ed), rif)
                for (x, y, z) in b:
                    self.assertTrue(ed.x <= x < ed.x1 and ed.z <= z < ed.z1, (x, y, z))

    def test_un_lotto_piccolo_resta_una_casa_comune(self):
        piccolo = fornaio(larghezza=9, profondita=9)
        self.assertFalse(FO.disegno_fornaio(piccolo))
        self.assertNotIn("composter", sopra(costruisci(piccolo), piccolo))

    def test_i_blocchi_esistono_in_java(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        ver = PyMCTranslate.new_translation_manager().get_version("java", (1, 21, 4))
        for nome, prop in FO._locale()[0]:
            blocco = Block("universal_minecraft", nome, {k: StringTag(v) for k, v in prop.items()})
            self.assertEqual(ver.block.from_universal(blocco)[0].namespace, "minecraft", (nome, prop))


if __name__ == "__main__":
    unittest.main()
