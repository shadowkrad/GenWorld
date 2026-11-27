"""Due siti sul fondale del mare del concept: il relitto (docs/concept/relitto) e le rovine sommerse
(docs/concept/rovine_sommerse). Tutto sott'acqua: si disegnano solo i blocchi solidi, l'acqua c'e' gia'.

Coordinate: (x, z) il centro, g = s.y - 1 = l'ultimo strato solido del fondale (sabbia); u = dx, v = dz.

Relitto 23 x 9 (u da -11 a 11), alto 11 dal fondale: un galeone spezzato in due tronconi su uno scoglio, il
troncone di prua con la stiva sventrata e il forziere del tesoro sotto le assi crollate, quello di poppa col
cassero (cabina del capitano: leggio, teschio, forziere delle carte), il moncone d'albero con i brandelli di vela
e le catene, tre forzieri, barili, tre annegati.

Rovine sommerse 19 x 19: il padiglione maggiore a nord (9 x 7, alto 7) con arco, pavimento di granito levigato
e lanterna marina, podio col forziere; l'edicola a ovest (5 x 5) con il blocco di magma; il portico a est
con quattro colonne spezzate e un architrave superstite; il selciato sconnesso; alghe, vasi antichi, tre
forzieri, tre annegati.
"""
from __future__ import annotations

from .siti import Disegno, Sito, _combattente, _rng

# --- il relitto ----------------------------------------------------------------------------------------

_LARGHEZZA_PRUA = {-11: 0, -10: 1, -9: 2, -8: 3}      # il resto, fino a -2, e' largo 4 per lato


def _mezza_scafo(u: int) -> int:
    if u in _LARGHEZZA_PRUA:
        return _LARGHEZZA_PRUA[u]
    if u == 10:
        return 3
    if u == 11:
        return 2
    return 4


def disegna_relitto(s: Sito) -> Disegno:
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1
    rng = _rng(s)

    def ok(p: float) -> bool:
        return float(rng.random()) < p

    # il fondale attorno: sabbia e ghiaia a chiazze, sotto lo scafo
    for u in range(-13, 14):
        for v in range(-6, 7):
            d.p(x + u, g, z + v, "ghiaia" if ok(0.3) else "sabbia")
    # --- lo scoglio d'impatto al centro, con concrezioni di prismarino
    for u in range(-2, 3):
        for v in range(-3, 4):
            alt = max(0, 3 - abs(u) - abs(v) // 2 + int(rng.integers(0, 2)))
            if alt:
                d.b(x + u, g + 1, z + v, x + u, g + alt, z + v, "prismarino" if ok(0.25) else "ciottoli_m")
    # --- il troncone di prua: u in [-11, -2], incassato di un blocco nel fondale
    for u in range(-11, -1):
        w = _mezza_scafo(u)
        for v in range(-w, w + 1):
            d.p(x + u, g, z + v, "assi_ds")                                         # il fondo
            if abs(v) == w or u == -11:
                for y in range(1, 5):
                    if not ok(0.18 + 0.1 * y):                                      # il fasciame sventrato
                        d.p(x + u, g + y, z + v, "assi_ds")
        if u >= -10:
            d.p(x + u, g + 1, z, "tronco_ds_s")                                      # la chiglia scoperta
    d.b(x - 11, g + 3, z, x - 9, g + 6, z, "recinto_ab")                            # il bompresso spezzato
    for u in range(-9, -2):                                                         # il ponte, a tratti crollato
        for v in range(-3, 4):
            if abs(v) <= _mezza_scafo(u) and ok(0.45):
                d.p(x + u, g + 5, z + v, "assi_ab")
    d.p(x - 6, g + 1, z, "assi_ab")
    d.forziere(x - 6, g + 1, z + 1, "relitto_tesoro", "south")                      # il forziere del tesoro
    d.p(x - 6, g + 2, z + 1, "assi_ab")                                             # nascosto sotto le assi crollate
    d.p(x - 7, g + 2, z + 1, "assi_ab")
    d.p(x - 5, g + 1, z - 1, "oro_grezzo")
    d.p(x - 5, g + 1, z + 2, "blocco_oro")
    d.p(x - 4, g + 1, z - 2, "oro_grezzo")
    # --- la spaccatura: travi di chiglia, barili rovesciati, alghe
    for u in (-1, 0, 1):
        d.p(x + u, g + 4, z, "tronco_ds_s")
    d.p(x, g + 1, z - 3, "barile_lato")
    d.p(x + 1, g + 1, z + 3, "barile_lato")
    # --- il troncone di poppa: u in [2, 11]
    for u in range(2, 12):
        w = _mezza_scafo(u)
        for v in range(-w, w + 1):
            d.p(x + u, g, z + v, "assi_ds")
            if abs(v) == w or u == 11:
                for y in range(1, 6):
                    if not ok(0.12 + 0.08 * y):
                        d.p(x + u, g + y, z + v, "assi_ds")
        d.p(x + u, g + 1, z, "tronco_ds_s")
    for u in range(2, 12):                                                          # il ponte sfondato
        w = _mezza_scafo(u)
        for v in range(-w, w + 1):
            if ok(0.6):
                d.p(x + u, g + 6, z + v, "assi_ab")
    # il moncone d'albero: alto 8 dalla chiglia, con i brandelli di vela e le catene
    d.b(x + 4, g + 1, z, x + 4, g + 9, z, "tronco_ab")
    for (dv, dy) in ((1, 9), (1, 8), (-1, 9), (2, 8), (-1, 7)):
        d.p(x + 4, g + dy, z + dv, "lana")
    for dv in (-2, 2):
        d.b(x + 4, g + 5, z + dv, x + 4, g + 8, z + dv, "catena")
    # la stiva di poppa: barili e il forziere delle provviste
    for (u, v, y) in ((3, 2, 1), (3, 2, 2), (3, 3, 1), (5, 2, 1), (5, -3, 1), (5, -3, 2)):
        d.p(x + u, g + y, z + v, "barile")
    d.forziere(x + 6, g + 1, z - 2, "relitto_provviste", "west")
    # il cassero e la cabina del capitano
    for u in range(8, 12):
        w = _mezza_scafo(u)
        for v in range(-w, w + 1):
            if abs(v) == w or u in (8, 11):
                for y in range(7, 10):
                    if not ok(0.25):
                        d.p(x + u, g + y, z + v, "assi_ds")
    d.b(x + 8, g + 10, z - 3, x + 11, g + 10, z + 3, "assi_ab")
    for (u, v) in ((8, -3), (8, 0), (11, 2), (10, 3)):
        d.p(x + u, g + 10, z + v, "acqua")
    d.p(x + 10, g + 7, z - 2, "leggio:south")
    d.forziere(x + 10, g + 7, z + 2, "relitto_mappe", "west")
    d.p(x + 9, g + 7, z + 2, "teschio")
    d.p(x + 9, g + 7, z - 1, "lastra_ab")
    d.p(x + 9, g + 9, z, "lanterna_app")
    d.p(x - 8, g + 1, z + 2, "lanterna_mare")
    d.p(x + 9, g + 1, z, "lanterna_mare")
    # le incrostazioni di corallo e le alghe
    for k in range(34):
        u, v = int(rng.integers(-12, 13)), int(rng.integers(-5, 6))
        d.p(x + u, g + 1, z + v, "corallo" if k % 6 == 0 else ("alga" if k % 2 else "posidonia"), True)
    # i presidianti
    d.creature.append(_combattente(x - 7, g + 2, z - 1, "annegato", s.seme + 1))
    d.creature.append(_combattente(x + 5, g + 2, z + 1, "annegato", s.seme + 2))
    d.creature.append(_combattente(x + 10, g + 7, z, "annegato", s.seme + 3))
    return d


# --- le rovine sommerse --------------------------------------------------------------------------------

def _muro(d: Disegno, rng, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, rovina: float) -> None:
    """Un muro pieno fra due angoli, di mattoni misti, con qualche blocco mancante in alto."""
    for xx in range(min(x0, x1), max(x0, x1) + 1):
        for zz in range(min(z0, z1), max(z0, z1) + 1):
            for y in range(y0, y1 + 1):
                if y > y0 + 1 and float(rng.random()) < rovina * (y - y0) / max(1, y1 - y0):
                    continue
                r = float(rng.random())
                d.p(xx, y, zz, "mattoni_m" if r < 0.4 else ("mattoni_c" if r < 0.65 else "mattoni"))


def disegna_rovine_sommerse(s: Sito) -> Disegno:
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1
    rng = _rng(s)

    def ok(p: float) -> bool:
        return float(rng.random()) < p

    # il fondale e il selciato sconnesso
    for u in range(-10, 11):
        for v in range(-10, 11):
            r = float(rng.random())
            d.p(x + u, g, z + v, "ghiaia" if r < 0.25 else ("mattoni_m" if r < 0.45 else "sabbia"))
    # --- il padiglione maggiore a nord: 9 x 7, alto 7
    _muro(d, rng, x - 4, g + 1, z - 9, x + 4, g + 7, z - 9, 0.5)                       # il fondo
    _muro(d, rng, x - 4, g + 1, z - 9, x - 4, g + 7, z - 3, 0.55)
    _muro(d, rng, x + 4, g + 1, z - 9, x + 4, g + 7, z - 3, 0.55)
    _muro(d, rng, x - 4, g + 1, z - 3, x - 2, g + 7, z - 3, 0.4)                       # il fronte, con l'arco
    _muro(d, rng, x + 2, g + 1, z - 3, x + 4, g + 7, z - 3, 0.4)
    for (u, v) in ((-4, -9), (4, -9), (-4, -3), (4, -3)):
        d.b(x + u, g + 1, z + v, x + u, g + 5, z + v, "mattoni_s")
    d.b(x - 4, g, z - 9, x + 4, g, z - 3, "granito_l")                                  # il pavimento nobile
    d.p(x, g, z - 6, "lanterna_mare")
    for (u, f) in ((-1, "east"), (0, "south"), (1, "west")):                            # l'arco a scale rovesciate
        d.p(x + u, g + 4, z - 3, f"scala_pietra_alta:{f}")
    d.b(x - 1, g + 5, z - 3, x + 1, g + 5, z - 3, "mattoni_s")
    d.b(x - 1, g + 1, z - 8, x + 1, g + 1, z - 8, "mattoni")                            # il podio
    d.forziere(x, g + 2, z - 8, "rovine_sommerse", "south")
    d.p(x - 2, g + 1, z - 8, "vaso_antico")
    d.p(x + 2, g + 1, z - 8, "vaso_antico")
    for u in range(-3, 4):                                                              # la volta spezzata
        for v in range(-8, -3):
            if ok(0.4):
                d.p(x + u, g + 7, z + v, "mattoni_m")
    # --- l'edicola a ovest: 5 x 5, alta 5
    _muro(d, rng, x - 9, g + 1, z - 2, x - 5, g + 5, z - 2, 0.5)
    _muro(d, rng, x - 9, g + 1, z + 2, x - 5, g + 5, z + 2, 0.5)
    _muro(d, rng, x - 9, g + 1, z - 2, x - 9, g + 5, z + 2, 0.4)
    _muro(d, rng, x - 5, g + 1, z - 2, x - 5, g + 5, z - 1, 0.5)
    d.b(x - 8, g, z - 1, x - 6, g, z + 1, "pietra")
    d.p(x - 7, g, z, "magma")
    d.p(x - 8, g + 1, z + 1, "barile")
    d.forziere(x - 8, g + 1, z - 1, "rovine_sommerse", "east")
    for u in range(-9, -4):
        for v in range(-2, 3):
            if ok(0.3):
                d.p(x + u, g + 5, z + v, "mattoni_c")
    # --- il portico a est: 4 colonne spezzate, un architrave superstite
    for v, h in ((-3, 5), (-1, 5), (1, 3), (3, 2)):
        d.b(x + 7, g + 1, z + v, x + 7, g + h, z + v, "mattoni_s" if v < 0 else "mattoni")
    d.b(x + 7, g + 6, z - 3, x + 7, g + 6, z - 1, "mattoni_s")
    d.p(x + 6, g + 1, z - 4, "lanterna_mare")
    d.forziere(x + 8, g + 1, z + 2, "rovine_sommerse", "west")                           # sotto la ghiaia
    d.p(x + 8, g + 2, z + 2, "ghiaia")
    d.p(x + 8, g + 2, z + 1, "mattoni_m")
    # --- reperti, alghe, coralli, presidio
    for (u, v) in ((-2, 3), (3, 5)):
        d.p(x + u, g + 1, z + v, "vaso_antico")
    for k in range(40):
        u, v = int(rng.integers(-9, 10)), int(rng.integers(-2, 10))
        d.p(x + u, g + 1, z + v, "alga" if k % 2 else "posidonia", True)
    d.creature.append(_combattente(x, g + 1, z + 2, "annegato", s.seme + 1))
    d.creature.append(_combattente(x - 3, g + 1, z + 4, "annegato", s.seme + 2))
    d.creature.append(_combattente(x + 4, g + 1, z + 5, "annegato", s.seme + 3))
    return d
