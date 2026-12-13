"""La fucina del fabbro del concept, come l'ha rifatta Alessio in gioco il 2026-11-29 (docs/concept/fucina).

E' un disegno a mano di 12 x 12, non si stira: una tettoia di pietra e legno con il tetto d'ardesia a L (due falde
che si incrociano), un camino di mattoni rossi lungo il muro di destra con il cappello di botole e il fuoco da campo,
la forgia (altoforno, forno, vasca, mola, incudine, banco) sotto la tettoia, una legnaia di staccionate e barili a
sinistra e un cortile di terra battuta e ghiaia. Si posa dove sta il lotto: la facciata (il lato v = 0) guarda la
strada (`ed.porta`) e dove il lotto e' piu' piccolo di 12 resta la fucina parametrica di prima.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la porta a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (il suolo battuto sta a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LATO = 12

_BLOCCHI = (
    ('gravel', {}), ('coarse_dirt', {}), ('dirt', {}), ('fence', {'material': 'spruce', 'east': 'true', 'north':
    'false', 'south': 'true', 'west': 'false'}), ('fence', {'material': 'spruce', 'east': 'true', 'north': 'false',
    'south': 'false', 'west': 'true'}), ('fence', {'material': 'spruce', 'east': 'false', 'north': 'false', 'south':
    'false', 'west': 'true'}), ('stone_bricks', {'variant': 'cracked'}), ('stone_bricks', {'variant': 'normal'}),
    ('fence', {'material': 'spruce', 'east': 'false', 'north': 'true', 'south': 'true', 'west': 'false'}), ('log',
    {'material': 'oak', 'axis': 'x', 'stripped': 'false'}), ('grindstone', {'face': 'floor', 'facing': 'west'}),
    ('cauldron', {'level': '3', 'cauldron_liquid': 'water'}), ('anvil', {'damage': 'normal', 'facing': 'south'}),
    ('stairs', {'material': 'stone_brick', 'facing': 'north', 'half': 'bottom', 'shape': 'straight'}), ('campfire',
    {'facing': 'east', 'lit': 'true', 'signal_fire': 'false'}), ('stairs', {'material': 'stone_brick', 'facing':
    'south', 'half': 'bottom', 'shape': 'straight'}), ('barrel', {'facing': 'east', 'open': 'false'}), ('barrel',
    {'facing': 'up', 'open': 'false'}), ('chest', {'material': 'wood', 'facing': 'west', 'connection': 'right'}),
    ('stairs', {'material': 'spruce', 'facing': 'west', 'half': 'top', 'shape': 'straight'}), ('slab', {'material':
    'spruce', 'type': 'top'}), ('stairs', {'material': 'spruce', 'facing': 'east', 'half': 'top', 'shape':
    'straight'}), ('crafting_table', {}), ('chest', {'material': 'wood', 'facing': 'west', 'connection': 'left'}),
    ('log', {'material': 'spruce', 'axis': 'y', 'stripped': 'false'}), ('stairs', {'material': 'brick', 'facing':
    'north', 'half': 'top', 'shape': 'straight'}), ('slab', {'material': 'brick', 'type': 'top'}), ('stairs',
    {'material': 'brick', 'facing': 'south', 'half': 'top', 'shape': 'straight'}), ('blast_furnace', {'facing':
    'west', 'lit': 'false'}), ('fence', {'material': 'spruce', 'east': 'true', 'north': 'true', 'south': 'true',
    'west': 'false'}), ('barrel', {'facing': 'north', 'open': 'false'}), ('flower_pot', {'plant': 'dandelion', 'update':
    'false'}), ('furnace', {'facing': 'west', 'lit': 'false'}), ('fence', {'material': 'spruce', 'east': 'true',
    'north': 'true', 'south': 'false', 'west': 'true'}), ('stairs', {'material': 'stone_brick', 'facing': 'east',
    'half': 'bottom', 'shape': 'outer_right'}), ('stairs', {'material': 'stone_brick', 'facing': 'east', 'half':
    'bottom', 'shape': 'straight'}), ('brick_block', {}), ('stairs', {'material': 'stone_brick', 'facing': 'east',
    'half': 'bottom', 'shape': 'outer_left'}), ('slab', {'material': 'spruce', 'type': 'bottom'}), ('lantern',
    {'material': 'iron', 'hanging': 'true'}), ('chain', {'material': 'iron', 'axis': 'y'}), ('log', {'material':
    'spruce', 'axis': 'z', 'stripped': 'false'}), ('log', {'material': 'spruce', 'axis': 'x', 'stripped': 'false'}),
    ('stairs', {'material': 'deepslate_brick', 'facing': 'east', 'half': 'bottom', 'shape': 'straight'}), ('stairs',
    {'material': 'deepslate_brick', 'facing': 'west', 'half': 'top', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'east', 'half': 'top', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'west', 'half': 'bottom', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'north', 'half': 'top', 'shape': 'outer_right'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'south', 'half': 'bottom', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'south', 'half': 'bottom', 'shape': 'inner_left'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'north', 'half': 'top', 'shape': 'inner_right'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'north', 'half': 'top', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'west', 'half': 'top', 'shape': 'outer_right'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'south', 'half': 'top', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'east', 'half': 'top', 'shape': 'inner_right'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'north', 'half': 'bottom', 'shape': 'straight'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'north', 'half': 'bottom', 'shape': 'outer_left'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'east', 'half': 'bottom', 'shape': 'inner_right'}), ('stairs', {'material':
    'deepslate_brick', 'facing': 'west', 'half': 'bottom', 'shape': 'outer_right'}), ('trapdoor', {'material':
    'spruce', 'facing': 'north', 'half': 'bottom', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'material':
    'spruce', 'facing': 'west', 'half': 'bottom', 'open': 'true', 'powered': 'false'}), ('campfire', {'facing':
    'south', 'lit': 'true', 'signal_fire': 'false'}), ('trapdoor', {'material': 'spruce', 'facing': 'east', 'half':
    'bottom', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'material': 'spruce', 'facing': 'south', 'half':
    'bottom', 'open': 'true', 'powered': 'false'}),
)

_RUN = (
    (5, 8, 0, -1, 0), (2, 4, 1, -1, 1), (5, 6, 1, -1, 0), (7, 10, 1, -1, 1), (1, 4, 2, -1, 1), (5, 6, 2, -1, 0), (7,
    10, 2, -1, 1), (1, 4, 3, -1, 1), (5, 6, 3, -1, 0), (7, 10, 3, -1, 1), (1, 4, 4, -1, 1), (5, 7, 4, -1, 0), (8,
    10, 4, -1, 1), (1, 5, 5, -1, 1), (6, 7, 5, -1, 0), (8, 10, 5, -1, 1), (1, 6, 6, -1, 2), (7, 7, 6, -1, 0), (8,
    10, 6, -1, 2), (1, 10, 7, -1, 2), (1, 8, 8, -1, 1), (9, 10, 8, -1, 2), (1, 1, 9, -1, 1), (2, 2, 9, -1, 2), (3,
    8, 9, -1, 1), (9, 10, 9, -1, 2), (1, 10, 10, -1, 2), (1, 1, 1, 0, 3), (2, 2, 1, 0, 4), (3, 3, 1, 0, 5), (7, 7,
    1, 0, 6), (8, 9, 1, 0, 7), (10, 10, 1, 0, 6), (1, 1, 2, 0, 8), (9, 9, 2, 0, 9), (10, 10, 2, 0, 7), (1, 1, 3, 0,
    8), (2, 2, 3, 0, 10), (8, 8, 3, 0, 11), (9, 9, 3, 0, 9), (10, 10, 3, 0, 7), (1, 1, 4, 0, 8), (8, 9, 4, 0, 6),
    (10, 10, 4, 0, 7), (1, 1, 5, 0, 8), (5, 5, 5, 0, 12), (8, 8, 5, 0, 13), (9, 9, 5, 0, 14), (10, 10, 5, 0, 7), (1,
    1, 6, 0, 8), (8, 8, 6, 0, 15), (9, 9, 6, 0, 14), (10, 10, 6, 0, 7), (1, 1, 7, 0, 6), (2, 2, 7, 0, 16), (8, 9, 7,
    0, 6), (10, 10, 7, 0, 7), (1, 1, 8, 0, 7), (2, 2, 8, 0, 17), (9, 9, 8, 0, 18), (10, 10, 8, 0, 7), (1, 1, 9, 0,
    7), (2, 2, 9, 0, 17), (3, 3, 9, 0, 19), (4, 5, 9, 0, 20), (6, 6, 9, 0, 21), (7, 7, 9, 0, 22), (9, 9, 9, 0, 23),
    (10, 10, 9, 0, 7), (1, 6, 10, 0, 7), (7, 7, 10, 0, 6), (8, 9, 10, 0, 7), (10, 10, 10, 0, 6), (7, 7, 1, 1, 24),
    (10, 10, 1, 1, 24), (10, 10, 2, 1, 7), (9, 9, 3, 1, 9), (10, 10, 3, 1, 6), (9, 9, 4, 1, 25), (10, 10, 4, 1, 6),
    (9, 9, 5, 1, 26), (10, 10, 5, 1, 7), (9, 9, 6, 1, 26), (10, 10, 6, 1, 6), (1, 1, 7, 1, 24), (9, 9, 7, 1, 27),
    (10, 10, 7, 1, 7), (1, 1, 8, 1, 8), (9, 9, 8, 1, 28), (10, 10, 8, 1, 6), (1, 1, 9, 1, 29), (2, 2, 9, 1, 30), (6,
    6, 9, 1, 31), (9, 9, 9, 1, 32), (10, 10, 9, 1, 7), (1, 1, 10, 1, 24), (2, 2, 10, 1, 33), (3, 6, 10, 1, 4), (7,
    7, 10, 1, 24), (8, 8, 10, 1, 4), (9, 9, 10, 1, 33), (10, 10, 10, 1, 24), (7, 7, 1, 2, 24), (10, 10, 1, 2, 24),
    (10, 10, 2, 2, 7), (10, 10, 3, 2, 7), (8, 8, 4, 2, 34), (9, 9, 4, 2, 15), (10, 10, 4, 2, 7), (8, 8, 5, 2, 35),
    (9, 9, 5, 2, 36), (10, 10, 5, 2, 6), (8, 8, 6, 2, 35), (9, 9, 6, 2, 36), (10, 10, 6, 2, 7), (1, 1, 7, 2, 24),
    (8, 8, 7, 2, 37), (9, 9, 7, 2, 13), (10, 10, 7, 2, 7), (9, 9, 8, 2, 38), (10, 10, 8, 2, 6), (9, 9, 9, 2, 38),
    (10, 10, 9, 2, 7), (1, 1, 10, 2, 24), (7, 7, 10, 2, 24), (10, 10, 10, 2, 24), (6, 6, 1, 3, 39), (7, 7, 1, 3,
    24), (10, 10, 1, 3, 24), (10, 10, 2, 3, 6), (10, 10, 3, 3, 6), (10, 10, 4, 3, 7), (9, 9, 5, 3, 36), (10, 10, 5,
    3, 7), (1, 1, 6, 3, 39), (9, 9, 6, 3, 36), (10, 10, 6, 3, 7), (1, 1, 7, 3, 24), (7, 7, 7, 3, 39), (10, 10, 7, 3,
    6), (10, 10, 8, 3, 7), (10, 10, 9, 3, 7), (1, 1, 10, 3, 24), (7, 7, 10, 3, 24), (10, 10, 10, 3, 24), (6, 6, 1,
    4, 40), (7, 7, 1, 4, 24), (10, 10, 1, 4, 24), (10, 10, 2, 4, 7), (10, 10, 3, 4, 7), (10, 10, 4, 4, 7), (9, 9, 5,
    4, 36), (10, 10, 5, 4, 7), (1, 1, 6, 4, 40), (9, 9, 6, 4, 36), (10, 10, 6, 4, 7), (1, 1, 7, 4, 24), (7, 7, 7, 4,
    40), (10, 10, 7, 4, 7), (10, 10, 8, 4, 7), (10, 10, 9, 4, 6), (1, 1, 10, 4, 24), (7, 7, 10, 4, 24), (10, 10, 10,
    4, 24), (7, 7, 0, 5, 41), (10, 10, 0, 5, 41), (6, 9, 1, 5, 42), (10, 10, 1, 5, 24), (11, 11, 1, 5, 42), (7, 7,
    2, 5, 41), (10, 10, 2, 5, 41), (7, 7, 3, 5, 41), (10, 10, 3, 5, 41), (7, 7, 4, 5, 41), (10, 10, 4, 5, 41), (7,
    7, 5, 5, 41), (9, 9, 5, 5, 36), (10, 10, 5, 5, 41), (1, 1, 6, 5, 41), (7, 7, 6, 5, 41), (9, 9, 6, 5, 36), (10,
    10, 6, 5, 41), (0, 6, 7, 5, 42), (7, 7, 7, 5, 41), (8, 9, 7, 5, 42), (10, 10, 7, 5, 41), (1, 1, 8, 5, 41), (7,
    7, 8, 5, 41), (10, 10, 8, 5, 41), (1, 1, 9, 5, 41), (7, 7, 9, 5, 41), (10, 10, 9, 5, 41), (0, 6, 10, 5, 42), (7,
    7, 10, 5, 41), (8, 9, 10, 5, 42), (10, 10, 10, 5, 41), (11, 11, 10, 5, 42), (1, 1, 11, 5, 41), (7, 7, 11, 5,
    41), (10, 10, 11, 5, 41), (6, 6, 0, 6, 43), (7, 7, 0, 6, 44), (10, 10, 0, 6, 45), (11, 11, 0, 6, 46), (6, 6, 1,
    6, 43), (7, 7, 1, 6, 44), (10, 10, 1, 6, 45), (11, 11, 1, 6, 46), (6, 6, 2, 6, 43), (7, 7, 2, 6, 44), (10, 10,
    2, 6, 45), (11, 11, 2, 6, 46), (6, 6, 3, 6, 43), (7, 7, 3, 6, 44), (10, 10, 3, 6, 45), (11, 11, 3, 6, 46), (6,
    6, 4, 6, 43), (7, 7, 4, 6, 44), (10, 10, 4, 6, 45), (11, 11, 4, 6, 46), (6, 6, 5, 6, 43), (7, 7, 5, 6, 44), (9,
    9, 5, 6, 36), (10, 10, 5, 6, 47), (11, 11, 5, 6, 46), (0, 5, 6, 6, 48), (6, 6, 6, 6, 49), (7, 7, 6, 6, 44), (9,
    9, 6, 6, 36), (10, 10, 6, 6, 50), (11, 11, 6, 6, 46), (0, 6, 7, 6, 51), (7, 7, 7, 6, 52), (10, 10, 7, 6, 45),
    (11, 11, 7, 6, 46), (10, 10, 8, 6, 45), (11, 11, 8, 6, 46), (10, 10, 9, 6, 45), (11, 11, 9, 6, 46), (0, 9, 10,
    6, 53), (10, 10, 10, 6, 54), (11, 11, 10, 6, 46), (0, 10, 11, 6, 55), (11, 11, 11, 6, 56), (7, 7, 0, 7, 43), (8,
    8, 0, 7, 44), (9, 9, 0, 7, 45), (10, 10, 0, 7, 46), (7, 7, 1, 7, 43), (8, 8, 1, 7, 44), (9, 9, 1, 7, 45), (10,
    10, 1, 7, 46), (7, 7, 2, 7, 43), (8, 8, 2, 7, 44), (9, 9, 2, 7, 45), (10, 10, 2, 7, 46), (7, 7, 3, 7, 43), (8,
    8, 3, 7, 44), (9, 9, 3, 7, 45), (10, 10, 3, 7, 46), (7, 7, 4, 7, 43), (8, 8, 4, 7, 44), (9, 9, 4, 7, 45), (10,
    10, 4, 7, 46), (7, 7, 5, 7, 43), (8, 8, 5, 7, 44), (9, 9, 5, 7, 36), (10, 10, 5, 7, 46), (7, 7, 6, 7, 43), (8,
    8, 6, 7, 44), (9, 9, 6, 7, 36), (10, 10, 6, 7, 46), (0, 6, 7, 7, 48), (7, 7, 7, 7, 57), (8, 8, 7, 7, 44), (9, 9,
    7, 7, 45), (10, 10, 7, 7, 46), (0, 7, 8, 7, 51), (8, 8, 8, 7, 52), (9, 9, 8, 7, 45), (10, 10, 8, 7, 46), (0, 7,
    9, 7, 53), (8, 8, 9, 7, 54), (9, 9, 9, 7, 45), (10, 10, 9, 7, 46), (0, 9, 10, 7, 55), (10, 10, 10, 7, 58), (8,
    8, 0, 8, 43), (9, 9, 0, 8, 46), (8, 8, 1, 8, 43), (9, 9, 1, 8, 46), (8, 8, 2, 8, 43), (9, 9, 2, 8, 46), (8, 8,
    3, 8, 43), (9, 9, 3, 8, 46), (8, 8, 4, 8, 43), (9, 9, 4, 8, 46), (8, 8, 5, 8, 43), (9, 9, 5, 8, 36), (8, 8, 6,
    8, 43), (9, 9, 6, 8, 36), (8, 8, 7, 8, 43), (9, 9, 7, 8, 46), (0, 7, 8, 8, 48), (8, 8, 8, 8, 57), (9, 9, 8, 8,
    46), (0, 8, 9, 8, 55), (9, 9, 9, 8, 56), (9, 9, 5, 9, 36), (9, 9, 6, 9, 36), (9, 9, 4, 10, 59), (8, 8, 5, 10,
    60), (9, 9, 5, 10, 61), (10, 10, 5, 10, 62), (8, 8, 6, 10, 60), (9, 9, 6, 10, 14), (10, 10, 6, 10, 62), (9, 9,
    7, 10, 63),
)


def posa_fucina(posa, tav, ed) -> bool:
    """Posa la fucina nel lotto di `ed`; falso se il lotto e' piu' piccolo di 12 (resta la fucina parametrica)."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    lungo = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    fondo = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    if lungo < LATO or fondo < LATO:
        return False
    quarti = {NORD: 0, EST: 1, SUD: 2, OVEST: 3}[ed.porta]
    u0 = (lungo - LATO) // 2

    def mondo(u: int, v: int) -> tuple[int, int]:
        a = u0 + u
        if ed.porta == NORD:
            return x0 + a, z0 + v
        if ed.porta == EST:
            return x1 - v, z0 + a
        if ed.porta == SUD:
            return x1 - a, z1 - v
        return x0 + v, z1 - a

    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    # il suolo del cortile e' erba dove la terra battuta e la ghiaia non arrivano (sopra la fondazione del lotto)
    erba = tav.b("grass_block", snowy="false")
    for u in range(LATO):
        for v in range(LATO):
            gx, gz = mondo(u, v)
            posa(gx, ed.base - 1, gz, erba)
    for ua, ub, v, yy, k in _RUN:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    return True
