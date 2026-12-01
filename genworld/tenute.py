"""La tenuta con ranch del concept, come l'ha rifatta Alessio in gioco il 2026-12-01 (docs/concept/ranch).

E' un disegno a mano di 17 x 17, non si stira: la casa di abete (12 x 7, tetto a ciottoli con il soppalco del fienile,
camino sul retro) con la porta sul fronte, il recinto dei cavalli (staccionate, una tettoia con fieno, abbeveratoio e
composter), una stalletta e il vialetto di ghiaia che arriva dalla strada. Si posa dove sta il lotto: la facciata (il
lato v = 0, quello del vialetto) guarda la strada (`ed.porta`) e dove il lotto e' piu' piccolo di 17 resta il ranch
parametrico di prima. Sulle scale della sala ci sono due cornici a terra con una campana e una spiga (`cornici`).

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la facciata a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (il suolo battuto e il basamento stanno a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LATO = 17

# il recinto dei cavalli nel riferimento locale: staccionata da u = 0 a 9, da v = 0 a 6 (l'interno e' 1..8 x 1..5)
RECINTO = (0, 9, 0, 6)

# le cornici a terra sulle scale della sala: (u, yy, v, oggetto); guardano in su
_CORNICI = ((9, 2, 14, "bell"), (10, 2, 14, "wheat"))

_BLOCCHI = (
    ('coarse_dirt', {}), ('gravel', {}), ('dirt', {}), ('cobblestone', {}), ('fence', {'east': 'true', 'material':
    'spruce', 'north': 'false', 'south': 'true', 'west': 'false'}), ('fence', {'east': 'true', 'material': 'spruce',
    'north': 'false', 'south': 'true', 'west': 'true'}), ('fence', {'east': 'true', 'material': 'spruce', 'north':
    'false', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false',
    'south': 'true', 'west': 'true'}), ('fence', {'east': 'true', 'material': 'spruce', 'north': 'true', 'south':
    'true', 'west': 'false'}), ('composter', {'level': '0'}), ('cauldron', {'cauldron_liquid': 'water', 'level':
    '3'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true', 'south': 'true', 'west': 'false'}),
    ('barrel', {'facing': 'east', 'open': 'false'}), ('fence_gate', {'facing': 'west', 'in_wall': 'false',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('hay_block', {'axis': 'y'}), ('fence', {'east':
    'true', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'false'}), ('fence', {'east': 'true',
    'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'false',
    'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'false',
    'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}), ('slab', {'material': 'spruce',
    'type': 'bottom'}), ('leaves', {'check_decay': 'false', 'distance': '7', 'material': 'jungle', 'persistent':
    'true'}), ('barrel', {'facing': 'north', 'open': 'false'}), ('stairs', {'facing': 'south', 'half': 'bottom',
    'material': 'spruce', 'shape': 'straight'}), ('barrel', {'facing': 'up', 'open': 'false'}), ('log', {'axis':
    'y', 'material': 'spruce', 'stripped': 'false'}), ('stone_bricks', {'variant': 'normal'}), ('hay_block',
    {'axis': 'z'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west':
    'true'}), ('planks', {'material': 'spruce'}), ('door', {'facing': 'south', 'half': 'lower', 'hinge': 'right',
    'material': 'oak', 'open': 'true', 'powered': 'false'}), ('stairs', {'facing': 'east', 'half': 'bottom',
    'material': 'spruce', 'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce',
    'shape': 'straight'}), ('trapped_chest', {'connection': 'right', 'facing': 'south'}), ('trapped_chest',
    {'connection': 'left', 'facing': 'south'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material':
    'cobblestone', 'shape': 'straight'}), ('chiseled_bookshelf', {'facing': 'west', 'slot_0_occupied': 'false',
    'slot_1_occupied': 'false', 'slot_2_occupied': 'false', 'slot_3_occupied': 'false', 'slot_4_occupied': 'false',
    'slot_5_occupied': 'false'}), ('campfire', {'facing': 'west', 'lit': 'true', 'signal_fire': 'false'}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'cobblestone', 'shape': 'straight'}),
    ('crafting_table', {}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'spruce', 'shape':
    'straight'}), ('chiseled_bookshelf', {'facing': 'north', 'slot_0_occupied': 'false', 'slot_1_occupied': 'false',
    'slot_2_occupied': 'false', 'slot_3_occupied': 'false', 'slot_4_occupied': 'false', 'slot_5_occupied':
    'false'}), ('lantern', {'hanging': 'true', 'material': 'iron'}), ('glass_pane', {'east': 'true', 'north':
    'false', 'south': 'false', 'west': 'true'}), ('slab', {'material': 'spruce', 'type': 'double'}), ('door',
    {'facing': 'south', 'half': 'upper', 'hinge': 'right', 'material': 'oak', 'open': 'true', 'powered': 'false'}),
    ('shelf', {'facing': 'south', 'material': 'oak', 'powered': 'false', 'side_chain': 'unconnected'}),
    ('glass_pane', {'east': 'false', 'north': 'true', 'south': 'true', 'west': 'false'}), ('flower_pot', {'plant':
    'blue_orchid', 'update': 'false'}), ('slab', {'material': 'spruce', 'type': 'top'}), ('slab', {'material':
    'cobblestone', 'type': 'double'}), ('log', {'axis': 'x', 'material': 'spruce', 'stripped': 'false'}), ('log',
    {'axis': 'z', 'material': 'spruce', 'stripped': 'false'}), ('stairs', {'facing': 'north', 'half': 'bottom',
    'material': 'cobblestone', 'shape': 'straight'}), ('bed', {'color': 'white', 'facing': 'east', 'occupied':
    'false', 'part': 'foot'}), ('bed', {'color': 'white', 'facing': 'east', 'occupied': 'false', 'part': 'head'}),
    ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}), ('flower_pot',
    {'plant': 'poppy', 'update': 'false'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'cobblestone',
    'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'cobblestone', 'shape':
    'straight'}), ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('trapdoor', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('campfire', {'facing': 'north', 'lit': 'true', 'signal_fire': 'false'}), ('trapdoor',
    {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor',
    {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
)

_RUN = (
    (12, 12, 0, -1, 0), (3, 3, 1, -1, 0), (6, 6, 1, -1, 0), (11, 11, 1, -1, 0), (12, 14, 1, -1, 1), (1, 1, 2, -1,
    2), (3, 4, 2, -1, 0), (6, 11, 2, -1, 0), (12, 14, 2, -1, 1), (15, 15, 2, -1, 0), (1, 1, 3, -1, 2), (4, 7, 3, -1,
    0), (9, 10, 3, -1, 0), (11, 14, 3, -1, 1), (1, 1, 4, -1, 2), (4, 10, 4, -1, 0), (11, 14, 4, -1, 1), (1, 1, 5,
    -1, 2), (7, 7, 5, -1, 0), (11, 13, 5, -1, 1), (7, 7, 6, -1, 0), (11, 13, 6, -1, 1), (11, 11, 7, -1, 2), (12, 13,
    7, -1, 3), (9, 10, 8, -1, 2), (11, 13, 8, -1, 3), (14, 15, 8, -1, 2), (1, 1, 9, -1, 2), (4, 15, 9, -1, 3), (0,
    1, 10, -1, 2), (4, 15, 10, -1, 3), (0, 1, 11, -1, 2), (4, 15, 11, -1, 3), (0, 0, 12, -1, 2), (4, 15, 12, -1, 3),
    (4, 15, 13, -1, 3), (4, 15, 14, -1, 3), (4, 15, 15, -1, 3), (0, 0, 0, 0, 4), (1, 1, 0, 0, 5), (2, 8, 0, 0, 6),
    (9, 9, 0, 0, 7), (0, 0, 1, 0, 8), (1, 1, 1, 0, 9), (5, 5, 1, 0, 10), (9, 9, 1, 0, 11), (0, 0, 2, 0, 8), (1, 1,
    2, 0, 12), (9, 9, 2, 0, 11), (0, 0, 3, 0, 8), (1, 1, 3, 0, 12), (9, 9, 3, 0, 13), (0, 0, 4, 0, 8), (1, 1, 4, 0,
    14), (9, 9, 4, 0, 11), (0, 0, 5, 0, 8), (1, 1, 5, 0, 14), (9, 9, 5, 0, 11), (0, 0, 6, 0, 15), (1, 1, 6, 0, 16),
    (2, 8, 6, 0, 6), (9, 9, 6, 0, 17), (10, 10, 7, 0, 18), (11, 13, 7, 0, 19), (14, 14, 7, 0, 18), (5, 8, 8, 0, 20),
    (9, 9, 8, 0, 21), (10, 14, 8, 0, 22), (15, 15, 8, 0, 23), (1, 1, 9, 0, 14), (4, 4, 9, 0, 24), (5, 6, 9, 0, 3),
    (7, 7, 9, 0, 25), (8, 11, 9, 0, 3), (12, 12, 9, 0, 25), (13, 14, 9, 0, 3), (15, 15, 9, 0, 24), (0, 0, 10, 0,
    14), (1, 1, 10, 0, 26), (4, 4, 10, 0, 3), (5, 14, 10, 0, 25), (15, 15, 10, 0, 3), (0, 1, 11, 0, 14), (4, 4, 11,
    0, 3), (5, 14, 11, 0, 25), (15, 15, 11, 0, 3), (16, 16, 11, 0, 20), (0, 0, 12, 0, 14), (4, 4, 12, 0, 3), (5, 14,
    12, 0, 25), (15, 15, 12, 0, 3), (16, 16, 12, 0, 20), (4, 4, 13, 0, 3), (5, 14, 13, 0, 25), (15, 15, 13, 0, 3),
    (16, 16, 13, 0, 20), (4, 4, 14, 0, 3), (5, 14, 14, 0, 25), (15, 15, 14, 0, 3), (4, 4, 15, 0, 24), (5, 14, 15, 0,
    3), (15, 15, 15, 0, 24), (0, 0, 0, 1, 4), (1, 2, 0, 1, 6), (3, 3, 0, 1, 27), (0, 0, 1, 1, 11), (0, 0, 2, 1, 8),
    (1, 1, 2, 1, 12), (0, 0, 3, 1, 8), (1, 1, 3, 1, 12), (0, 0, 4, 1, 11), (0, 0, 5, 1, 11), (0, 0, 6, 1, 15), (1,
    2, 6, 1, 6), (3, 3, 6, 1, 27), (10, 10, 7, 1, 18), (14, 14, 7, 1, 18), (4, 4, 9, 1, 24), (5, 11, 9, 1, 28), (12,
    12, 9, 1, 29), (13, 14, 9, 1, 28), (15, 15, 9, 1, 24), (0, 0, 10, 1, 14), (4, 4, 10, 1, 28), (6, 6, 10, 1, 30),
    (7, 7, 10, 1, 31), (8, 9, 10, 1, 12), (10, 10, 10, 1, 32), (11, 11, 10, 1, 33), (15, 15, 10, 1, 28), (0, 0, 11,
    1, 14), (4, 4, 11, 1, 28), (6, 6, 11, 1, 30), (7, 7, 11, 1, 31), (8, 9, 11, 1, 12), (15, 15, 11, 1, 28), (4, 4,
    12, 1, 28), (15, 15, 12, 1, 28), (4, 4, 13, 1, 28), (5, 5, 13, 1, 34), (14, 14, 13, 1, 35), (15, 15, 13, 1, 28),
    (4, 4, 14, 1, 28), (5, 5, 14, 1, 36), (6, 6, 14, 1, 37), (8, 8, 14, 1, 38), (9, 9, 14, 1, 31), (10, 10, 14, 1,
    39), (13, 13, 14, 1, 40), (14, 14, 14, 1, 35), (15, 15, 14, 1, 28), (4, 4, 15, 1, 24), (5, 14, 15, 1, 28), (15,
    15, 15, 1, 24), (0, 0, 0, 2, 18), (3, 3, 0, 2, 18), (0, 0, 6, 2, 18), (3, 3, 6, 2, 18), (10, 10, 7, 2, 18), (11,
    11, 7, 2, 41), (13, 13, 7, 2, 41), (14, 14, 7, 2, 18), (4, 4, 9, 2, 24), (5, 5, 9, 2, 28), (6, 6, 9, 2, 42), (7,
    7, 9, 2, 43), (8, 11, 9, 2, 28), (12, 12, 9, 2, 44), (13, 14, 9, 2, 28), (15, 15, 9, 2, 24), (4, 4, 10, 2, 28),
    (7, 7, 10, 2, 30), (8, 8, 10, 2, 31), (9, 9, 10, 2, 12), (10, 11, 10, 2, 45), (15, 15, 10, 2, 28), (4, 4, 11, 2,
    28), (7, 7, 11, 2, 30), (8, 8, 11, 2, 31), (9, 9, 11, 2, 12), (15, 15, 11, 2, 28), (4, 4, 12, 2, 46), (15, 15,
    12, 2, 46), (4, 4, 13, 2, 28), (15, 15, 13, 2, 28), (4, 4, 14, 2, 28), (14, 14, 14, 2, 47), (15, 15, 14, 2, 28),
    (4, 4, 15, 2, 24), (5, 6, 15, 2, 28), (7, 7, 15, 2, 42), (8, 11, 15, 2, 28), (12, 12, 15, 2, 42), (13, 14, 15,
    2, 28), (15, 15, 15, 2, 24), (0, 0, 0, 3, 30), (1, 1, 0, 3, 31), (2, 2, 0, 3, 48), (3, 3, 0, 3, 18), (0, 0, 1,
    3, 30), (1, 1, 1, 3, 31), (2, 2, 1, 3, 48), (3, 3, 1, 3, 41), (0, 0, 2, 3, 30), (1, 1, 2, 3, 31), (2, 2, 2, 3,
    48), (0, 0, 3, 3, 30), (1, 1, 3, 3, 31), (2, 2, 3, 3, 48), (0, 0, 4, 3, 30), (1, 1, 4, 3, 31), (2, 2, 4, 3, 48),
    (0, 0, 5, 3, 30), (1, 1, 5, 3, 31), (2, 2, 5, 3, 48), (3, 3, 5, 3, 41), (0, 0, 6, 3, 30), (1, 1, 6, 3, 31), (2,
    2, 6, 3, 48), (3, 3, 6, 3, 18), (10, 14, 7, 3, 19), (10, 14, 8, 3, 19), (4, 4, 9, 3, 24), (5, 5, 9, 3, 28), (6,
    6, 9, 3, 42), (7, 7, 9, 3, 43), (8, 14, 9, 3, 28), (15, 15, 9, 3, 24), (4, 4, 10, 3, 28), (8, 8, 10, 3, 30), (9,
    9, 10, 3, 31), (15, 15, 10, 3, 28), (4, 4, 11, 3, 28), (8, 8, 11, 3, 30), (9, 9, 11, 3, 31), (15, 15, 11, 3,
    28), (4, 4, 12, 3, 46), (15, 15, 12, 3, 46), (4, 4, 13, 3, 28), (15, 15, 13, 3, 28), (4, 4, 14, 3, 28), (5, 5,
    14, 3, 49), (15, 15, 14, 3, 28), (4, 4, 15, 3, 24), (5, 6, 15, 3, 28), (7, 7, 15, 3, 42), (8, 11, 15, 3, 28),
    (12, 12, 15, 3, 42), (13, 14, 15, 3, 28), (15, 15, 15, 3, 24), (3, 3, 0, 4, 19), (3, 3, 1, 4, 19), (3, 3, 2, 4,
    19), (3, 3, 3, 4, 19), (3, 3, 4, 4, 19), (3, 3, 5, 4, 19), (3, 3, 6, 4, 19), (3, 16, 8, 4, 34), (4, 4, 9, 4,
    24), (5, 14, 9, 4, 50), (15, 15, 9, 4, 24), (4, 4, 10, 4, 51), (9, 9, 10, 4, 30), (10, 14, 10, 4, 43), (15, 15,
    10, 4, 51), (4, 4, 11, 4, 51), (9, 9, 11, 4, 30), (10, 14, 11, 4, 43), (15, 15, 11, 4, 51), (4, 4, 12, 4, 51),
    (10, 14, 12, 4, 43), (15, 15, 12, 4, 51), (4, 4, 13, 4, 51), (10, 14, 13, 4, 43), (15, 15, 13, 4, 51), (4, 4,
    14, 4, 51), (5, 5, 14, 4, 49), (10, 14, 14, 4, 43), (15, 15, 14, 4, 51), (4, 4, 15, 4, 24), (5, 14, 15, 4, 50),
    (15, 15, 15, 4, 24), (3, 16, 16, 4, 52), (3, 3, 9, 5, 34), (4, 15, 9, 5, 22), (16, 16, 9, 5, 34), (4, 4, 10, 5,
    49), (15, 15, 10, 5, 3), (4, 4, 11, 5, 49), (13, 13, 11, 5, 53), (14, 14, 11, 5, 54), (15, 15, 11, 5, 3), (4, 4,
    12, 5, 49), (14, 14, 12, 5, 39), (15, 15, 12, 5, 3), (4, 4, 13, 5, 49), (13, 13, 13, 5, 53), (14, 14, 13, 5,
    54), (15, 15, 13, 5, 3), (4, 5, 14, 5, 49), (15, 15, 14, 5, 3), (3, 3, 15, 5, 52), (4, 15, 15, 5, 55), (16, 16,
    15, 5, 52), (3, 3, 10, 6, 34), (4, 15, 10, 6, 22), (16, 16, 10, 6, 34), (4, 4, 11, 6, 49), (15, 15, 11, 6, 3),
    (4, 4, 12, 6, 49), (14, 14, 12, 6, 56), (15, 15, 12, 6, 46), (4, 4, 13, 6, 49), (15, 15, 13, 6, 3), (3, 3, 14,
    6, 52), (4, 4, 14, 6, 55), (5, 5, 14, 6, 49), (6, 15, 14, 6, 55), (16, 16, 14, 6, 52), (3, 3, 11, 7, 34), (4,
    15, 11, 7, 22), (16, 16, 11, 7, 34), (3, 3, 12, 7, 57), (4, 4, 12, 7, 49), (13, 13, 12, 7, 41), (15, 15, 12, 7,
    3), (16, 16, 12, 7, 58), (3, 3, 13, 7, 52), (4, 15, 13, 7, 55), (16, 16, 13, 7, 52), (5, 5, 14, 7, 49), (3, 16,
    12, 8, 19), (5, 5, 14, 8, 49), (5, 5, 13, 9, 59), (4, 4, 14, 9, 60), (5, 5, 14, 9, 61), (6, 6, 14, 9, 62), (5,
    5, 15, 9, 63),
)


def _mondo(ed):
    """(lato lungo, quarti, funzione (u, v) -> (x, z)) per il lotto di `ed`; None se il lotto e' troppo piccolo."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    lungo = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    fondo = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    if lungo < LATO or fondo < LATO:
        return None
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

    return {NORD: 0, EST: 1, SUD: 2, OVEST: 3}[ed.porta], mondo


def disegno_ranch(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il disegno di Alessio (17 x 17)."""
    return _mondo(ed) is not None


def recinto_disegno(ed) -> tuple[int, int, int, int]:
    """Il recinto cavalli del disegno in coordinate di mondo: (x0, x1, z0, z1) della staccionata."""
    quarti, mondo = _mondo(ed)
    (xa, za), (xb, zb) = mondo(RECINTO[0], RECINTO[2]), mondo(RECINTO[1], RECINTO[3])
    return min(xa, xb), max(xa, xb), min(za, zb), max(za, zb)


def posa_ranch(posa, tav, ed) -> bool:
    """Posa la tenuta nel lotto di `ed`; falso se il lotto e' piu' piccolo di 17 (resta il ranch parametrico)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    # il suolo e' erba dove la terra battuta, la ghiaia e il basamento della casa non arrivano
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


def cornici(ed) -> list:
    """Le due cornici a terra della sala (entita'), nel mondo del lotto di `ed`; vuoto se il lotto e' piccolo."""
    from .banchi import Cornice

    m = _mondo(ed)
    if m is None or getattr(ed, "tipologia", "") != "ranch":
        return []
    _, mondo = m
    out = []
    for i, (u, yy, v, oggetto) in enumerate(_CORNICI):
        gx, gz = mondo(u, v)
        out.append(Cornice(x=gx + 0.5, y=ed.base + yy + 0.03125, z=gz + 0.5, faccia="up", oggetto=oggetto,
                           seme=ed.seme * 7 + i))
    return out
