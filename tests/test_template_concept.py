"""Test per la posa da template concept NBT (.nbt) integrata in GenWorld."""

import os
import sys
import unittest
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E
from genworld import template as TM


class FintoScrittore:
    id_aria = 0

    def __init__(self):
        self.voci = {"air": 0}

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in self.voci:
            self.voci[chiave] = len(self.voci)
        return self.voci[chiave]


class TestTemplateConcept(unittest.TestCase):
    def test_posa_rurale_concept_nbt(self):
        """Verifica che il template rurale.nbt venga posato correttamente dentro un chunk."""
        scrittore = FintoScrittore()
        tav = E.TavolozzaEdilizia(scrittore)

        # Griglia di chunk (16, 64, 16)
        out = np.zeros((16, 64, 16), dtype=np.uint32)

        ed = E.Edificio(
            x=0, z=0, larghezza=15, profondita=17, base=10,
            piani=1, porta=E.NORD, tipologia="rurale",
            usa_template_concept=True
        )

        # Chiamata a costruisci con usa_template_concept=True
        E.costruisci(out, 0, 0, 0, ed, tav)

        # Il chunk non deve essere vuoto
        non_vuoti = int((out != tav.aria).sum())
        self.assertGreater(non_vuoti, 100, "La posa del template concept deve scrivere blocchi nel chunk")

    def test_tutti_i_template_concept_sono_validi(self):
        """Verifica che tutti i file .nbt in templates/concept/ siano validi e caricabili."""
        cartella = "templates/concept"
        self.assertTrue(os.path.isdir(cartella), f"Cartella {cartella} non trovata")
        modelli = TM.carica_cartella(cartella)
        attesi = [f for f in os.listdir(cartella) if f.endswith(".nbt")]
        self.assertGreaterEqual(len(attesi), 17)
        self.assertEqual(len(modelli), len(attesi), "un modello non si carica")
        for m in modelli:
            self.assertGreater(m.dx, 0)
            self.assertGreater(m.dy, 0)
            self.assertGreater(m.dz, 0)
            self.assertGreater(len(m.tavolozza), 0)


if __name__ == "__main__":
    unittest.main()
