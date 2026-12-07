"""Il palazzo patrizio del concept, come l'ha rifatto Alessio in gioco il 2026-12-07 (docs/concept/patrizio).

E' un disegno a mano di 15 x 13, non si stira: lo zoccolo di mattoni di pietra con i gradini tutt'attorno, il colonnato
di quarzo sui quattro lati con catene e lanterne, il corpo di arenaria, il piano nobile con i balconi di ferro e le
persiane, la cornice e il tetto a gradoni con il comignolo; davanti il vialetto di mattoni. La fontana non c'e' piu'.
La facciata (il lato v = 0, quello del vialetto) guarda la strada (`ed.porta`); in un lotto piu' piccolo resta il palazzo
parametrico di prima, e in citta' il palazzo si sceglie solo nei lotti della misura giusta (`edifici.scegli_tipologia`).

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la facciata a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (il suolo sta a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 15, 13

_BLOCCHI = (
    ('dirt', {}), ('stone_bricks', {'variant': 'normal'}), ('stairs', {'facing': 'north', 'half': 'bottom',
    'material': 'stone_brick', 'shape': 'straight'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material':
    'stone_brick', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'stone_brick',
    'shape': 'straight'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'quartz', 'shape': 'straight'}),
    ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'quartz', 'shape': 'straight'}), ('door', {'facing':
    'south', 'half': 'lower', 'hinge': 'right', 'material': 'dark_oak', 'open': 'true', 'powered': 'false'}),
    ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
    ('carpet', {'color': 'brown'}), ('quartz_block', {'axis': 'y'}), ('sandstone', {'variant': 'chiseled'}),
    ('sandstone', {'variant': 'smooth'}), ('door', {'facing': 'south', 'half': 'upper', 'hinge': 'right',
    'material': 'dark_oak', 'open': 'true', 'powered': 'false'}), ('sandstone', {'variant': 'cut'}), ('lantern',
    {'hanging': 'true', 'material': 'iron'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material':
    'dark_oak', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'quartz', 'shape':
    'straight'}), ('slab', {'material': 'quartz', 'type': 'top'}), ('stairs', {'facing': 'south', 'half': 'top',
    'material': 'quartz', 'shape': 'straight'}), ('chain', {'axis': 'y', 'material': 'iron'}), ('stairs', {'facing':
    'north', 'half': 'top', 'material': 'quartz', 'shape': 'straight'}), ('bars', {'east': 'false', 'material':
    'iron', 'north': 'false', 'south': 'false', 'west': 'true'}), ('bars', {'east': 'true', 'material': 'iron',
    'north': 'false', 'south': 'false', 'west': 'true'}), ('bars', {'east': 'true', 'material': 'iron', 'north':
    'false', 'south': 'false', 'west': 'false'}), ('trapdoor', {'facing': 'south', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'south', 'half': 'top', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('bars', {'east': 'false', 'material': 'iron', 'north': 'true',
    'south': 'false', 'west': 'false'}), ('trapdoor', {'facing': 'east', 'half': 'bottom', 'material': 'spruce',
    'open': 'true', 'powered': 'false'}), ('glass_pane', {'east': 'true', 'north': 'false', 'south': 'false',
    'west': 'true'}), ('trapdoor', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('bars', {'east': 'false', 'material': 'iron', 'north': 'true', 'south': 'true', 'west':
    'false'}), ('glass_pane', {'east': 'false', 'north': 'true', 'south': 'true', 'west': 'false'}), ('campfire',
    {'facing': 'south', 'lit': 'true', 'signal_fire': 'false'}), ('bars', {'east': 'false', 'material': 'iron',
    'north': 'false', 'south': 'true', 'west': 'false'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'smooth_sandstone', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'top', 'material':
    'smooth_sandstone', 'shape': 'straight'}), ('bed', {'color': 'purple', 'facing': 'west', 'occupied': 'false',
    'part': 'foot'}), ('bed', {'color': 'purple', 'facing': 'west', 'occupied': 'false', 'part': 'head'}),
    ('trapdoor', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
    ('trapdoor', {'facing': 'north', 'half': 'top', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'false'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    ('fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    ('stairs', {'facing': 'east', 'half': 'top', 'material': 'stone_brick', 'shape': 'straight'}), ('fence',
    {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'true', 'west': 'false'}), ('stairs',
    {'facing': 'north', 'half': 'top', 'material': 'smooth_sandstone', 'shape': 'straight'}), ('stairs', {'facing':
    'west', 'half': 'top', 'material': 'smooth_sandstone', 'shape': 'straight'}), ('stairs', {'facing': 'south',
    'half': 'top', 'material': 'smooth_sandstone', 'shape': 'straight'}), ('slab', {'material': 'stone_brick',
    'type': 'bottom'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'inner_left'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'inner_left'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'outer_left'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'outer_left'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'inner_right'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'inner_right'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'inner_right'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'polished_deepslate', 'shape':
    'inner_right'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'outer_left'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'straight'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'outer_left'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'inner_left'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'stone_brick', 'shape':
    'inner_left'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'polished_deepslate', 'shape':
    'outer_right'}), ('polished_deepslate', {}), ('wall', {'east': 'tall', 'material': 'stone_brick', 'north':
    'none', 'south': 'none', 'up': 'true', 'west': 'none'}), ('stairs', {'facing': 'south', 'half': 'bottom',
    'material': 'polished_deepslate', 'shape': 'outer_right'}), ('wall', {'east': 'none', 'material': 'stone_brick',
    'north': 'none', 'south': 'tall', 'up': 'true', 'west': 'none'}), ('slab', {'material': 'polished_deepslate',
    'type': 'top'}), ('slab', {'material': 'stone_brick', 'type': 'top'}), ('stairs', {'facing': 'south', 'half':
    'bottom', 'material': 'polished_deepslate', 'shape': 'inner_right'}), ('stairs', {'facing': 'south', 'half':
    'bottom', 'material': 'polished_deepslate', 'shape': 'inner_left'}), ('slab', {'material': 'polished_granite',
    'type': 'bottom'}), ('campfire', {'facing': 'north', 'lit': 'true', 'signal_fire': 'false'}),
)

_RUN = (
    (5, 9, 0, -1, 1), (5, 9, 1, -1, 1), (1, 12, 2, -1, 1), (13, 13, 2, -1, 0), (0, 14, 3, -1, 1), (0, 14, 4, -1, 1),
    (0, 14, 5, -1, 1), (0, 14, 6, -1, 1), (0, 14, 7, -1, 1), (0, 14, 8, -1, 1), (0, 14, 9, -1, 1), (0, 14, 10, -1,
    1), (0, 0, 11, -1, 0), (1, 13, 11, -1, 1), (14, 14, 11, -1, 0), (1, 1, 12, -1, 0), (2, 12, 12, -1, 1), (13, 13,
    12, -1, 0), (1, 1, 2, 0, 1), (5, 5, 2, 0, 1), (9, 9, 2, 0, 1), (13, 13, 2, 0, 1), (0, 1, 3, 0, 1), (2, 4, 3, 0,
    5), (5, 5, 3, 0, 1), (6, 8, 3, 0, 5), (9, 9, 3, 0, 1), (10, 12, 3, 0, 5), (13, 14, 3, 0, 1), (1, 1, 4, 0, 4),
    (2, 12, 4, 0, 1), (13, 13, 4, 0, 3), (1, 1, 5, 0, 4), (2, 12, 5, 0, 1), (13, 13, 5, 0, 3), (1, 1, 6, 0, 4), (2,
    12, 6, 0, 1), (13, 13, 6, 0, 3), (0, 14, 7, 0, 1), (1, 1, 8, 0, 4), (2, 12, 8, 0, 1), (13, 13, 8, 0, 3), (1, 1,
    9, 0, 4), (2, 12, 9, 0, 1), (13, 13, 9, 0, 3), (1, 1, 10, 0, 4), (2, 12, 10, 0, 1), (13, 13, 10, 0, 3), (0, 1,
    11, 0, 1), (2, 4, 11, 0, 2), (5, 5, 11, 0, 1), (6, 8, 11, 0, 2), (9, 9, 11, 0, 1), (10, 12, 11, 0, 2), (13, 14,
    11, 0, 1), (1, 1, 12, 0, 1), (5, 5, 12, 0, 1), (9, 9, 12, 0, 1), (13, 13, 12, 0, 1), (1, 1, 3, 1, 1), (5, 5, 3,
    1, 1), (9, 9, 3, 1, 1), (13, 13, 3, 1, 1), (6, 6, 4, 1, 9), (7, 7, 4, 1, 10), (8, 8, 4, 1, 9), (3, 6, 5, 1, 1),
    (7, 7, 5, 1, 8), (8, 11, 5, 1, 1), (3, 3, 6, 1, 1), (11, 11, 6, 1, 1), (1, 1, 7, 1, 1), (3, 3, 7, 1, 1), (11,
    11, 7, 1, 1), (13, 13, 7, 1, 1), (3, 3, 8, 1, 1), (5, 5, 8, 1, 7), (6, 6, 8, 1, 6), (11, 11, 8, 1, 1), (3, 11,
    9, 1, 1), (0, 0, 11, 1, 4), (1, 1, 11, 1, 1), (5, 5, 11, 1, 1), (9, 9, 11, 1, 1), (13, 13, 11, 1, 1), (14, 14,
    11, 1, 3), (1, 1, 12, 1, 2), (5, 5, 12, 1, 2), (9, 9, 12, 1, 2), (13, 13, 12, 1, 2), (1, 1, 3, 2, 11), (5, 5, 3,
    2, 11), (9, 9, 3, 2, 11), (13, 13, 3, 2, 11), (6, 6, 4, 2, 9), (8, 8, 4, 2, 9), (3, 3, 5, 2, 12), (5, 6, 5, 2,
    13), (7, 7, 5, 2, 14), (8, 9, 5, 2, 13), (11, 11, 5, 2, 12), (3, 3, 6, 2, 13), (11, 11, 6, 2, 13), (1, 1, 7, 2,
    11), (13, 13, 7, 2, 11), (3, 3, 8, 2, 13), (6, 6, 8, 2, 7), (7, 7, 8, 2, 6), (11, 11, 8, 2, 13), (3, 3, 9, 2,
    12), (4, 10, 9, 2, 13), (11, 11, 9, 2, 12), (1, 1, 11, 2, 11), (5, 5, 11, 2, 11), (9, 9, 11, 2, 11), (13, 13,
    11, 2, 11), (1, 1, 3, 3, 11), (5, 5, 3, 3, 11), (9, 9, 3, 3, 11), (13, 13, 3, 3, 11), (6, 6, 4, 3, 16), (8, 8,
    4, 3, 16), (3, 3, 5, 3, 15), (5, 9, 5, 3, 13), (11, 11, 5, 3, 15), (3, 3, 6, 3, 13), (11, 11, 6, 3, 13), (1, 1,
    7, 3, 11), (13, 13, 7, 3, 11), (3, 3, 8, 3, 13), (7, 7, 8, 3, 7), (8, 8, 8, 3, 6), (11, 11, 8, 3, 13), (3, 3, 9,
    3, 15), (4, 10, 9, 3, 13), (11, 11, 9, 3, 15), (1, 1, 11, 3, 11), (5, 5, 11, 3, 11), (9, 9, 11, 3, 11), (13, 13,
    11, 3, 11), (1, 1, 3, 4, 11), (5, 5, 3, 4, 11), (9, 9, 3, 4, 11), (13, 13, 3, 4, 11), (3, 3, 4, 4, 16), (6, 8,
    4, 4, 17), (11, 11, 4, 4, 16), (2, 2, 5, 4, 16), (3, 3, 5, 4, 15), (4, 10, 5, 4, 13), (11, 11, 5, 4, 15), (12,
    12, 5, 4, 16), (3, 3, 6, 4, 13), (11, 11, 6, 4, 13), (1, 1, 7, 4, 11), (3, 3, 7, 4, 13), (11, 11, 7, 4, 13),
    (13, 13, 7, 4, 11), (3, 3, 8, 4, 13), (8, 8, 8, 4, 7), (9, 9, 8, 4, 6), (11, 11, 8, 4, 13), (2, 2, 9, 4, 16),
    (3, 3, 9, 4, 15), (4, 10, 9, 4, 13), (11, 11, 9, 4, 15), (12, 12, 9, 4, 16), (3, 3, 10, 4, 16), (7, 7, 10, 4,
    16), (11, 11, 10, 4, 16), (1, 1, 11, 4, 11), (5, 5, 11, 4, 11), (9, 9, 11, 4, 11), (13, 13, 11, 4, 11), (1, 1,
    3, 5, 11), (2, 2, 3, 5, 6), (3, 3, 3, 5, 19), (4, 4, 3, 5, 18), (5, 5, 3, 5, 11), (6, 6, 3, 5, 6), (7, 7, 3, 5,
    19), (8, 8, 3, 5, 18), (9, 9, 3, 5, 11), (10, 10, 3, 5, 6), (11, 11, 3, 5, 19), (12, 12, 3, 5, 18), (13, 13, 3,
    5, 11), (1, 1, 4, 5, 22), (3, 3, 4, 5, 21), (11, 11, 4, 5, 21), (13, 13, 4, 5, 22), (1, 1, 5, 5, 19), (2, 2, 5,
    5, 21), (3, 3, 5, 5, 15), (4, 10, 5, 5, 13), (11, 11, 5, 5, 15), (12, 12, 5, 5, 21), (13, 13, 5, 5, 19), (1, 1,
    6, 5, 20), (3, 3, 6, 5, 13), (11, 11, 6, 5, 13), (13, 13, 6, 5, 20), (1, 1, 7, 5, 11), (3, 3, 7, 5, 13), (11,
    11, 7, 5, 13), (13, 13, 7, 5, 11), (1, 1, 8, 5, 22), (3, 3, 8, 5, 13), (9, 9, 8, 5, 7), (10, 10, 8, 5, 6), (11,
    11, 8, 5, 13), (13, 13, 8, 5, 22), (1, 1, 9, 5, 19), (2, 2, 9, 5, 21), (3, 3, 9, 5, 15), (4, 10, 9, 5, 13), (11,
    11, 9, 5, 15), (12, 12, 9, 5, 21), (13, 13, 9, 5, 19), (1, 1, 10, 5, 20), (3, 3, 10, 5, 21), (7, 7, 10, 5, 21),
    (11, 11, 10, 5, 21), (13, 13, 10, 5, 20), (1, 1, 11, 5, 11), (2, 2, 11, 5, 6), (3, 3, 11, 5, 19), (4, 4, 11, 5,
    18), (5, 5, 11, 5, 11), (6, 6, 11, 5, 6), (7, 7, 11, 5, 19), (8, 8, 11, 5, 18), (9, 9, 11, 5, 11), (10, 10, 11,
    5, 6), (11, 11, 11, 5, 19), (12, 12, 11, 5, 18), (13, 13, 11, 5, 11), (2, 4, 2, 6, 20), (6, 8, 2, 6, 20), (10,
    12, 2, 6, 20), (1, 13, 3, 6, 1), (0, 0, 4, 6, 18), (1, 1, 4, 6, 1), (2, 12, 4, 6, 15), (13, 13, 4, 6, 1), (14,
    14, 4, 6, 6), (0, 0, 5, 6, 18), (1, 1, 5, 6, 1), (2, 12, 5, 6, 15), (13, 13, 5, 6, 1), (14, 14, 5, 6, 6), (0, 0,
    6, 6, 18), (1, 1, 6, 6, 1), (2, 12, 6, 6, 15), (13, 13, 6, 6, 1), (14, 14, 6, 6, 6), (1, 1, 7, 6, 1), (2, 12, 7,
    6, 15), (13, 13, 7, 6, 1), (0, 0, 8, 6, 18), (1, 1, 8, 6, 1), (2, 6, 8, 6, 15), (10, 10, 8, 6, 7), (11, 12, 8,
    6, 15), (13, 13, 8, 6, 1), (14, 14, 8, 6, 6), (0, 0, 9, 6, 18), (1, 1, 9, 6, 1), (2, 12, 9, 6, 15), (13, 13, 9,
    6, 1), (14, 14, 9, 6, 6), (0, 0, 10, 6, 18), (1, 1, 10, 6, 1), (2, 12, 10, 6, 15), (13, 13, 10, 6, 1), (14, 14,
    10, 6, 6), (1, 13, 11, 6, 1), (2, 4, 12, 6, 22), (6, 8, 12, 6, 22), (10, 12, 12, 6, 22), (2, 2, 2, 7, 25), (3,
    3, 2, 7, 24), (4, 4, 2, 7, 23), (6, 6, 2, 7, 25), (7, 7, 2, 7, 24), (8, 8, 2, 7, 23), (10, 10, 2, 7, 25), (11,
    11, 2, 7, 24), (12, 12, 2, 7, 23), (1, 1, 3, 7, 11), (2, 2, 3, 7, 9), (4, 4, 3, 7, 9), (5, 5, 3, 7, 11), (6, 6,
    3, 7, 9), (8, 8, 3, 7, 41), (9, 9, 3, 7, 11), (10, 10, 3, 7, 9), (12, 12, 3, 7, 9), (13, 13, 3, 7, 11), (0, 0,
    4, 7, 35), (1, 1, 4, 7, 40), (2, 2, 4, 7, 13), (3, 3, 4, 7, 30), (4, 6, 4, 7, 13), (7, 7, 4, 7, 30), (8, 10, 4,
    7, 13), (11, 11, 4, 7, 30), (12, 12, 4, 7, 13), (13, 13, 4, 7, 29), (14, 14, 4, 7, 35), (0, 0, 5, 7, 32), (2, 2,
    5, 7, 33), (12, 12, 5, 7, 33), (14, 14, 5, 7, 32), (0, 0, 6, 7, 28), (1, 1, 6, 7, 40), (2, 2, 6, 7, 13), (3, 3,
    6, 7, 39), (4, 4, 6, 7, 38), (12, 12, 6, 7, 13), (13, 13, 6, 7, 29), (14, 14, 6, 7, 28), (1, 1, 7, 7, 11), (2,
    2, 7, 7, 13), (3, 3, 7, 7, 39), (4, 4, 7, 7, 38), (9, 9, 7, 7, 37), (10, 10, 7, 7, 36), (12, 12, 7, 7, 13), (13,
    13, 7, 7, 11), (0, 0, 8, 7, 35), (1, 1, 8, 7, 31), (2, 2, 8, 7, 13), (12, 12, 8, 7, 13), (13, 13, 8, 7, 29),
    (14, 14, 8, 7, 35), (0, 0, 9, 7, 32), (2, 2, 9, 7, 33), (4, 4, 9, 7, 4), (5, 5, 9, 7, 34), (6, 6, 9, 7, 3), (12,
    12, 9, 7, 33), (14, 14, 9, 7, 32), (0, 0, 10, 7, 28), (1, 1, 10, 7, 31), (2, 2, 10, 7, 13), (3, 3, 10, 7, 30),
    (4, 6, 10, 7, 13), (7, 7, 10, 7, 30), (8, 10, 10, 7, 13), (11, 11, 10, 7, 30), (12, 12, 10, 7, 13), (13, 13, 10,
    7, 29), (14, 14, 10, 7, 28), (1, 1, 11, 7, 11), (2, 2, 11, 7, 26), (4, 4, 11, 7, 26), (5, 5, 11, 7, 11), (6, 6,
    11, 7, 27), (8, 8, 11, 7, 26), (9, 9, 11, 7, 11), (10, 10, 11, 7, 26), (12, 12, 11, 7, 26), (13, 13, 11, 7, 11),
    (2, 2, 12, 7, 25), (3, 3, 12, 7, 24), (4, 4, 12, 7, 23), (6, 6, 12, 7, 25), (7, 7, 12, 7, 24), (8, 8, 12, 7,
    23), (10, 10, 12, 7, 25), (11, 11, 12, 7, 24), (12, 12, 12, 7, 23), (1, 1, 2, 8, 16), (5, 5, 2, 8, 16), (9, 9,
    2, 8, 16), (13, 13, 2, 8, 16), (0, 0, 3, 8, 16), (1, 1, 3, 8, 11), (2, 2, 3, 8, 9), (4, 4, 3, 8, 9), (5, 5, 3,
    8, 11), (6, 6, 3, 8, 9), (8, 8, 3, 8, 9), (9, 9, 3, 8, 11), (10, 10, 3, 8, 9), (12, 12, 3, 8, 9), (13, 13, 3, 8,
    11), (14, 14, 3, 8, 16), (1, 1, 4, 8, 40), (2, 2, 4, 8, 13), (3, 3, 4, 8, 30), (4, 6, 4, 8, 13), (7, 7, 4, 8,
    30), (8, 10, 4, 8, 13), (11, 11, 4, 8, 30), (12, 12, 4, 8, 13), (13, 13, 4, 8, 29), (2, 2, 5, 8, 33), (12, 12,
    5, 8, 33), (1, 1, 6, 8, 40), (2, 2, 6, 8, 13), (12, 12, 6, 8, 13), (13, 13, 6, 8, 29), (0, 0, 7, 8, 16), (1, 1,
    7, 8, 11), (2, 2, 7, 8, 13), (8, 8, 7, 8, 37), (9, 9, 7, 8, 36), (12, 12, 7, 8, 13), (13, 13, 7, 8, 11), (14,
    14, 7, 8, 16), (1, 1, 8, 8, 40), (2, 2, 8, 8, 13), (12, 12, 8, 8, 13), (13, 13, 8, 8, 29), (2, 2, 9, 8, 33), (5,
    5, 9, 8, 1), (12, 12, 9, 8, 33), (1, 1, 10, 8, 40), (2, 2, 10, 8, 13), (3, 3, 10, 8, 30), (4, 6, 10, 8, 13), (7,
    7, 10, 8, 30), (8, 10, 10, 8, 13), (11, 11, 10, 8, 30), (12, 12, 10, 8, 13), (13, 13, 10, 8, 29), (0, 0, 11, 8,
    16), (1, 1, 11, 8, 11), (2, 2, 11, 8, 26), (4, 4, 11, 8, 26), (5, 5, 11, 8, 11), (6, 6, 11, 8, 26), (8, 8, 11,
    8, 26), (9, 9, 11, 8, 11), (10, 10, 11, 8, 26), (12, 12, 11, 8, 26), (13, 13, 11, 8, 11), (14, 14, 11, 8, 16),
    (1, 1, 12, 8, 16), (5, 5, 12, 8, 16), (9, 9, 12, 8, 16), (13, 13, 12, 8, 16), (1, 1, 2, 9, 46), (5, 5, 2, 9,
    46), (9, 9, 2, 9, 46), (13, 13, 2, 9, 46), (0, 0, 3, 9, 44), (1, 1, 3, 9, 11), (5, 5, 3, 9, 11), (9, 9, 3, 9,
    11), (13, 13, 3, 9, 11), (14, 14, 3, 9, 43), (2, 12, 4, 9, 13), (2, 2, 5, 9, 13), (12, 12, 5, 9, 13), (2, 2, 6,
    9, 13), (12, 12, 6, 9, 13), (0, 0, 7, 9, 44), (1, 1, 7, 9, 11), (2, 2, 7, 9, 13), (7, 7, 7, 9, 37), (8, 8, 7, 9,
    36), (12, 12, 7, 9, 13), (13, 13, 7, 9, 11), (14, 14, 7, 9, 43), (2, 2, 8, 9, 13), (12, 12, 8, 9, 13), (2, 2, 9,
    9, 13), (4, 4, 9, 9, 45), (5, 5, 9, 9, 1), (12, 12, 9, 9, 13), (2, 12, 10, 9, 13), (0, 0, 11, 9, 44), (1, 1, 11,
    9, 11), (5, 5, 11, 9, 11), (9, 9, 11, 9, 11), (13, 13, 11, 9, 11), (14, 14, 11, 9, 43), (1, 1, 12, 9, 42), (5,
    5, 12, 9, 42), (9, 9, 12, 9, 42), (13, 13, 12, 9, 42), (1, 1, 3, 10, 11), (2, 2, 3, 10, 6), (3, 3, 3, 10, 19),
    (4, 4, 3, 10, 18), (5, 5, 3, 10, 11), (6, 6, 3, 10, 6), (7, 7, 3, 10, 19), (8, 8, 3, 10, 18), (9, 9, 3, 10, 11),
    (10, 10, 3, 10, 6), (11, 11, 3, 10, 19), (12, 12, 3, 10, 18), (13, 13, 3, 10, 11), (1, 1, 4, 10, 22), (2, 12, 4,
    10, 13), (13, 13, 4, 10, 22), (1, 1, 5, 10, 19), (2, 2, 5, 10, 13), (12, 12, 5, 10, 13), (13, 13, 5, 10, 19),
    (1, 1, 6, 10, 20), (2, 2, 6, 10, 13), (12, 12, 6, 10, 13), (13, 13, 6, 10, 20), (1, 1, 7, 10, 11), (2, 2, 7, 10,
    13), (6, 6, 7, 10, 37), (7, 7, 7, 10, 36), (12, 12, 7, 10, 13), (13, 13, 7, 10, 11), (1, 1, 8, 10, 22), (2, 2,
    8, 10, 13), (12, 12, 8, 10, 13), (13, 13, 8, 10, 22), (1, 1, 9, 10, 19), (2, 2, 9, 10, 13), (4, 5, 9, 10, 1),
    (12, 12, 9, 10, 13), (13, 13, 9, 10, 19), (1, 1, 10, 10, 20), (2, 12, 10, 10, 13), (13, 13, 10, 10, 20), (1, 1,
    11, 10, 11), (2, 2, 11, 10, 6), (3, 3, 11, 10, 19), (4, 4, 11, 10, 18), (5, 5, 11, 10, 11), (6, 6, 11, 10, 6),
    (7, 7, 11, 10, 19), (8, 8, 11, 10, 18), (9, 9, 11, 10, 11), (10, 10, 11, 10, 6), (11, 11, 11, 10, 19), (12, 12,
    11, 10, 18), (13, 13, 11, 10, 11), (1, 1, 3, 11, 13), (2, 4, 3, 11, 49), (5, 5, 3, 11, 13), (6, 8, 3, 11, 49),
    (9, 9, 3, 11, 13), (10, 12, 3, 11, 49), (13, 13, 3, 11, 13), (1, 1, 4, 11, 37), (2, 12, 4, 11, 13), (13, 13, 4,
    11, 48), (1, 1, 5, 11, 37), (2, 12, 5, 11, 13), (13, 13, 5, 11, 48), (1, 1, 6, 11, 37), (2, 12, 6, 11, 13), (13,
    13, 6, 11, 48), (1, 5, 7, 11, 13), (6, 6, 7, 11, 36), (10, 11, 7, 11, 15), (12, 13, 7, 11, 13), (1, 1, 8, 11,
    37), (2, 3, 8, 11, 13), (4, 4, 8, 11, 15), (5, 12, 8, 11, 13), (13, 13, 8, 11, 48), (1, 1, 9, 11, 37), (2, 3, 9,
    11, 13), (4, 4, 9, 11, 1), (5, 12, 9, 11, 13), (13, 13, 9, 11, 48), (1, 1, 10, 11, 37), (2, 12, 10, 11, 13),
    (13, 13, 10, 11, 48), (1, 1, 11, 11, 13), (2, 4, 11, 11, 47), (5, 5, 11, 11, 13), (6, 8, 11, 11, 47), (9, 9, 11,
    11, 13), (10, 12, 11, 11, 47), (13, 13, 11, 11, 13), (1, 1, 3, 12, 50), (2, 2, 3, 12, 2), (3, 3, 3, 12, 50), (4,
    4, 3, 12, 2), (5, 5, 3, 12, 50), (6, 6, 3, 12, 2), (7, 7, 3, 12, 50), (8, 8, 3, 12, 2), (9, 9, 3, 12, 50), (10,
    10, 3, 12, 2), (11, 11, 3, 12, 50), (12, 12, 3, 12, 70), (13, 13, 3, 12, 50), (1, 1, 4, 12, 69), (2, 2, 4, 12,
    68), (3, 5, 4, 12, 67), (6, 8, 4, 12, 1), (9, 11, 4, 12, 67), (12, 12, 4, 12, 66), (13, 13, 4, 12, 4), (1, 1, 5,
    12, 50), (2, 2, 5, 12, 60), (3, 3, 5, 12, 65), (4, 6, 5, 12, 64), (8, 10, 5, 12, 64), (11, 11, 5, 12, 63), (12,
    12, 5, 12, 56), (13, 13, 5, 12, 50), (1, 1, 6, 12, 3), (2, 2, 6, 12, 1), (3, 3, 6, 12, 62), (11, 11, 6, 12, 61),
    (12, 12, 6, 12, 56), (13, 13, 6, 12, 4), (1, 1, 7, 12, 50), (2, 2, 7, 12, 1), (11, 11, 7, 12, 61), (12, 12, 7,
    12, 56), (13, 13, 7, 12, 50), (1, 1, 8, 12, 3), (2, 2, 8, 12, 1), (3, 3, 8, 12, 62), (11, 11, 8, 12, 61), (12,
    12, 8, 12, 56), (13, 13, 8, 12, 4), (1, 1, 9, 12, 50), (2, 2, 9, 12, 60), (3, 3, 9, 12, 59), (4, 4, 9, 12, 1),
    (5, 10, 9, 12, 58), (11, 11, 9, 12, 57), (12, 12, 9, 12, 56), (13, 13, 9, 12, 50), (1, 1, 10, 12, 3), (2, 2, 10,
    12, 55), (3, 11, 10, 12, 54), (12, 12, 10, 12, 53), (13, 13, 10, 12, 52), (1, 1, 11, 12, 50), (2, 2, 11, 12,
    51), (3, 3, 11, 12, 50), (4, 4, 11, 12, 5), (5, 5, 11, 12, 50), (6, 6, 11, 12, 5), (7, 7, 11, 12, 50), (8, 8,
    11, 12, 5), (9, 9, 11, 12, 50), (10, 10, 11, 12, 5), (11, 11, 11, 12, 50), (12, 12, 11, 12, 5), (13, 13, 11, 12,
    50), (6, 6, 4, 13, 75), (8, 8, 4, 13, 75), (3, 5, 5, 13, 67), (6, 6, 5, 13, 72), (7, 7, 5, 13, 30), (8, 8, 5,
    13, 72), (9, 10, 5, 13, 67), (11, 11, 5, 13, 74), (2, 2, 6, 13, 73), (3, 3, 6, 13, 72), (4, 6, 6, 13, 64), (8,
    9, 6, 13, 64), (10, 10, 6, 13, 63), (11, 11, 6, 13, 56), (3, 3, 7, 13, 33), (10, 10, 7, 13, 61), (11, 11, 7, 13,
    56), (2, 2, 8, 13, 73), (3, 3, 8, 13, 72), (4, 9, 8, 13, 58), (10, 10, 8, 13, 57), (11, 11, 8, 13, 56), (3, 3,
    9, 13, 54), (4, 4, 9, 13, 1), (5, 10, 9, 13, 54), (11, 11, 9, 13, 71), (6, 6, 4, 14, 4), (7, 7, 4, 14, 77), (8,
    8, 4, 14, 3), (6, 6, 5, 14, 60), (7, 7, 5, 14, 76), (8, 8, 5, 14, 56), (2, 2, 6, 14, 5), (3, 5, 6, 14, 67), (6,
    6, 6, 14, 79), (7, 7, 6, 14, 76), (8, 8, 6, 14, 78), (9, 9, 6, 14, 67), (10, 10, 6, 14, 66), (2, 2, 7, 14, 77),
    (3, 9, 7, 14, 76), (10, 10, 7, 14, 56), (2, 2, 8, 14, 2), (3, 9, 8, 14, 54), (10, 10, 8, 14, 53), (4, 4, 9, 14,
    1), (7, 7, 4, 15, 50), (7, 7, 5, 15, 80), (7, 7, 6, 15, 80), (2, 2, 7, 15, 50), (3, 9, 7, 15, 80), (4, 4, 9, 15,
    1), (4, 4, 8, 16, 9), (3, 3, 9, 16, 40), (4, 4, 9, 16, 81), (5, 5, 9, 16, 29), (4, 4, 10, 16, 26),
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


def disegno_palazzo(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il disegno di Alessio (15 di fronte x 13)."""
    return _mondo(ed) is not None


def posa_palazzo(posa, tav, ed) -> bool:
    """Posa il palazzo nel lotto di `ed`; falso se il lotto e' troppo piccolo (resta il palazzo parametrico)."""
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
