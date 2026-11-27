"""La piramide del deserto del concept (docs/concept/piramide), disegnata da codice.

23 x 23, alta 13 (da g a g + 12, con g = la superficie del suolo): una piramide a gradoni di un blocco per lato in
arenaria, con fasce di terracotta arancio (e tasselli blu), due torri-pilone frontali a sud con i bracieri, un
pronao col portale; dentro una sala ipostila 15 x 15 (il soffitto sale a gradoni con la piramide) con quattro
colonne, il mosaico a stella di terracotta arancio e blu attorno al pozzo 3 x 3, vasi antichi, teschi, ragnatele,
il forziere dell'anticamera dietro un filo d'inciampo con due distributori di frecce, due scheletri e due
zombi secchi. Una scala a rampa lungo la parete ovest scende alla cripta 9 x 9 (da g - 9): sarcofago a nord,
quattro forzieri sui lati, cataste d'oro, e al centro (proprio sotto il pozzo) una piastra a pressione sopra
uno strato 3 x 3 di TNT: chi cade dal pozzo ci finisce sopra.

Coordinate: (x, z) il centro, g = s.y - 1; u = dx (est), v = dz (sud, il fronte con le torri).
"""
from __future__ import annotations

from .siti import Disegno, Sito, _combattente, _spazio

MEZZO = 11
ALTEZZA = 13
MEZZO_SALA = 7          # mezza larghezza della sala a livello del pavimento
PROFONDITA = 11         # sotto g: il TNT sta a g - 10, il fondo a g - 11
ALTO_CRIPTA = 8         # aria da g - 8 a g - 1


def _anello(d: Disegno, x: int, z: int, y: int, r: int, k: str) -> None:
    d.b(x - r, y, z - r, x + r, y, z - r, k)
    d.b(x - r, y, z + r, x + r, y, z + r, k)
    d.b(x - r, y, z - r, x - r, y, z + r, k)
    d.b(x + r, y, z - r, x + r, y, z + r, k)


def disegna_piramide(s: Sito) -> Disegno:
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1
    _spazio(d, s, MEZZO, ALTEZZA + 1, PROFONDITA + 3)

    # --- la piramide: un gradone per livello, la base k = 0 e' il pavimento della sala
    for k in range(0, 11):
        r = MEZZO - k
        d.b(x - r, g + k, z - r, x + r, g + k, z + r, "arenaria_t" if k % 4 == 3 else "arenaria")
    d.p(x, g + 11, z, "arenaria_c")
    d.p(x, g + 12, z, "blocco_oro")
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            if (dx, dz) != (0, 0) and (dx + dz) % 2 == 0:
                d.p(x + dx, g + 10, z + dz, "blocco_oro")
    # le fasce di terracotta arancio sul bordo di ogni terza falda, con i tasselli blu
    for k in (3, 6, 9):
        r = MEZZO - k
        _anello(d, x, z, g + k, r, "terra_arancio")
        for t in range(-r + 2, r - 1, 4):
            for (px, pz) in ((x + t, z + r), (x + t, z - r), (x + r, z + t), (x - r, z + t)):
                d.p(px, g + k, pz, "terra_blu")
    # i geroglifici: un tassello scolpito al centro di ogni faccia, a ogni falda bassa
    for k in (1, 2):
        r = MEZZO - k
        for (px, pz) in ((x, z + r), (x, z - r), (x + r, z), (x - r, z)):
            d.p(px, g + k, pz, "arenaria_c")

    # --- le torri-pilone sul fronte sud e il pronao col portale
    for sg in (-1, 1):
        x0, x1 = (x + 5, x + 9) if sg > 0 else (x - 9, x - 5)
        d.b(x0, g + 1, z + 7, x1, g + 9, z + 11, "arenaria")
        d.b(x0, g + 10, z + 7, x1, g + 10, z + 11, "arenaria_c")
        for (px, pz) in ((x0, z + 7), (x1, z + 7), (x0, z + 11), (x1, z + 11)):
            d.p(px, g + 11, pz, "arenaria_c")
        # il fregio di terracotta arancio sulla faccia sud: un rombo a gradoni
        cx = x + 7 * sg
        for dy, larg in ((3, 0), (4, 1), (5, 0), (6, 1), (7, 0), (8, 0)):
            for dx in range(-larg, larg + 1):
                d.p(cx + dx, g + dy, z + 11, "terra_arancio")
        d.b(x0, g + 6, z + 7, x1, g + 6, z + 7, "arenaria_t")
    d.b(x - 2, g + 1, z + 8, x + 2, g + 4, z + 11, "arenaria_t")                # il pronao, 5 x 4
    d.b(x - 2, g + 4, z + 8, x + 2, g + 4, z + 11, "arenaria_c")                # l'architrave
    for sg in (-1, 1):
        d.p(x + 3 * sg, g + 1, z + 11, "arenaria_c")                            # i bracieri
        d.p(x + 3 * sg, g + 2, z + 11, "fuoco")

    # --- la sala ipostila: pavimento, scavo a gradoni, portale
    d.b(x - MEZZO_SALA, g, z - MEZZO_SALA, x + MEZZO_SALA, g, z + MEZZO_SALA, "arenaria_s")
    for k in range(1, 6):
        half = min(MEZZO_SALA, MEZZO - k - 2)
        d.b(x - half, g + k, z - half, x + half, g + k, z + half, "aria")
    d.b(x - 1, g + 1, z + 8, x + 1, g + 3, z + 11, "aria")                      # il portale, alto 3
    # il mosaico a stella di terracotta attorno al pozzo
    for dx in range(-6, 7):
        for dz in range(-6, 7):
            if max(abs(dx), abs(dz)) <= 1:
                continue
            if dx == 0 or dz == 0 or abs(dx) == abs(dz):
                if max(abs(dx), abs(dz)) <= 5:
                    d.p(x + dx, g, z + dz, "terra_arancio" if (abs(dx) + abs(dz)) % 2 == 0 else "terra_blu")
    d.b(x - 2, g, z - 2, x + 2, g, z + 2, "arenaria_c")
    d.b(x - 1, g, z - 1, x + 1, g, z + 1, "aria")                               # il pozzo 3 x 3
    # le quattro colonne
    for dx, dz in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        d.b(x + dx, g + 1, z + dz, x + dx, g + 3, z + dz, "arenaria_t")
        d.p(x + dx, g + 4, z + dz, "arenaria_c")
        d.p(x + dx, g + 5, z + dz, "lanterna_anima")
    # il corredo: vasi antichi agli angoli, teschi sui basamenti, ragnatele
    for dx, dz in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        d.p(x + dx, g + 1, z + dz, "vaso_antico")
    d.p(x - 6, g + 1, z + 2, "arenaria_c")
    d.p(x - 6, g + 2, z + 2, "teschio")
    d.p(x + 6, g + 1, z - 2, "arenaria_c")
    d.p(x + 6, g + 2, z - 2, "teschio")
    for dx, dz in ((-7, -7), (7, -7), (-7, 5), (7, 3)):
        d.p(x + dx, g + 3, z + dz, "ragnatela")
    # il forziere dell'anticamera, dietro il filo d'inciampo (due ganci, due distributori nei piloni)
    d.forziere(x, g + 1, z - 7, "piramide", "south")
    vf = z - 5
    d.p(x - 6, g + 1, vf, "gancio:east")
    d.p(x + 6, g + 1, vf, "gancio:west")
    d.b(x - 5, g + 1, vf, x + 5, g + 1, vf, "filo:x")
    for sg, f in ((-1, "east"), (1, "west")):
        d.p(x + 7 * sg, g + 1, vf, "arenaria_t")
        d.p(x + 7 * sg, g + 2, vf, f"distributore:{f}")
        d.distributori.append((x + 7 * sg, g + 2, vf))

    # --- la scala a rampa lungo la parete ovest: dal pavimento della sala giu' fino alla cripta
    for i in range(8):                       # il gradino i e' a (x - 6, g - i, z - 4 + i)
        zz = z - 4 + i
        d.b(x - 6, g - i + 1, zz, x - 6, g, zz, "aria")
        d.p(x - 6, g - i, zz, "scala_arenaria:north")
        d.p(x - 7, g - 9, zz, "arenaria_s")
    d.b(x - 7, g - 9, z - 4, x - 7, g - 1, z + 5, "arenaria_s")                 # la parete ovest del pozzo scala
    d.b(x - 6, g - 9, z - 4, x - 6, g - 9, z + 4, "arenaria_s")                 # il fondo della rampa
    d.p(x - 6, g - 8, z + 4, "arenaria_s")                                      # il pianerottolo
    d.b(x - 6, g - 8, z + 5, x - 6, g, z + 5, "arenaria_s")                     # chiusura a sud
    # --- la cripta 9 x 9: guscio, scavo, porta dalla rampa
    d.b(x - 5, g - PROFONDITA, z - 5, x + 5, g - 1, z + 5, "arenaria_s")
    d.b(x - 4, g - ALTO_CRIPTA, z - 4, x + 4, g - 1, z + 4, "aria")
    d.b(x - 4, g - 9, z - 4, x + 4, g - 9, z + 4, "arenaria_s")                 # il pavimento
    d.b(x - 5, g - 7, z + 4, x - 5, g - 6, z + 4, "aria")                       # la porta, alta due
    d.p(x - 4, g - 8, z + 4, "scala_arenaria:west")
    # il foro del pozzo nel soffitto della cripta (che e' il pavimento della sala)
    d.b(x - 1, g, z - 1, x + 1, g, z + 1, "aria")
    # la trappola: TNT 3 x 3 a g - 10, il blocco tagliato e la piastra a pressione al centro
    d.b(x - 1, g - 10, z - 1, x + 1, g - 10, z + 1, "tnt")
    d.p(x, g - 9, z, "arenaria_t")
    d.p(x, g - 8, z, "piastra")
    # il sarcofago a nord, intarsiato d'oro, con il teschio
    d.b(x - 1, g - 8, z - 3, x + 1, g - 7, z - 2, "arenaria_s")
    d.b(x - 1, g - 6, z - 3, x + 1, g - 6, z - 3, "arenaria_c")
    d.p(x, g - 7, z - 3, "blocco_oro")
    d.p(x, g - 5, z - 3, "teschio")
    # i quattro forzieri del Faraone sui lati, cataste d'oro e vasi
    d.forziere(x + 4, g - 8, z, "piramide", "west")
    d.forziere(x - 4, g - 8, z - 1, "piramide", "east")
    d.forziere(x, g - 8, z + 4, "piramide", "north")
    d.forziere(x, g - 8, z - 4, "piramide", "south")
    for (px, pz) in ((4, 1), (4, -1), (3, 4), (1, 4), (-1, 4)):
        d.p(x + px, g - 8, z + pz, "blocco_oro")
    d.p(x + 4, g - 7, z + 1, "blocco_oro")
    for (px, pz) in ((-4, -4), (4, -4), (4, 4)):
        d.p(x + px, g - 8, z + pz, "vaso_antico")
        d.p(x + px, g - 7, z + pz, "lanterna_anima")
    # --- i guardiani: due scheletri e due zombi secchi nella sala
    d.creature.append(_combattente(x - 3, g + 1, z - 3, "scheletro", s.seme + 1))
    d.creature.append(_combattente(x + 3, g + 1, z + 3, "scheletro", s.seme + 2))
    d.creature.append(_combattente(x - 5, g + 1, z + 4, "husk", s.seme + 3))
    d.creature.append(_combattente(x + 5, g + 1, z - 3, "husk", s.seme + 4))
    return d
