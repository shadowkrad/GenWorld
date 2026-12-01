"""La capanna del pescatore del concept, come l'ha rifatta Alessio in gioco il 2026-12-01 (docs/concept/pescatore).

E' una palafitta sul lago di 17 x 12, non si stira: un molo basso di lastre di abete che parte dalla riva, una
piattaforma alta con la capanna di assi d'abete e il tetto di scale di quercia scura, una scala che sale dal molo, una
rastrelliera di barili, un calderone e il banco del cartografo, e sotto tutto una foresta di pali di tronco che
scendono nel lago. Si posa dove sta il lotto: il lato v = 0 (la riva) guarda la terraferma (`ed.porta`) e dove il lotto
non e' una palafitta da 17 x 12 resta il capanno di prima.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la riva (`_RUN`: u0, u1, v, yy, tipo), in un
riferimento locale con la riva a NORD: u verso est lungo la riva, v verso il lago (v = 0 e' il bordo del lotto verso
terra) e yy rispetto a `ed.base` (la palafitta sta due blocchi sopra il pelo dell'acqua: il molo basso e' a yy = -1). I
pali (`_PALI`) non hanno quota fissa: partono dal fondale del lotto, qualunque profondita' abbia il lago."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 17, 12            # la riva e la profondita' verso il lago
_ULTIMO_PALO = -3                # i pali di tronco fissi cominciano a yy = -2 (un blocco sopra il pelo dell'acqua - 1)

_BLOCCHI = (
    ('log', {'axis': 'y', 'material': 'spruce', 'stripped': 'false'}), ('planks', {'material': 'spruce'}),
    ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}), ('slab',
    {'material': 'spruce', 'type': 'top'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true',
    'south': 'true', 'west': 'false'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce',
    'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'true', 'west': 'false'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    ('torch', {'facing': 'up'}), ('lantern', {'hanging': 'true', 'material': 'iron'}), ('fence', {'east': 'true',
    'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}), ('cauldron', {'cauldron_liquid':
    'water', 'level': '3'}), ('scaffolding', {'bottom': 'false', 'distance': '0', 'stability_checked': 'true'}),
    ('door', {'facing': 'east', 'half': 'lower', 'hinge': 'right', 'material': 'dark_oak', 'open': 'false',
    'powered': 'false'}), ('trapped_chest', {'connection': 'none', 'facing': 'west'}), ('stairs', {'facing': 'west',
    'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'top',
    'material': 'dark_oak', 'shape': 'straight'}), ('cartography_table', {}), ('barrel', {'facing': 'north', 'open':
    'false'}), ('barrel', {'facing': 'up', 'open': 'false'}), ('crafting_table', {}), ('chiseled_bookshelf',
    {'facing': 'south', 'slot_0_occupied': 'false', 'slot_1_occupied': 'false', 'slot_2_occupied': 'false',
    'slot_3_occupied': 'false', 'slot_4_occupied': 'false', 'slot_5_occupied': 'false'}), ('chest', {'connection':
    'none', 'facing': 'south', 'material': 'wood'}), ('chain', {'axis': 'y', 'material': 'iron'}), ('fence',
    {'east': 'false', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'false'}), ('door',
    {'facing': 'east', 'half': 'upper', 'hinge': 'right', 'material': 'dark_oak', 'open': 'false', 'powered':
    'false'}), ('torch', {'facing': 'west'}), ('lantern', {'hanging': 'false', 'material': 'iron'}), ('cobweb', {}),
    ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('log', {'axis':
    'x', 'material': 'spruce', 'stripped': 'false'}), ('log', {'axis': 'z', 'material': 'spruce', 'stripped':
    'false'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}),
    ('slab', {'material': 'dark_oak', 'type': 'top'}), ('slab', {'material': 'dark_oak', 'type': 'bottom'}),
)

_RUN = (
    (0, 0, 0, -2, 0), (1, 2, 0, -2, 1), (3, 3, 0, -2, 0), (6, 6, 2, -2, 0), (9, 9, 2, -2, 0), (12, 12, 2, -2, 0),
    (15, 15, 2, -2, 0), (0, 0, 5, -2, 0), (3, 3, 5, -2, 0), (6, 6, 5, -2, 0), (6, 6, 8, -2, 0), (9, 9, 8, -2, 0),
    (12, 12, 8, -2, 0), (15, 15, 8, -2, 0), (0, 0, 10, -2, 0), (3, 3, 10, -2, 0), (6, 6, 11, -2, 0), (9, 9, 11, -2,
    0), (12, 12, 11, -2, 0), (15, 15, 11, -2, 0), (0, 0, 0, -1, 0), (1, 2, 0, -1, 2), (3, 3, 0, -1, 0), (0, 3, 1,
    -1, 3), (0, 3, 2, -1, 3), (6, 6, 2, -1, 0), (9, 9, 2, -1, 0), (12, 12, 2, -1, 0), (15, 15, 2, -1, 0), (0, 3, 3,
    -1, 3), (0, 3, 4, -1, 3), (0, 0, 5, -1, 0), (1, 2, 5, -1, 3), (3, 3, 5, -1, 0), (6, 6, 5, -1, 0), (0, 3, 6, -1,
    3), (0, 3, 7, -1, 3), (0, 3, 8, -1, 3), (6, 6, 8, -1, 0), (9, 9, 8, -1, 0), (12, 12, 8, -1, 0), (15, 15, 8, -1,
    0), (0, 3, 9, -1, 3), (0, 0, 10, -1, 0), (1, 2, 10, -1, 3), (3, 3, 10, -1, 0), (6, 6, 11, -1, 0), (9, 9, 11, -1,
    0), (12, 12, 11, -1, 0), (15, 15, 11, -1, 0), (0, 0, 0, 0, 0), (3, 3, 0, 0, 0), (0, 0, 1, 0, 4), (3, 3, 1, 0,
    4), (0, 0, 2, 0, 4), (3, 3, 2, 0, 4), (6, 6, 2, 0, 0), (9, 9, 2, 0, 0), (15, 15, 2, 0, 0), (0, 0, 3, 0, 4), (3,
    3, 3, 0, 4), (0, 0, 4, 0, 4), (3, 3, 4, 0, 4), (0, 0, 5, 0, 0), (3, 3, 5, 0, 0), (6, 6, 5, 0, 0), (0, 0, 6, 0,
    4), (4, 4, 6, 0, 5), (5, 5, 6, 0, 6), (0, 0, 7, 0, 4), (4, 4, 7, 0, 5), (5, 5, 7, 0, 6), (0, 0, 8, 0, 4), (3, 3,
    8, 0, 7), (6, 6, 8, 0, 0), (9, 9, 8, 0, 0), (12, 12, 8, 0, 0), (15, 15, 8, 0, 0), (0, 0, 9, 0, 4), (3, 3, 9, 0,
    4), (0, 0, 10, 0, 0), (3, 3, 10, 0, 0), (6, 6, 11, 0, 0), (9, 9, 11, 0, 0), (12, 12, 11, 0, 0), (15, 15, 11, 0,
    0), (0, 0, 0, 1, 8), (6, 6, 2, 1, 0), (7, 8, 2, 1, 3), (9, 9, 2, 1, 0), (10, 11, 2, 1, 3), (12, 12, 2, 1, 0),
    (13, 14, 2, 1, 3), (15, 15, 2, 1, 0), (6, 15, 3, 1, 3), (6, 15, 4, 1, 3), (0, 0, 5, 1, 9), (6, 6, 5, 1, 0), (7,
    15, 5, 1, 3), (5, 5, 6, 1, 5), (6, 6, 6, 1, 6), (7, 15, 6, 1, 3), (5, 5, 7, 1, 5), (6, 6, 7, 1, 6), (7, 15, 7,
    1, 3), (6, 6, 8, 1, 0), (7, 8, 8, 1, 3), (9, 9, 8, 1, 0), (10, 11, 8, 1, 3), (12, 12, 8, 1, 0), (13, 14, 8, 1,
    3), (15, 15, 8, 1, 0), (6, 15, 9, 1, 3), (6, 15, 10, 1, 3), (6, 6, 11, 1, 0), (7, 8, 11, 1, 3), (9, 9, 11, 1,
    0), (10, 11, 11, 1, 3), (12, 12, 11, 1, 0), (13, 14, 11, 1, 3), (15, 15, 11, 1, 0), (0, 0, 0, 2, 8), (0, 0, 1,
    2, 10), (6, 6, 2, 2, 0), (7, 8, 2, 2, 11), (9, 9, 2, 2, 0), (10, 14, 2, 2, 1), (15, 15, 2, 2, 0), (6, 6, 3, 2,
    4), (8, 8, 3, 2, 12), (9, 9, 3, 2, 1), (10, 10, 3, 2, 13), (14, 14, 3, 2, 13), (15, 15, 3, 2, 1), (6, 6, 4, 2,
    4), (9, 9, 4, 2, 1), (15, 15, 4, 2, 1), (6, 6, 5, 2, 0), (9, 9, 5, 2, 14), (15, 15, 5, 2, 1), (9, 9, 6, 2, 1),
    (14, 14, 6, 2, 15), (15, 15, 6, 2, 1), (9, 9, 7, 2, 1), (10, 10, 7, 2, 16), (11, 11, 7, 2, 17), (13, 13, 7, 2,
    18), (14, 14, 7, 2, 19), (15, 15, 7, 2, 1), (6, 6, 8, 2, 0), (9, 9, 8, 2, 0), (10, 14, 8, 2, 1), (15, 15, 8, 2,
    0), (6, 6, 9, 2, 4), (10, 10, 9, 2, 20), (11, 11, 9, 2, 21), (12, 12, 9, 2, 22), (13, 13, 9, 2, 23), (15, 15, 9,
    2, 24), (6, 6, 10, 2, 4), (15, 15, 10, 2, 24), (6, 6, 11, 2, 0), (7, 8, 11, 2, 11), (9, 9, 11, 2, 0), (10, 11,
    11, 2, 11), (12, 12, 11, 2, 0), (13, 14, 11, 2, 11), (15, 15, 11, 2, 0), (0, 0, 0, 3, 7), (0, 0, 1, 3, 25), (9,
    9, 2, 3, 0), (10, 10, 2, 3, 1), (12, 12, 2, 3, 1), (14, 14, 2, 3, 1), (15, 15, 2, 3, 0), (9, 9, 3, 3, 1), (14,
    14, 3, 3, 13), (15, 15, 3, 3, 1), (9, 9, 4, 3, 1), (15, 15, 4, 3, 1), (9, 9, 5, 3, 26), (8, 8, 6, 3, 27), (9, 9,
    6, 3, 1), (15, 15, 6, 3, 1), (9, 9, 7, 3, 1), (10, 10, 7, 3, 28), (14, 14, 7, 3, 19), (15, 15, 7, 3, 1), (9, 9,
    8, 3, 0), (10, 11, 8, 3, 1), (13, 14, 8, 3, 1), (15, 15, 8, 3, 0), (11, 11, 9, 3, 20), (15, 15, 9, 3, 24), (15,
    15, 10, 3, 24), (15, 15, 11, 3, 8), (9, 9, 2, 4, 0), (10, 10, 2, 4, 1), (12, 12, 2, 4, 1), (14, 14, 2, 4, 1),
    (15, 15, 2, 4, 0), (9, 9, 3, 4, 1), (11, 11, 3, 4, 24), (14, 14, 3, 4, 13), (15, 15, 3, 4, 1), (9, 9, 4, 4, 1),
    (11, 11, 4, 4, 24), (15, 15, 4, 4, 1), (9, 9, 5, 4, 1), (9, 9, 6, 4, 1), (15, 15, 6, 4, 1), (9, 9, 7, 4, 1),
    (14, 14, 7, 4, 29), (15, 15, 7, 4, 1), (9, 9, 8, 4, 0), (10, 11, 8, 4, 1), (13, 14, 8, 4, 1), (15, 15, 8, 4, 0),
    (15, 15, 9, 4, 4), (15, 15, 10, 4, 4), (15, 15, 11, 4, 25), (8, 16, 1, 5, 30), (9, 9, 2, 5, 0), (10, 14, 2, 5,
    31), (15, 15, 2, 5, 0), (9, 9, 3, 5, 32), (11, 11, 3, 5, 24), (12, 12, 3, 5, 32), (14, 14, 3, 5, 13), (15, 15,
    3, 5, 32), (9, 9, 4, 5, 32), (11, 11, 4, 5, 24), (12, 12, 4, 5, 32), (15, 15, 4, 5, 32), (9, 9, 5, 5, 32), (12,
    12, 5, 5, 32), (15, 15, 5, 5, 32), (9, 9, 6, 5, 32), (12, 12, 6, 5, 32), (15, 15, 6, 5, 32), (9, 9, 7, 5, 32),
    (12, 12, 7, 5, 32), (15, 15, 7, 5, 32), (9, 9, 8, 5, 0), (10, 15, 8, 5, 31), (8, 16, 9, 5, 33), (8, 16, 2, 6,
    30), (8, 8, 3, 6, 29), (9, 9, 3, 6, 1), (11, 11, 3, 6, 24), (14, 14, 3, 6, 13), (15, 15, 3, 6, 1), (9, 9, 4, 6,
    1), (11, 11, 4, 6, 24), (15, 15, 4, 6, 1), (9, 9, 5, 6, 1), (15, 15, 5, 6, 1), (9, 9, 6, 6, 1), (15, 15, 6, 6,
    1), (9, 9, 7, 6, 1), (15, 15, 7, 6, 1), (8, 16, 8, 6, 33), (8, 16, 3, 7, 30), (9, 9, 4, 7, 1), (11, 11, 4, 7,
    24), (15, 15, 4, 7, 1), (9, 9, 5, 7, 1), (15, 15, 5, 7, 1), (9, 9, 6, 7, 1), (15, 15, 6, 7, 1), (8, 16, 7, 7,
    33), (8, 16, 4, 8, 30), (8, 8, 5, 8, 34), (9, 9, 5, 8, 1), (15, 15, 5, 8, 1), (16, 16, 5, 8, 34), (8, 16, 6, 8,
    33), (8, 16, 5, 9, 35),
)

# i pali di tronco che scendono nel lago (u, v): si allungano fino al fondale
_PALI = (
    (0, 0), (0, 5), (0, 10), (3, 0), (3, 5), (3, 10), (6, 2), (6, 5), (6, 8), (6, 11), (9, 2), (9, 8), (9, 11), (12,
    2), (12, 8), (12, 11), (15, 2), (15, 8), (15, 11),
)


def _mondo(ed):
    """(quarti, funzione (u, v) -> (x, z)) per il lotto di `ed`; None se non e' una palafitta da 17 x 12."""
    if not getattr(ed, "palafitta", False):
        return None
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    lungo = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    fondo = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    if lungo < LUNGO or fondo < FONDO:
        return None
    u0 = (lungo - LUNGO) // 2

    def mondo(u: int, v: int) -> tuple[int, int]:
        a = u0 + u
        if ed.porta == NORD:
            return x0 + a, z0 + v
        if ed.porta == EST:
            return x1 - v, z0 + a
        if ed.porta == SUD:
            return x1 - a, z1 - v
        return x0 + v, z1 - a

    return {NORD: 0, EST: 1, SUD: 2, OVEST: 3}[ed.porta], mondo


def disegno_pescatore(ed) -> bool:
    """Vero se `ed` e' una palafitta abbastanza grande per il disegno di Alessio (17 x 12)."""
    return _mondo(ed) is not None


def posa_pescatore(posa, tav, ed) -> bool:
    """Posa la capanna nel lotto di `ed`; falso se non e' una palafitta da 17 x 12 (resta il capanno di prima)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    for ua, ub, v, yy, k in _RUN:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    # i pali di tronco scendono dal tavolato fino al fondale, qualunque sia la profondita' del lago
    palo = tav.b("log", axis="y", material="spruce", stripped="false")
    fondale = ed.fondale if 0 < ed.fondale < ed.base + _ULTIMO_PALO else ed.base - 5     # l'ultimo blocco pieno
    for u, v in _PALI:
        gx, gz = mondo(u, v)
        for gy in range(fondale + 1, ed.base + _ULTIMO_PALO + 1):
            posa(gx, gy, gz, palo)
    return True
