"""La fortezza-tempio indigena della giungla del concept (docs/concept/tempio_giungla), disegnata da codice.

19 x 23 (u = est, v = sud, il fronte con la scalinata), alta 12 sopra il suolo (g = s.y - 1) piu' un sotterraneo
da g - 5. Due gradoni massicci di ciottoli e mattoni muschiosi avvolti di liane; una larga scalinata a sud
fra due pilastri totemici coi bracieri; sulla cima il tempio con tre portali e la sala dell'idolo (altare a
gradini con quattro blocchi di smeraldo e oro, teschi e un vaso, il primo forziere, due scheletri e un ragno);
dalla sala una scala a pioli scende nel sotterraneo: il corridoio delle trappole (due fili d'inciampo con i
distributori di frecce murati fra le liane) che gira a L nella sala dell'enigma, tre leve su una parete scolpita
(una sola apre la porta di ferro) e la camera del tesoro con due forzieri, oro e smeraldi; un forziere esca in
fondo al corridoio.
"""
from __future__ import annotations

import numpy as np

from .siti import Disegno, Sito, _combattente, _rng, _spazio

MEZZO_U = 9
MEZZO_V = 11
ALTEZZA = 12
PROFONDITA = 5


def disegna_tempio_giungla(s: Sito) -> Disegno:
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1
    rng = _rng(s)
    _spazio(d, s, MEZZO_V, ALTEZZA + 2, PROFONDITA + 3)

    # --- il sotterraneo: un blocco pieno di muratura muschiosa, poi lo scavo
    d.b(x - MEZZO_U, g - PROFONDITA, z - MEZZO_V, x + MEZZO_U, g - 1, z + MEZZO_V, "mattoni_m")
    for k in range(40):                                              # a chiazze: ciottoli e mattoni crepati
        px, pz = int(rng.integers(-MEZZO_U, MEZZO_U + 1)), int(rng.integers(-MEZZO_V, MEZZO_V + 1))
        d.p(x + px, g - PROFONDITA + int(rng.integers(0, 5)), z + pz, "ciottoli_m" if k % 2 else "mattoni_c")

    # --- i due gradoni massicci (A: 3 alti, B: 3 alti) e la scalinata
    d.b(x - 9, g, z - 11, x + 9, g, z + 3, "ciottoli_m")
    d.b(x - 9, g + 1, z - 11, x + 9, g + 3, z + 3, "mattoni_m")
    d.b(x - 7, g + 4, z - 9, x + 7, g + 6, z + 1, "mattoni_m")
    for k in range(30):
        px, pz = int(rng.integers(-9, 10)), int(rng.integers(-11, 4))
        d.p(x + px, g + int(rng.integers(1, 4)), z + pz, "ciottoli" if k % 2 else "mattoni_c")
    # lo spigolo di ogni gradone e' scolpito
    for (u0, u1, v0, v1, ya) in ((9, 9, -11, 3, g + 3), (7, 7, -9, 1, g + 6)):
        d.b(x - u0, ya, z + v0, x + u0, ya, z + v0, "mattoni_s")
        d.b(x - u0, ya, z + v1, x + u0, ya, z + v1, "mattoni_s")
        d.b(x - u0, ya, z + v0, x - u0, ya, z + v1, "mattoni_s")
        d.b(x + u0, ya, z + v0, x + u0, ya, z + v1, "mattoni_s")
    # la scalinata centrale a sud: 5 larga, sale di un blocco per riga fino alla piattaforma a g + 6
    for v in range(2, 12):
        h = min(6, 12 - v)
        d.b(x - 2, g + 1, z + v, x + 2, g + h - 1, z + v, "mattoni_m")
        if v >= 6:
            d.b(x - 2, g + h, z + v, x + 2, g + h, z + v, "scala_mattoni_m:north")
        else:
            d.b(x - 2, g + h, z + v, x + 2, g + h, z + v, "mattoni_s" if v == 2 else "mattoni_m")
    for sg in (-1, 1):                                               # le fiancate della scalinata
        for v in range(6, 12):
            h = min(6, 12 - v)
            d.b(x + 3 * sg, g + 1, z + v, x + 3 * sg, g + h + 1, z + v, "ciottoli_m")
    # i due pilastri totemici coi bracieri a piedi della scalinata
    for sg in (-1, 1):
        d.b(x + 4 * sg, g + 1, z + 10, x + 4 * sg, g + 3, z + 10, "mattoni_s")
        d.p(x + 4 * sg, g + 4, z + 10, "mattoni_s")
        d.p(x + 4 * sg, g + 5, z + 10, "fuoco")

    # --- il tempio in cima: guscio 11 x 7, sala 9 x 5 alta 4, tre portali a sud
    d.b(x - 5, g + 7, z - 8, x + 5, g + 10, z - 2, "mattoni_m")
    d.b(x - 4, g + 7, z - 7, x + 4, g + 10, z - 3, "aria")
    for u in (-3, 0, 3):
        d.b(x + u, g + 7, z - 2, x + u, g + 9, z - 2, "aria")                   # i portali, alti 3
    for u in (-4, -1, 1, 4):                                                    # i pilastri fra i portali
        d.b(x + u, g + 7, z - 2, x + u, g + 9, z - 2, "mattoni_s")
    d.b(x - 5, g + 10, z - 2, x + 5, g + 10, z - 2, "mattoni_s")                # l'architrave
    d.b(x - 6, g + 11, z - 9, x + 6, g + 11, z - 1, "mattoni_m")                # il tetto, con gronda
    d.b(x - 5, g + 12, z - 8, x + 5, g + 12, z - 2, "ciottoli_m")
    for (cx, cz) in ((-4, -7), (4, -7), (-1, -3), (3, -5)):                     # cespugli sul tetto
        d.b(x + cx, g + 13, z + cz, x + cx + 1, g + 13, z + cz + 1, "foglie_gl")
    # --- la sala dell'idolo: l'altare a gradini, il totem di smeraldo e oro, i teschi, il vaso
    d.b(x - 3, g + 7, z - 7, x + 3, g + 7, z - 5, "mattoni_m")                  # la pedana (alta uno)
    d.b(x - 3, g + 7, z - 4, x + 3, g + 7, z - 4, "scala_mattoni_m:north")      # i gradini davanti
    for u, k in ((-2, "smeraldo"), (-1, "blocco_oro"), (0, "smeraldo"), (1, "blocco_oro")):
        d.p(x + u, g + 8, z - 7, k)
    for u in (-2, 0, 1):
        d.p(x + u, g + 9, z - 7, "teschio")
    d.p(x + 2, g + 8, z - 7, "vaso_antico")
    d.p(x - 3, g + 8, z - 6, "lanterna")
    d.p(x + 3, g + 8, z - 6, "lanterna")
    d.forziere(x, g + 7, z - 3, "tempio_giungla", "south")                      # il 1o forziere, delle offerte
    # --- il sotterraneo: camera d'arrivo, corridoio a L con due fili d'inciampo, sala dell'enigma, tesoro
    d.b(x + 2, g - 4, z - 7, x + 4, g - 2, z - 5, "aria")                       # arrivo
    d.b(x + 2, g - 4, z - 4, x + 4, g - 2, z + 9, "aria")                       # corridoio 1 (sud)
    d.b(x - 3, g - 4, z + 7, x + 4, g - 2, z + 9, "aria")                       # corridoio 2 (ovest)
    d.b(x - 8, g - 4, z + 5, x - 4, g - 2, z + 10, "aria")                      # sala dell'enigma
    d.b(x - 8, g - 4, z - 1, x - 4, g - 2, z + 3, "aria")                       # camera del tesoro
    # la scala a pioli: dalla sala giu' nel sotterraneo, addossata al lato est
    d.b(x + 4, g - 4, z - 6, x + 4, g + 7, z - 6, "pioli:west")
    for vf in (z - 1, z + 3):                                                   # i fili d'inciampo
        d.p(x + 2, g - 4, vf, "gancio:east")
        d.p(x + 4, g - 4, vf, "gancio:west")
        d.p(x + 3, g - 4, vf, "filo:x")
        for ux, f in ((x + 1, "east"), (x + 5, "west")):
            d.p(ux, g - 3, vf, f"distributore:{f}")
            d.distributori.append((ux, g - 3, vf))
        d.p(x + 1, g - 2, vf, "liana:east")
        d.p(x + 5, g - 2, vf, "liana:west")
    d.forziere(x + 4, g - 4, z + 9, "tempio_giungla", "west")                   # il forziere esca
    # la parete dell'enigma: mattoni scolpiti, tre leve (una sola e' collegata alla porta di ferro)
    d.b(x - 8, g - 4, z + 4, x - 4, g - 2, z + 4, "mattoni_s")
    d.b(x - 4, g - 4, z + 4, x - 4, g - 3, z + 4, "aria")
    d.p(x - 4, g - 4, z + 4, "porta_ferro:south:lower")
    d.p(x - 4, g - 3, z + 4, "porta_ferro:south:upper")
    for u in (-7, -6, -5):
        d.p(x + u, g - 3, z + 5, "leva:south")
    # il Sancta Sanctorum: due forzieri, cataste di oro e smeraldi, barili
    d.forziere(x - 7, g - 4, z - 1, "tempio_giungla", "south")
    d.forziere(x - 5, g - 4, z - 1, "tempio_giungla", "south")
    d.b(x - 8, g - 4, z + 1, x - 7, g - 3, z + 1, "blocco_oro")
    d.b(x - 8, g - 4, z + 2, x - 8, g - 3, z + 2, "smeraldo")
    d.p(x - 7, g - 4, z + 2, "smeraldo")
    d.p(x - 5, g - 4, z + 3, "barile")
    d.p(x - 4, g - 4, z + 3, "barile")
    d.p(x - 8, g - 4, z - 1, "vaso_antico")
    d.p(x - 8, g - 3, z + 3, "teschio")
    # le lanterne sotterranee
    for (u, y, v) in ((3, g - 2, z - 6), (3, g - 2, z + 5), (-6, g - 2, z + 8), (-6, g - 2, z + 1)):
        d.p(x + u, y, v, "lanterna_app")

    # --- la giungla attorno: liane sulle facce, cespugli e bambu' nel cortile
    for k in range(70):
        face = int(rng.integers(0, 4))
        y = g + int(rng.integers(1, 7))
        if y <= g + 3:
            u0, u1, v0, v1 = 9, 9, -11, 3
        else:
            u0, u1, v0, v1 = 7, 7, -9, 1
        if face == 0:
            px, pz, f = int(rng.integers(-u0, u0 + 1)), v1 + 1, "north"
        elif face == 1:
            px, pz, f = int(rng.integers(-u0, u0 + 1)), v0 - 1, "south"
        elif face == 2:
            px, pz, f = u1 + 1, int(rng.integers(v0, v1 + 1)), "west"
        else:
            px, pz, f = -u1 - 1, int(rng.integers(v0, v1 + 1)), "east"
        if face == 0 and abs(px) <= 3:
            continue                                                       # non sulla scalinata
        d.p(x + px, y, z + pz, f"liana:{f}")
    for k in range(26):
        px, pz = int(rng.integers(-9, 10)), int(rng.integers(4, 12))        # il cortile davanti ai gradoni
        if abs(px) <= 4:
            continue
        d.p(x + px, g + 1, z + pz, "bambu" if k % 3 else "foglie_gl")
    # le creature: due scheletri e un ragno delle caverne nella sala dell'idolo
    d.creature.append(_combattente(x - 2, g + 7, z - 5, "scheletro", s.seme + 1))
    d.creature.append(_combattente(x + 2, g + 7, z - 4, "scheletro", s.seme + 2))
    d.creature.append(_combattente(x, g + 7, z - 5, "ragno_grotta", s.seme + 3))
    return d
