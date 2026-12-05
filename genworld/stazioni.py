"""La stazione del concept, come l'ha rifatta Alessio in gioco il 2026-12-05 (docs/concept/stazione).

E' un disegno a mano: la sala d'attesa di ciottoli e legno con i pali d'angolo, la porta e le finestre, la banchina con la
pensilina di lastre e le staccionate, il binario di corsa e accanto il binario morto con il respingente, tutto su un letto
di ghiaia. Il treno non c'e' ancora (Alessio lo rifara' a parte): per ora la stazione e' senza locomotiva.

I dati sono relativi al centro del sito: u lungo il binario (+x quando la linea corre est-ovest), v di traverso (+z) e h
sopra il binario (`s.y`, la ghiaia sta a h = -1). Blocchi per tipo (`_BLOCCHI`, registrati come alias `sta:<n>` e, ruotati
di tre quarti per la linea nord-sud, `sta_z:<n>` nella tavola di `siti.py`) e file di blocchi uguali lungo u (`_RUN`: u0,
u1, v, h, tipo)."""

from __future__ import annotations

from .botteghe import _ruota

_BLOCCHI = (
    ('dirt', {}), ('gravel', {}), ('log', {'axis': 'y', 'material': 'oak', 'stripped': 'false'}), ('cobblestone',
    {}), ('stairs', {'facing': 'east', 'half': 'bottom', 'material': 'oak', 'shape': 'straight'}), ('fence',
    {'east': 'false', 'material': 'oak', 'north': 'true', 'south': 'false', 'west': 'false'}), ('fence', {'east':
    'false', 'material': 'oak', 'north': 'false', 'south': 'false', 'west': 'false'}), ('rail', {'shape':
    'east_west'}), ('slab', {'material': 'spruce', 'type': 'double'}), ('button', {'face': 'wall', 'facing': 'east',
    'material': 'birch', 'powered': 'false'}), ('planks', {'material': 'spruce'}), ('slab', {'material': 'oak',
    'type': 'double'}), ('slab', {'material': 'oak', 'type': 'bottom'}), ('lantern', {'hanging': 'false',
    'material': 'iron'}), ('stairs', {'facing': 'west', 'half': 'bottom', 'material': 'birch', 'shape':
    'straight'}), ('door', {'facing': 'north', 'half': 'lower', 'hinge': 'right', 'material': 'oak', 'open': 'true',
    'powered': 'false'}), ('fence', {'east': 'true', 'material': 'oak', 'north': 'false', 'south': 'false', 'west':
    'true'}), ('fence', {'east': 'false', 'material': 'oak', 'north': 'false', 'south': 'true', 'west': 'true'}),
    ('fence', {'east': 'false', 'material': 'oak', 'north': 'true', 'south': 'true', 'west': 'false'}),
    ('glass_pane', {'east': 'false', 'north': 'true', 'south': 'true', 'west': 'false'}), ('bars', {'east': 'false',
    'material': 'iron', 'north': 'true', 'south': 'true', 'west': 'false'}), ('glass_pane', {'east': 'true',
    'north': 'false', 'south': 'false', 'west': 'true'}), ('door', {'facing': 'north', 'half': 'upper', 'hinge':
    'right', 'material': 'oak', 'open': 'true', 'powered': 'false'}), ('lantern', {'hanging': 'true', 'material':
    'iron'}), ('stairs', {'facing': 'south', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    ('stairs', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}), ('stairs',
    {'facing': 'east', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}), ('slab', {'material': 'spruce',
    'type': 'top'}), ('stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
)

_RUN = (
    (-6, 1, -8, -1, 0), (-6, 1, -7, -1, 0), (-6, 1, -6, -1, 0), (-6, 1, -5, -1, 0), (-8, 8, -4, -1, 1), (-9, 8, -3,
    -1, 1), (-8, 9, -2, -1, 1), (-9, 9, -1, -1, 1), (-9, 10, 0, -1, 1), (-10, 8, 1, -1, 1), (-10, 9, 2, -1, 1),
    (-11, -11, 3, -1, 0), (-10, 7, 3, -1, 1), (-10, -10, 4, -1, 0), (-9, 10, 4, -1, 1), (-11, 12, 5, -1, 1), (-5,
    -5, 6, -1, 1), (0, 0, 6, -1, 1), (4, 4, 6, -1, 1), (6, 6, 6, -1, 1), (-6, -6, -8, 0, 2), (-5, 0, -8, 0, 3), (1,
    1, -8, 0, 2), (-6, 1, -7, 0, 3), (-6, 1, -6, 0, 3), (-6, -6, -5, 0, 2), (-5, 0, -5, 0, 3), (1, 1, -5, 0, 2),
    (-7, -7, -4, 0, 4), (-5, -5, -4, 0, 5), (-2, -2, -4, 0, 5), (1, 1, -4, 0, 5), (4, 4, -4, 0, 6), (7, 7, -4, 0,
    6), (-7, -7, -3, 0, 4), (-7, -7, -2, 0, 4), (-5, -5, -2, 0, 6), (-2, -2, -2, 0, 6), (1, 1, -2, 0, 6), (4, 4, -2,
    0, 6), (7, 7, -2, 0, 6), (-9, 10, 0, 0, 7), (-11, -11, 3, 0, 4), (-10, -10, 3, 0, 8), (-9, -9, 3, 0, 9), (-10,
    -10, 4, 0, 8), (-9, 4, 4, 0, 7), (-11, -11, 5, 0, 4), (-10, -10, 5, 0, 8), (-9, -9, 5, 0, 9), (-6, -6, -8, 1,
    2), (-5, 0, -8, 1, 10), (1, 1, -8, 1, 2), (-6, 1, -7, 1, 10), (-6, 1, -6, 1, 10), (-6, -6, -5, 1, 2), (-5, 0,
    -5, 1, 10), (1, 1, -5, 1, 2), (2, 7, -5, 1, 11), (-6, 6, -4, 1, 12), (7, 7, -4, 1, 11), (-6, 6, -3, 1, 12), (7,
    7, -3, 1, 11), (-6, -1, -2, 1, 12), (0, 0, -2, 1, 11), (1, 4, -2, 1, 12), (5, 5, -2, 1, 11), (6, 6, -2, 1, 12),
    (7, 7, -2, 1, 11), (-10, -10, 3, 1, 13), (-6, -6, -8, 2, 2), (-5, 0, -8, 2, 10), (1, 1, -8, 2, 2), (-6, -6, -7,
    2, 10), (-5, -5, -7, 2, 14), (-1, -1, -7, 2, 10), (1, 1, -7, 2, 10), (-6, -6, -6, 2, 10), (-5, -5, -6, 2, 14),
    (-1, -1, -6, 2, 10), (1, 1, -6, 2, 10), (-6, -6, -5, 2, 2), (-5, -4, -5, 2, 10), (-1, -1, -5, 2, 10), (0, 0, -5,
    2, 15), (1, 1, -5, 2, 2), (2, 6, -5, 2, 16), (7, 7, -5, 2, 17), (7, 7, -4, 2, 18), (7, 7, -3, 2, 18), (0, 0, -2,
    2, 6), (5, 5, -2, 2, 6), (7, 7, -2, 2, 5), (-6, -6, -8, 3, 2), (-5, 0, -8, 3, 10), (1, 1, -8, 3, 2), (-6, -6,
    -7, 3, 19), (-1, -1, -7, 3, 20), (1, 1, -7, 3, 10), (-6, -6, -6, 3, 19), (-1, -1, -6, 3, 20), (1, 1, -6, 3, 10),
    (-6, -6, -5, 3, 2), (-5, -5, -5, 3, 21), (-4, -4, -5, 3, 10), (-1, -1, -5, 3, 10), (0, 0, -5, 3, 22), (1, 1, -5,
    3, 2), (-6, -6, -4, 3, 23), (0, 0, -2, 3, 6), (5, 5, -2, 3, 6), (-6, -6, -8, 4, 2), (-5, 0, -8, 4, 10), (1, 1,
    -8, 4, 2), (-6, -6, -7, 4, 19), (-1, -1, -7, 4, 10), (1, 1, -7, 4, 10), (-6, -6, -6, 4, 19), (-1, -1, -6, 4,
    10), (1, 1, -6, 4, 10), (-6, -6, -5, 4, 2), (-5, -5, -5, 4, 21), (-4, 0, -5, 4, 10), (1, 1, -5, 4, 2), (-6, -6,
    -4, 4, 5), (-1, -1, -2, 4, 23), (0, 0, -2, 4, 6), (5, 5, -2, 4, 6), (6, 6, -2, 4, 23), (-7, 2, -9, 5, 24), (-6,
    -6, -8, 5, 2), (-5, 0, -8, 5, 10), (1, 1, -8, 5, 2), (-6, -6, -7, 5, 10), (-1, -1, -7, 5, 10), (1, 1, -7, 5,
    10), (-6, -6, -6, 5, 10), (-1, -1, -6, 5, 10), (0, 0, -6, 5, 23), (1, 1, -6, 5, 10), (-6, -6, -5, 5, 2), (-5, 0,
    -5, 5, 10), (1, 1, -5, 5, 2), (-7, 2, -4, 5, 25), (-1, 6, -3, 5, 12), (-1, 6, -2, 5, 12), (-7, 2, -8, 6, 24),
    (-7, -7, -7, 6, 26), (-6, -6, -7, 6, 10), (-5, -2, -7, 6, 27), (-1, 0, -7, 6, 8), (1, 1, -7, 6, 10), (2, 2, -7,
    6, 28), (-7, -7, -6, 6, 26), (-6, -6, -6, 6, 10), (-5, -2, -6, 6, 27), (-1, 0, -6, 6, 8), (1, 1, -6, 6, 10), (2,
    2, -6, 6, 28), (-7, 2, -5, 6, 25),
    # la ghiaia sotto il binario morto, uno strato piu' giu'
    (-6, -6, 3, -2, 1), (-4, -4, 3, -2, 1), (3, 3, 4, -2, 1), (5, 5, 4, -2, 1), (5, 5, 5, -2, 1),
)


def _girato(nome: str, prop: dict) -> dict:
    """Le proprieta' per la linea nord-sud: tre quarti di giro (u -> -z, v -> +x)."""
    if nome == "rail":
        forma = {"east_west": "north_south", "north_south": "east_west"}
        return {**prop, "shape": forma.get(prop.get("shape"), prop.get("shape"))}
    return _ruota(nome, prop, 3)


def registra(blocchi: dict) -> None:
    """Mette i blocchi della stazione nella tavola degli alias di `siti.py` (all'importazione, come il santuario)."""
    for i, (nome, prop) in enumerate(_BLOCCHI):
        blocchi.setdefault(f"sta:{i}", (nome, prop))
        blocchi.setdefault(f"sta_z:{i}", (nome, _girato(nome, prop)))


def disegna(d, s, blocchi: dict) -> None:
    """Posa la stazione di `s` in `d`. Con la linea est-ovest u va lungo x e v lungo z; con la nord-sud il disegno gira
    di tre quarti: u va verso -z e v verso +x (cosi' resta dentro l'ingombro che `ferrovie._stazione` lascia libero)."""
    registra(blocchi)
    lungo_z = s.extra.get("asse", "x") == "z"
    pref = "sta_z" if lungo_z else "sta"

    def P(u: int, v: int) -> tuple[int, int]:
        return (s.x + v, s.z - u) if lungo_z else (s.x + u, s.z + v)

    (xa, za), (xb, zb) = P(-12, -10), P(12, 8)                    # spazio libero sopra tutto il sito
    d.b(min(xa, xb), s.y, min(za, zb), max(xa, xb), s.y + 9, max(za, zb), "aria")
    for u0, u1, v, h, k in _RUN:
        (xa, za), (xb, zb) = P(u0, v), P(u1, v)
        d.b(min(xa, xb), s.y + h, min(za, zb), max(xa, xb), s.y + h, max(za, zb), f"{pref}:{k}")
