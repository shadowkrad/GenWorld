"""La casa a graticcio del concept, come l'ha rifatta Alessio in gioco il 2026-12-05 (docs/concept/graticcio).

E' un disegno a mano, non si stira: piano terra di pietra e mattoni di pietra, piano alto a graticcio (quarzo e
legno) che sporge su tutti i lati con le fioriere sotto le finestre, tetto di quercia scura a capanna, interni
arredati. Accanto, se il lotto lo consente, il pozzo coperto con la lanterna e il vialetto di ghiaia e sentiero che
lo collega all'ingresso.

Due misure:
* **intera** (`LOTTO_INTERO`, 18 di fronte x 19 di profondita'): casa, pozzo e vialetti, com'e' nel suo mondo;
* **sola casa** (`LOTTO_CASA`, 16 x 17): senza il pozzo e il pezzo di vialetto davanti.
In un lotto piu' piccolo resta la casa a graticcio parametrica di prima.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo),
in un riferimento locale con la porta a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo
del lotto sulla strada) e yy sopra il pavimento (il suolo sta a yy = -1). `_RUN_POZZO` e `_RUN_FRONTE` sono i pezzi
che si posano solo nella misura intera."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LOTTO_INTERO = (18, 19)
LOTTO_CASA = (16, 17)
# il manichino con l'armatura d'oro al piano alto: (u, yy, v, rotazione nel riferimento locale, pezzi)
_MANICHINO = (3, 6, 5, -45.0, (("feet", "golden_boots"), ("legs", "golden_leggings"),
                                ("chest", "golden_chestplate")))

_BLOCCHI = (
    ('stone_bricks', {'variant': 'normal'}), ('dirt', {}), ('gravel', {}), ('grass_path', {}), ('stone', {}),
    ('cobblestone', {}), ('barrel', {'facing': 'west', 'open': 'false'}), ('barrel', {'facing': 'north', 'open':
    'false'}), ('chiseled_bookshelf', {'facing': 'north', 'slot_0_occupied': 'false', 'slot_1_occupied': 'false',
    'slot_2_occupied': 'false', 'slot_3_occupied': 'false', 'slot_4_occupied': 'false', 'slot_5_occupied':
    'false'}), ('grindstone', {'face': 'floor', 'facing': 'south'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'stone', 'shape': 'outer_right'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material':
    'stone', 'shape': 'straight'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'stone', 'shape':
    'outer_right'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'stone', 'shape': 'straight'}),
    ('water', {'falling': 'false', 'flowing': 'false', 'level': '0'}), ('stairs', {'facing': 'east', 'half':
    'bottom', 'material': 'stone', 'shape': 'straight'}), ('stairs', {'facing': 'south', 'half': 'top', 'material':
    'dark_oak', 'shape': 'straight'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone',
    'shape': 'outer_right'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone', 'shape':
    'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'stone', 'shape': 'outer_right'}),
    ('slab', {'material': 'dark_oak', 'type': 'top'}), ('stairs', {'facing': 'north', 'half': 'top', 'material':
    'dark_oak', 'shape': 'straight'}), ('crafting_table', {}), ('stairs', {'facing': 'south', 'half': 'bottom',
    'material': 'dark_oak', 'shape': 'straight'}), ('chest', {'connection': 'none', 'facing': 'east', 'material':
    'wood'}), ('door', {'facing': 'north', 'half': 'lower', 'hinge': 'right', 'material': 'spruce', 'open': 'false',
    'powered': 'false'}), ('door', {'facing': 'north', 'half': 'lower', 'hinge': 'left', 'material': 'spruce',
    'open': 'false', 'powered': 'false'}), ('trapdoor', {'facing': 'east', 'half': 'bottom', 'material': 'spruce',
    'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'west', 'half': 'bottom', 'material': 'spruce',
    'open': 'true', 'powered': 'false'}), ('wall', {'east': 'none', 'material': 'stone_brick', 'north': 'none',
    'south': 'tall', 'up': 'true', 'west': 'none'}), ('glass_pane', {'east': 'true', 'north': 'false', 'south':
    'false', 'west': 'true'}), ('glass_pane', {'east': 'false', 'north': 'true', 'south': 'true', 'west': 'false'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    ('candle', {'candles': '1', 'color': 'default', 'lit': 'true'}), ('door', {'facing': 'north', 'half': 'upper',
    'hinge': 'right', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('door', {'facing': 'north',
    'half': 'upper', 'hinge': 'left', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('lantern',
    {'hanging': 'true', 'material': 'iron'}), ('stairs', {'facing': 'east', 'half': 'top', 'material':
    'stone_brick', 'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'stone_brick',
    'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'outer_left'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'outer_right'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west':
    'true'}), ('fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    ('fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    ('stairs', {'facing': 'west', 'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('stairs',
    {'facing': 'east', 'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}), ('planks', {'material':
    'dark_oak'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}),
    ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('trapdoor',
    {'facing': 'south', 'half': 'top', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('wood',
    {'axis': 'x', 'material': 'dark_oak', 'stripped': 'true'}), ('wood', {'axis': 'z', 'material': 'dark_oak',
    'stripped': 'true'}), ('planks', {'material': 'spruce'}), ('trapdoor', {'facing': 'east', 'half': 'top',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('trapdoor', {'facing': 'west', 'half': 'top',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('wood', {'axis': 'y', 'material': 'dark_oak',
    'stripped': 'true'}), ('trapdoor', {'facing': 'north', 'half': 'top', 'material': 'spruce', 'open': 'false',
    'powered': 'false'}), ('trapdoor', {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('quartz_block', {'axis': 'y'}), ('carpet', {'color': 'orange'}), ('jukebox',
    {'has_record': 'false'}), ('fence', {'east': 'false', 'material': 'dark_oak', 'north': 'true', 'south': 'false',
    'west': 'false'}), ('trapdoor', {'facing': 'east', 'half': 'top', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('fence', {'east': 'false', 'material': 'dark_oak', 'north': 'true', 'south': 'true',
    'west': 'false'}), ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('ladder', {'facing': 'east'}), ('fence', {'east': 'true', 'material': 'dark_oak',
    'north': 'false', 'south': 'false', 'west': 'true'}), ('fence', {'east': 'true', 'material': 'dark_oak',
    'north': 'false', 'south': 'true', 'west': 'false'}), ('chiseled_bookshelf', {'facing': 'west',
    'slot_0_occupied': 'false', 'slot_1_occupied': 'false', 'slot_2_occupied': 'false', 'slot_3_occupied': 'false',
    'slot_4_occupied': 'false', 'slot_5_occupied': 'false'}), ('chiseled_bookshelf', {'facing': 'south',
    'slot_0_occupied': 'false', 'slot_1_occupied': 'false', 'slot_2_occupied': 'false', 'slot_3_occupied': 'false',
    'slot_4_occupied': 'false', 'slot_5_occupied': 'false'}), ('flower_pot', {'plant': 'blue_orchid', 'update':
    'false'}), ('candle', {'candles': '2', 'color': 'default', 'lit': 'true'}), ('flower_pot', {'plant':
    'torchflower', 'update': 'false'}), ('end_rod', {'facing': 'up'}), ('trapdoor', {'facing': 'north', 'half':
    'top', 'material': 'spruce', 'open': 'true', 'powered': 'false'}), ('chain', {'axis': 'y', 'material': 'iron'}),
    ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('bookshelf',
    {}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'oak', 'shape': 'straight'}), ('carpet',
    {'color': 'blue'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'brick', 'shape':
    'outer_right'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'brick', 'shape': 'straight'}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'brick', 'shape': 'straight'}), ('campfire',
    {'facing': 'west', 'lit': 'true', 'signal_fire': 'false'}), ('bed', {'color': 'light_blue', 'facing': 'north',
    'occupied': 'false', 'part': 'foot'}), ('bed', {'color': 'light_blue', 'facing': 'north', 'occupied': 'false',
    'part': 'head'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'brick', 'shape': 'outer_left'}),
    ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'brick', 'shape': 'straight'}), ('candle',
    {'candles': '3', 'color': 'default', 'lit': 'true'}), ('brewing_stand', {'has_bottle_0': 'true', 'has_bottle_1':
    'false', 'has_bottle_2': 'true'}), ('lantern', {'hanging': 'false', 'material': 'iron'}), ('brick_block', {}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'inner_left'}), ('stairs',
    {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'inner_right'}), ('slab', {'material':
    'dark_oak', 'type': 'bottom'}),
)

_RUN = (
    (7, 8, 2, -1, 3), (7, 8, 3, -1, 3), (7, 8, 4, -1, 3), (3, 12, 5, -1, 0), (3, 12, 6, -1, 0), (3, 12, 7, -1, 0),
    (3, 12, 8, -1, 0), (3, 12, 9, -1, 0), (3, 12, 10, -1, 0), (3, 12, 11, -1, 0), (3, 12, 12, -1, 0), (3, 12, 13,
    -1, 0), (3, 12, 14, -1, 0), (3, 12, 15, -1, 0), (6, 6, 4, 0, 29), (9, 9, 4, 0, 29), (10, 10, 4, 0, 28), (11, 12,
    4, 0, 23), (13, 13, 4, 0, 27), (3, 6, 5, 0, 0), (7, 7, 5, 0, 26), (8, 8, 5, 0, 25), (9, 12, 5, 0, 0), (3, 3, 6,
    0, 5), (12, 12, 6, 0, 5), (3, 3, 7, 0, 5), (12, 12, 7, 0, 5), (3, 3, 8, 0, 5), (4, 4, 8, 0, 24), (10, 11, 8, 0,
    23), (12, 12, 8, 0, 5), (3, 3, 9, 0, 5), (4, 4, 9, 0, 22), (10, 11, 9, 0, 21), (12, 12, 9, 0, 5), (3, 3, 10, 0,
    5), (4, 4, 10, 0, 21), (12, 12, 10, 0, 5), (3, 3, 11, 0, 5), (4, 4, 11, 0, 20), (11, 11, 11, 0, 6), (12, 12, 11,
    0, 5), (3, 3, 12, 0, 5), (4, 4, 12, 0, 16), (11, 11, 12, 0, 6), (12, 12, 12, 0, 5), (3, 3, 13, 0, 5), (12, 12,
    13, 0, 5), (3, 3, 14, 0, 5), (4, 4, 14, 0, 9), (7, 8, 14, 0, 8), (10, 10, 14, 0, 7), (11, 11, 14, 0, 6), (12,
    12, 14, 0, 5), (3, 6, 15, 0, 0), (7, 8, 15, 0, 4), (9, 12, 15, 0, 0), (6, 6, 4, 1, 29), (9, 9, 4, 1, 29), (3, 3,
    5, 1, 0), (4, 4, 5, 1, 4), (5, 5, 5, 1, 30), (6, 6, 5, 1, 0), (7, 7, 5, 1, 35), (8, 8, 5, 1, 34), (9, 9, 5, 1,
    0), (10, 10, 5, 1, 30), (11, 11, 5, 1, 4), (12, 12, 5, 1, 0), (3, 3, 6, 1, 0), (12, 12, 6, 1, 0), (3, 3, 7, 1,
    31), (12, 12, 7, 1, 31), (3, 3, 8, 1, 0), (12, 12, 8, 1, 0), (3, 3, 9, 1, 0), (10, 11, 9, 1, 23), (12, 12, 9, 1,
    0), (3, 3, 10, 1, 5), (4, 4, 10, 1, 33), (10, 11, 10, 1, 21), (12, 12, 10, 1, 5), (3, 3, 11, 1, 5), (12, 12, 11,
    1, 5), (3, 3, 12, 1, 5), (11, 11, 12, 1, 6), (12, 12, 12, 1, 5), (3, 3, 13, 1, 31), (12, 12, 13, 1, 31), (3, 3,
    14, 1, 0), (7, 8, 14, 1, 8), (10, 10, 14, 1, 7), (12, 12, 14, 1, 0), (3, 3, 15, 1, 0), (4, 5, 15, 1, 4), (6, 6,
    15, 1, 30), (7, 8, 15, 1, 4), (9, 9, 15, 1, 30), (10, 11, 15, 1, 4), (12, 12, 15, 1, 0), (6, 6, 4, 2, 41), (7,
    8, 4, 2, 40), (9, 9, 4, 2, 39), (3, 3, 5, 2, 0), (4, 4, 5, 2, 4), (5, 5, 5, 2, 30), (6, 6, 5, 2, 0), (7, 7, 5,
    2, 38), (8, 8, 5, 2, 37), (9, 9, 5, 2, 0), (10, 10, 5, 2, 30), (11, 11, 5, 2, 4), (12, 12, 5, 2, 0), (3, 3, 6,
    2, 0), (12, 12, 6, 2, 0), (3, 3, 7, 2, 31), (12, 12, 7, 2, 31), (3, 3, 8, 2, 4), (12, 12, 8, 2, 4), (3, 3, 9, 2,
    4), (12, 12, 9, 2, 4), (3, 3, 10, 2, 5), (10, 11, 10, 2, 23), (12, 12, 10, 2, 5), (3, 3, 11, 2, 5), (10, 11, 11,
    2, 21), (12, 12, 11, 2, 5), (3, 3, 12, 2, 5), (12, 12, 12, 2, 5), (3, 3, 13, 2, 31), (12, 12, 13, 2, 31), (3, 3,
    14, 2, 0), (12, 12, 14, 2, 0), (3, 4, 15, 2, 0), (5, 5, 15, 2, 5), (6, 6, 15, 2, 30), (7, 8, 15, 2, 5), (9, 9,
    15, 2, 30), (10, 10, 15, 2, 5), (11, 12, 15, 2, 0), (3, 3, 5, 3, 0), (4, 11, 5, 3, 4), (12, 12, 5, 3, 0), (3, 3,
    6, 3, 4), (12, 12, 6, 3, 4), (3, 3, 7, 3, 4), (12, 12, 7, 3, 4), (3, 3, 8, 3, 4), (6, 6, 8, 3, 36), (12, 12, 8,
    3, 4), (3, 3, 9, 3, 4), (12, 12, 9, 3, 4), (3, 3, 10, 3, 5), (9, 9, 10, 3, 36), (12, 12, 10, 3, 5), (3, 3, 11,
    3, 5), (10, 11, 11, 3, 23), (12, 12, 11, 3, 5), (3, 3, 12, 3, 5), (6, 6, 12, 3, 36), (10, 11, 12, 3, 21), (12,
    12, 12, 3, 5), (3, 3, 13, 3, 4), (12, 12, 13, 3, 4), (3, 3, 14, 3, 4), (12, 12, 14, 3, 4), (3, 4, 15, 3, 0), (5,
    11, 15, 3, 5), (12, 12, 15, 3, 0), (3, 3, 4, 4, 16), (12, 12, 4, 4, 16), (2, 2, 5, 4, 46), (3, 3, 5, 4, 0), (4,
    4, 5, 4, 4), (5, 10, 5, 4, 0), (11, 11, 5, 4, 4), (12, 12, 5, 4, 0), (13, 13, 5, 4, 45), (3, 3, 6, 4, 4), (6, 6,
    6, 4, 47), (9, 9, 6, 4, 47), (12, 12, 6, 4, 4), (3, 3, 7, 4, 0), (6, 6, 7, 4, 47), (9, 9, 7, 4, 47), (12, 12, 7,
    4, 0), (3, 3, 8, 4, 0), (6, 6, 8, 4, 47), (9, 9, 8, 4, 47), (12, 12, 8, 4, 0), (3, 3, 9, 4, 0), (6, 6, 9, 4,
    47), (9, 9, 9, 4, 47), (12, 12, 9, 4, 0), (2, 2, 10, 4, 46), (3, 3, 10, 4, 0), (6, 6, 10, 4, 47), (9, 9, 10, 4,
    47), (12, 12, 10, 4, 0), (13, 13, 10, 4, 45), (3, 3, 11, 4, 0), (6, 6, 11, 4, 47), (9, 9, 11, 4, 47), (12, 12,
    11, 4, 0), (3, 3, 12, 4, 0), (6, 6, 12, 4, 47), (9, 9, 12, 4, 47), (10, 11, 12, 4, 23), (12, 12, 12, 4, 0), (3,
    3, 13, 4, 0), (6, 6, 13, 4, 47), (9, 9, 13, 4, 47), (10, 11, 13, 4, 21), (12, 12, 13, 4, 0), (3, 3, 14, 4, 0),
    (6, 6, 14, 4, 47), (9, 9, 14, 4, 47), (12, 12, 14, 4, 0), (2, 2, 15, 4, 46), (3, 4, 15, 4, 0), (5, 6, 15, 4, 5),
    (7, 7, 15, 4, 0), (8, 8, 15, 4, 5), (9, 12, 15, 4, 0), (13, 13, 15, 4, 45), (3, 3, 16, 4, 21), (12, 12, 16, 4,
    21), (5, 6, 3, 5, 57), (9, 10, 3, 5, 57), (2, 12, 4, 5, 51), (13, 13, 4, 5, 52), (2, 2, 5, 5, 56), (3, 12, 5, 5,
    53), (13, 13, 5, 5, 52), (2, 2, 6, 5, 52), (3, 12, 6, 5, 53), (13, 13, 6, 5, 52), (1, 1, 7, 5, 55), (2, 2, 7, 5,
    52), (3, 12, 7, 5, 53), (13, 13, 7, 5, 52), (14, 14, 7, 5, 54), (1, 1, 8, 5, 55), (2, 2, 8, 5, 52), (3, 12, 8,
    5, 53), (13, 13, 8, 5, 52), (14, 14, 8, 5, 54), (2, 2, 9, 5, 52), (3, 12, 9, 5, 53), (13, 13, 9, 5, 52), (2, 2,
    10, 5, 52), (3, 9, 10, 5, 53), (12, 12, 10, 5, 53), (13, 13, 10, 5, 52), (2, 2, 11, 5, 52), (3, 9, 11, 5, 53),
    (12, 12, 11, 5, 53), (13, 13, 11, 5, 52), (1, 1, 12, 5, 55), (2, 2, 12, 5, 52), (3, 9, 12, 5, 53), (12, 12, 12,
    5, 53), (13, 13, 12, 5, 52), (14, 14, 12, 5, 54), (1, 1, 13, 5, 55), (2, 2, 13, 5, 52), (3, 9, 13, 5, 53), (10,
    11, 13, 5, 23), (12, 12, 13, 5, 53), (13, 13, 13, 5, 52), (14, 14, 13, 5, 54), (2, 2, 14, 5, 52), (3, 12, 14, 5,
    53), (13, 13, 14, 5, 52), (2, 2, 15, 5, 52), (3, 12, 15, 5, 53), (13, 13, 15, 5, 52), (2, 2, 16, 5, 52), (3, 13,
    16, 5, 51), (5, 6, 17, 5, 50), (9, 10, 17, 5, 50), (5, 6, 2, 6, 65), (9, 10, 2, 6, 65), (4, 4, 3, 6, 28), (5, 6,
    3, 6, 1), (7, 7, 3, 6, 27), (8, 8, 3, 6, 28), (9, 10, 3, 6, 1), (11, 11, 3, 6, 27), (2, 2, 4, 6, 56), (3, 12, 4,
    6, 59), (13, 13, 4, 6, 56), (2, 2, 5, 6, 59), (7, 7, 5, 6, 45), (8, 8, 5, 6, 46), (11, 11, 5, 6, 70), (12, 12,
    5, 6, 69), (13, 13, 5, 6, 59), (1, 1, 6, 6, 65), (2, 2, 6, 6, 59), (7, 8, 6, 6, 60), (12, 12, 6, 6, 69), (13,
    13, 6, 6, 59), (14, 14, 6, 6, 65), (0, 0, 7, 6, 28), (1, 1, 7, 6, 1), (2, 2, 7, 6, 59), (7, 8, 7, 6, 60), (13,
    13, 7, 6, 59), (14, 14, 7, 6, 1), (15, 15, 7, 6, 27), (0, 0, 8, 6, 28), (1, 1, 8, 6, 1), (2, 2, 8, 6, 59), (7,
    8, 8, 6, 60), (13, 13, 8, 6, 59), (14, 14, 8, 6, 1), (15, 15, 8, 6, 27), (1, 1, 9, 6, 58), (2, 2, 9, 6, 59), (7,
    8, 9, 6, 60), (9, 9, 9, 6, 68), (10, 11, 9, 6, 67), (12, 12, 9, 6, 47), (13, 13, 9, 6, 59), (14, 14, 9, 6, 58),
    (2, 2, 10, 6, 56), (3, 3, 10, 6, 66), (4, 8, 10, 6, 60), (9, 9, 10, 6, 64), (12, 12, 10, 6, 47), (13, 13, 10, 6,
    56), (1, 1, 11, 6, 65), (2, 2, 11, 6, 59), (7, 8, 11, 6, 60), (9, 9, 11, 6, 64), (12, 12, 11, 6, 47), (13, 13,
    11, 6, 59), (14, 14, 11, 6, 65), (0, 0, 12, 6, 28), (1, 1, 12, 6, 1), (2, 2, 12, 6, 59), (7, 8, 12, 6, 60), (9,
    9, 12, 6, 64), (12, 12, 12, 6, 47), (13, 13, 12, 6, 59), (14, 14, 12, 6, 1), (15, 15, 12, 6, 63), (0, 0, 13, 6,
    28), (1, 1, 13, 6, 1), (2, 2, 13, 6, 59), (7, 8, 13, 6, 60), (9, 9, 13, 6, 62), (12, 12, 13, 6, 47), (13, 13,
    13, 6, 59), (14, 14, 13, 6, 1), (15, 15, 13, 6, 27), (1, 1, 14, 6, 58), (2, 2, 14, 6, 59), (7, 11, 14, 6, 60),
    (12, 12, 14, 6, 47), (13, 13, 14, 6, 59), (14, 14, 14, 6, 58), (2, 2, 15, 6, 59), (3, 3, 15, 6, 61), (7, 11, 15,
    6, 60), (12, 12, 15, 6, 47), (13, 13, 15, 6, 59), (2, 2, 16, 6, 56), (3, 12, 16, 6, 59), (13, 13, 16, 6, 56),
    (4, 4, 17, 6, 28), (5, 6, 17, 6, 1), (7, 7, 17, 6, 27), (8, 8, 17, 6, 28), (9, 10, 17, 6, 1), (11, 11, 17, 6,
    27), (5, 6, 18, 6, 58), (9, 10, 18, 6, 58), (4, 4, 3, 7, 75), (7, 7, 3, 7, 75), (8, 8, 3, 7, 65), (11, 11, 3, 7,
    65), (2, 2, 4, 7, 56), (3, 4, 4, 7, 59), (5, 6, 4, 7, 30), (7, 8, 4, 7, 59), (9, 10, 4, 7, 30), (11, 12, 4, 7,
    59), (13, 13, 4, 7, 56), (2, 2, 5, 7, 59), (7, 7, 5, 7, 74), (8, 8, 5, 7, 72), (12, 12, 5, 7, 69), (13, 13, 5,
    7, 59), (1, 1, 6, 7, 28), (2, 2, 6, 7, 59), (13, 13, 6, 7, 59), (14, 14, 6, 7, 27), (2, 2, 7, 7, 31), (13, 13,
    7, 7, 31), (2, 2, 8, 7, 31), (13, 13, 8, 7, 31), (1, 1, 9, 7, 28), (2, 2, 9, 7, 59), (13, 13, 9, 7, 59), (14,
    14, 9, 7, 27), (2, 2, 10, 7, 56), (3, 3, 10, 7, 66), (12, 12, 10, 7, 73), (13, 13, 10, 7, 56), (1, 1, 11, 7,
    28), (2, 2, 11, 7, 59), (12, 12, 11, 7, 72), (13, 13, 11, 7, 59), (14, 14, 11, 7, 27), (2, 2, 12, 7, 31), (13,
    13, 12, 7, 31), (2, 2, 13, 7, 31), (13, 13, 13, 7, 31), (1, 1, 14, 7, 28), (2, 2, 14, 7, 59), (12, 12, 14, 7,
    71), (13, 13, 14, 7, 59), (14, 14, 14, 7, 27), (2, 2, 15, 7, 59), (13, 13, 15, 7, 59), (2, 2, 16, 7, 56), (3, 4,
    16, 7, 59), (5, 6, 16, 7, 30), (7, 8, 16, 7, 59), (9, 10, 16, 7, 30), (11, 12, 16, 7, 59), (13, 13, 16, 7, 56),
    (4, 4, 17, 7, 58), (7, 8, 17, 7, 58), (11, 11, 17, 7, 58), (4, 4, 3, 8, 65), (7, 8, 3, 8, 65), (11, 11, 3, 8,
    65), (2, 2, 4, 8, 56), (3, 4, 4, 8, 59), (5, 6, 4, 8, 30), (7, 8, 4, 8, 59), (9, 10, 4, 8, 30), (11, 12, 4, 8,
    59), (13, 13, 4, 8, 56), (2, 2, 5, 8, 59), (13, 13, 5, 8, 59), (1, 1, 6, 8, 28), (2, 2, 6, 8, 59), (13, 13, 6,
    8, 59), (14, 14, 6, 8, 27), (2, 2, 7, 8, 31), (13, 13, 7, 8, 31), (2, 2, 8, 8, 31), (13, 13, 8, 8, 31), (1, 1,
    9, 8, 28), (2, 2, 9, 8, 59), (13, 13, 9, 8, 59), (14, 14, 9, 8, 27), (2, 2, 10, 8, 56), (3, 3, 10, 8, 66), (13,
    13, 10, 8, 56), (1, 1, 11, 8, 28), (2, 2, 11, 8, 59), (13, 13, 11, 8, 59), (14, 14, 11, 8, 27), (2, 2, 12, 8,
    31), (13, 13, 12, 8, 31), (2, 2, 13, 8, 31), (13, 13, 13, 8, 31), (1, 1, 14, 8, 28), (2, 2, 14, 8, 59), (13, 13,
    14, 8, 59), (14, 14, 14, 8, 27), (2, 2, 15, 8, 59), (3, 3, 15, 8, 36), (13, 13, 15, 8, 59), (2, 2, 16, 8, 56),
    (3, 4, 16, 8, 59), (5, 6, 16, 8, 30), (7, 8, 16, 8, 59), (9, 10, 16, 8, 30), (11, 12, 16, 8, 59), (13, 13, 16,
    8, 56), (4, 4, 17, 8, 58), (7, 8, 17, 8, 58), (11, 11, 17, 8, 58), (2, 2, 4, 9, 56), (3, 12, 4, 9, 59), (13, 13,
    4, 9, 56), (2, 2, 5, 9, 59), (13, 13, 5, 9, 59), (2, 2, 6, 9, 59), (13, 13, 6, 9, 59), (2, 2, 7, 9, 59), (13,
    13, 7, 9, 59), (2, 2, 8, 9, 59), (13, 13, 8, 9, 59), (2, 2, 9, 9, 59), (13, 13, 9, 9, 59), (2, 2, 10, 9, 56),
    (3, 3, 10, 9, 66), (4, 4, 10, 9, 36), (11, 11, 10, 9, 36), (13, 13, 10, 9, 56), (2, 2, 11, 9, 59), (13, 13, 11,
    9, 59), (2, 2, 12, 9, 59), (13, 13, 12, 9, 59), (2, 2, 13, 9, 59), (13, 13, 13, 9, 59), (2, 2, 14, 9, 59), (13,
    13, 14, 9, 59), (2, 2, 15, 9, 59), (3, 3, 15, 9, 76), (13, 13, 15, 9, 59), (2, 2, 16, 9, 56), (3, 12, 16, 9,
    59), (13, 13, 16, 9, 56), (1, 14, 3, 10, 23), (2, 12, 4, 10, 51), (13, 13, 4, 10, 56), (2, 2, 5, 10, 52), (3,
    12, 5, 10, 53), (13, 13, 5, 10, 52), (2, 2, 6, 10, 52), (3, 12, 6, 10, 53), (13, 13, 6, 10, 52), (2, 2, 7, 10,
    52), (3, 12, 7, 10, 53), (13, 13, 7, 10, 52), (2, 2, 8, 10, 52), (3, 12, 8, 10, 53), (13, 13, 8, 10, 52), (2, 2,
    9, 10, 52), (3, 12, 9, 10, 53), (13, 13, 9, 10, 52), (2, 2, 10, 10, 52), (3, 3, 10, 10, 66), (4, 12, 10, 10,
    53), (13, 13, 10, 10, 52), (2, 2, 11, 10, 52), (3, 12, 11, 10, 53), (13, 13, 11, 10, 52), (2, 2, 12, 10, 52),
    (3, 12, 12, 10, 53), (13, 13, 12, 10, 52), (2, 2, 13, 10, 52), (3, 12, 13, 10, 53), (13, 13, 13, 10, 52), (2, 2,
    14, 10, 52), (3, 12, 14, 10, 53), (13, 13, 14, 10, 52), (2, 2, 15, 10, 52), (3, 12, 15, 10, 53), (13, 13, 15,
    10, 52), (2, 2, 16, 10, 56), (3, 12, 16, 10, 51), (13, 13, 16, 10, 52), (1, 14, 17, 10, 77), (1, 14, 4, 11, 23),
    (2, 2, 5, 11, 59), (3, 5, 5, 11, 47), (6, 9, 5, 11, 52), (10, 12, 5, 11, 47), (13, 13, 5, 11, 59), (2, 2, 6, 11,
    59), (3, 3, 6, 11, 88), (4, 4, 6, 11, 87), (6, 6, 6, 11, 21), (7, 8, 6, 11, 86), (9, 9, 6, 11, 21), (12, 12, 6,
    11, 78), (13, 13, 6, 11, 59), (2, 2, 7, 11, 59), (3, 3, 7, 11, 84), (4, 4, 7, 11, 83), (7, 8, 7, 11, 85), (12,
    12, 7, 11, 78), (13, 13, 7, 11, 59), (2, 2, 8, 11, 59), (3, 3, 8, 11, 84), (4, 4, 8, 11, 83), (12, 12, 8, 11,
    78), (13, 13, 8, 11, 59), (2, 2, 9, 11, 56), (3, 3, 9, 11, 82), (4, 4, 9, 11, 81), (12, 12, 9, 11, 78), (13, 13,
    9, 11, 56), (2, 2, 10, 11, 56), (12, 12, 10, 11, 78), (13, 13, 10, 11, 56), (2, 2, 11, 11, 56), (4, 6, 11, 11,
    80), (12, 12, 11, 11, 78), (13, 13, 11, 11, 56), (2, 2, 12, 11, 59), (3, 3, 12, 11, 21), (4, 6, 12, 11, 80),
    (12, 12, 12, 11, 78), (13, 13, 12, 11, 59), (2, 2, 13, 11, 59), (3, 3, 13, 11, 16), (4, 6, 13, 11, 80), (12, 12,
    13, 11, 78), (13, 13, 13, 11, 59), (2, 2, 14, 11, 59), (4, 6, 14, 11, 80), (8, 10, 14, 11, 79), (12, 12, 14, 11,
    78), (13, 13, 14, 11, 59), (2, 2, 15, 11, 59), (3, 12, 15, 11, 47), (13, 13, 15, 11, 59), (1, 14, 16, 11, 77),
    (1, 5, 5, 12, 23), (6, 6, 5, 12, 51), (7, 8, 5, 12, 30), (9, 9, 5, 12, 51), (10, 14, 5, 12, 23), (2, 2, 6, 12,
    59), (9, 9, 6, 12, 91), (12, 12, 6, 12, 78), (13, 13, 6, 12, 59), (2, 2, 7, 12, 59), (12, 12, 7, 12, 78), (13,
    13, 7, 12, 59), (2, 2, 8, 12, 56), (12, 12, 8, 12, 78), (13, 13, 8, 12, 56), (2, 2, 9, 12, 59), (12, 12, 9, 12,
    78), (13, 13, 9, 12, 59), (2, 2, 10, 12, 56), (12, 12, 10, 12, 78), (13, 13, 10, 12, 56), (2, 2, 11, 12, 59),
    (12, 12, 11, 12, 78), (13, 13, 11, 12, 59), (2, 2, 12, 12, 56), (3, 3, 12, 12, 90), (12, 12, 12, 12, 78), (13,
    13, 12, 12, 56), (2, 2, 13, 12, 59), (3, 3, 13, 12, 89), (12, 12, 13, 12, 78), (13, 13, 13, 12, 59), (2, 2, 14,
    12, 59), (12, 12, 14, 12, 78), (13, 13, 14, 12, 59), (1, 14, 15, 12, 77), (6, 6, 5, 13, 56), (7, 8, 5, 13, 30),
    (9, 9, 5, 13, 56), (1, 5, 6, 13, 23), (6, 6, 6, 13, 51), (9, 9, 6, 13, 51), (10, 14, 6, 13, 23), (2, 2, 7, 13,
    56), (3, 3, 7, 13, 92), (13, 13, 7, 13, 56), (2, 2, 8, 13, 59), (3, 3, 8, 13, 92), (12, 12, 8, 13, 72), (13, 13,
    8, 13, 59), (2, 2, 9, 13, 59), (13, 13, 9, 13, 59), (2, 2, 10, 13, 56), (13, 13, 10, 13, 56), (2, 2, 11, 13,
    59), (12, 12, 11, 13, 33), (13, 13, 11, 13, 59), (2, 2, 12, 13, 59), (13, 13, 12, 13, 59), (2, 2, 13, 13, 56),
    (13, 13, 13, 13, 56), (1, 14, 14, 13, 77), (6, 6, 4, 14, 49), (9, 9, 4, 14, 48), (6, 6, 5, 14, 49), (7, 8, 5,
    14, 51), (9, 9, 5, 14, 48), (6, 6, 6, 14, 49), (9, 9, 6, 14, 48), (1, 2, 7, 14, 23), (3, 3, 7, 14, 92), (4, 5,
    7, 14, 23), (6, 6, 7, 14, 94), (9, 9, 7, 14, 93), (10, 14, 7, 14, 23), (2, 2, 8, 14, 56), (3, 3, 8, 14, 92),
    (13, 13, 8, 14, 56), (2, 2, 9, 14, 56), (13, 13, 9, 14, 56), (2, 2, 10, 14, 56), (5, 5, 10, 14, 36), (10, 10,
    10, 14, 36), (13, 13, 10, 14, 56), (2, 2, 11, 14, 56), (13, 13, 11, 14, 56), (2, 2, 12, 14, 56), (13, 13, 12,
    14, 56), (1, 14, 13, 14, 77), (7, 7, 4, 15, 49), (8, 8, 4, 15, 48), (7, 7, 5, 15, 49), (8, 8, 5, 15, 48), (7, 7,
    6, 15, 49), (8, 8, 6, 15, 48), (3, 3, 7, 15, 92), (7, 7, 7, 15, 49), (8, 8, 7, 15, 48), (1, 2, 8, 15, 23), (3,
    3, 8, 15, 92), (4, 6, 8, 15, 23), (7, 7, 8, 15, 94), (8, 8, 8, 15, 93), (9, 14, 8, 15, 23), (2, 2, 9, 15, 59),
    (13, 13, 9, 15, 59), (2, 2, 10, 15, 56), (5, 5, 10, 15, 76), (10, 10, 10, 15, 76), (13, 13, 10, 15, 56), (2, 2,
    11, 15, 59), (13, 13, 11, 15, 59), (1, 14, 12, 15, 77), (3, 3, 7, 16, 92), (3, 3, 8, 16, 82), (1, 14, 9, 16,
    23), (2, 2, 10, 16, 56), (3, 12, 10, 16, 47), (13, 13, 10, 16, 56), (1, 14, 11, 16, 77), (3, 3, 7, 17, 92), (1,
    14, 10, 17, 95), (3, 3, 6, 18, 65), (2, 2, 7, 18, 28), (3, 3, 7, 18, 84), (4, 4, 7, 18, 27), (3, 3, 8, 18, 58),
)

_RUN_POZZO = (
    (9, 13, 1, -1, 3), (9, 14, 2, -1, 3), (13, 15, 3, -1, 3), (11, 12, 4, -1, 1), (14, 15, 4, -1, 3), (15, 16, 5,
    -1, 2), (15, 16, 6, -1, 2), (15, 17, 7, -1, 2), (16, 17, 8, -1, 2), (15, 16, 9, -1, 2), (15, 16, 10, -1, 2),
    (15, 17, 11, -1, 1), (15, 17, 12, -1, 1), (15, 17, 13, -1, 1), (15, 15, 11, 0, 19), (16, 16, 11, 0, 18), (17,
    17, 11, 0, 17), (15, 15, 12, 0, 15), (16, 16, 12, 0, 14), (17, 17, 12, 0, 13), (15, 15, 13, 0, 12), (16, 16, 13,
    0, 11), (17, 17, 13, 0, 10), (15, 15, 12, 1, 32), (17, 17, 12, 1, 32), (15, 15, 12, 2, 32), (16, 16, 12, 2, 36),
    (17, 17, 12, 2, 32), (15, 15, 12, 3, 44), (16, 16, 12, 3, 43), (17, 17, 12, 3, 42), (15, 15, 11, 4, 49), (16,
    16, 11, 4, 20), (17, 17, 11, 4, 48), (15, 15, 12, 4, 49), (16, 16, 12, 4, 20), (17, 17, 12, 4, 48), (15, 15, 13,
    4, 49), (16, 16, 13, 4, 20), (17, 17, 13, 4, 48),
)

_RUN_FRONTE = (
    (4, 4, 0, -1, 1), (7, 8, 0, -1, 3), (7, 8, 1, -1, 3),
)


def _misura(ed):
    """("intera" | "casa", quarti, mondo) per il lotto di `ed`, o None se il lotto e' troppo piccolo."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    lungo = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    fondo = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    if lungo >= LOTTO_INTERO[0] and fondo >= LOTTO_INTERO[1]:
        misura, largo, dv = "intera", LOTTO_INTERO[0], 0
    elif lungo >= LOTTO_CASA[0] and fondo >= LOTTO_CASA[1]:
        misura, largo, dv = "casa", LOTTO_CASA[0], -2      # senza il giardino davanti: la casa arriva al bordo
    else:
        return None
    u0 = (lungo - largo) // 2

    def mondo(u: int, v: int) -> tuple[int, int]:
        a, v = u0 + u, v + dv
        if ed.porta == NORD:
            return x0 + a, z0 + v
        if ed.porta == EST:
            return x1 - v, z0 + a
        if ed.porta == SUD:
            return x1 - a, z1 - v
        return x0 + v, z1 - a

    return misura, {NORD: 0, EST: 1, SUD: 2, OVEST: 3}[ed.porta], mondo


def misura(ed) -> str:
    """"intera", "casa" o "" (lotto troppo piccolo: resta la casa parametrica)."""
    m = _misura(ed)
    return m[0] if m else ""


def posa_graticcio(posa, tav, ed) -> bool:
    """Posa la casa nel lotto di `ed`; falso se il lotto e' troppo piccolo (resta la casa parametrica)."""
    m = _misura(ed)
    if m is None:
        return False
    quale, quarti, mondo = m
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    largo, fondo = LOTTO_INTERO if quale == "intera" else LOTTO_CASA
    dv = 0 if quale == "intera" else 2
    erba = tav.b("grass_block", snowy="false")
    for u in range(largo):
        for v in range(fondo):
            gx, gz = mondo(u, v + dv)
            posa(gx, ed.base - 1, gz, erba)
    pezzi = _RUN + (_RUN_POZZO + _RUN_FRONTE if quale == "intera" else ())
    for ua, ub, v, yy, k in pezzi:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    return True


def manichini(ed) -> list:
    """Il manichino con l'armatura d'oro al piano alto (entita'); vuoto se non c'e' la casa disegnata."""
    from .torri import Manichino

    if getattr(ed, "tipologia", "") != "graticcio":
        return []
    m = _misura(ed)
    if m is None:
        return []
    _, quarti, mondo = m
    u, yy, v, rot, pezzi = _MANICHINO
    gx, gz = mondo(u, v)
    return [Manichino(x=gx + 0.5, y=float(ed.base + yy), z=gz + 0.5, rotazione=(rot + 90.0 * quarti) % 360.0,
                      seme=ed.seme * 11 + 5, pezzi=pezzi)]
