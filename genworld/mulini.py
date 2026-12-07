"""Il mulino abitativo del concept, come l'ha rifatto Alessio in gioco il 2026-12-07 (docs/concept/mulino).

E' un disegno a mano di 20 x 17, non si stira: la torre tonda di mattoni su base di ciottoli con le pale sul davanti,
l'annesso di legno a ovest, il campo di grano con l'acqua, il sentiero di terra battuta e ghiaia e il lampione; dentro i
forzieri, i barili, il fumatoio, il banco da fabbro, i pioli fino al sottotetto. La facciata (il lato v = 0, quello del
campo) guarda la strada (`ed.porta`); in un lotto piu' piccolo resta il mulino parametrico di prima, e nei villaggi il
lotto del mulino si progetta gia' della misura giusta (`insediamenti._progetta_lotto`). L'erba alta e l'albero del suo
mondo stanno solo nel diorama.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la facciata a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (il suolo sta a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 20, 17

_BLOCCHI = (
    ('grass_path', {}), ('gravel', {}), ('farmland', {'moisture': '7'}), ('dirt', {}), ('water', {'falling':
    'false', 'flowing': 'false', 'level': '0'}), ('cobblestone', {}), ('fence', {'east': 'true', 'material':
    'spruce', 'north': 'false', 'south': 'true', 'west': 'false'}), ('fence', {'east': 'true', 'material': 'spruce',
    'north': 'false', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'false', 'material': 'spruce', 'north':
    'false', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'true', 'material': 'spruce', 'north': 'false',
    'south': 'false', 'west': 'false'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false',
    'south': 'true', 'west': 'true'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true', 'south':
    'true', 'west': 'false'}), ('wall', {'east': 'none', 'material': 'mossy_cobblestone', 'north': 'none', 'south':
    'none', 'up': 'true', 'west': 'none'}), ('wheat', {'age': '2'}), ('wheat', {'age': '1'}), ('wheat', {'age':
    '0'}), ('fence', {'east': 'true', 'material': 'spruce', 'north': 'true', 'south': 'true', 'west': 'false'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'false'}),
    ('stone_bricks', {'variant': 'normal'}), ('door', {'facing': 'north', 'half': 'lower', 'hinge': 'left',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('door', {'facing': 'north', 'half': 'lower',
    'hinge': 'right', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('stone_bricks', {'variant':
    'cracked'}), ('log', {'axis': 'y', 'material': 'spruce', 'stripped': 'false'}), ('chest', {'connection':
    'right', 'facing': 'west', 'material': 'wood'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material':
    'stone_brick', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'spruce',
    'shape': 'straight'}), ('chest', {'connection': 'left', 'facing': 'west', 'material': 'wood'}), ('barrel',
    {'facing': 'north', 'open': 'false'}), ('hay_block', {'axis': 'x'}), ('hay_block', {'axis': 'y'}), ('log',
    {'axis': 'z', 'material': 'spruce', 'stripped': 'false'}), ('log', {'axis': 'x', 'material': 'spruce',
    'stripped': 'false'}), ('barrel', {'facing': 'up', 'open': 'false'}), ('hay_block', {'axis': 'z'}), ('stairs',
    {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}), ('smoker', {'facing': 'north',
    'lit': 'false'}), ('smithing_table', {}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false',
    'south': 'false', 'west': 'false'}), ('door', {'facing': 'north', 'half': 'upper', 'hinge': 'left', 'material':
    'spruce', 'open': 'false', 'powered': 'false'}), ('door', {'facing': 'north', 'half': 'upper', 'hinge': 'right',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('torch', {'facing': 'south'}), ('flower_pot',
    {'plant': 'cornflower', 'update': 'false'}), ('lantern', {'hanging': 'true', 'material': 'iron'}), ('stairs',
    {'facing': 'south', 'half': 'top', 'material': 'stone_brick', 'shape': 'straight'}), ('stairs', {'facing':
    'west', 'half': 'top', 'material': 'stone_brick', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half':
    'top', 'material': 'stone_brick', 'shape': 'straight'}), ('fence', {'east': 'true', 'material': 'oak', 'north':
    'false', 'south': 'false', 'west': 'false'}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'false',
    'south': 'false', 'west': 'true'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak',
    'shape': 'straight'}), ('slab', {'material': 'stone_brick', 'type': 'top'}), ('slab', {'material':
    'stone_brick', 'type': 'double'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'dark_oak',
    'shape': 'straight'}), ('wool', {'color': 'white'}), ('lectern', {'facing': 'south', 'has_book': 'false',
    'powered': 'false'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape':
    'inner_right'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    ('stairs', {'facing': 'east', 'half': 'top', 'material': 'spruce', 'shape': 'inner_left'}), ('stairs',
    {'facing': 'north', 'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('barrel', {'facing': 'west',
    'open': 'false'}), ('chain', {'axis': 'y', 'material': 'iron'}), ('stairs', {'facing': 'south', 'half': 'top',
    'material': 'dark_oak', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material':
    'stone_brick', 'shape': 'straight'}), ('lantern', {'hanging': 'false', 'material': 'iron'}), ('stairs',
    {'facing': 'north', 'half': 'bottom', 'material': 'stone_brick', 'shape': 'straight'}), ('bars', {'east':
    'true', 'material': 'iron', 'north': 'false', 'south': 'false', 'west': 'true'}), ('stairs', {'facing': 'east',
    'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('planks', {'material': 'dark_oak'}), ('stairs',
    {'facing': 'west', 'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('fence', {'east': 'true',
    'material': 'oak', 'north': 'false', 'south': 'false', 'west': 'true'}), ('bookshelf', {}), ('ladder',
    {'facing': 'west'}), ('fence', {'east': 'true', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west':
    'false'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west':
    'true'}), ('log', {'axis': 'z', 'material': 'oak', 'stripped': 'false'}), ('fence', {'east': 'false',
    'material': 'oak', 'north': 'true', 'south': 'true', 'west': 'false'}), ('stairs', {'facing': 'east', 'half':
    'top', 'material': 'dark_oak', 'shape': 'outer_right'}), ('stairs', {'facing': 'west', 'half': 'top',
    'material': 'dark_oak', 'shape': 'outer_left'}), ('stairs', {'facing': 'west', 'half': 'top', 'material':
    'dark_oak', 'shape': 'inner_left'}), ('slab', {'material': 'dark_oak', 'type': 'top'}), ('stairs', {'facing':
    'south', 'half': 'top', 'material': 'dark_oak', 'shape': 'outer_right'}), ('stairs', {'facing': 'north', 'half':
    'top', 'material': 'dark_oak', 'shape': 'outer_right'}), ('stairs', {'facing': 'east', 'half': 'top',
    'material': 'dark_oak', 'shape': 'inner_left'}), ('stairs', {'facing': 'north', 'half': 'top', 'material':
    'dark_oak', 'shape': 'outer_left'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak',
    'shape': 'outer_right'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'dark_oak', 'shape':
    'outer_left'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak', 'shape':
    'inner_left'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak', 'shape':
    'inner_right'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('slab',
    {'material': 'dark_oak', 'type': 'double'}), ('ladder', {'facing': 'east'}), ('stairs', {'facing': 'north',
    'half': 'bottom', 'material': 'dark_oak', 'shape': 'outer_right'}), ('stairs', {'facing': 'east', 'half':
    'bottom', 'material': 'dark_oak', 'shape': 'inner_left'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'dark_oak', 'shape': 'inner_right'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material':
    'dark_oak', 'shape': 'outer_left'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak',
    'shape': 'outer_left'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape':
    'inner_right'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'dark_oak', 'shape':
    'outer_right'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'dark_oak', 'shape': 'inner_left'}),
    ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'outer_left'}), ('stairs',
    {'facing': 'north', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'inner_right'}), ('torch', {'facing':
    'north'}), ('fence', {'east': 'true', 'material': 'oak', 'north': 'false', 'south': 'true', 'west': 'false'}),
    ('fence', {'east': 'false', 'material': 'oak', 'north': 'false', 'south': 'true', 'west': 'true'}), ('fence',
    {'east': 'false', 'material': 'oak', 'north': 'true', 'south': 'false', 'west': 'true'}), ('fence', {'east':
    'true', 'material': 'oak', 'north': 'true', 'south': 'false', 'west': 'false'}), ('fence', {'east': 'false',
    'material': 'oak', 'north': 'false', 'south': 'false', 'west': 'false'}),
)

_RUN = (
    (6, 10, 0, -1, 0), (11, 12, 0, -1, 1), (18, 18, 0, -1, 0), (6, 6, 1, -1, 0), (7, 7, 1, -1, 1), (8, 10, 1, -1,
    0), (11, 12, 1, -1, 1), (13, 16, 1, -1, 2), (18, 18, 1, -1, 3), (6, 8, 2, -1, 1), (9, 11, 2, -1, 0), (12, 12, 2,
    -1, 1), (13, 13, 2, -1, 2), (14, 15, 2, -1, 4), (16, 16, 2, -1, 2), (5, 6, 3, -1, 0), (7, 11, 3, -1, 1), (13,
    16, 3, -1, 2), (5, 7, 4, -1, 0), (8, 11, 4, -1, 1), (12, 15, 4, -1, 0), (5, 6, 5, -1, 1), (7, 9, 5, -1, 0), (10,
    12, 5, -1, 1), (13, 16, 5, -1, 0), (4, 5, 6, -1, 1), (6, 8, 6, -1, 0), (11, 12, 6, -1, 1), (3, 5, 7, -1, 1), (6,
    7, 7, -1, 0), (10, 13, 7, -1, 5), (5, 5, 8, -1, 1), (9, 14, 8, -1, 5), (1, 1, 9, -1, 3), (7, 15, 9, -1, 5), (1,
    1, 10, -1, 3), (7, 16, 10, -1, 5), (1, 1, 11, -1, 3), (7, 16, 11, -1, 5), (1, 1, 12, -1, 3), (3, 4, 12, -1, 3),
    (6, 6, 12, -1, 3), (7, 16, 12, -1, 5), (1, 6, 13, -1, 3), (7, 16, 13, -1, 5), (1, 7, 14, -1, 3), (8, 15, 14, -1,
    5), (9, 14, 15, -1, 5), (10, 13, 16, -1, 5), (1, 1, 0, 0, 6), (2, 4, 0, 0, 7), (5, 5, 0, 0, 8), (13, 13, 0, 0,
    9), (14, 16, 0, 0, 7), (17, 17, 0, 0, 10), (1, 1, 1, 0, 11), (5, 5, 1, 0, 12), (13, 13, 1, 0, 13), (14, 14, 1,
    0, 14), (15, 15, 1, 0, 15), (16, 16, 1, 0, 14), (17, 17, 1, 0, 16), (1, 1, 2, 0, 11), (13, 13, 2, 0, 15), (16,
    16, 2, 0, 15), (17, 17, 2, 0, 11), (1, 1, 3, 0, 17), (13, 15, 3, 0, 15), (16, 16, 3, 0, 14), (17, 17, 3, 0, 11),
    (17, 17, 4, 0, 17), (10, 10, 7, 0, 18), (11, 11, 7, 0, 19), (12, 12, 7, 0, 20), (13, 13, 7, 0, 18), (9, 9, 8, 0,
    18), (14, 14, 8, 0, 21), (1, 1, 9, 0, 22), (7, 7, 9, 0, 22), (8, 8, 9, 0, 18), (15, 15, 9, 0, 21), (1, 1, 10, 0,
    5), (7, 7, 10, 0, 23), (8, 8, 10, 0, 18), (9, 9, 10, 0, 24), (15, 15, 10, 0, 25), (16, 16, 10, 0, 21), (1, 1,
    11, 0, 5), (7, 7, 11, 0, 26), (8, 9, 11, 0, 18), (15, 15, 11, 0, 23), (16, 16, 11, 0, 21), (1, 1, 12, 0, 5), (3,
    3, 12, 0, 22), (4, 4, 12, 0, 27), (6, 6, 12, 0, 28), (7, 7, 12, 0, 29), (8, 9, 12, 0, 18), (15, 15, 12, 0, 26),
    (16, 16, 12, 0, 18), (1, 1, 13, 0, 5), (2, 2, 13, 0, 30), (3, 3, 13, 0, 31), (4, 4, 13, 0, 32), (5, 5, 13, 0,
    29), (6, 6, 13, 0, 33), (7, 7, 13, 0, 29), (8, 9, 13, 0, 18), (15, 15, 13, 0, 25), (16, 16, 13, 0, 18), (1, 1,
    14, 0, 22), (2, 6, 14, 0, 5), (7, 7, 14, 0, 22), (8, 8, 14, 0, 21), (9, 9, 14, 0, 18), (15, 15, 14, 0, 18), (9,
    9, 15, 0, 21), (10, 10, 15, 0, 34), (11, 11, 15, 0, 35), (12, 12, 15, 0, 36), (13, 13, 15, 0, 25), (14, 14, 15,
    0, 18), (10, 11, 16, 0, 21), (12, 13, 16, 0, 18), (5, 5, 1, 1, 37), (10, 10, 7, 1, 18), (11, 11, 7, 1, 38), (12,
    12, 7, 1, 39), (13, 13, 7, 1, 18), (9, 9, 8, 1, 18), (10, 10, 8, 1, 40), (13, 13, 8, 1, 40), (14, 14, 8, 1, 18),
    (1, 1, 9, 1, 22), (7, 7, 9, 1, 22), (8, 8, 9, 1, 18), (15, 15, 9, 1, 18), (1, 1, 10, 1, 5), (8, 8, 10, 1, 18),
    (16, 16, 10, 1, 18), (1, 1, 11, 1, 5), (8, 8, 11, 1, 18), (9, 9, 11, 1, 24), (16, 16, 11, 1, 18), (1, 1, 12, 1,
    5), (8, 9, 12, 1, 18), (16, 16, 12, 1, 18), (1, 1, 13, 1, 5), (3, 3, 13, 1, 30), (4, 4, 13, 1, 32), (6, 6, 13,
    1, 33), (7, 7, 13, 1, 28), (8, 9, 13, 1, 18), (15, 15, 13, 1, 41), (16, 16, 13, 1, 18), (1, 1, 14, 1, 22), (2,
    6, 14, 1, 5), (7, 7, 14, 1, 22), (8, 9, 14, 1, 18), (15, 15, 14, 1, 18), (9, 9, 15, 1, 18), (14, 14, 15, 1, 18),
    (10, 13, 16, 1, 18), (5, 5, 1, 2, 37), (6, 6, 1, 2, 42), (11, 12, 6, 2, 43), (10, 10, 7, 2, 18), (11, 11, 7, 2,
    44), (12, 12, 7, 2, 45), (13, 13, 7, 2, 18), (9, 9, 8, 2, 18), (14, 14, 8, 2, 18), (1, 1, 9, 2, 22), (7, 7, 9,
    2, 22), (8, 8, 9, 2, 18), (15, 15, 9, 2, 18), (1, 1, 10, 2, 5), (8, 8, 10, 2, 18), (16, 16, 10, 2, 18), (1, 1,
    11, 2, 5), (8, 8, 11, 2, 18), (16, 16, 11, 2, 18), (1, 1, 12, 2, 5), (8, 8, 12, 2, 18), (9, 9, 12, 2, 24), (16,
    16, 12, 2, 18), (1, 1, 13, 2, 5), (4, 4, 13, 2, 27), (8, 9, 13, 2, 18), (16, 16, 13, 2, 18), (1, 1, 14, 2, 22),
    (2, 6, 14, 2, 5), (7, 7, 14, 2, 22), (8, 9, 14, 2, 18), (15, 15, 14, 2, 18), (9, 9, 15, 2, 18), (14, 14, 15, 2,
    18), (10, 13, 16, 2, 18), (5, 5, 1, 3, 9), (6, 6, 1, 3, 8), (12, 12, 5, 3, 46), (13, 13, 5, 3, 47), (11, 12, 6,
    3, 24), (10, 13, 7, 3, 18), (0, 8, 8, 3, 48), (9, 9, 8, 3, 18), (10, 13, 8, 3, 49), (14, 14, 8, 3, 18), (1, 1,
    9, 3, 22), (2, 6, 9, 3, 31), (7, 7, 9, 3, 22), (8, 8, 9, 3, 18), (9, 14, 9, 3, 49), (15, 15, 9, 3, 18), (1, 1,
    10, 3, 30), (7, 7, 10, 3, 30), (8, 8, 10, 3, 50), (10, 14, 10, 3, 49), (15, 15, 10, 3, 21), (16, 16, 10, 3, 18),
    (1, 1, 11, 3, 30), (4, 4, 11, 3, 42), (7, 7, 11, 3, 30), (8, 8, 11, 3, 50), (10, 14, 11, 3, 49), (15, 15, 11, 3,
    21), (16, 16, 11, 3, 18), (1, 1, 12, 3, 30), (7, 7, 12, 3, 30), (8, 8, 12, 3, 50), (10, 14, 12, 3, 49), (15, 15,
    12, 3, 21), (16, 16, 12, 3, 18), (1, 1, 13, 3, 30), (7, 7, 13, 3, 30), (8, 8, 13, 3, 50), (9, 9, 13, 3, 24),
    (10, 14, 13, 3, 49), (15, 15, 13, 3, 21), (16, 16, 13, 3, 18), (1, 1, 14, 3, 22), (2, 6, 14, 3, 31), (7, 7, 14,
    3, 22), (8, 8, 14, 3, 18), (9, 9, 14, 3, 50), (10, 14, 14, 3, 49), (15, 15, 14, 3, 18), (0, 8, 15, 3, 51), (9,
    9, 15, 3, 18), (10, 13, 15, 3, 49), (14, 14, 15, 3, 18), (10, 13, 16, 3, 18), (12, 12, 5, 4, 46), (13, 13, 5, 4,
    52), (10, 13, 8, 4, 18), (0, 8, 9, 4, 48), (9, 9, 9, 4, 18), (10, 10, 9, 4, 53), (11, 11, 9, 4, 54), (12, 12, 9,
    4, 55), (13, 13, 9, 4, 56), (14, 14, 9, 4, 18), (0, 7, 10, 4, 57), (8, 8, 10, 4, 18), (14, 14, 10, 4, 58), (15,
    15, 10, 4, 18), (4, 4, 11, 4, 59), (8, 8, 11, 4, 18), (14, 14, 11, 4, 58), (15, 15, 11, 4, 18), (8, 8, 12, 4,
    18), (13, 15, 12, 4, 18), (0, 7, 13, 4, 60), (8, 8, 13, 4, 18), (13, 15, 13, 4, 18), (0, 8, 14, 4, 51), (9, 9,
    14, 4, 18), (12, 12, 14, 4, 61), (13, 14, 14, 4, 18), (10, 13, 15, 4, 18), (12, 12, 5, 5, 46), (13, 13, 5, 5,
    52), (10, 13, 8, 5, 18), (9, 9, 9, 5, 18), (13, 13, 9, 5, 62), (14, 14, 9, 5, 18), (0, 7, 10, 5, 48), (8, 8, 10,
    5, 18), (14, 14, 10, 5, 58), (15, 15, 10, 5, 18), (0, 7, 11, 5, 57), (8, 8, 11, 5, 18), (14, 14, 11, 5, 58),
    (15, 15, 11, 5, 18), (0, 7, 12, 5, 60), (8, 8, 12, 5, 18), (13, 15, 12, 5, 18), (0, 7, 13, 5, 51), (8, 8, 13, 5,
    18), (13, 13, 13, 5, 63), (14, 15, 13, 5, 18), (9, 9, 14, 5, 18), (14, 14, 14, 5, 18), (10, 13, 15, 5, 18), (12,
    12, 5, 6, 46), (13, 13, 5, 6, 52), (10, 10, 8, 6, 18), (11, 12, 8, 6, 64), (13, 13, 8, 6, 18), (9, 9, 9, 6, 18),
    (14, 14, 9, 6, 18), (8, 8, 10, 6, 18), (14, 14, 10, 6, 58), (15, 15, 10, 6, 18), (0, 7, 11, 6, 48), (8, 8, 11,
    6, 18), (13, 13, 11, 6, 18), (15, 15, 11, 6, 18), (0, 7, 12, 6, 51), (8, 8, 12, 6, 18), (13, 13, 12, 6, 63),
    (14, 15, 12, 6, 18), (8, 8, 13, 6, 18), (14, 15, 13, 6, 18), (9, 9, 14, 6, 18), (14, 14, 14, 6, 18), (10, 10,
    15, 6, 18), (11, 12, 15, 6, 64), (13, 13, 15, 6, 18), (12, 12, 5, 7, 46), (13, 13, 5, 7, 52), (10, 13, 8, 7,
    18), (9, 9, 9, 7, 18), (10, 13, 9, 7, 49), (14, 14, 9, 7, 18), (8, 8, 10, 7, 18), (9, 12, 10, 7, 49), (13, 13,
    10, 7, 50), (14, 14, 10, 7, 49), (15, 15, 10, 7, 18), (8, 8, 11, 7, 18), (9, 12, 11, 7, 49), (13, 13, 11, 7,
    63), (14, 14, 11, 7, 49), (15, 15, 11, 7, 18), (8, 8, 12, 7, 18), (9, 12, 12, 7, 49), (14, 14, 12, 7, 50), (15,
    15, 12, 7, 18), (8, 8, 13, 7, 18), (9, 12, 13, 7, 49), (14, 14, 13, 7, 50), (15, 15, 13, 7, 18), (9, 9, 14, 7,
    18), (10, 12, 14, 7, 49), (14, 14, 14, 7, 18), (10, 13, 15, 7, 18), (12, 12, 5, 8, 46), (13, 13, 5, 8, 52), (10,
    13, 7, 8, 60), (9, 9, 8, 8, 65), (10, 13, 8, 8, 66), (14, 14, 8, 8, 67), (8, 8, 9, 8, 65), (9, 14, 9, 8, 66),
    (15, 15, 9, 8, 60), (7, 7, 10, 8, 65), (8, 12, 10, 8, 66), (13, 13, 10, 8, 51), (14, 15, 10, 8, 66), (16, 16,
    10, 8, 67), (7, 7, 11, 8, 65), (8, 12, 11, 8, 66), (14, 15, 11, 8, 66), (16, 16, 11, 8, 67), (7, 7, 12, 8, 65),
    (8, 12, 12, 8, 66), (14, 15, 12, 8, 66), (16, 16, 12, 8, 67), (7, 7, 13, 8, 65), (8, 12, 13, 8, 66), (14, 15,
    13, 8, 66), (16, 16, 13, 8, 67), (8, 8, 14, 8, 57), (9, 12, 14, 8, 66), (14, 14, 14, 8, 66), (15, 15, 14, 8,
    57), (9, 9, 15, 8, 65), (10, 13, 15, 8, 66), (14, 14, 15, 8, 57), (10, 13, 16, 8, 57), (5, 5, 5, 9, 46), (6, 11,
    5, 9, 52), (12, 12, 5, 9, 68), (13, 13, 5, 9, 52), (11, 12, 7, 9, 66), (10, 13, 8, 9, 66), (9, 9, 9, 9, 66),
    (10, 11, 9, 9, 69), (13, 13, 9, 9, 70), (14, 14, 9, 9, 66), (7, 7, 10, 9, 6), (8, 8, 10, 9, 66), (15, 15, 10, 9,
    66), (16, 16, 10, 9, 10), (7, 7, 11, 9, 11), (16, 16, 11, 9, 11), (7, 7, 12, 9, 11), (16, 16, 12, 9, 11), (7, 7,
    13, 9, 71), (8, 8, 13, 9, 66), (15, 15, 13, 9, 66), (16, 16, 13, 9, 72), (9, 9, 14, 9, 66), (14, 14, 14, 9, 66),
    (10, 10, 15, 9, 66), (13, 13, 15, 9, 66), (10, 10, 16, 9, 71), (11, 12, 16, 9, 7), (13, 13, 16, 9, 72), (5, 5,
    5, 10, 46), (6, 11, 5, 10, 68), (12, 12, 5, 10, 73), (13, 18, 5, 10, 68), (19, 19, 5, 10, 47), (12, 12, 6, 10,
    74), (11, 12, 7, 10, 66), (10, 13, 8, 10, 66), (9, 9, 9, 10, 66), (10, 11, 9, 10, 69), (12, 12, 9, 10, 40), (13,
    13, 9, 10, 70), (14, 14, 9, 10, 66), (8, 8, 10, 10, 66), (15, 15, 10, 10, 66), (8, 8, 13, 10, 66), (15, 15, 13,
    10, 66), (9, 9, 14, 10, 66), (14, 14, 14, 10, 66), (10, 10, 15, 10, 66), (13, 13, 15, 10, 66), (11, 11, 5, 11,
    52), (12, 12, 5, 11, 68), (13, 18, 5, 11, 52), (19, 19, 5, 11, 47), (11, 12, 7, 11, 48), (10, 13, 8, 11, 66),
    (9, 9, 9, 11, 66), (10, 11, 9, 11, 69), (13, 13, 9, 11, 70), (14, 14, 9, 11, 66), (8, 8, 10, 11, 66), (15, 15,
    10, 11, 66), (8, 8, 11, 11, 66), (15, 15, 11, 11, 66), (8, 8, 12, 11, 66), (15, 15, 12, 11, 66), (8, 8, 13, 11,
    66), (15, 15, 13, 11, 66), (9, 9, 14, 11, 66), (14, 14, 14, 11, 66), (10, 13, 15, 11, 66), (11, 11, 5, 12, 52),
    (12, 12, 5, 12, 47), (9, 9, 7, 12, 75), (10, 13, 7, 12, 60), (14, 14, 7, 12, 76), (8, 9, 8, 12, 65), (10, 13, 8,
    12, 66), (14, 14, 8, 12, 77), (15, 15, 8, 12, 60), (7, 8, 9, 12, 65), (9, 9, 9, 12, 66), (10, 12, 9, 12, 78),
    (13, 13, 9, 12, 70), (14, 14, 9, 12, 66), (15, 15, 9, 12, 60), (16, 16, 9, 12, 79), (7, 7, 10, 12, 65), (8, 8,
    10, 12, 66), (9, 14, 10, 12, 78), (15, 15, 10, 12, 66), (16, 16, 10, 12, 67), (7, 7, 11, 12, 65), (8, 8, 11, 12,
    66), (9, 14, 11, 12, 78), (15, 15, 11, 12, 66), (16, 16, 11, 12, 67), (7, 7, 12, 12, 65), (8, 8, 12, 12, 66),
    (9, 14, 12, 12, 78), (15, 15, 12, 12, 66), (16, 16, 12, 12, 67), (7, 7, 13, 12, 65), (8, 8, 13, 12, 66), (9, 14,
    13, 12, 78), (15, 15, 13, 12, 66), (16, 16, 13, 12, 67), (7, 7, 14, 12, 80), (8, 8, 14, 12, 81), (9, 9, 14, 12,
    66), (10, 13, 14, 12, 78), (14, 14, 14, 12, 66), (15, 15, 14, 12, 57), (16, 16, 14, 12, 82), (8, 9, 15, 12, 65),
    (10, 13, 15, 12, 66), (14, 15, 15, 12, 57), (9, 9, 16, 12, 80), (10, 14, 16, 12, 57), (11, 11, 5, 13, 52), (12,
    12, 5, 13, 47), (8, 8, 7, 13, 83), (9, 14, 7, 13, 48), (15, 15, 7, 13, 84), (7, 7, 8, 13, 83), (8, 8, 8, 13,
    85), (9, 14, 8, 13, 66), (15, 15, 8, 13, 86), (16, 16, 8, 13, 84), (7, 7, 9, 13, 87), (8, 9, 9, 13, 66), (14,
    15, 9, 13, 66), (16, 16, 9, 13, 88), (7, 7, 10, 13, 87), (8, 9, 10, 13, 66), (15, 15, 10, 13, 66), (16, 16, 10,
    13, 88), (7, 7, 11, 13, 87), (8, 9, 11, 13, 66), (15, 15, 11, 13, 66), (16, 16, 11, 13, 88), (7, 7, 12, 13, 87),
    (8, 9, 12, 13, 66), (10, 10, 12, 13, 89), (11, 11, 12, 13, 90), (15, 15, 12, 13, 66), (16, 16, 12, 13, 88), (7,
    7, 13, 13, 87), (8, 9, 13, 13, 66), (15, 15, 13, 13, 66), (16, 16, 13, 13, 88), (7, 7, 14, 13, 87), (8, 9, 14,
    13, 66), (14, 15, 14, 13, 66), (16, 16, 14, 13, 88), (7, 7, 15, 13, 91), (8, 8, 15, 13, 92), (9, 14, 15, 13,
    66), (15, 15, 15, 13, 93), (16, 16, 15, 13, 94), (8, 8, 16, 13, 91), (9, 14, 16, 13, 51), (15, 15, 16, 13, 94),
    (11, 11, 5, 14, 52), (12, 12, 5, 14, 47), (9, 9, 8, 14, 83), (10, 13, 8, 14, 48), (14, 14, 8, 14, 84), (8, 8, 9,
    14, 95), (9, 9, 9, 14, 96), (14, 14, 9, 14, 86), (15, 15, 9, 14, 97), (8, 8, 10, 14, 87), (9, 9, 10, 14, 67),
    (14, 14, 10, 14, 65), (15, 15, 10, 14, 88), (8, 8, 11, 14, 87), (9, 9, 11, 14, 67), (14, 14, 11, 14, 65), (15,
    15, 11, 14, 88), (8, 8, 12, 14, 87), (9, 9, 12, 14, 67), (10, 10, 12, 14, 89), (11, 11, 12, 14, 90), (14, 14,
    12, 14, 65), (15, 15, 12, 14, 88), (8, 8, 13, 14, 87), (9, 9, 13, 14, 67), (14, 14, 13, 14, 98), (15, 15, 13,
    14, 88), (8, 8, 14, 14, 99), (9, 9, 14, 14, 100), (10, 13, 14, 14, 60), (14, 14, 14, 14, 93), (15, 15, 14, 14,
    94), (9, 9, 15, 14, 99), (10, 13, 15, 14, 51), (14, 14, 15, 14, 94), (11, 11, 5, 15, 52), (12, 12, 5, 15, 47),
    (10, 13, 9, 15, 66), (9, 9, 10, 15, 66), (14, 14, 10, 15, 66), (9, 9, 11, 15, 66), (14, 14, 11, 15, 66), (9, 9,
    12, 15, 66), (10, 10, 12, 15, 89), (11, 11, 12, 15, 90), (14, 14, 12, 15, 66), (9, 9, 13, 15, 66), (12, 12, 13,
    15, 101), (14, 14, 13, 15, 66), (10, 13, 14, 15, 66), (11, 11, 5, 16, 52), (12, 12, 5, 16, 47), (10, 13, 9, 16,
    66), (9, 9, 10, 16, 66), (10, 13, 10, 16, 78), (14, 14, 10, 16, 66), (9, 9, 11, 16, 66), (10, 13, 11, 16, 78),
    (14, 14, 11, 16, 66), (9, 9, 12, 16, 66), (10, 10, 12, 16, 89), (11, 11, 12, 16, 90), (12, 13, 12, 16, 78), (14,
    14, 12, 16, 66), (9, 9, 13, 16, 66), (10, 13, 13, 16, 78), (14, 14, 13, 16, 66), (10, 13, 14, 16, 66), (11, 11,
    5, 17, 46), (12, 12, 5, 17, 47), (10, 10, 9, 17, 102), (11, 12, 9, 17, 68), (13, 13, 9, 17, 103), (9, 9, 10, 17,
    102), (10, 10, 10, 17, 104), (13, 13, 10, 17, 105), (14, 14, 10, 17, 103), (9, 9, 11, 17, 74), (12, 12, 11, 17,
    89), (14, 14, 11, 17, 74), (9, 9, 12, 17, 74), (14, 14, 12, 17, 74), (9, 9, 13, 17, 105), (10, 10, 13, 17, 103),
    (13, 13, 13, 17, 102), (14, 14, 13, 17, 104), (10, 10, 14, 17, 105), (11, 12, 14, 17, 68), (13, 13, 14, 17,
    104), (12, 12, 11, 18, 89), (12, 12, 11, 19, 106), (10, 10, 11, 20, 46), (11, 11, 11, 20, 52), (12, 12, 11, 20,
    47),
)


def _mondo(ed):
    """(quarti, mondo) per il lotto di `ed`, o None se e' piu' piccolo del disegno."""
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


def disegno_mulino_abitativo(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il disegno di Alessio (20 di fronte x 17)."""
    return _mondo(ed) is not None


def posa_mulino_abitativo(posa, tav, ed) -> bool:
    """Posa il mulino nel lotto di `ed`; falso se il lotto e' troppo piccolo (resta il mulino parametrico)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    erba = tav.b("grass_block", snowy="false")              # il prato del lotto: sotto non resta il basamento di pietra
    for gx in range(ed.x, ed.x1):
        for gz in range(ed.z, ed.z1):
            posa(gx, ed.base - 1, gz, erba)
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    for ua, ub, v, yy, k in _RUN:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    return True
