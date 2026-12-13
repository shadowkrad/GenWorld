"""La bottega artigiana del concept, come l'ha rifatta Alessio in gioco il 2026-11-27 (docs/concept/bottega).

E' un disegno a mano di 9 x 9 (stalla di pietra a pianterreno, piano di legno che sporge di un blocco, sottotetto con i
letti e il camino, un banco di vendita sotto un tendalino davanti): non si stira, perche' ogni colonna ha le sue finestre
e i suoi arredi. Si posa dove sta il lotto: la porta guarda la strada (`ed.porta`), la facciata e' centrata sul lato
e dove il lotto e' piu' grande c'e' il selciato di andesite, come nel suo mondo.

I dati sono blocchi per tipo (`_BLOCCHI`) e file di blocchi uguali lungo la facciata (`_RUN`: u0, u1, v, yy, tipo), in un
riferimento locale con la porta a NORD: u verso est lungo la facciata, v verso l'interno (la parete della porta e' a
v = 0) e yy sopra il pavimento (le fondamenta stanno a yy = -1)."""

from __future__ import annotations

NORD, EST, SUD, OVEST = range(4)
_GIRO = {"north": "east", "east": "south", "south": "west", "west": "north"}
_LATI = ("north", "east", "south", "west")
LATO = 9

_BLOCCHI = (
    ('stone_bricks', {'variant': 'normal'}), ('fence', {'east': 'false', 'material': 'spruce', 'north': 'false',
    'south': 'false', 'west': 'false'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'spruce',
    'shape': 'outer_right'}), ('slab', {'material': 'spruce', 'type': 'top'}), ('stairs', {'facing': 'south',
    'half': 'top', 'material': 'spruce', 'shape': 'straight'}), ('door', {'facing': 'north', 'half': 'lower',
    'hinge': 'left', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('door', {'facing': 'north',
    'half': 'lower', 'hinge': 'right', 'material': 'spruce', 'open': 'true', 'powered': 'false'}), ('stairs',
    {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}), ('trapdoor', {'facing':
    'north', 'half': 'top', 'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('furnace', {'facing':
    'east', 'lit': 'false'}), ('planks', {'material': 'spruce'}), ('chest', {'connection': 'none', 'facing':
    'east', 'material': 'wood'}), ('lantern', {'hanging': 'false', 'material': 'iron'}), ('crafting_table', {}),
    ('anvil', {'damage': 'normal', 'facing': 'north'}), ('stairs', {'facing': 'west', 'half': 'bottom',
    'material': 'spruce', 'shape': 'straight'}), ('door', {'facing': 'north', 'half': 'upper', 'hinge': 'left',
    'material': 'spruce', 'open': 'false', 'powered': 'false'}), ('door', {'facing': 'north', 'half': 'upper',
    'hinge': 'right', 'material': 'spruce', 'open': 'true', 'powered': 'false'}), ('flower_pot', {'plant':
    'poppy', 'update': 'false'}), ('cobblestone', {}), ('fence', {'east': 'false', 'material': 'spruce', 'north':
    'false', 'south': 'false', 'west': 'true'}), ('slab', {'material': 'white_wool', 'type': 'bottom'}),
    ('slab', {'material': 'red_wool', 'type': 'bottom'}), ('trapdoor', {'facing': 'north', 'half': 'top',
    'material': 'oak', 'open': 'false', 'powered': 'false'}), ('stairs', {'facing': 'east', 'half': 'top',
    'material': 'spruce', 'shape': 'outer_right'}), ('stairs', {'facing': 'east', 'half': 'top', 'material':
    'spruce', 'shape': 'straight'}), ('trapdoor', {'facing': 'east', 'half': 'top', 'material': 'oak', 'open':
    'false', 'powered': 'false'}), ('stairs', {'facing': 'east', 'half': 'top', 'material': 'spruce', 'shape':
    'outer_left'}), ('stairs', {'facing': 'north', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    ('stairs', {'facing': 'north', 'half': 'top', 'material': 'spruce', 'shape': 'outer_left'}), ('trapdoor',
    {'facing': 'north', 'half': 'bottom', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('trapdoor',
    {'facing': 'west', 'half': 'bottom', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('trapdoor',
    {'facing': 'east', 'half': 'bottom', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('log',
    {'axis': 'y', 'material': 'oak', 'stripped': 'true'}), ('wood', {'axis': 'y', 'material': 'birch',
    'stripped': 'true'}), ('cauldron', {'cauldron_liquid': 'water', 'level': '0'}), ('wood', {'axis': 'z',
    'material': 'birch', 'stripped': 'true'}), ('blast_furnace', {'facing': 'east', 'lit': 'false'}), ('smoker',
    {'facing': 'east', 'lit': 'false'}), ('carpet', {'color': 'black'}), ('trapdoor', {'facing': 'south',
    'half': 'bottom', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('stairs', {'facing': 'east',
    'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}), ('wood', {'axis': 'x', 'material': 'birch',
    'stripped': 'true'}), ('plant', {'plant_type': 'azure_bluet'}), ('plant', {'plant_type': 'allium'}),
    ('plant', {'plant_type': 'poppy'}), ('bars', {'east': 'true', 'material': 'iron', 'north': 'false', 'south':
    'false', 'west': 'true'}), ('bars', {'east': 'false', 'material': 'iron', 'north': 'true', 'south': 'true',
    'west': 'false'}), ('plant', {'plant_type': 'blue_orchid'}), ('lantern', {'hanging': 'true', 'material':
    'iron'}), ('log', {'axis': 'z', 'material': 'oak', 'stripped': 'true'}), ('log', {'axis': 'x', 'material':
    'oak', 'stripped': 'true'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'deepslate_tile',
    'shape': 'straight'}), ('bookshelf', {}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material':
    'spruce', 'shape': 'straight'}), ('bed', {'color': 'light_blue', 'facing': 'north', 'occupied': 'false',
    'part': 'head'}), ('stairs', {'facing': 'south', 'half': 'top', 'material': 'cobblestone', 'shape':
    'straight'}), ('bed', {'color': 'light_blue', 'facing': 'north', 'occupied': 'false', 'part': 'foot'}),
    ('campfire', {'facing': 'west', 'lit': 'true', 'signal_fire': 'false'}), ('carpet', {'color': 'cyan'}),
    ('stairs', {'facing': 'north', 'half': 'top', 'material': 'cobblestone', 'shape': 'straight'}), ('stairs',
    {'facing': 'north', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'straight'}), ('stairs',
    {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}), ('stairs', {'facing':
    'south', 'half': 'bottom', 'material': 'cobblestone', 'shape': 'straight'}), ('slab', {'material':
    'cobblestone', 'type': 'top'}), ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'cobblestone',
    'shape': 'straight'}), ('glass_pane', {'east': 'true', 'north': 'false', 'south': 'false', 'west': 'true'}),
    ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'cobblestone', 'shape': 'straight'}), ('stairs',
    {'facing': 'east', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'straight'}), ('stairs',
    {'facing': 'west', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'straight'}), ('stairs',
    {'facing': 'east', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'inner_right'}), ('stairs',
    {'facing': 'south', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'inner_right'}), ('stairs',
    {'facing': 'south', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'inner_left'}), ('stairs',
    {'facing': 'west', 'half': 'bottom', 'material': 'deepslate_tile', 'shape': 'inner_left'}), ('stairs',
    {'facing': 'east', 'half': 'top', 'material': 'deepslate_tile', 'shape': 'straight'}), ('slab', {'material':
    'deepslate_tile', 'type': 'top'}), ('stairs', {'facing': 'west', 'half': 'top', 'material':
    'deepslate_tile', 'shape': 'straight'}), ('slab', {'material': 'deepslate_tile', 'type': 'bottom'}),
    ('trapdoor', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered':
    'false'}), ('trapdoor', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'open': 'true',
    'powered': 'false'}), ('campfire', {'facing': 'south', 'lit': 'true', 'signal_fire': 'false'}), ('trapdoor',
    {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered': 'false'}),
    ('trapdoor', {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'open': 'true', 'powered':
    'false'}),
)

_RUN = (
    (0, 8, 0, -1, 0), (0, 8, 1, -1, 0), (0, 8, 2, -1, 0), (0, 8, 3, -1, 0), (0, 8, 4, -1, 0), (0, 8, 5, -1, 0),
    (0, 8, 6, -1, 0), (0, 8, 7, -1, 0), (0, 8, 8, -1, 0), (4, 4, -3, 0, 1), (7, 7, -3, 0, 1), (4, 4, -1, 0, 2),
    (5, 6, -1, 0, 3), (7, 7, -1, 0, 4), (0, 0, 0, 0, 0), (1, 1, 0, 0, 5), (2, 2, 0, 0, 6), (3, 3, 0, 0, 0), (4,
    4, 0, 0, 7), (8, 8, 0, 0, 0), (0, 0, 1, 0, 0), (4, 4, 1, 0, 8), (8, 8, 1, 0, 0), (0, 0, 2, 0, 0), (4, 4, 2,
    0, 7), (8, 8, 2, 0, 0), (0, 0, 3, 0, 0), (1, 1, 3, 0, 9), (4, 4, 3, 0, 10), (8, 8, 3, 0, 10), (9, 9, 3, 0,
    11), (0, 0, 4, 0, 0), (1, 1, 4, 0, 9), (3, 3, 4, 0, 12), (4, 5, 4, 0, 10), (6, 7, 4, 0, 4), (8, 8, 4, 0,
    10), (0, 0, 5, 0, 0), (1, 1, 5, 0, 13), (8, 8, 5, 0, 10), (9, 9, 5, 0, 14), (0, 0, 6, 0, 0), (1, 1, 6, 0,
    13), (8, 8, 6, 0, 0), (0, 0, 7, 0, 0), (1, 4, 7, 0, 10), (5, 5, 7, 0, 15), (8, 8, 7, 0, 0), (0, 8, 8, 0, 0),
    (4, 4, -3, 1, 1), (7, 7, -3, 1, 1), (0, 0, 0, 1, 0), (1, 1, 0, 1, 16), (2, 2, 0, 1, 17), (3, 3, 0, 1, 0),
    (8, 8, 0, 1, 0), (0, 0, 1, 1, 0), (8, 8, 1, 1, 0), (0, 0, 2, 1, 0), (4, 4, 2, 1, 18), (5, 5, 2, 1, 10), (8,
    8, 2, 1, 0), (0, 0, 3, 1, 0), (1, 1, 3, 1, 19), (0, 0, 4, 1, 0), (1, 1, 4, 1, 19), (4, 4, 4, 1, 1), (0, 0,
    5, 1, 0), (0, 0, 6, 1, 0), (8, 8, 6, 1, 0), (0, 0, 7, 1, 0), (1, 3, 7, 1, 10), (4, 4, 7, 1, 15), (8, 8, 7,
    1, 0), (0, 8, 8, 1, 0), (4, 4, -3, 2, 1), (7, 7, -3, 2, 1), (0, 3, 0, 2, 0), (8, 8, 0, 2, 0), (0, 0, 1, 2,
    0), (2, 4, 1, 2, 10), (8, 8, 1, 2, 0), (0, 0, 2, 2, 0), (3, 7, 2, 2, 10), (8, 8, 2, 2, 0), (0, 0, 3, 2, 0),
    (1, 1, 3, 2, 19), (8, 8, 3, 2, 10), (0, 0, 4, 2, 0), (1, 1, 4, 2, 19), (4, 4, 4, 2, 1), (0, 0, 5, 2, 0), (0,
    0, 6, 2, 0), (8, 8, 6, 2, 0), (9, 9, 6, 2, 20), (0, 0, 7, 2, 0), (1, 2, 7, 2, 10), (3, 3, 7, 2, 15), (8, 8,
    7, 2, 0), (0, 8, 8, 2, 0), (4, 4, -3, 3, 21), (5, 5, -3, 3, 22), (6, 6, -3, 3, 21), (7, 7, -3, 3, 22), (1,
    2, -2, 3, 23), (4, 4, -2, 3, 21), (5, 5, -2, 3, 22), (6, 6, -2, 3, 21), (7, 7, -2, 3, 22), (-1, -1, -1, 3,
    24), (0, 0, -1, 3, 4), (1, 2, -1, 3, 3), (3, 3, -1, 3, 4), (4, 7, -1, 3, 10), (8, 8, -1, 3, 4), (9, 9, -1,
    3, 2), (-1, -1, 0, 3, 25), (0, 8, 0, 3, 10), (9, 9, 0, 3, 7), (-1, -1, 1, 3, 25), (0, 8, 1, 3, 10), (9, 9,
    1, 3, 7), (10, 10, 1, 3, 26), (-1, -1, 2, 3, 25), (0, 8, 2, 3, 10), (9, 9, 2, 3, 7), (10, 10, 2, 3, 26),
    (-1, -1, 3, 3, 25), (0, 0, 3, 3, 10), (1, 1, 3, 3, 19), (2, 8, 3, 3, 10), (9, 9, 3, 3, 7), (-1, -1, 4, 3,
    25), (0, 0, 4, 3, 10), (1, 1, 4, 3, 19), (2, 8, 4, 3, 10), (9, 9, 4, 3, 7), (-1, -1, 5, 3, 25), (0, 8, 5, 3,
    10), (9, 9, 5, 3, 7), (-1, -1, 6, 3, 25), (0, 8, 6, 3, 10), (9, 9, 6, 3, 7), (10, 10, 6, 3, 26), (-1, -1, 7,
    3, 25), (0, 1, 7, 3, 10), (2, 2, 7, 3, 15), (6, 8, 7, 3, 10), (9, 9, 7, 3, 7), (10, 10, 7, 3, 26), (-1, -1,
    8, 3, 25), (0, 8, 8, 3, 10), (9, 9, 8, 3, 7), (-1, -1, 9, 3, 27), (0, 8, 9, 3, 28), (9, 9, 9, 3, 29), (1, 2,
    -3, 4, 30), (6, 7, -3, 4, 30), (0, 0, -2, 4, 31), (3, 3, -2, 4, 32), (5, 5, -2, 4, 31), (8, 8, -2, 4, 32),
    (-1, -1, -1, 4, 33), (0, 3, -1, 4, 34), (4, 4, -1, 4, 33), (5, 8, -1, 4, 34), (9, 9, -1, 4, 33), (-1, -1, 0,
    4, 34), (0, 0, 0, 4, 35), (9, 9, 0, 4, 36), (10, 10, 0, 4, 30), (-1, -1, 1, 4, 34), (0, 0, 1, 4, 37), (9, 9,
    1, 4, 34), (11, 11, 1, 4, 32), (-1, -1, 2, 4, 34), (0, 0, 2, 4, 38), (3, 6, 2, 4, 39), (9, 9, 2, 4, 34),
    (11, 11, 2, 4, 32), (-1, -1, 3, 4, 34), (0, 1, 3, 4, 19), (3, 6, 3, 4, 39), (9, 9, 3, 4, 34), (10, 10, 3, 4,
    40), (-1, -1, 4, 4, 34), (0, 1, 4, 4, 19), (3, 6, 4, 4, 39), (9, 9, 4, 4, 34), (-1, -1, 5, 4, 34), (0, 0, 5,
    4, 7), (3, 6, 5, 4, 39), (9, 9, 5, 4, 34), (10, 10, 5, 4, 30), (-1, -1, 6, 4, 34), (0, 0, 6, 4, 13), (9, 9,
    6, 4, 34), (11, 11, 6, 4, 32), (-1, -1, 7, 4, 36), (0, 0, 7, 4, 7), (9, 9, 7, 4, 34), (11, 11, 7, 4, 32),
    (-1, -1, 8, 4, 34), (2, 2, 8, 4, 41), (3, 8, 8, 4, 10), (9, 9, 8, 4, 34), (10, 10, 8, 4, 40), (-1, -1, 9, 4,
    33), (0, 3, 9, 4, 34), (4, 4, 9, 4, 33), (5, 6, 9, 4, 34), (7, 7, 9, 4, 42), (8, 8, 9, 4, 34), (9, 9, 9, 4,
    33), (1, 1, -2, 5, 43), (2, 2, -2, 5, 44), (6, 6, -2, 5, 45), (7, 7, -2, 5, 44), (-1, -1, -1, 5, 33), (0, 0,
    -1, 5, 42), (1, 2, -1, 5, 46), (3, 3, -1, 5, 34), (4, 4, -1, 5, 33), (5, 5, -1, 5, 34), (6, 7, -1, 5, 46),
    (8, 8, -1, 5, 34), (9, 9, -1, 5, 33), (-1, -1, 0, 5, 34), (0, 0, 0, 5, 3), (9, 9, 0, 5, 34), (-1, -1, 1, 5,
    34), (0, 0, 1, 5, 3), (9, 9, 1, 5, 47), (10, 10, 1, 5, 45), (-1, -1, 2, 5, 34), (0, 0, 2, 5, 3), (9, 9, 2,
    5, 47), (10, 10, 2, 5, 48), (-1, -1, 3, 5, 34), (0, 1, 3, 5, 19), (9, 9, 3, 5, 34), (-1, -1, 4, 5, 34), (0,
    1, 4, 5, 19), (9, 9, 4, 5, 34), (-1, -1, 5, 5, 34), (9, 9, 5, 5, 34), (-1, -1, 6, 5, 36), (9, 9, 6, 5, 47),
    (10, 10, 6, 5, 48), (-1, -1, 7, 5, 34), (9, 9, 7, 5, 47), (10, 10, 7, 5, 45), (-1, -1, 8, 5, 34), (3, 3, 8,
    5, 41), (4, 8, 8, 5, 10), (9, 9, 8, 5, 34), (-1, -1, 9, 5, 33), (0, 0, 9, 5, 42), (1, 3, 9, 5, 34), (4, 4,
    9, 5, 33), (5, 8, 9, 5, 34), (9, 9, 9, 5, 33), (-1, -1, -1, 6, 33), (0, 0, -1, 6, 42), (1, 2, -1, 6, 3), (3,
    3, -1, 6, 34), (4, 4, -1, 6, 33), (5, 5, -1, 6, 42), (6, 7, -1, 6, 3), (8, 8, -1, 6, 34), (9, 9, -1, 6, 33),
    (-1, -1, 0, 6, 36), (9, 9, 0, 6, 34), (-1, -1, 1, 6, 36), (9, 9, 1, 6, 3), (-1, -1, 2, 6, 34), (9, 9, 2, 6,
    3), (-1, -1, 3, 6, 34), (0, 1, 3, 6, 19), (9, 9, 3, 6, 34), (-1, -1, 4, 6, 34), (0, 1, 4, 6, 19), (9, 9, 4,
    6, 34), (-1, -1, 5, 6, 36), (0, 0, 5, 6, 15), (9, 9, 5, 6, 34), (-1, -1, 6, 6, 36), (0, 0, 6, 6, 15), (9, 9,
    6, 6, 3), (-1, -1, 7, 6, 36), (0, 0, 7, 6, 15), (9, 9, 7, 6, 3), (-1, -1, 8, 6, 36), (4, 4, 8, 6, 41), (5,
    8, 8, 6, 10), (9, 9, 8, 6, 34), (-1, -1, 9, 6, 33), (0, 0, 9, 6, 42), (1, 2, 9, 6, 34), (3, 3, 9, 6, 42),
    (4, 4, 9, 6, 33), (5, 5, 9, 6, 42), (6, 7, 9, 6, 34), (8, 8, 9, 6, 42), (9, 9, 9, 6, 33), (-1, -1, -1, 7,
    33), (0, 2, -1, 7, 34), (3, 3, -1, 7, 42), (4, 4, -1, 7, 33), (5, 8, -1, 7, 42), (9, 9, -1, 7, 33), (-1, -1,
    0, 7, 36), (9, 9, 0, 7, 36), (-1, -1, 1, 7, 36), (9, 9, 1, 7, 36), (-1, -1, 2, 7, 36), (9, 9, 2, 7, 36),
    (-1, -1, 3, 7, 36), (0, 1, 3, 7, 19), (9, 9, 3, 7, 36), (-1, -1, 4, 7, 34), (0, 1, 4, 7, 19), (5, 5, 4, 7,
    49), (9, 9, 4, 7, 36), (-1, -1, 5, 7, 34), (9, 9, 5, 7, 36), (-1, -1, 6, 7, 36), (9, 9, 6, 7, 36), (-1, -1,
    7, 7, 36), (9, 9, 7, 7, 36), (-1, -1, 8, 7, 34), (5, 5, 8, 7, 41), (6, 8, 8, 7, 10), (9, 9, 8, 7, 36), (-1,
    -1, 9, 7, 33), (0, 0, 9, 7, 42), (1, 2, 9, 7, 34), (3, 3, 9, 7, 42), (4, 4, 9, 7, 33), (5, 5, 9, 7, 42), (6,
    6, 9, 7, 34), (7, 8, 9, 7, 42), (9, 9, 9, 7, 33), (-1, -1, -1, 8, 50), (0, 8, -1, 8, 51), (9, 9, -1, 8, 50),
    (-1, -1, 0, 8, 50), (0, 8, 0, 8, 10), (9, 9, 0, 8, 50), (-1, -1, 1, 8, 50), (0, 8, 1, 8, 10), (9, 9, 1, 8,
    50), (-1, -1, 2, 8, 50), (0, 8, 2, 8, 10), (9, 9, 2, 8, 50), (-1, -1, 3, 8, 50), (0, 1, 3, 8, 19), (2, 8, 3,
    8, 10), (9, 9, 3, 8, 50), (-1, -1, 4, 8, 50), (0, 1, 4, 8, 19), (2, 8, 4, 8, 10), (9, 9, 4, 8, 50), (-1, -1,
    5, 8, 50), (0, 8, 5, 8, 10), (9, 9, 5, 8, 50), (-1, -1, 6, 8, 50), (0, 8, 6, 8, 10), (9, 9, 6, 8, 50), (-1,
    -1, 7, 8, 50), (0, 8, 7, 8, 10), (9, 9, 7, 8, 50), (-1, -1, 8, 8, 50), (0, 2, 8, 8, 10), (6, 6, 8, 8, 41),
    (7, 8, 8, 8, 10), (9, 9, 8, 8, 50), (-1, -1, 9, 8, 50), (0, 8, 9, 8, 51), (9, 9, 9, 8, 50), (-2, 10, -2, 9,
    52), (-1, 9, -1, 9, 34), (-1, -1, 0, 9, 34), (0, 2, 0, 9, 53), (3, 3, 0, 9, 54), (4, 5, 0, 9, 10), (6, 6, 0,
    9, 54), (7, 8, 0, 9, 53), (9, 9, 0, 9, 34), (-1, -1, 1, 9, 34), (4, 5, 1, 9, 55), (9, 9, 1, 9, 34), (-1, -1,
    2, 9, 34), (0, 1, 2, 9, 56), (4, 5, 2, 9, 57), (9, 9, 2, 9, 34), (-1, -1, 3, 9, 34), (0, 0, 3, 9, 19), (1,
    1, 3, 9, 58), (9, 9, 3, 9, 34), (-1, -1, 4, 9, 33), (0, 0, 4, 9, 19), (1, 1, 4, 9, 58), (3, 6, 4, 9, 59),
    (9, 9, 4, 9, 33), (-1, -1, 5, 9, 34), (0, 1, 5, 9, 60), (3, 6, 5, 9, 59), (9, 9, 5, 9, 34), (-1, -1, 6, 9,
    34), (3, 6, 6, 9, 59), (9, 9, 6, 9, 34), (-1, -1, 7, 9, 34), (9, 9, 7, 9, 34), (-1, -1, 8, 9, 34), (0, 2, 8,
    9, 53), (9, 9, 8, 9, 34), (-1, 8, 9, 9, 34), (9, 9, 9, 9, 36), (-2, 10, 10, 9, 61), (-2, 2, -1, 10, 52), (3,
    6, -1, 10, 62), (7, 10, -1, 10, 52), (-1, -1, 0, 10, 36), (0, 2, 0, 10, 53), (3, 3, 0, 10, 28), (4, 5, 0,
    10, 10), (6, 6, 0, 10, 28), (7, 8, 0, 10, 53), (9, 9, 0, 10, 36), (-1, -1, 1, 10, 34), (9, 9, 1, 10, 34),
    (-1, -1, 2, 10, 34), (0, 1, 2, 10, 63), (9, 9, 2, 10, 34), (-1, -1, 3, 10, 34), (0, 0, 3, 10, 19), (1, 1, 3,
    10, 64), (9, 9, 3, 10, 34), (-1, -1, 4, 10, 33), (0, 0, 4, 10, 19), (1, 1, 4, 10, 64), (9, 9, 4, 10, 33),
    (-1, -1, 5, 10, 34), (0, 1, 5, 10, 65), (9, 9, 5, 10, 34), (-1, -1, 6, 10, 34), (9, 9, 6, 10, 34), (-1, -1,
    7, 10, 34), (9, 9, 7, 10, 34), (-1, -1, 8, 10, 34), (0, 2, 8, 10, 53), (9, 9, 8, 10, 34), (-2, 10, 9, 10,
    61), (-2, 2, 0, 11, 52), (3, 3, 0, 11, 10), (4, 5, 0, 11, 66), (6, 6, 0, 11, 10), (7, 10, 0, 11, 52), (-1,
    -1, 1, 11, 34), (7, 7, 1, 11, 49), (9, 9, 1, 11, 34), (-1, -1, 2, 11, 34), (9, 9, 2, 11, 36), (-1, -1, 3,
    11, 34), (0, 0, 3, 11, 19), (1, 1, 3, 11, 67), (9, 9, 3, 11, 36), (-1, -1, 4, 11, 33), (0, 0, 4, 11, 19),
    (1, 1, 4, 11, 67), (9, 9, 4, 11, 33), (-1, -1, 5, 11, 34), (9, 9, 5, 11, 36), (-1, -1, 6, 11, 34), (9, 9, 6,
    11, 42), (-1, -1, 7, 11, 34), (6, 6, 7, 11, 49), (9, 9, 7, 11, 34), (-2, 10, 8, 11, 61), (3, 3, -1, 12, 68),
    (6, 6, -1, 12, 69), (3, 3, 0, 12, 68), (4, 5, 0, 12, 66), (6, 6, 0, 12, 69), (-2, 2, 1, 12, 52), (3, 3, 1,
    12, 70), (6, 6, 1, 12, 71), (7, 10, 1, 12, 52), (-1, -1, 2, 12, 34), (9, 9, 2, 12, 34), (-1, -1, 3, 12, 34),
    (0, 0, 3, 12, 19), (9, 9, 3, 12, 34), (-1, -1, 4, 12, 33), (0, 0, 4, 12, 19), (9, 9, 4, 12, 33), (-1, -1, 5,
    12, 34), (9, 9, 5, 12, 34), (-1, -1, 6, 12, 34), (9, 9, 6, 12, 36), (-2, 10, 7, 12, 61), (4, 4, -1, 13, 68),
    (5, 5, -1, 13, 69), (4, 4, 0, 13, 68), (5, 5, 0, 13, 69), (4, 4, 1, 13, 68), (5, 5, 1, 13, 69), (-2, 3, 2,
    13, 52), (4, 4, 2, 13, 72), (5, 5, 2, 13, 73), (6, 10, 2, 13, 52), (-1, -1, 3, 13, 36), (0, 0, 3, 13, 19),
    (9, 9, 3, 13, 36), (-1, -1, 4, 13, 33), (0, 0, 4, 13, 19), (9, 9, 4, 13, 33), (-1, -1, 5, 13, 36), (9, 9, 5,
    13, 36), (-2, 10, 6, 13, 61), (-2, -1, 3, 14, 52), (0, 0, 3, 14, 19), (1, 10, 3, 14, 52), (-2, -2, 4, 14,
    74), (-1, -1, 4, 14, 33), (0, 0, 4, 14, 19), (1, 8, 4, 14, 75), (9, 9, 4, 14, 33), (10, 10, 4, 14, 76), (-2,
    10, 5, 14, 61), (0, 0, 3, 15, 19), (-2, -1, 4, 15, 77), (0, 0, 4, 15, 19), (1, 10, 4, 15, 77), (0, 0, 3, 16,
    19), (0, 0, 4, 16, 19), (0, 0, 2, 17, 78), (-1, -1, 3, 17, 79), (0, 0, 3, 17, 80), (1, 1, 3, 17, 81), (-1,
    -1, 4, 17, 79), (0, 0, 4, 17, 80), (1, 1, 4, 17, 81), (0, 0, 5, 17, 82),
)

_BANCO = (1, 5, 0)


def _ruota(nome: str, prop: dict, quarti: int) -> dict:
    """Le proprieta' di un blocco ruotate di `quarti` giri in senso orario (nord -> est)."""
    if not quarti:
        return prop
    r = dict(prop)
    for _ in range(quarti):
        if "facing" in r and r["facing"] in _GIRO:
            r["facing"] = _GIRO[r["facing"]]
        if "axis" in r and r["axis"] in ("x", "z"):
            r["axis"] = "z" if r["axis"] == "x" else "x"
        if all(k in r for k in _LATI):
            r = {**r, **{_GIRO[k]: prop_k for k, prop_k in ((k, r[k]) for k in _LATI)}}
    return r


def costruisci_bottega(posa, tav, ed) -> bool:
    """Posa la bottega nel lotto di `ed`; falso se il lotto e' piu' piccolo di 9 (resta la bottega parametrica)."""
    from .edifici import BOTTEGA, _arredo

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

    def dentro(gx: int, gz: int) -> bool:
        return x0 <= gx <= x1 and z0 <= gz <= z1

    # il selciato di andesite attorno (fin dove arriva il lotto)
    andesite = tav.b("andesite", polished="false")
    for u in range(-3, LATO + 3):
        for v in range(-3, LATO + 3):
            if 0 <= u < LATO and 0 <= v < LATO:
                continue
            gx, gz = mondo(u, v)
            if dentro(gx, gz):
                posa(gx, ed.base - 1, gz, andesite)

    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in _BLOCCHI]
    # La terra delle fioriere: nel mini mondo c'e', ma l'importazione scarta la terra come terreno e restavano i fiori
    # sospesi (segnalato da Alessio, 2026-12-13).
    terra = tav.b("dirt", snowy="false")
    for ua, ub, v, yy, k in _RUN:
        if _BLOCCHI[k][0] == "plant":
            for u in range(ua, ub + 1):
                gx, gz = mondo(u, v)
                posa(gx, ed.base + yy - 1, gz, terra)
    banco = None
    if ed.mestiere in BOTTEGA:
        banco = _arredo(tav, BOTTEGA[ed.mestiere][0], NORD)
    for ua, ub, v, yy, k in _RUN:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            blocco = ids[k]
            if banco is not None and (u, v, yy) == _BANCO:
                blocco = banco
            posa(gx, ed.base + yy, gz, blocco)
    return True
