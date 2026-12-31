"""Il collaudo del piano deve accorgersi dei difetti che Alessio ha trovato camminando nel mondo."""
import os
import sys
import tempfile
import unittest
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import citta as C  # noqa: E402
from genworld import collaudo as K  # noqa: E402
from genworld import edifici as E  # noqa: E402
from genworld import strade as ST  # noqa: E402
from genworld.mappa import PRATERIA  # noqa: E402

MARE = 62


def piano(siti, lato=500):
    cls = np.full((lato, lato), PRATERIA, np.uint8)
    h = np.full((lato, lato), 75, np.int32)
    ed, h, vie, muro, citta, banchi, urbano, cls, liv = C.pianifica(cls, h, h.astype(np.float32), siti, MARE, seed=1)
    return SimpleNamespace(h=h, cls=cls, edifici=ed, citta=citta, banchi=banchi, muro=muro, arredi=[], vie=vie,
                           tipo_strada=vie.copy(), urbano=urbano, luoghi=[], abitanti=[], incarichi=[],
                           oggetti_incarico={}, libri={}, saga=None)


class TestCollaudo(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.p = piano([(130, 130, 55), (130, 330, 40), (330, 130, 28), (330, 330, 28)])

    def righe(self, p=None):
        return "\n".join(K.controlla(p or self.p))

    def test_un_piano_sano_non_ha_difetti(self):
        self.assertEqual(len(self.p.citta), 4)
        self.assertIn("nessun difetto", self.righe())
        self.assertIn("tipi disegnati che qui non compaiono", self.righe())

    def test_due_case_attaccate_si_vedono(self):
        a = self.p.edifici[0]
        vicina = E.Edificio(**{**a.__dict__, "x": a.x + 1, "riserva": tuple(
            v + (1 if i % 2 == 0 else 0) for i, v in enumerate(a.riserva))})
        p = SimpleNamespace(**{**self.p.__dict__, "edifici": self.p.edifici + [vicina]})
        self.assertIn("solo 0 blocchi in mezzo", self.righe(p))

    def test_fiori_sospesi_e_vasi_vuoti(self):
        e = self.p.edifici[0]
        b = {(0, e.base + 3, 0): ("plant", {"plant_type": "poppy"}), (1, e.base, 0): ("flower_pot", {"plant": "none"})}
        d = " ".join(K.difetti_casa(e, b))
        self.assertIn("1 piante senza terra", d)
        self.assertIn("1 vasi vuoti", d)
        b[(0, e.base + 2, 0)] = ("dirt", {})
        self.assertNotIn("piante", " ".join(K.difetti_casa(e, b)))

    def test_un_villaggio_minuscolo_ha_la_casa_del_suo_bioma(self):
        cls = np.full((160, 160), PRATERIA, np.uint8)
        h = np.full((160, 160), 75, np.int32)
        for bioma, tipo in C.CARATTERE.items():
            for seme in range(5):
                ed = C.lotti(cls, h, h.astype(np.float32), (80, 80), 20, False, MARE, np.random.default_rng(seme), bioma=bioma)
                self.assertIn(tipo, {e.tipologia for e in ed}, (bioma, seme))

    def test_i_villaggi_non_sono_tutti_uguali(self):
        v = [c for c in self.p.citta if not c.murata]
        self.assertEqual(len(v), 2)
        piante = {tuple(sorted((e.tipologia, e.x - c.x, e.z - c.z) for e in self.p.edifici if e.villaggio == c.sito))
                  for c in v}
        self.assertEqual(len(piante), 2)

    def test_i_banchi_non_stanno_sugli_assi_ne_uno_sull_altro(self):
        for lato, murata in ((52, True), (44, True), (36, True), (38, False), (30, False)):
            b = C.mercato((100, 100), lato, murata, np.full((200, 200), 75), np.random.default_rng(1))
            self.assertTrue(b)
            for i, a in enumerate(b):
                self.assertFalse(a.x <= 101 and a.x1 > 99, (lato, a))
                self.assertFalse(a.z <= 101 and a.z1 > 99, (lato, a))
                for c in b[i + 1:]:
                    self.assertGreaterEqual(K._distanza((a.x, a.z, a.x1, a.z1), (c.x, c.z, c.x1, c.z1)), 1, lato)

    def test_un_abitato_senza_la_casa_del_suo_bioma_si_vede(self):
        """Fino al 2026-12-31 le baite non uscivano mai, e nessuno se n'era accorto."""
        import copy
        citta = [copy.copy(c) for c in self.p.citta]
        citta[0].bioma = "montagna"
        p = SimpleNamespace(**{**self.p.__dict__, "citta": citta})
        self.assertIn("senza nemmeno una casa di tipo baita", self.righe(p))

    def test_le_avventure_senza_un_pezzo_si_vedono(self):
        from genworld.luoghi import Luogo
        from genworld.torri import Combattente
        capo = Combattente(x=0, y=70, z=0, specie="zombie", capo=True, nome="Aldric",
                           trofeo={"id": "gold_ingot", "nome": "Sigillo", "uid": "u1"})
        inc = [SimpleNamespace(uid="u1", tipo="uccidi", meta="Torre", committente="Ada"),
               SimpleNamespace(uid="u2", tipo="recupera", meta="Cripta", committente="Ada")]
        base = {**self.p.__dict__, "abitanti": [capo], "incarichi": inc, "oggetti_incarico": {(0, 60, 0): [{"uid": "u2"}]},
                "luoghi": [Luogo("Torre", "torre", 0, 0), Luogo("Cripta", "rovina", 9, 9)]}
        self.assertEqual(K.difetti_avventure(SimpleNamespace(**base)), {})
        guai = K.difetti_avventure(SimpleNamespace(**{**base, "abitanti": [], "oggetti_incarico": {}}))
        self.assertEqual(sorted(sum(guai.values(), [])), ["Cripta", "Torre"])
        doppi = K.difetti_avventure(SimpleNamespace(**{**base, "luoghi": base["luoghi"] + [Luogo("Torre", "isola", 5, 5)]}))
        self.assertEqual(doppi, {"due luoghi con lo stesso nome": ["Torre"]})

    def test_le_tavole_si_disegnano(self):
        with tempfile.TemporaryDirectory() as t:
            f = K.tavole(self.p, t)
            self.assertEqual(len(f), 1)
            self.assertGreater(os.path.getsize(f[0]), 5000)


class TestStradeFraAbitati(unittest.TestCase):

    def test_la_strada_gira_attorno_all_abitato(self):
        """Fra la porta ovest e quella sud la via piu' corta passerebbe in mezzo alle case."""
        cls = np.full((240, 240), PRATERIA, np.uint8)
        h = np.full((240, 240), 75, np.int32)
        abitato = np.zeros((240, 240), bool)
        abitato[80:161, 80:161] = True
        for maschera, attesa in ((None, True), (abitato, False)):
            tipo, _, _ = ST.pianifica(cls, h, h.astype(np.float32), [(120, 20, 10), (220, 180, 10)], [], MARE,
                                      ancore=[[(120, 20)], [(120, 220)]], abitato=maschera)
            self.assertTrue((tipo > 0).any())
            self.assertEqual(bool((tipo[90:151, 90:151] > 0).any()), attesa)


if __name__ == "__main__":
    unittest.main()
