"""I banchi del mercato: il disegno a mano di Alessio (docs/concept/banchi, 2026-11-28) e i difetti visti in gioco.

Il banco di riferimento sta alle coordinate del suo mondo (x 9..14, z 4..9, pavimento di ciottoli a y = 2, base = 3).
Difetto visto in gioco: la base del banco era la mediana del terreno + 1, e citta', campi e strade muovono le quote dopo
che il mercato e' stato disegnato: i banchi restavano sospesi. Ora la base e' il punto piu' basso a terreno definitivo,
e i pali scendono fino a toccare terra.
"""

from __future__ import annotations

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import edifici as E  # noqa: E402
from genworld import motore as MO  # noqa: E402

ARIA = "air"


class Registratore:
    id_aria = 0

    def __init__(self):
        self.voci = {ARIA: 0}
        self.inverso = {0: (ARIA, {})}

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in self.voci:
            self.voci[chiave] = len(self.voci)
            self.inverso[self.voci[chiave]] = (nome, dict(prop))
        return self.voci[chiave]


def terreno(altezza: int, H: int = 120) -> np.ndarray:
    """Un chunk (16, H, 16): pietra (id grande) fino all'altezza, aria sopra."""
    out = np.zeros((16, H, 16), np.uint32)
    out[:, :altezza, :] = 9999
    return out


def costruisci(b, altezza=2):
    s = Registratore()
    tav = E.TavolozzaEdilizia(s)
    out = terreno(altezza)
    E.costruisci_banco(out, 0, 0, 0, b, tav)
    blocchi = {}
    for lx, gy, lz in zip(*np.nonzero(out)):
        if out[lx, gy, lz] != 9999:
            blocchi[(int(lx), int(gy), int(lz))] = s.inverso[int(out[lx, gy, lz])]
    return blocchi, out, tav


def banco(verso=E.SUD, merce="frutta", x=9, z=4, base=3):
    return E.Banco(x=x, z=z, base=base, verso=verso, merce=merce, seme=3)


class TestBancoDiRiferimento(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.b, _, _ = costruisci(banco())

    def nome(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[0]

    def prop(self, x, y, z):
        return self.b.get((x, y, z), (ARIA, {}))[1]

    def test_il_pavimento_e_di_ciottoli(self):
        for x in range(9, 14):
            for z in range(4, 10):
                self.assertEqual(self.nome(x, 2, z), "cobblestone")
        for x in (10, 11, 12):
            self.assertEqual(self.nome(x, 2, 10), "cobblestone")
        self.assertEqual(self.nome(9, 2, 10), ARIA)

    def test_quattro_pali_di_abete_alti_tre(self):
        for x, z in ((9, 4), (13, 4), (9, 8), (13, 8)):
            for y in (3, 4, 5):
                self.assertEqual((self.nome(x, y, z), self.prop(x, y, z)["material"]), ("fence", "spruce"))

    def test_la_parete_di_fondo_ha_tre_librerie(self):
        for x in (10, 11, 12):
            self.assertEqual(self.nome(x, 4, 4), "chiseled_bookshelf")
            self.assertEqual(self.prop(x, 4, 4)["facing"], "south")
            self.assertEqual(self.prop(x, 3, 4)["type"], "double")

    def test_il_bancone_e_il_retrobanco(self):
        for x in (10, 11, 12):
            self.assertEqual((self.nome(x, 3, 8), self.prop(x, 3, 8)["material"]), ("planks", "oak"))
        self.assertEqual(self.nome(10, 4, 8), "flower_pot")
        self.assertEqual(self.nome(10, 3, 5), "barrel")
        self.assertEqual(self.nome(11, 3, 5), "barrel")
        self.assertEqual((self.nome(12, 3, 5), self.prop(12, 3, 5)["facing"]), ("chest", "south"))
        self.assertEqual(self.nome(11, 6, 8), "lantern")

    def test_il_tendone_a_due_falde_e_a_righe(self):
        for z, colore in ((4, "red"), (5, "white"), (6, "red"), (7, "white")):
            for x, faccia in ((10, "east"), (12, "west")):
                self.assertEqual(self.nome(x, 7, z), "stairs")
                self.assertEqual(self.prop(x, 7, z)["material"], colore + "_wool")
                self.assertEqual(self.prop(x, 7, z)["facing"], faccia)
            self.assertEqual((self.nome(11, 8, z), self.prop(11, 8, z)["material"]), ("slab", colore + "_wool"))
        for x in (10, 11, 12):
            self.assertEqual(self.nome(x, 7, 8), "stairs")                   # la gronda davanti, di abete

    def test_il_cavalletto_della_merce_a_fianco(self):
        self.assertEqual(self.nome(14, 3, 5), "hay_block")
        self.assertEqual((self.nome(14, 3, 6), self.nome(14, 4, 6)), ("melon", "melon"))
        self.assertEqual(self.nome(14, 3, 7), "barrel")

    def test_il_venditore_sta_dietro_il_bancone(self):
        x, z = banco().posto_venditore()
        cx, cz = int(x), int(z)
        self.assertEqual((cx, cz), (11, 7))
        self.assertEqual((self.nome(cx, 3, cz), self.nome(cx, 4, cz)), (ARIA, ARIA))


class TestPaliDelBanco(unittest.TestCase):

    def test_su_terreno_piano_il_banco_appoggia(self):
        _, out, tav = costruisci(banco(), altezza=2)
        for gx, gz in ((9, 4), (13, 4), (9, 8), (13, 8)):
            self.assertNotEqual(int(out[gx, 3, gz]), 0)
            self.assertEqual(int(out[gx, 1, gz]), 9999)                      # terra, mai toccata

    def test_un_palo_in_aria_scende_fino_a_terra(self):
        """La base e' piu' alta del terreno di tre blocchi: i pali riempiono il vuoto, non restano sospesi."""
        b = banco(base=73, x=4, z=4)
        s = Registratore()
        tav = E.TavolozzaEdilizia(s)
        out = terreno(70)
        E.costruisci_banco(out, 0, 0, 0, b, tav)
        palo = tav.b("fence", material="spruce", north="false", south="false", east="false", west="false")
        for gx, gz in ((4, 4), (8, 4), (4, 8), (8, 8)):
            for y in (70, 71):
                self.assertEqual(int(out[gx, y, gz]), palo, f"buco nel palo a y={y}")
            self.assertNotEqual(int(out[gx, 72, gz]), 0)                     # il ciottolo del pavimento
            self.assertNotEqual(int(out[gx, 73, gz]), 0)

    def test_la_discesa_ha_un_limite(self):
        b = banco(base=100, x=4, z=4)
        out = terreno(40)
        E.costruisci_banco(out, 0, 0, 0, b, E.TavolozzaEdilizia(Registratore()))
        self.assertEqual(int(out[4, 100 - 10, 4]), 0, "il palo e' sceso troppo")


class TestMisureERotazione(unittest.TestCase):

    def test_misure_dipendono_da_dove_si_serve(self):
        self.assertEqual(E.Banco.misure(E.NORD), (6, 5))
        self.assertEqual(E.Banco.misure(E.SUD), (6, 5))
        self.assertEqual(E.Banco.misure(E.EST), (5, 6))
        b = E.Banco(x=2, z=3, base=70, verso=E.OVEST)
        self.assertEqual((b.x1 - b.x, b.z1 - b.z), (5, 6))

    def test_il_banco_ruotato_e_lo_stesso_disegno(self):
        """Riportati nel riferimento del disegno (verso SUD), i nomi e le colonne dei blocchi sono gli stessi per i quattro versi."""
        def locale(b, blocchi):
            r = {}
            for (x, y, z), (n, p) in blocchi.items():
                dx, dz = x - b.x, z - b.z
                if y < 3 and n == "cobblestone":
                    pass
                q = (b.verso + 2) % 4          # giri del disegno: verso e' il lato del cliente
                if q == 0:
                    u, v = dx, dz
                elif q == 1:
                    u, v = dz, 4 - dx
                elif q == 2:
                    u, v = 5 - dx, 4 - dz
                else:
                    u, v = 5 - dz, dx
                r[(u, v, y)] = n
            return r
        rif = locale(banco(), costruisci(banco())[0])
        for verso in (E.EST, E.NORD, E.OVEST):
            with self.subTest(verso=verso):
                b = banco(verso=verso)
                self.assertEqual(locale(b, costruisci(b)[0]), rif)

    def test_il_bancone_guarda_il_cliente(self):
        """La botte e il forziere dietro il bancone guardano verso il cliente, per ogni verso."""
        attesi = {E.NORD: "north", E.EST: "east", E.SUD: "south", E.OVEST: "west"}
        for verso, faccia in attesi.items():
            with self.subTest(verso=verso):
                blocchi, _, _ = costruisci(banco(verso=verso))
                forzieri = [p for n, p in blocchi.values() if n == "chest"]
                self.assertEqual([p["facing"] for p in forzieri], [faccia])


class TestTendoneEMerce(unittest.TestCase):

    def test_il_tendone_ha_il_colore_della_merce(self):
        for merce, colore in (("frutta", "red"), ("pesce", "blue"), ("verdura", "yellow")):
            with self.subTest(merce=merce):
                blocchi, _, _ = costruisci(banco(merce=merce))
                lana = {p["material"] for n, p in blocchi.values() if n == "stairs" and p["material"].endswith("_wool")}
                self.assertEqual(lana, {colore + "_wool", "white_wool"})

    def test_ogni_merce_ha_il_suo_cavalletto(self):
        sul_fianco = {}
        for merce in E.MERCE:
            blocchi, _, _ = costruisci(banco(merce=merce))
            sul_fianco[merce] = tuple(blocchi.get((14, y, z), (ARIA,))[0] for z in (5, 6, 7) for y in (3, 4))
        self.assertEqual(len(set(sul_fianco.values())), len(E.MERCE))


class TestCornice(unittest.TestCase):
    """La cornice con la merce sul davanti del bancone e' un'entita': item_frame come nel mondo di Alessio."""

    def test_la_cornice_di_riferimento(self):
        c = banco().cornice()
        self.assertEqual((c.x, c.y, c.z, c.faccia, c.oggetto), (11.5, 3.5, 9.03125, "south", "wheat"))
        t = c.nbt_tag()
        self.assertEqual(str(t["id"]), "minecraft:item_frame")
        self.assertEqual(int(t["Facing"]), 3)
        self.assertEqual([int(v) for v in t["block_pos"]], [11, 3, 9])
        self.assertEqual(str(t["Item"]["id"]), "minecraft:wheat")

    def test_la_cornice_sta_davanti_al_bancone_per_ogni_verso(self):
        attese = {E.NORD: ("north", 2), E.EST: ("east", 5), E.SUD: ("south", 3), E.OVEST: ("west", 4)}
        for verso, (faccia, byte) in attese.items():
            with self.subTest(verso=verso):
                b = banco(verso=verso)
                c = b.cornice()
                blocchi, _, _ = costruisci(b)
                t = c.nbt_tag()
                self.assertEqual((c.faccia, int(t["Facing"])), (faccia, {"south": 3, "west": 4, "north": 2, "east": 5}[faccia]))
                cx, cy, cz = (int(v) for v in t["block_pos"])
                self.assertNotIn((cx, cy, cz), blocchi)                          # la cella della cornice e' libera
                fx, fz = {"south": (0, 1), "north": (0, -1), "west": (-1, 0), "east": (1, 0)}[faccia]
                self.assertEqual(blocchi[(cx - fx, cy, cz - fz)][0], "planks")   # il retro e' il bancone

    def test_la_merce_nella_cornice(self):
        self.assertEqual({m: banco(merce=m).cornice().oggetto for m in E.MERCE},
                         {"frutta": "wheat", "carne": "beef", "pesce": "cod", "verdura": "carrot"})


class TestBaseDefinitiva(unittest.TestCase):

    def test_la_tabella_dei_mestieri_e_a_livello_di_modulo(self):
        self.assertEqual(MO.MERCE_MESTIERE["carne"], "macellaio")
        self.assertEqual(set(MO.MERCE_MESTIERE), set(E.MERCE))


class TestTraduzione(unittest.TestCase):

    def test_i_blocchi_si_traducono(self):
        import PyMCTranslate
        from amulet.api.block import Block
        from amulet_nbt import StringTag
        v = PyMCTranslate.new_translation_manager().get_version("java", (26, 3, 0))
        visti = set()
        for merce in E.MERCE:
            for verso in (E.NORD, E.EST):
                for nome, prop in costruisci(banco(merce=merce, verso=verso))[0].values():
                    chiave = (nome, tuple(sorted(prop.items())))
                    if chiave in visti:
                        continue
                    visti.add(chiave)
                    r = v.block.from_universal(Block("universal_minecraft", nome, {a: StringTag(str(c)) for a, c in prop.items()}))
                    self.assertTrue(r[0].namespaced_name.startswith("minecraft:"), (nome, prop, r))
                    self.assertNotEqual(r[0].base_name, "air", (nome, prop))


if __name__ == "__main__":
    unittest.main()
