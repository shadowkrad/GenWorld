"""La locanda del borgo del concept, come l'ha rifatta Alessio in gioco il 2026-12-05 (docs/concept/locanda).

E' un disegno a mano di 18 x 18, non si stira: la locanda a due piani (14 x 8) con il piano terra di pietra e il piano
alto di legno a graticcio, il tetto di scale, le stanze con i letti e la sala con barili, forzieri e alambicchi; davanti
il cortile di ghiaia e di lato il sentiero. Si posa dove sta il lotto: la facciata (il lato v = 0, quello del cortile)
guarda la strada (`ed.porta`). In un lotto piu' piccolo resta la locanda parametrica di prima; nei villaggi il lotto
della locanda si progetta gia' della misura giusta (`insediamenti._progetta_lotto`). Due manichini spogli (`manichini`).

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in
un riferimento locale con la facciata a NORD: u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del
lotto) e yy sopra il pavimento (il suolo e il basamento stanno a yy = -1)."""

from __future__ import annotations

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LATO = 18

# i manichini senza armatura: (u, yy, v, rotazione nel riferimento locale)
_MANICHINI = ((11, 5, 15, 135.0), (15, 10, 14, 135.0))

_BLOCCHI = (
    ('gravel', {}), ('grass_path', {}), ('cobblestone', {}), ('fence', {'east': 'true', 'material': 'oak', 'north':
    'false', 'south': 'false', 'west': 'false'}), ('fence', {'east': 'true', 'material': 'oak', 'north': 'false',
    'south': 'false', 'west': 'true'}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'false', 'south':
    'true', 'west': 'true'}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'true', 'south': 'true',
    'west': 'false'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'oak', 'shape': 'straight'}),
    ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'true', 'west': 'false'}),
    ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'oak', 'shape': 'straight'}), ('fence', {'east':
    'false', 'material': 'spruce', 'north': 'true', 'south': 'false', 'west': 'false'}), ('barrel', {'facing': 'up',
    'open': 'false'}), ('cauldron', {'cauldron_liquid': 'water', 'level': '3'}), ('stone_bricks', {'variant':
    'normal'}), ('stone_bricks', {'variant': 'mossy'}), ('door', {'facing': 'south', 'half': 'lower', 'hinge':
    'right', 'material': 'dark_oak', 'open': 'true', 'powered': 'false'}), ('door', {'facing': 'south', 'half':
    'lower', 'hinge': 'left', 'material': 'dark_oak', 'open': 'true', 'powered': 'false'}), ('mossy_cobblestone',
    {}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'false', 'south': 'false', 'west': 'false'}),
    ('decorated_pot', {'cracked': 'false', 'facing': 'west'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'spruce', 'shape': 'straight'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'spruce',
    'shape': 'straight'}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape':
    'straight'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    ('barrel', {'facing': 'north', 'open': 'false'}), ('chiseled_bookshelf', {'facing': 'north', 'slot_0_occupied':
    'false', 'slot_1_occupied': 'false', 'slot_2_occupied': 'false', 'slot_3_occupied': 'false', 'slot_4_occupied':
    'false', 'slot_5_occupied': 'false'}), ('torch', {'facing': 'up'}), ('pressure_plate', {'material': 'spruce',
    'powered': 'false'}), ('glass_pane', {'east': 'true', 'north': 'false', 'south': 'false', 'west': 'true'}),
    ('door', {'facing': 'south', 'half': 'upper', 'hinge': 'right', 'material': 'dark_oak', 'open': 'true',
    'powered': 'false'}), ('door', {'facing': 'south', 'half': 'upper', 'hinge': 'left', 'material': 'dark_oak',
    'open': 'true', 'powered': 'false'}), ('glass_pane', {'east': 'false', 'north': 'true', 'south': 'true', 'west':
    'false'}), ('brewing_stand', {'has_bottle_0': 'false', 'has_bottle_1': 'false', 'has_bottle_2': 'false'}),
    ('flower_pot', {'plant': 'dandelion', 'update': 'false'}), ('lantern', {'hanging': 'true', 'material': 'iron'}),
    ('log', {'axis': 'z', 'material': 'oak', 'stripped': 'false'}), ('wood', {'axis': 'x', 'material': 'oak',
    'stripped': 'false'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'dark_oak', 'shape':
    'outer_left'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'dark_oak', 'shape': 'straight'}),
    ('wood', {'axis': 'y', 'material': 'oak', 'stripped': 'false'}), ('stairs', {'facing': 'east', 'half': 'top',
    'material': 'dark_oak', 'shape': 'straight'}), ('planks', {'material': 'dark_oak'}), ('wood', {'axis': 'z',
    'material': 'oak', 'stripped': 'false'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'dark_oak',
    'shape': 'outer_left'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'dark_oak', 'shape':
    'straight'}), ('log', {'axis': 'y', 'material': 'oak', 'stripped': 'false'}), ('planks', {'material': 'oak'}),
    ('fence', {'east': 'true', 'material': 'oak', 'north': 'false', 'south': 'true', 'west': 'false'}), ('bed',
    {'color': 'red', 'facing': 'west', 'occupied': 'false', 'part': 'head'}), ('bed', {'color': 'red', 'facing':
    'west', 'occupied': 'false', 'part': 'foot'}), ('chest', {'connection': 'none', 'facing': 'south', 'material':
    'wood'}), ('bed', {'color': 'red', 'facing': 'north', 'occupied': 'false', 'part': 'head'}), ('bed', {'color':
    'red', 'facing': 'east', 'occupied': 'false', 'part': 'foot'}), ('bed', {'color': 'red', 'facing': 'east',
    'occupied': 'false', 'part': 'head'}), ('bed', {'color': 'red', 'facing': 'north', 'occupied': 'false', 'part':
    'foot'}), ('door', {'facing': 'north', 'half': 'lower', 'hinge': 'left', 'material': 'jungle', 'open': 'false',
    'powered': 'false'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'stone', 'shape':
    'straight'}), ('door', {'facing': 'east', 'half': 'lower', 'hinge': 'left', 'material': 'oak', 'open': 'false',
    'powered': 'false'}), ('door', {'facing': 'west', 'half': 'lower', 'hinge': 'right', 'material': 'jungle',
    'open': 'true', 'powered': 'false'}), ('door', {'facing': 'east', 'half': 'lower', 'hinge': 'right', 'material':
    'jungle', 'open': 'true', 'powered': 'false'}), ('campfire', {'facing': 'east', 'lit': 'true', 'signal_fire':
    'false'}), ('door', {'facing': 'east', 'half': 'lower', 'hinge': 'right', 'material': 'oak', 'open': 'false',
    'powered': 'false'}), ('chest', {'connection': 'right', 'facing': 'west', 'material': 'wood'}), ('ladder',
    {'facing': 'west'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'stone', 'shape':
    'straight'}), ('chest', {'connection': 'left', 'facing': 'west', 'material': 'wood'}), ('bed', {'color': 'red',
    'facing': 'south', 'occupied': 'false', 'part': 'foot'}), ('fence', {'east': 'true', 'material': 'oak', 'north':
    'true', 'south': 'false', 'west': 'false'}), ('bed', {'color': 'red', 'facing': 'south', 'occupied': 'false',
    'part': 'head'}), ('decorated_pot', {'cracked': 'false', 'facing': 'south'}), ('chest', {'connection': 'none',
    'facing': 'north', 'material': 'wood'}), ('lantern', {'hanging': 'false', 'material': 'iron'}), ('door',
    {'facing': 'north', 'half': 'upper', 'hinge': 'left', 'material': 'jungle', 'open': 'false', 'powered':
    'false'}), ('door', {'facing': 'east', 'half': 'upper', 'hinge': 'left', 'material': 'oak', 'open': 'false',
    'powered': 'false'}), ('door', {'facing': 'west', 'half': 'upper', 'hinge': 'right', 'material': 'jungle',
    'open': 'true', 'powered': 'false'}), ('door', {'facing': 'east', 'half': 'upper', 'hinge': 'right', 'material':
    'jungle', 'open': 'true', 'powered': 'false'}), ('door', {'facing': 'east', 'half': 'upper', 'hinge': 'right',
    'material': 'oak', 'open': 'false', 'powered': 'false'}), ('fence', {'east': 'true', 'material': 'spruce',
    'north': 'false', 'south': 'false', 'west': 'false'}), ('stairs', {'facing': 'south', 'half': 'bottom',
    'material': 'dark_oak', 'shape': 'straight'}), ('log', {'axis': 'x', 'material': 'oak', 'stripped': 'false'}),
    ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('barrel',
    {'facing': 'east', 'open': 'false'}), ('barrel', {'facing': 'south', 'open': 'false'}), ('barrel', {'facing':
    'west', 'open': 'false'}), ('chest', {'connection': 'none', 'facing': 'east', 'material': 'wood'}), ('trapdoor',
    {'facing': 'west', 'half': 'bottom', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('stairs',
    {'facing': 'east', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('stairs', {'facing':
    'west', 'half': 'bottom', 'material': 'dark_oak', 'shape': 'straight'}), ('stairs', {'facing': 'east', 'half':
    'bottom', 'material': 'dark_oak', 'shape': 'inner_right'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'dark_oak', 'shape': 'inner_left'}), ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'west', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'east', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}), ('trapdoor', {'facing': 'south', 'half': 'bottom', 'material':
    'spruce', 'open': 'true', 'powered': 'false'}),
)

_RUN = (
    (6, 11, 0, -1, 0), (5, 5, 1, -1, 1), (7, 11, 1, -1, 0), (2, 4, 2, -1, 1), (7, 16, 2, -1, 0), (1, 3, 3, -1, 1),
    (5, 16, 3, -1, 0), (1, 1, 4, -1, 1), (3, 16, 4, -1, 0), (0, 1, 5, -1, 1), (3, 16, 5, -1, 0), (0, 1, 6, -1, 1),
    (3, 16, 6, -1, 0), (0, 1, 7, -1, 1), (3, 16, 7, -1, 0), (3, 16, 8, -1, 2), (3, 16, 9, -1, 2), (0, 1, 10, -1, 1),
    (3, 16, 10, -1, 2), (0, 1, 11, -1, 1), (3, 16, 11, -1, 2), (0, 1, 12, -1, 1), (3, 16, 12, -1, 2), (1, 1, 13, -1,
    1), (3, 16, 13, -1, 2), (3, 16, 14, -1, 2), (3, 16, 15, -1, 2), (11, 11, 2, 0, 3), (12, 15, 2, 0, 4), (16, 16,
    2, 0, 5), (16, 16, 3, 0, 6), (5, 5, 4, 0, 7), (6, 6, 4, 0, 8), (7, 7, 4, 0, 9), (12, 12, 4, 0, 7), (13, 13, 4,
    0, 8), (14, 14, 4, 0, 9), (16, 16, 4, 0, 6), (5, 5, 5, 0, 7), (6, 6, 5, 0, 10), (7, 7, 5, 0, 9), (12, 12, 5, 0,
    7), (13, 13, 5, 0, 10), (14, 14, 5, 0, 9), (16, 16, 5, 0, 6), (16, 16, 6, 0, 6), (4, 4, 7, 0, 11), (12, 12, 7,
    0, 11), (15, 15, 7, 0, 12), (16, 16, 7, 0, 6), (3, 3, 8, 0, 13), (4, 6, 8, 0, 2), (7, 7, 8, 0, 14), (8, 8, 8, 0,
    13), (9, 9, 8, 0, 15), (10, 10, 8, 0, 16), (11, 11, 8, 0, 13), (12, 15, 8, 0, 17), (16, 16, 8, 0, 13), (1, 1, 9,
    0, 18), (3, 3, 9, 0, 2), (4, 4, 9, 0, 19), (5, 5, 9, 0, 20), (6, 6, 9, 0, 21), (7, 7, 9, 0, 22), (12, 12, 9, 0,
    20), (13, 14, 9, 0, 21), (15, 15, 9, 0, 22), (16, 16, 9, 0, 13), (3, 3, 10, 0, 2), (16, 16, 10, 0, 13), (3, 3,
    11, 0, 13), (16, 16, 11, 0, 13), (3, 3, 12, 0, 17), (10, 15, 12, 0, 21), (16, 16, 12, 0, 13), (3, 3, 13, 0, 17),
    (5, 5, 13, 0, 22), (6, 6, 13, 0, 23), (7, 7, 13, 0, 24), (16, 16, 13, 0, 13), (1, 1, 14, 0, 18), (3, 3, 14, 0,
    17), (5, 5, 14, 0, 22), (6, 6, 14, 0, 23), (7, 8, 14, 0, 24), (10, 15, 14, 0, 25), (16, 16, 14, 0, 13), (3, 8,
    15, 0, 13), (9, 10, 15, 0, 14), (11, 11, 15, 0, 13), (12, 12, 15, 0, 14), (13, 13, 15, 0, 13), (14, 14, 15, 0,
    14), (15, 16, 15, 0, 13), (16, 16, 2, 1, 26), (6, 6, 4, 1, 27), (13, 13, 4, 1, 27), (6, 6, 5, 1, 27), (13, 13,
    5, 1, 27), (3, 3, 8, 1, 13), (4, 4, 8, 1, 17), (5, 6, 8, 1, 28), (7, 8, 8, 1, 13), (9, 9, 8, 1, 29), (10, 10, 8,
    1, 30), (11, 11, 8, 1, 13), (12, 12, 8, 1, 2), (13, 14, 8, 1, 28), (15, 16, 8, 1, 13), (1, 1, 9, 1, 18), (3, 3,
    9, 1, 13), (16, 16, 9, 1, 13), (3, 3, 10, 1, 31), (16, 16, 10, 1, 31), (3, 3, 11, 1, 13), (16, 16, 11, 1, 14),
    (3, 3, 12, 1, 13), (16, 16, 12, 1, 14), (3, 3, 13, 1, 31), (6, 6, 13, 1, 22), (7, 7, 13, 1, 23), (16, 16, 13, 1,
    31), (1, 1, 14, 1, 18), (3, 3, 14, 1, 14), (6, 6, 14, 1, 22), (7, 7, 14, 1, 23), (8, 8, 14, 1, 24), (10, 10, 14,
    1, 32), (12, 12, 14, 1, 33), (14, 14, 14, 1, 32), (16, 16, 14, 1, 13), (3, 6, 15, 1, 13), (7, 8, 15, 1, 2), (9,
    9, 15, 1, 13), (10, 10, 15, 1, 2), (11, 12, 15, 1, 13), (13, 15, 15, 1, 2), (16, 16, 15, 1, 13), (8, 8, 7, 2,
    34), (11, 11, 7, 2, 34), (3, 3, 8, 2, 13), (4, 6, 8, 2, 17), (7, 8, 8, 2, 14), (9, 11, 8, 2, 13), (12, 15, 8, 2,
    2), (16, 16, 8, 2, 13), (1, 1, 9, 2, 18), (3, 3, 9, 2, 13), (16, 16, 9, 2, 14), (3, 3, 10, 2, 13), (16, 16, 10,
    2, 13), (3, 3, 11, 2, 13), (16, 16, 11, 2, 14), (3, 3, 12, 2, 13), (16, 16, 12, 2, 14), (3, 3, 13, 2, 13), (7,
    7, 13, 2, 22), (8, 8, 13, 2, 23), (16, 16, 13, 2, 14), (1, 1, 14, 2, 18), (3, 3, 14, 2, 14), (7, 7, 14, 2, 22),
    (8, 8, 14, 2, 23), (16, 16, 14, 2, 14), (3, 7, 15, 2, 13), (8, 12, 15, 2, 14), (13, 16, 15, 2, 13), (8, 8, 7, 3,
    8), (11, 11, 7, 3, 8), (3, 3, 8, 3, 13), (4, 4, 8, 3, 17), (5, 15, 8, 3, 13), (16, 16, 8, 3, 2), (1, 1, 9, 3,
    18), (3, 3, 9, 3, 13), (16, 16, 9, 3, 13), (3, 3, 10, 3, 13), (16, 16, 10, 3, 13), (3, 3, 11, 3, 13), (5, 5, 11,
    3, 34), (13, 13, 11, 3, 34), (16, 16, 11, 3, 13), (3, 3, 12, 3, 14), (16, 16, 12, 3, 13), (3, 3, 13, 3, 14), (8,
    8, 13, 3, 22), (9, 9, 13, 3, 23), (16, 16, 13, 3, 14), (1, 1, 14, 3, 18), (3, 3, 14, 3, 14), (8, 8, 14, 3, 22),
    (9, 9, 14, 3, 23), (16, 16, 14, 3, 14), (3, 16, 15, 3, 13), (3, 3, 7, 4, 35), (4, 6, 7, 4, 36), (7, 7, 7, 4,
    35), (8, 11, 7, 4, 36), (12, 12, 7, 4, 35), (13, 15, 7, 4, 36), (16, 16, 7, 4, 35), (0, 0, 8, 4, 37), (1, 2, 8,
    4, 38), (3, 3, 8, 4, 35), (4, 6, 8, 4, 39), (7, 7, 8, 4, 35), (8, 11, 8, 4, 39), (12, 12, 8, 4, 35), (13, 15, 8,
    4, 36), (16, 16, 8, 4, 35), (0, 0, 9, 4, 40), (1, 2, 9, 4, 41), (3, 3, 9, 4, 35), (4, 5, 9, 4, 36), (6, 6, 9, 4,
    42), (7, 7, 9, 4, 35), (8, 11, 9, 4, 42), (12, 12, 9, 4, 35), (13, 15, 9, 4, 36), (16, 16, 9, 4, 35), (0, 0, 10,
    4, 40), (1, 2, 10, 4, 41), (3, 3, 10, 4, 35), (4, 6, 10, 4, 36), (7, 7, 10, 4, 35), (8, 9, 10, 4, 42), (10, 10,
    10, 4, 36), (11, 11, 10, 4, 42), (12, 12, 10, 4, 35), (13, 15, 10, 4, 36), (16, 16, 10, 4, 35), (0, 0, 11, 4,
    40), (1, 2, 11, 4, 41), (3, 3, 11, 4, 35), (4, 6, 11, 4, 36), (7, 7, 11, 4, 35), (8, 11, 11, 4, 42), (12, 12,
    11, 4, 35), (13, 15, 11, 4, 36), (16, 16, 11, 4, 35), (0, 0, 12, 4, 40), (1, 2, 12, 4, 41), (3, 3, 12, 4, 35),
    (4, 6, 12, 4, 36), (7, 7, 12, 4, 35), (8, 11, 12, 4, 42), (12, 12, 12, 4, 35), (13, 15, 12, 4, 36), (16, 16, 12,
    4, 35), (0, 0, 13, 4, 40), (1, 2, 13, 4, 41), (3, 3, 13, 4, 35), (4, 5, 13, 4, 36), (9, 9, 13, 4, 22), (10, 10,
    13, 4, 36), (11, 11, 13, 4, 42), (12, 12, 13, 4, 35), (13, 15, 13, 4, 36), (16, 16, 13, 4, 35), (0, 0, 14, 4,
    40), (1, 2, 14, 4, 41), (3, 3, 14, 4, 35), (4, 5, 14, 4, 42), (9, 9, 14, 4, 22), (10, 11, 14, 4, 36), (12, 12,
    14, 4, 35), (13, 15, 14, 4, 36), (16, 16, 14, 4, 35), (0, 0, 15, 4, 43), (1, 2, 15, 4, 44), (3, 3, 15, 4, 35),
    (4, 6, 15, 4, 39), (7, 7, 15, 4, 35), (8, 11, 15, 4, 36), (12, 12, 15, 4, 35), (13, 15, 15, 4, 36), (16, 16, 15,
    4, 35), (3, 3, 16, 4, 35), (4, 6, 16, 4, 36), (7, 7, 16, 4, 35), (8, 11, 16, 4, 36), (12, 12, 16, 4, 35), (13,
    15, 16, 4, 36), (16, 16, 16, 4, 35), (3, 3, 7, 5, 45), (4, 6, 7, 5, 46), (7, 7, 7, 5, 45), (8, 11, 7, 5, 46),
    (12, 12, 7, 5, 45), (13, 15, 7, 5, 46), (16, 16, 7, 5, 45), (0, 0, 8, 5, 47), (1, 2, 8, 5, 4), (3, 3, 8, 5, 46),
    (6, 6, 8, 5, 40), (7, 7, 8, 5, 46), (8, 8, 8, 5, 48), (9, 9, 8, 5, 49), (12, 12, 8, 5, 46), (13, 13, 8, 5, 50),
    (14, 14, 8, 5, 51), (15, 15, 8, 5, 44), (16, 16, 8, 5, 46), (0, 0, 9, 5, 6), (3, 3, 9, 5, 46), (5, 5, 9, 5, 52),
    (6, 6, 9, 5, 53), (7, 7, 9, 5, 46), (12, 12, 9, 5, 46), (14, 14, 9, 5, 54), (16, 16, 9, 5, 46), (0, 0, 10, 5,
    6), (3, 3, 10, 5, 46), (5, 5, 10, 5, 52), (6, 6, 10, 5, 53), (7, 9, 10, 5, 46), (10, 10, 10, 5, 55), (11, 12,
    10, 5, 46), (15, 15, 10, 5, 56), (16, 16, 10, 5, 46), (0, 0, 11, 5, 6), (3, 3, 11, 5, 57), (7, 7, 11, 5, 58),
    (12, 12, 11, 5, 59), (15, 15, 11, 5, 60), (16, 16, 11, 5, 46), (0, 0, 12, 5, 6), (3, 3, 12, 5, 61), (7, 7, 12,
    5, 46), (8, 8, 12, 5, 19), (12, 12, 12, 5, 46), (15, 15, 12, 5, 60), (16, 16, 12, 5, 46), (0, 0, 13, 5, 6), (2,
    2, 13, 5, 62), (3, 3, 13, 5, 46), (6, 6, 13, 5, 46), (11, 11, 13, 5, 63), (12, 12, 13, 5, 46), (15, 15, 13, 5,
    64), (16, 16, 13, 5, 46), (0, 0, 14, 5, 6), (2, 2, 14, 5, 65), (3, 3, 14, 5, 46), (4, 4, 14, 5, 66), (6, 6, 14,
    5, 46), (12, 12, 14, 5, 46), (14, 14, 14, 5, 66), (16, 16, 14, 5, 46), (0, 0, 15, 5, 67), (1, 2, 15, 5, 4), (3,
    3, 15, 5, 46), (4, 4, 15, 5, 68), (5, 5, 15, 5, 38), (6, 7, 15, 5, 46), (8, 8, 15, 5, 69), (9, 10, 15, 5, 38),
    (12, 12, 15, 5, 46), (13, 13, 15, 5, 38), (14, 14, 15, 5, 68), (15, 15, 15, 5, 70), (16, 16, 15, 5, 46), (3, 3,
    16, 5, 45), (4, 6, 16, 5, 46), (7, 7, 16, 5, 45), (8, 11, 16, 5, 46), (12, 12, 16, 5, 45), (13, 15, 16, 5, 46),
    (16, 16, 16, 5, 45), (3, 3, 7, 6, 45), (4, 4, 7, 6, 46), (5, 5, 7, 6, 28), (6, 6, 7, 6, 46), (7, 7, 7, 6, 45),
    (8, 8, 7, 6, 46), (9, 10, 7, 6, 28), (11, 11, 7, 6, 46), (12, 12, 7, 6, 45), (13, 13, 7, 6, 46), (14, 14, 7, 6,
    28), (15, 15, 7, 6, 46), (16, 16, 7, 6, 45), (3, 3, 8, 6, 46), (6, 6, 8, 6, 71), (7, 7, 8, 6, 46), (12, 12, 8,
    6, 46), (15, 15, 8, 6, 71), (16, 16, 8, 6, 46), (3, 3, 9, 6, 46), (7, 7, 9, 6, 46), (12, 12, 9, 6, 46), (16, 16,
    9, 6, 46), (3, 3, 10, 6, 46), (7, 9, 10, 6, 46), (10, 10, 10, 6, 72), (11, 12, 10, 6, 46), (16, 16, 10, 6, 46),
    (3, 3, 11, 6, 73), (7, 7, 11, 6, 74), (12, 12, 11, 6, 75), (15, 15, 11, 6, 13), (16, 16, 11, 6, 46), (3, 3, 12,
    6, 76), (7, 7, 12, 6, 46), (12, 12, 12, 6, 46), (15, 15, 12, 6, 13), (16, 16, 12, 6, 46), (3, 3, 13, 6, 46), (6,
    6, 13, 6, 46), (11, 11, 13, 6, 63), (12, 12, 13, 6, 46), (16, 16, 13, 6, 46), (3, 3, 14, 6, 46), (6, 6, 14, 6,
    46), (12, 12, 14, 6, 46), (16, 16, 14, 6, 46), (3, 3, 15, 6, 46), (5, 5, 15, 6, 71), (6, 7, 15, 6, 46), (10, 10,
    15, 6, 33), (12, 12, 15, 6, 46), (13, 13, 15, 6, 71), (16, 16, 15, 6, 46), (3, 3, 16, 6, 45), (4, 4, 16, 6, 46),
    (5, 5, 16, 6, 28), (6, 6, 16, 6, 46), (7, 7, 16, 6, 45), (8, 8, 16, 6, 46), (9, 10, 16, 6, 28), (11, 11, 16, 6,
    46), (12, 12, 16, 6, 45), (13, 13, 16, 6, 46), (14, 14, 16, 6, 28), (15, 15, 16, 6, 46), (16, 16, 16, 6, 45),
    (3, 3, 7, 7, 45), (4, 4, 7, 7, 46), (5, 5, 7, 7, 28), (6, 6, 7, 7, 46), (7, 7, 7, 7, 45), (8, 8, 7, 7, 46), (9,
    10, 7, 7, 28), (11, 11, 7, 7, 46), (12, 12, 7, 7, 45), (13, 13, 7, 7, 46), (14, 14, 7, 7, 28), (15, 15, 7, 7,
    46), (16, 16, 7, 7, 45), (3, 3, 8, 7, 46), (7, 7, 8, 7, 46), (12, 12, 8, 7, 46), (16, 16, 8, 7, 46), (3, 3, 9,
    7, 46), (7, 7, 9, 7, 46), (12, 12, 9, 7, 46), (16, 16, 9, 7, 46), (2, 2, 10, 7, 34), (3, 3, 10, 7, 46), (7, 12,
    10, 7, 46), (16, 16, 10, 7, 46), (3, 3, 11, 7, 46), (7, 7, 11, 7, 46), (12, 12, 11, 7, 46), (15, 15, 11, 7, 13),
    (16, 16, 11, 7, 46), (3, 3, 12, 7, 46), (7, 7, 12, 7, 46), (12, 12, 12, 7, 46), (15, 15, 12, 7, 13), (16, 16,
    12, 7, 46), (2, 2, 13, 7, 34), (3, 3, 13, 7, 46), (6, 6, 13, 7, 46), (11, 11, 13, 7, 63), (12, 12, 13, 7, 46),
    (16, 16, 13, 7, 46), (3, 3, 14, 7, 46), (6, 6, 14, 7, 46), (12, 12, 14, 7, 46), (16, 16, 14, 7, 46), (3, 3, 15,
    7, 46), (6, 7, 15, 7, 46), (12, 12, 15, 7, 46), (16, 16, 15, 7, 46), (3, 3, 16, 7, 45), (4, 4, 16, 7, 46), (5,
    5, 16, 7, 28), (6, 6, 16, 7, 46), (7, 7, 16, 7, 45), (8, 8, 16, 7, 46), (9, 10, 16, 7, 28), (11, 11, 16, 7, 46),
    (12, 12, 16, 7, 45), (13, 13, 16, 7, 46), (14, 14, 16, 7, 28), (15, 15, 16, 7, 46), (16, 16, 16, 7, 45), (3, 3,
    7, 8, 45), (4, 6, 7, 8, 46), (7, 7, 7, 8, 45), (8, 11, 7, 8, 46), (12, 12, 7, 8, 45), (13, 15, 7, 8, 46), (16,
    16, 7, 8, 45), (3, 3, 8, 8, 46), (7, 7, 8, 8, 46), (12, 12, 8, 8, 46), (16, 16, 8, 8, 46), (3, 3, 9, 8, 46), (7,
    7, 9, 8, 46), (12, 12, 9, 8, 46), (16, 16, 9, 8, 46), (2, 2, 10, 8, 77), (3, 3, 10, 8, 46), (7, 12, 10, 8, 46),
    (16, 16, 10, 8, 46), (3, 3, 11, 8, 46), (7, 7, 11, 8, 46), (12, 12, 11, 8, 46), (15, 15, 11, 8, 13), (16, 16,
    11, 8, 46), (3, 3, 12, 8, 46), (7, 7, 12, 8, 46), (9, 9, 12, 8, 34), (12, 12, 12, 8, 46), (15, 15, 12, 8, 13),
    (16, 16, 12, 8, 46), (2, 2, 13, 8, 77), (3, 3, 13, 8, 46), (6, 7, 13, 8, 46), (11, 11, 13, 8, 63), (12, 12, 13,
    8, 46), (16, 16, 13, 8, 46), (3, 3, 14, 8, 46), (6, 7, 14, 8, 46), (12, 12, 14, 8, 46), (16, 16, 14, 8, 46), (3,
    3, 15, 8, 46), (6, 7, 15, 8, 46), (12, 12, 15, 8, 46), (16, 16, 15, 8, 46), (3, 3, 16, 8, 45), (4, 6, 16, 8,
    46), (7, 7, 16, 8, 45), (8, 11, 16, 8, 46), (12, 12, 16, 8, 45), (13, 15, 16, 8, 46), (16, 16, 16, 8, 45), (2,
    17, 6, 9, 78), (3, 3, 7, 9, 35), (4, 6, 7, 9, 79), (7, 7, 7, 9, 35), (8, 11, 7, 9, 79), (12, 12, 7, 9, 35), (13,
    15, 7, 9, 79), (16, 16, 7, 9, 35), (3, 3, 8, 9, 35), (4, 6, 8, 9, 46), (7, 7, 8, 9, 35), (8, 11, 8, 9, 46), (12,
    12, 8, 9, 35), (13, 15, 8, 9, 46), (16, 16, 8, 9, 35), (3, 3, 9, 9, 35), (4, 6, 9, 9, 46), (7, 7, 9, 9, 35), (8,
    11, 9, 9, 46), (12, 12, 9, 9, 35), (13, 15, 9, 9, 46), (16, 16, 9, 9, 35), (3, 3, 10, 9, 35), (4, 6, 10, 9, 46),
    (7, 7, 10, 9, 35), (8, 11, 10, 9, 46), (12, 12, 10, 9, 35), (13, 15, 10, 9, 46), (16, 16, 10, 9, 35), (3, 3, 11,
    9, 35), (4, 6, 11, 9, 46), (7, 7, 11, 9, 35), (8, 11, 11, 9, 46), (12, 12, 11, 9, 35), (13, 14, 11, 9, 46), (15,
    15, 11, 9, 13), (16, 16, 11, 9, 35), (3, 3, 12, 9, 35), (4, 6, 12, 9, 46), (7, 7, 12, 9, 35), (8, 11, 12, 9,
    46), (12, 12, 12, 9, 35), (13, 14, 12, 9, 46), (15, 15, 12, 9, 13), (16, 16, 12, 9, 35), (3, 3, 13, 9, 35), (4,
    6, 13, 9, 46), (7, 7, 13, 9, 35), (8, 10, 13, 9, 46), (11, 11, 13, 9, 63), (12, 12, 13, 9, 35), (13, 15, 13, 9,
    46), (16, 16, 13, 9, 35), (3, 3, 14, 9, 35), (4, 6, 14, 9, 46), (7, 7, 14, 9, 35), (8, 11, 14, 9, 46), (12, 12,
    14, 9, 35), (13, 15, 14, 9, 46), (16, 16, 14, 9, 35), (3, 3, 15, 9, 35), (4, 6, 15, 9, 46), (7, 7, 15, 9, 35),
    (8, 11, 15, 9, 46), (12, 12, 15, 9, 35), (13, 15, 15, 9, 46), (16, 16, 15, 9, 35), (3, 3, 16, 9, 35), (4, 6, 16,
    9, 79), (7, 7, 16, 9, 35), (8, 11, 16, 9, 79), (12, 12, 16, 9, 35), (13, 15, 16, 9, 79), (16, 16, 16, 9, 35),
    (2, 17, 17, 9, 80), (2, 17, 7, 10, 78), (3, 3, 8, 10, 13), (4, 15, 8, 10, 41), (16, 16, 8, 10, 13), (3, 3, 9,
    10, 13), (4, 5, 9, 10, 81), (6, 6, 9, 10, 82), (8, 10, 9, 10, 82), (11, 11, 9, 10, 50), (12, 15, 9, 10, 82),
    (16, 16, 9, 10, 13), (3, 3, 10, 10, 13), (4, 5, 10, 10, 82), (14, 15, 10, 10, 83), (16, 16, 10, 10, 13), (3, 3,
    11, 10, 13), (15, 16, 11, 10, 13), (3, 3, 12, 10, 13), (15, 16, 12, 10, 13), (3, 3, 13, 10, 13), (4, 5, 13, 10,
    81), (6, 6, 13, 10, 11), (16, 16, 13, 10, 13), (3, 3, 14, 10, 13), (4, 5, 14, 10, 81), (6, 6, 14, 10, 84), (13,
    14, 14, 10, 24), (16, 16, 14, 10, 13), (3, 3, 15, 10, 13), (4, 15, 15, 10, 41), (16, 16, 15, 10, 13), (2, 17,
    16, 10, 80), (2, 3, 8, 11, 78), (4, 4, 8, 11, 41), (5, 6, 8, 11, 28), (7, 7, 8, 11, 41), (8, 11, 8, 11, 78),
    (12, 12, 8, 11, 41), (13, 14, 8, 11, 28), (15, 15, 8, 11, 41), (16, 17, 8, 11, 78), (3, 3, 9, 11, 13), (4, 4, 9,
    11, 44), (7, 7, 9, 11, 44), (9, 9, 9, 11, 82), (12, 12, 9, 11, 82), (15, 15, 9, 11, 82), (16, 16, 9, 11, 13),
    (3, 3, 10, 11, 13), (14, 14, 10, 11, 71), (16, 16, 10, 11, 13), (3, 3, 11, 11, 85), (15, 16, 11, 11, 13), (3, 3,
    12, 11, 85), (15, 16, 12, 11, 13), (3, 3, 13, 11, 13), (4, 4, 13, 11, 81), (6, 6, 13, 11, 71), (16, 16, 13, 11,
    13), (3, 3, 14, 11, 13), (4, 5, 14, 11, 81), (13, 13, 14, 11, 24), (16, 16, 14, 11, 13), (2, 17, 15, 11, 80),
    (4, 4, 8, 12, 86), (5, 6, 8, 12, 28), (7, 7, 8, 12, 87), (12, 12, 8, 12, 86), (13, 14, 8, 12, 28), (15, 15, 8,
    12, 87), (2, 3, 9, 12, 78), (4, 4, 9, 12, 88), (7, 7, 9, 12, 89), (8, 11, 9, 12, 78), (12, 12, 9, 12, 88), (15,
    15, 9, 12, 89), (16, 17, 9, 12, 78), (3, 3, 10, 12, 13), (4, 4, 10, 12, 44), (7, 12, 10, 12, 44), (15, 15, 10,
    12, 44), (16, 16, 10, 12, 13), (3, 3, 11, 12, 13), (15, 16, 11, 12, 13), (3, 3, 12, 12, 13), (15, 16, 12, 12,
    13), (3, 3, 13, 12, 13), (4, 15, 13, 12, 38), (16, 16, 13, 12, 13), (2, 17, 14, 12, 80), (5, 5, 8, 13, 86), (6,
    6, 8, 13, 87), (13, 13, 8, 13, 86), (14, 14, 8, 13, 87), (5, 5, 9, 13, 86), (6, 6, 9, 13, 87), (13, 13, 9, 13,
    86), (14, 14, 9, 13, 87), (2, 4, 10, 13, 78), (5, 5, 10, 13, 88), (6, 6, 10, 13, 89), (7, 12, 10, 13, 78), (13,
    13, 10, 13, 88), (14, 14, 10, 13, 89), (15, 17, 10, 13, 78), (3, 3, 11, 13, 13), (4, 14, 11, 13, 44), (15, 16,
    11, 13, 13), (3, 3, 12, 13, 13), (4, 14, 12, 13, 38), (15, 16, 12, 13, 13), (2, 17, 13, 13, 80), (2, 14, 11, 14,
    78), (15, 15, 11, 14, 13), (16, 17, 11, 14, 78), (2, 14, 12, 14, 80), (15, 15, 12, 14, 13), (16, 17, 12, 14,
    80), (15, 15, 11, 15, 13), (15, 15, 12, 15, 13), (15, 15, 10, 16, 90), (14, 14, 11, 16, 91), (15, 15, 11, 16,
    60), (16, 16, 11, 16, 92), (14, 14, 12, 16, 91), (15, 15, 12, 16, 60), (16, 16, 12, 16, 92), (15, 15, 13, 16,
    93),
)


def _mondo(ed):
    """(quarti, mondo) per il lotto di `ed`, o None se e' piu' piccolo del disegno."""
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


def disegno_locanda(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il disegno di Alessio (18 x 18)."""
    return _mondo(ed) is not None


def posa_locanda(posa, tav, ed) -> bool:
    """Posa la locanda nel lotto di `ed`; falso se il lotto e' piu' piccolo di 18 (resta la locanda parametrica)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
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


def manichini(ed) -> list:
    """I due manichini spogli della locanda (entita'); vuoto se non c'e' la locanda disegnata."""
    from .torri import Manichino

    if getattr(ed, "tipologia", "") != "locanda":
        return []
    m = _mondo(ed)
    if m is None:
        return []
    quarti, mondo = m
    out = []
    for i, (u, yy, v, rot) in enumerate(_MANICHINI):
        gx, gz = mondo(u, v)
        out.append(Manichino(x=gx + 0.5, y=float(ed.base + yy), z=gz + 0.5,
                             rotazione=(rot + 90.0 * quarti) % 360.0, seme=ed.seme * 13 + i, pezzi=()))
    return out
