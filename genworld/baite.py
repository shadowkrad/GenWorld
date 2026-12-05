"""La baita montana del concept, come l'ha rifatta Alessio in gioco il 2026-12-05 (docs/concept/baita).

E' un disegno a mano di 12 x 11, non si stira: lo zoccolo di ciottoli, le pareti di tronchi e assi, il tetto spiovente
di scale, il camino con il fuoco, i gradini davanti alla porta; dentro i letti, il fumatoio, il banco, i barili, i
forzieri e gli scaffali. Si posa dove sta il lotto: la facciata (il lato v = 0, quello dei gradini) guarda la strada
(`ed.porta`); in un lotto piu' piccolo resta la baita parametrica di prima, e nei villaggi il lotto della baita si
progetta gia' della misura giusta (`insediamenti._progetta_lotto`). La neve attorno la mette il clima, non il disegno.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la facciata a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (lo zoccolo sta a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 12, 11

_BLOCCHI = (
    ('cobblestone', {}), ('dirt', {}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'cobblestone',
    'shape': 'straight'}), ('log', {'axis': 'z', 'material': 'spruce', 'stripped': 'false'}), ('planks',
    {'material': 'dark_oak'}), ('fence', {'east': 'false', 'material': 'dark_oak', 'north': 'false', 'south':
    'false', 'west': 'false'}), ('barrel', {'facing': 'west', 'open': 'false'}), ('smoker', {'facing': 'north',
    'lit': 'false'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'oak', 'shape': 'straight'}),
    ('slab', {'material': 'oak', 'type': 'top'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'oak',
    'shape': 'straight'}), ('crafting_table', {}), ('log', {'axis': 'x', 'material': 'spruce', 'stripped':
    'false'}), ('shelf', {'facing': 'east', 'material': 'oak', 'powered': 'false', 'side_chain': 'unconnected'}),
    ('stairs', {'facing': 'north', 'half': 'top', 'material': 'cobblestone', 'shape': 'straight'}), ('fence',
    {'east': 'false', 'material': 'dark_oak', 'north': 'true', 'south': 'false', 'west': 'false'}), ('chest',
    {'connection': 'none', 'facing': 'east', 'material': 'wood'}), ('fence', {'east': 'false', 'material':
    'dark_oak', 'north': 'true', 'south': 'true', 'west': 'false'}), ('door', {'facing': 'south', 'half': 'lower',
    'hinge': 'left', 'material': 'dark_oak', 'open': 'true', 'powered': 'false'}), ('decorated_pot', {'cracked':
    'false', 'facing': 'west'}), ('fence', {'east': 'true', 'material': 'dark_oak', 'north': 'false', 'south':
    'false', 'west': 'true'}), ('fence', {'east': 'true', 'material': 'dark_oak', 'north': 'false', 'south': 'true',
    'west': 'false'}), ('trapdoor', {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('glass_pane', {'east': 'true', 'north': 'false', 'south': 'false', 'west': 'true'}),
    ('flower_pot', {'plant': 'blue_orchid', 'update': 'false'}), ('trapdoor', {'facing': 'east', 'half': 'top',
    'material': 'spruce', 'open': 'true', 'powered': 'false'}), ('glass_pane', {'east': 'false', 'north': 'true',
    'south': 'true', 'west': 'false'}), ('door', {'facing': 'south', 'half': 'upper', 'hinge': 'left', 'material':
    'dark_oak', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'north', 'half': 'top', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('lantern', {'hanging': 'true', 'material': 'iron'}),
    ('trapdoor', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
    ('slab', {'material': 'dark_oak', 'type': 'top'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material':
    'dark_oak', 'shape': 'straight'}), ('campfire', {'facing': 'south', 'lit': 'true', 'signal_fire': 'false'}),
    ('bars', {'east': 'false', 'material': 'iron', 'north': 'false', 'south': 'true', 'west': 'true'}), ('bars',
    {'east': 'true', 'material': 'iron', 'north': 'false', 'south': 'false', 'west': 'true'}), ('bars', {'east':
    'true', 'material': 'iron', 'north': 'false', 'south': 'true', 'west': 'true'}), ('carpet', {'color':
    'orange'}), ('bed', {'color': 'orange', 'facing': 'west', 'occupied': 'false', 'part': 'foot'}), ('bed',
    {'color': 'orange', 'facing': 'west', 'occupied': 'false', 'part': 'head'}), ('chest', {'connection': 'left',
    'facing': 'south', 'material': 'wood'}), ('chest', {'connection': 'right', 'facing': 'south', 'material':
    'wood'}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'false', 'south': 'true', 'west': 'false'}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('flower_pot',
    {'plant': 'torchflower', 'update': 'false'}), ('slab', {'material': 'dark_oak', 'type': 'bottom'}), ('campfire',
    {'facing': 'east', 'lit': 'true', 'signal_fire': 'false'}), ('trapdoor', {'facing': 'west', 'half': 'bottom',
    'material': 'spruce', 'open': 'true', 'powered': 'false'}),
)

_RUN = (
    (5, 7, 0, -1, 1), (0, 10, 1, -1, 0), (0, 10, 2, -1, 0), (0, 10, 3, -1, 0), (0, 10, 4, -1, 0), (0, 10, 5, -1, 0),
    (0, 10, 6, -1, 0), (0, 10, 7, -1, 0), (0, 10, 8, -1, 0), (0, 10, 9, -1, 0), (5, 7, 0, 0, 2), (0, 10, 1, 0, 0),
    (0, 10, 2, 0, 0), (0, 10, 3, 0, 0), (0, 10, 4, 0, 0), (0, 10, 5, 0, 0), (0, 10, 6, 0, 0), (0, 10, 7, 0, 0), (0,
    10, 8, 0, 0), (0, 10, 9, 0, 0), (0, 0, 1, 1, 21), (1, 1, 1, 1, 20), (2, 2, 1, 1, 3), (3, 3, 1, 1, 19), (10, 10,
    1, 1, 3), (0, 0, 2, 1, 17), (2, 2, 2, 1, 3), (3, 5, 2, 1, 4), (6, 6, 2, 1, 18), (7, 9, 2, 1, 4), (10, 10, 2, 1,
    3), (0, 0, 3, 1, 17), (2, 2, 3, 1, 3), (3, 3, 3, 1, 16), (10, 10, 3, 1, 3), (0, 0, 4, 1, 15), (2, 2, 4, 1, 3),
    (9, 9, 4, 1, 2), (10, 10, 4, 1, 3), (1, 1, 5, 1, 12), (2, 2, 5, 1, 3), (3, 3, 5, 1, 13), (9, 9, 5, 1, 14), (10,
    10, 5, 1, 3), (1, 1, 6, 1, 12), (2, 2, 6, 1, 3), (3, 3, 6, 1, 13), (9, 9, 6, 1, 6), (10, 10, 6, 1, 3), (1, 1, 7,
    1, 12), (2, 2, 7, 1, 3), (9, 9, 7, 1, 6), (10, 10, 7, 1, 3), (1, 1, 8, 1, 12), (2, 2, 8, 1, 3), (3, 3, 8, 1,
    11), (4, 4, 8, 1, 10), (5, 6, 8, 1, 9), (7, 7, 8, 1, 8), (8, 8, 8, 1, 7), (9, 9, 8, 1, 6), (10, 10, 8, 1, 3),
    (0, 0, 9, 1, 5), (2, 2, 9, 1, 3), (3, 9, 9, 1, 4), (10, 10, 9, 1, 3), (2, 2, 1, 2, 3), (3, 3, 1, 2, 29), (9, 9,
    1, 2, 28), (10, 10, 1, 2, 3), (2, 2, 2, 2, 3), (3, 3, 2, 2, 4), (4, 4, 2, 2, 23), (5, 5, 2, 2, 4), (6, 6, 2, 2,
    27), (7, 7, 2, 2, 4), (8, 8, 2, 2, 23), (9, 9, 2, 2, 4), (10, 10, 2, 2, 3), (2, 2, 3, 2, 26), (10, 10, 3, 2, 3),
    (0, 0, 4, 2, 5), (2, 2, 4, 2, 3), (10, 10, 4, 2, 26), (2, 2, 5, 2, 3), (3, 3, 5, 2, 13), (9, 9, 5, 2, 2), (10,
    10, 5, 2, 3), (11, 11, 5, 2, 25), (1, 1, 6, 2, 12), (2, 2, 6, 2, 3), (3, 3, 6, 2, 13), (9, 9, 6, 2, 14), (10,
    10, 6, 2, 3), (1, 1, 7, 2, 12), (2, 2, 7, 2, 3), (9, 9, 7, 2, 6), (10, 10, 7, 2, 3), (2, 2, 8, 2, 3), (6, 6, 8,
    2, 24), (9, 9, 8, 2, 6), (10, 10, 8, 2, 3), (0, 0, 9, 2, 5), (2, 2, 9, 2, 3), (3, 5, 9, 2, 4), (6, 6, 9, 2, 23),
    (7, 9, 9, 2, 4), (10, 10, 9, 2, 3), (5, 5, 10, 2, 22), (2, 2, 1, 3, 3), (3, 3, 1, 3, 29), (9, 9, 1, 3, 29), (10,
    10, 1, 3, 3), (2, 2, 2, 3, 3), (3, 3, 2, 3, 4), (4, 4, 2, 3, 23), (5, 7, 2, 3, 4), (8, 8, 2, 3, 23), (9, 9, 2,
    3, 4), (10, 10, 2, 3, 3), (2, 2, 3, 3, 26), (10, 10, 3, 3, 3), (0, 0, 4, 3, 5), (2, 2, 4, 3, 3), (6, 6, 4, 3,
    30), (10, 10, 4, 3, 26), (2, 2, 5, 3, 3), (10, 10, 5, 3, 3), (11, 11, 5, 3, 31), (2, 2, 6, 3, 3), (9, 9, 6, 3,
    2), (10, 10, 6, 3, 3), (1, 1, 7, 3, 12), (2, 2, 7, 3, 3), (6, 6, 7, 3, 30), (9, 9, 7, 3, 14), (10, 10, 7, 3, 3),
    (2, 2, 8, 3, 3), (9, 9, 8, 3, 6), (10, 10, 8, 3, 3), (0, 0, 9, 3, 5), (2, 2, 9, 3, 3), (3, 5, 9, 3, 4), (6, 6,
    9, 3, 23), (7, 9, 9, 3, 4), (10, 10, 9, 3, 3), (5, 5, 10, 3, 22), (2, 2, 1, 4, 3), (6, 6, 1, 4, 30), (10, 10, 1,
    4, 3), (2, 2, 2, 4, 3), (3, 9, 2, 4, 12), (10, 10, 2, 4, 3), (2, 2, 3, 4, 3), (3, 5, 3, 4, 4), (6, 6, 3, 4, 3),
    (7, 8, 3, 4, 4), (10, 10, 3, 4, 3), (0, 0, 4, 4, 33), (1, 1, 4, 4, 32), (2, 2, 4, 4, 3), (3, 5, 4, 4, 4), (6, 6,
    4, 4, 3), (7, 8, 4, 4, 4), (10, 10, 4, 4, 3), (0, 0, 5, 4, 33), (1, 1, 5, 4, 32), (2, 2, 5, 4, 3), (3, 5, 5, 4,
    4), (6, 6, 5, 4, 3), (7, 8, 5, 4, 4), (10, 10, 5, 4, 3), (0, 0, 6, 4, 33), (1, 1, 6, 4, 32), (2, 2, 6, 4, 3),
    (3, 5, 6, 4, 4), (6, 6, 6, 4, 3), (7, 8, 6, 4, 4), (10, 10, 6, 4, 3), (0, 0, 7, 4, 33), (1, 1, 7, 4, 32), (2, 2,
    7, 4, 3), (3, 5, 7, 4, 4), (6, 6, 7, 4, 3), (7, 8, 7, 4, 4), (9, 9, 7, 4, 2), (10, 10, 7, 4, 3), (0, 0, 8, 4,
    33), (1, 1, 8, 4, 32), (2, 2, 8, 4, 3), (3, 5, 8, 4, 4), (6, 6, 8, 4, 3), (7, 9, 8, 4, 4), (10, 10, 8, 4, 3),
    (0, 0, 9, 4, 33), (1, 1, 9, 4, 32), (2, 2, 9, 4, 3), (3, 9, 9, 4, 4), (10, 10, 9, 4, 3), (2, 2, 1, 5, 3), (6, 6,
    1, 5, 43), (10, 10, 1, 5, 3), (2, 2, 2, 5, 3), (3, 9, 2, 5, 4), (10, 10, 2, 5, 3), (2, 2, 3, 5, 3), (3, 3, 3, 5,
    10), (7, 7, 3, 5, 42), (8, 8, 3, 5, 41), (10, 10, 3, 5, 3), (2, 2, 4, 5, 3), (3, 3, 4, 5, 40), (4, 4, 4, 5, 39),
    (6, 7, 4, 5, 38), (10, 10, 4, 5, 3), (2, 2, 5, 5, 3), (3, 3, 5, 5, 40), (4, 4, 5, 5, 39), (6, 7, 5, 5, 38), (10,
    10, 5, 5, 3), (2, 2, 6, 5, 3), (3, 3, 6, 5, 10), (6, 7, 6, 5, 38), (10, 10, 6, 5, 3), (2, 2, 7, 5, 3), (3, 3, 7,
    5, 37), (4, 4, 7, 5, 36), (5, 5, 7, 5, 35), (10, 10, 7, 5, 3), (2, 2, 8, 5, 3), (3, 3, 8, 5, 0), (4, 4, 8, 5,
    34), (5, 5, 8, 5, 0), (10, 10, 8, 5, 3), (2, 2, 9, 5, 3), (3, 9, 9, 5, 4), (10, 10, 9, 5, 3), (1, 1, 0, 6, 33),
    (11, 11, 0, 6, 44), (1, 1, 1, 6, 33), (2, 2, 1, 6, 3), (7, 7, 1, 6, 29), (10, 10, 1, 6, 3), (11, 11, 1, 6, 44),
    (1, 1, 2, 6, 33), (2, 2, 2, 6, 3), (3, 5, 2, 6, 4), (6, 6, 2, 6, 23), (7, 9, 2, 6, 4), (10, 10, 2, 6, 3), (11,
    11, 2, 6, 44), (1, 1, 3, 6, 33), (2, 2, 3, 6, 3), (3, 3, 3, 6, 45), (10, 10, 3, 6, 3), (11, 11, 3, 6, 44), (1,
    1, 4, 6, 33), (2, 2, 4, 6, 3), (10, 10, 4, 6, 3), (11, 11, 4, 6, 44), (1, 1, 5, 6, 33), (2, 2, 5, 6, 3), (10,
    10, 5, 6, 3), (11, 11, 5, 6, 44), (1, 1, 6, 6, 33), (2, 2, 6, 6, 3), (10, 10, 6, 6, 3), (11, 11, 6, 6, 44), (1,
    1, 7, 6, 33), (2, 2, 7, 6, 3), (10, 10, 7, 6, 3), (11, 11, 7, 6, 44), (1, 1, 8, 6, 33), (2, 2, 8, 6, 3), (3, 3,
    8, 6, 0), (5, 5, 8, 6, 0), (10, 10, 8, 6, 3), (11, 11, 8, 6, 44), (1, 1, 9, 6, 33), (2, 2, 9, 6, 3), (3, 5, 9,
    6, 4), (6, 6, 9, 6, 23), (7, 9, 9, 6, 4), (10, 10, 9, 6, 3), (11, 11, 9, 6, 44), (1, 1, 10, 6, 33), (5, 5, 10,
    6, 22), (11, 11, 10, 6, 44), (2, 2, 0, 7, 33), (10, 10, 0, 7, 44), (2, 2, 1, 7, 33), (7, 7, 1, 7, 29), (10, 10,
    1, 7, 44), (2, 2, 2, 7, 33), (3, 5, 2, 7, 4), (6, 6, 2, 7, 23), (7, 9, 2, 7, 4), (10, 10, 2, 7, 44), (2, 2, 3,
    7, 33), (10, 10, 3, 7, 44), (2, 2, 4, 7, 33), (10, 10, 4, 7, 44), (2, 2, 5, 7, 33), (10, 10, 5, 7, 44), (2, 2,
    6, 7, 33), (10, 10, 6, 7, 44), (2, 2, 7, 7, 33), (10, 10, 7, 7, 44), (2, 2, 8, 7, 33), (3, 5, 8, 7, 0), (10, 10,
    8, 7, 44), (2, 2, 9, 7, 33), (3, 5, 9, 7, 4), (6, 6, 9, 7, 23), (7, 9, 9, 7, 4), (10, 10, 9, 7, 44), (2, 2, 10,
    7, 33), (5, 5, 10, 7, 22), (10, 10, 10, 7, 44), (3, 3, 0, 8, 33), (9, 9, 0, 8, 44), (3, 3, 1, 8, 33), (9, 9, 1,
    8, 44), (3, 3, 2, 8, 33), (4, 8, 2, 8, 4), (9, 9, 2, 8, 44), (3, 3, 3, 8, 33), (9, 9, 3, 8, 44), (3, 3, 4, 8,
    33), (9, 9, 4, 8, 44), (3, 3, 5, 8, 33), (9, 9, 5, 8, 44), (3, 3, 6, 8, 33), (9, 9, 6, 8, 44), (3, 3, 7, 8, 33),
    (9, 9, 7, 8, 44), (3, 3, 8, 8, 33), (4, 5, 8, 8, 0), (9, 9, 8, 8, 44), (3, 3, 9, 8, 33), (4, 8, 9, 8, 4), (9, 9,
    9, 8, 44), (3, 3, 10, 8, 33), (9, 9, 10, 8, 44), (4, 4, 0, 9, 33), (8, 8, 0, 9, 44), (4, 4, 1, 9, 33), (8, 8, 1,
    9, 44), (4, 4, 2, 9, 33), (5, 7, 2, 9, 4), (8, 8, 2, 9, 44), (4, 4, 3, 9, 33), (8, 8, 3, 9, 44), (4, 4, 4, 9,
    33), (8, 8, 4, 9, 44), (4, 4, 5, 9, 33), (8, 8, 5, 9, 44), (4, 4, 6, 9, 33), (8, 8, 6, 9, 44), (4, 4, 7, 9, 33),
    (8, 8, 7, 9, 44), (4, 5, 8, 9, 0), (8, 8, 8, 9, 44), (4, 4, 9, 9, 33), (5, 7, 9, 9, 4), (8, 8, 9, 9, 44), (4, 4,
    10, 9, 33), (8, 8, 10, 9, 44), (5, 5, 0, 10, 33), (7, 7, 0, 10, 44), (5, 5, 1, 10, 33), (7, 7, 1, 10, 44), (5,
    5, 2, 10, 33), (6, 6, 2, 10, 4), (7, 7, 2, 10, 44), (5, 5, 3, 10, 33), (7, 7, 3, 10, 44), (5, 5, 4, 10, 33), (6,
    6, 4, 10, 30), (7, 7, 4, 10, 44), (5, 5, 5, 10, 33), (7, 7, 5, 10, 44), (5, 5, 6, 10, 33), (7, 7, 6, 10, 44),
    (5, 5, 7, 10, 33), (6, 6, 7, 10, 30), (7, 7, 7, 10, 44), (4, 5, 8, 10, 0), (7, 7, 8, 10, 44), (5, 5, 9, 10, 33),
    (6, 6, 9, 10, 4), (7, 7, 9, 10, 44), (5, 5, 10, 10, 33), (7, 7, 10, 10, 44), (6, 6, 0, 11, 46), (6, 6, 1, 11,
    46), (6, 6, 2, 11, 46), (6, 6, 3, 11, 46), (6, 6, 4, 11, 46), (6, 6, 5, 11, 46), (6, 6, 6, 11, 46), (6, 6, 7,
    11, 46), (4, 5, 8, 11, 0), (6, 6, 8, 11, 46), (6, 6, 9, 11, 46), (6, 6, 10, 11, 46), (4, 5, 7, 12, 29), (3, 3,
    8, 12, 48), (4, 5, 8, 12, 47), (6, 6, 8, 12, 31), (4, 5, 9, 12, 22),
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


def disegno_baita(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il disegno di Alessio (12 di fronte x 11)."""
    return _mondo(ed) is not None


def posa_baita(posa, tav, ed) -> bool:
    """Posa la baita nel lotto di `ed`; falso se il lotto e' troppo piccolo (resta la baita parametrica)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    for ua, ub, v, yy, k in _RUN:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    return True
