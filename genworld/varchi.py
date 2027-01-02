"""Il Varco: il passaggio dal Sottosopra alla Dimensione X (concept approvato da Alessio il 2026-12-31).

Dalle immagini in `docs/concept/varco/`: una piazza lastricata di 21 x 21 con quattro artigli che si piegano verso il
centro, un muretto spezzato, tre fenditure con l'acqua e l'ametista, due bracieri. L'ingresso guarda sempre a sud.

La struttura si disegna una volta sola, per il mondo di sopra, dove il centro e' murato d'ossidiana. Nel Sottosopra la
traduce `sottosopra.traduci`; `apri` ci mette cio' che la traduzione non puo' sapere: la cornice del portale dell'End
con undici occhi su dodici, a filo del lastricato, e la lava."""

from __future__ import annotations

import numpy as np

MEZZO = 10
# le dodici celle della cornice (dx, dz) e da che parte guardano: verso il centro
CORNICE = tuple((dx, dz, verso) for t in (-1, 0, 1)
                for dx, dz, verso in ((t, -2, "south"), (t, 2, "north"), (-2, t, "east"), (2, t, "west")))
SENZA_OCCHIO = (1, 2)               # sul lato dell'ingresso, come nell'immagine
PIANGE = ((1, -1), (-1, 0))         # l'ossidiana che piange, nel centro murato

# un quarto del muretto (|dx|, |dz|): gli altri tre sono speculari
MURETTO = ((2, 7), (3, 7), (3, 6), (4, 6), (5, 6), (5, 5), (6, 5), (6, 4), (6, 3), (7, 3), (7, 2))
CROLLATI = ((7, -2), (2, 7), (-7, 2))                   # le punte piu' basse, dove il muro finisce in un gradino
FENDITURE = ((0, -1), (1, 0), (-1, 0))                  # nord, est, ovest
GEMME = ((0, -8), (8, 0), (-7, 0), (-5, 0))             # ametista che cresce in fondo alle fenditure
VENE = ((1, -7), (1, -5), (8, -1), (6, -1), (6, 1), (-6, -1), (-9, -1), (-8, 1))     # ametista nelle loro pareti
BRACIERI = ((-4, -4), (4, 4))
PILASTRINI = ((-2, 10), (2, 10))
LEGGIO = (2, 4)                     # a destra di chi arriva, dalla parte della cornice vuota; il viale resta libero

# gli artigli: (segno x, segno z, altezza, catena). Ogni strato: (celle |dx|, |dz|), dal basso; salendo vanno al centro
ARTIGLI = ((1, -1, 10, True), (-1, -1, 9, True), (1, 1, 8, False), (-1, 1, 6, False))
_BASE = ((7, 7), (7, 8), (8, 7), (8, 8))
_SPALLA = ((6, 6), (6, 7), (7, 6), (7, 7))
_COLLO = ((6, 6), (6, 7), (7, 6))
_GOMITO = ((6, 6), (6, 5))
_PIEGA = ((5, 5), (6, 5))
_PUNTA = ((5, 5),)
PROFILI = {
    10: (_BASE,) * 4 + (_SPALLA, _COLLO, _COLLO, _GOMITO, _PIEGA, _PUNTA),
    9: (_BASE,) * 4 + (_SPALLA, _COLLO, _GOMITO, _PIEGA, _PUNTA),
    8: (_BASE,) * 3 + (_SPALLA, _COLLO, _GOMITO, _PIEGA, _PUNTA),
    6: (_BASE,) * 3 + (_SPALLA, _COLLO, ((6, 6),)),
}
RADICI = (((6, 8), "var:radice"), ((8, 6), "var:radice"), ((9, 7), "var:radice"), ((6, 7), "muschio"), ((7, 9), "muschio"))

_BLOCCHI = {
    "var:piange": ("crying_obsidian", {}),
    "var:pietrisco": ("cobbled_deepslate", {}),
    "var:gemma": ("amethyst_cluster", {"facing": "up"}),
    "var:radice": ("wood", {"axis": "y", "material": "dark_oak", "stripped": "false"}),
    "var:braciere": ("campfire", {"facing": "south", "lit": "true", "signal_fire": "false"}),
    "var:erba_alta": ("plant", {"plant_type": "grass"}),
    "var:leggio": ("lectern", {"facing": "south", "has_book": "true", "powered": "false"}),
}


def registra(blocchi: dict) -> None:
    """Gli alias del Varco nella tavola di `siti.py`. All'importazione: i processi che scrivono se la rifanno da zero."""
    for k, v in _BLOCCHI.items():
        blocchi.setdefault(k, v)


def _piazza() -> set:
    celle = {(dx, dz) for dx in range(-4, 5) for dz in range(-4, 5) if abs(dx) <= {3: 3, 4: 2}.get(abs(dz), 4)}
    return celle | {(dx, dz) for dx in (-1, 0, 1) for dz in range(5, MEZZO + 1)} | {(-4, 4), (4, -4)}


def disegna(d, s) -> None:
    """Posa in `d` il Varco murato. `s.y` e' la quota dei piedi: il lastricato sta a `s.y - 1`."""
    rng = np.random.default_rng(s.seme & 0x7FFFFFFF)
    prese: set = set()

    def p(dx, dy, dz, k):
        d.p(s.x + dx, s.y + dy, s.z + dz, k)
        prese.add((dx, dz))

    def pietra(*pesi):
        return ("mattoni", "mattoni_c", "mattoni_m", "ciottoli")[int(rng.choice(4, p=pesi))]

    piazza = _piazza()
    for dx, dz in sorted(piazza):
        orlo = any((dx + a, dz + b) not in piazza for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        p(dx, -1, dz, "mattoni_m" if (dx, dz) in ((-4, 4), (4, -4)) else
          pietra(*((0.45, 0.15, 0.15, 0.25) if orlo and dz >= 0 else (0.62, 0.18, 0.2, 0.0))))
    for dx in (-2, 2):
        p(dx, -1, 5, "ciottoli")

    # il centro: sedici pietre scolpite a filo e il vuoto murato
    for dx in range(-2, 3):
        for dz in range(-2, 3):
            centro = max(abs(dx), abs(dz)) <= 1
            p(dx, -2, dz, "ossidiana")
            p(dx, -1, dz, ("var:piange" if (dx, dz) in PIANGE else "ossidiana") if centro else "mattoni_s")

    # le tre fenditure: un solco con l'acqua un blocco sotto l'orlo, chiuso in cima perche' non scoli (di la' e' lava)
    for ux, uz in FENDITURE:
        def nel_solco(t, lato, ux=ux, uz=uz):
            return ux * t + abs(uz) * lato, uz * t + abs(ux) * lato
        for t in range(4, MEZZO + 2):
            for lato in (-1, 0, 1):
                dx, dz = nel_solco(t, lato)
                if t == 4:
                    p(dx, -2, dz, "mattoni")
                    continue
                d.b(s.x + dx, s.y - 6, s.z + dz, s.x + dx, s.y - 4, s.z + dz, "terra", True)
                p(dx, -3, dz, "ciottoli")
                if t > MEZZO:
                    p(dx, -2, dz, "ciottoli")
                elif lato:
                    p(dx, -2, dz, "ametista" if (dx, dz) in VENE else "terra")
                    p(dx, -1, dz, "tufo" if rng.random() < 0.18 else "ciottoli")
                else:
                    p(dx, -2, dz, "ametista" if (dx, dz) in GEMME else "acqua")
                    p(dx, -1, dz, "var:gemma" if (dx, dz) in GEMME else "aria")

    for sx in (-1, 1):
        for sz in (-1, 1):
            for ax, az in MURETTO:
                q = (sx * ax, sz * az)
                p(q[0], 0, q[1], "lastra_pietra" if q in CROLLATI else pietra(0.5, 0.22, 0.28, 0.0))
    for dx, dz in BRACIERI:
        p(dx, 0, dz, "mattoni")
        p(dx, 1, dz, "var:braciere")
    for dx, dz in PILASTRINI:
        p(dx, 0, dz, "muretto")
        p(dx, 1, dz, "muretto")
        p(dx, 2, dz, "lanterna")
    p(LEGGIO[0], 0, LEGGIO[1], "var:leggio")

    for sx, sz, alto, catena in ARTIGLI:
        for dy, strato in enumerate(PROFILI[alto]):
            for ax, az in strato:
                # le vene viola stanno sul lato che guarda il centro, mai in punta
                pesi = ((0.7, 0.3, 0, 0) if dy >= alto - 2 else (0.42, 0.22, 0.18, 0.18) if (ax, az) == min(strato)
                        else (0.62, 0.32, 0.03, 0.03))
                p(sx * ax, dy, sz * az, ("var:pietrisco", "tegole", "ossidiana", "var:piange")[int(rng.choice(4, p=pesi))])
        if catena:
            for dy, k in ((alto - 2, "catena"), (alto - 3, "catena"), (alto - 4, "lanterna_app")):
                p(sx * 5, dy, sz * 5, k)
        for (ax, az), k in RADICI:
            p(sx * ax, 0, sz * az, k)

    liberi = [(dx, dz) for dx in range(-MEZZO, MEZZO + 1) for dz in range(-MEZZO, MEZZO + 1) if (dx, dz) not in prese]
    for i in rng.permutation(len(liberi))[:len(liberi) // 6]:
        p(*(liberi[i][0], 0, liberi[i][1]), ("var:erba_alta", "felce", "tappeto_muschio")[int(rng.choice(3, p=(0.55, 0.3, 0.15)))])


def entita_leggio(varchi: list, libro, ox: int, oz: int, meta: int) -> list:
    """I `BlockEntity` dei leggii dei Varchi nel chunk, col libro che dice che cosa manca (`storie.apri_varco`).
    Vale per i due mondi: lo specchio lo copia com'e'."""
    if libro is None:
        return []
    from amulet.api.block_entity import BlockEntity
    from amulet_nbt import ByteTag, CompoundTag, IntTag, NamedTag

    from .bauli import _voce
    fuori = []
    for s in varchi:
        x, z = s.x + LEGGIO[0] - meta, s.z + LEGGIO[1] - meta
        if ox <= x < ox + 16 and oz <= z < oz + 16:
            pila = _voce((0, "written_book", 1, {"written_book_content": {
                "title": {"raw": libro.titolo}, "author": libro.autore, "pages": [{"raw": p} for p in libro.pagine]}}))
            del pila["Slot"]
            fuori.append(BlockEntity("universal_minecraft", "lectern", x, s.y, z, NamedTag(CompoundTag({
                "utags": CompoundTag({"isMovable": ByteTag(1), "Book": pila, "Page": IntTag(0)})}))))
    return fuori


def impronta(varchi: list, ox: int, oz: int, meta: int) -> np.ndarray | None:
    """Le colonne del chunk che stanno in un Varco, o None: nel Sottosopra non vanno in rovina (la rovina apriva buche
    nel lastricato fino alla lava)."""
    fuori = np.zeros((16, 16), bool)
    for s in varchi:
        x, z, r = s.x - meta - ox, s.z - meta - oz, MEZZO + 1
        fuori[max(0, x - r):max(0, x + r + 1), max(0, z - r):max(0, z + r + 1)] = True
    return fuori if fuori.any() else None


def apri(blocchi: np.ndarray, s, m, ox: int, oz: int, y0: int, meta: int) -> None:
    """Nel chunk del Sottosopra, dove di qua c'e' il muro, la cornice del portale con undici occhi su dodici e la lava.
    `m`: lo `ScrittoreMondo`."""
    def metti(dx, dy, dz, blocco):
        x, z = s.x + dx - meta - ox, s.z + dz - meta - oz
        if 0 <= x < 16 and 0 <= z < 16:
            blocchi[x, s.y + dy - y0, z] = blocco

    ossidiana, lava, piange = m.blocco("obsidian"), m.blocco("lava", level="0"), m.blocco("crying_obsidian")
    for dx in range(-2, 3):
        for dz in range(-2, 3):
            dentro = max(abs(dx), abs(dz)) <= 1
            metti(dx, -3, dz, ossidiana)
            metti(dx, -2, dz, lava if dentro else ossidiana)
            if dentro:
                metti(dx, -1, dz, lava)
            elif abs(dx) == abs(dz):
                metti(dx, -1, dz, m.blocco("chiseled_deepslate"))
            for dy in range(0, 5):
                metti(dx, dy, dz, m.id_aria)
    for dx, dz, verso in CORNICE:
        metti(dx, -1, dz, m.blocco("end_portal_frame", facing=verso,
                                   eye="false" if (dx, dz) == SENZA_OCCHIO else "true"))
    for dx, dz in VENE:                                 # di qua l'ametista e' sotto l'orlo, di la' affiora
        metti(dx, -1, dz, piange)
    ciottoli = m.blocco("cobbled_deepslate")
    for ux, uz in FENDITURE:                            # e la lava sale a filo dell'orlo, chiusa in fondo
        for t in range(5, MEZZO + 2):
            for dy in (-2, -1):
                metti(ux * t, dy, uz * t, lava if t <= MEZZO else ciottoli)
