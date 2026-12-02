"""Vita lungo le strade fuori dai paesi: pietre miliari, santelle e carovane.

Una strada di campagna senza niente accanto e' una riga sul prato. Qui le si
mettono accanto tre cose, tutte come gli arredi dei paesi (`arredi.py`): un
`Disegno` che si traduce una volta e si posa dove c'e' posto.

  - le pietre miliari, ogni cinquanta blocchi circa: un pilastrino di mattoni;
  - le santelle, ogni centocinquanta: un'edicola di pietra con un lume e una
    candela, rivolta verso la strada;
  - le carovane, poche: un carro con il carico, un fuoco acceso e un mercante
    ambulante con due lama, fermi in uno slargo a una decina di blocchi dalla strada.

Solo fuori dai paesi, mai su acqua, su pendii o dove c'e' gia' qualcosa.
"""
from __future__ import annotations

import numpy as np

from . import mappa as M
from .arredi import Arredo, Disegno

DIREZIONI = {"+x": (1, 0), "-x": (-1, 0), "+z": (0, 1), "-z": (0, -1)}
DISTANZA_MILIARI = 50
DISTANZA_SANTELLE = 150
DISTANZA_CAROVANE = 220
MARGINE_PAESE = 10


# I tre pezzi sono disegni a mano di Alessio (2026-12-02), scritti in un riferimento fisso e girati con `_gira`:
# (x, y, z, blocco, proprieta'). La miliare e la santella sono disegnate rivolte a +z (la strada a sud), la carovana
# a +x. I gradini e le lastre di lana hanno solo il nome universale (`u:`, vedi `arredi.Disegno.modello`).

_QUARTI = {"+z": 0, "-x": 1, "-z": 2, "+x": 3}       # giri in senso orario da +z (sud -> ovest -> nord -> est)


def _gira(nome: str, larghezza: int, profondita: int, alto: int, pezzi, quarti: int) -> Disegno:
    """Un `Disegno` dai `pezzi` (x, y, z, blocco, proprieta') di un riferimento largo `larghezza` (x) e profondo
    `profondita` (z), girato di `quarti` giri in senso orario: celle e proprieta' (facing, axis)."""
    from .botteghe import _ruota
    W, D = larghezza, profondita
    for _ in range(quarti % 4):
        pezzi = [(D - 1 - z, y, x, n, p) for x, y, z, n, p in pezzi]
        W, D = D, W
    d = Disegno(nome, W, alto, D)
    for x, y, z, n, p in pezzi:
        d.metti(x, y, z, n, **_ruota(n, dict(p), quarti % 4))
    return d


def _gradino(_mat: str, verso: str, meta: str = "bottom", forma: str = "straight") -> dict:
    """Le proprieta' di un gradino (`_mat` e' gia' nel nome del blocco: resta qui solo per leggere il disegno)."""
    return {"facing": verso, "half": meta, "shape": forma, "waterlogged": "false"}


_BOTOLA = {"open": "true", "powered": "false", "waterlogged": "false"}

_MILIARE = (
    (0, 0, 0, "mossy_stone_bricks", {}),
    (0, 1, 0, "stone_bricks", {}),
    (0, 2, 0, "lantern", {"hanging": "false", "waterlogged": "false"}),
    (0, 1, 1, "oak_wall_sign", {"facing": "south", "waterlogged": "false"}),     # il cartello verso la strada
)


def miliare(verso: str = "+z") -> Disegno:
    """La pietra miliare di Alessio (2026-12-02): un pilastrino col piede di mattoni muschiosi, un corso di mattoni e la
    lanterna accesa in cima, e sul lato della strada (`verso`) un cartello di quercia. 1 x 3 x 2 (il cartello davanti)."""
    return _gira(f"miliare{verso}", 1, 2, 3, _MILIARE, _QUARTI[verso])


_SANTELLA = (
    # lo zoccolo: il fondo di mattoni, il piano di ciottoli coi gradini ai lati, i gradini davanti e il vaso
    (2, 0, 0, "stone_bricks", {}),
    (0, 0, 1, "cobblestone_stairs", _gradino("cobblestone", "east")),
    (1, 0, 1, "cobblestone", {}), (2, 0, 1, "cobblestone", {}), (3, 0, 1, "cobblestone", {}),
    (4, 0, 1, "cobblestone_stairs", _gradino("cobblestone", "west")),
    (0, 0, 2, "potted_poppy", {}),
    (1, 0, 2, "cobblestone_stairs", _gradino("cobblestone", "north")),
    (2, 0, 2, "cobblestone_stairs", _gradino("cobblestone", "north")),
    (3, 0, 2, "cobblestone_stairs", _gradino("cobblestone", "north")),
    # la nicchia: fondo e fianchi di mattoni alti due, la candela in mezzo
    (2, 1, 0, "stone_bricks", {}), (2, 2, 0, "stone_bricks", {}),
    (1, 1, 1, "stone_bricks", {}), (1, 2, 1, "stone_bricks", {}),
    (3, 1, 1, "stone_bricks", {}), (3, 2, 1, "stone_bricks", {}),
    (2, 1, 1, "candle", {"candles": "2", "lit": "true", "waterlogged": "false"}),
    # il tetto di gradini di mattoni e la lastra d'abete in cima
    (1, 3, 0, "stone_brick_stairs", _gradino("stone_brick", "east", forma="outer_right")),
    (2, 3, 0, "stone_brick_stairs", _gradino("stone_brick", "south")),
    (3, 3, 0, "stone_brick_stairs", _gradino("stone_brick", "west", forma="outer_left")),
    (1, 3, 1, "stone_brick_stairs", _gradino("stone_brick", "east")),
    (2, 3, 1, "stone_brick_stairs", _gradino("stone_brick", "north", "top")),
    (3, 3, 1, "stone_brick_stairs", _gradino("stone_brick", "west")),
    (2, 4, 1, "spruce_slab", {"type": "bottom", "waterlogged": "false"}),
)


def santella(verso: str = "+z") -> Disegno:
    """La santella votiva di Alessio (2026-12-02): un'edicola bassa aperta verso `verso` (la strada), la nicchia di
    mattoni di pietra con una candela accesa, il piano di ciottoli con gradini davanti e ai lati, un vaso di papaveri
    sul fianco, il tetto a gradini di mattoni con la lastra d'abete in cima. 5 x 5 x 3 (largo 5 lungo la strada)."""
    return _gira(f"santella{verso}", 5, 3, 5, _SANTELLA, _QUARTI[verso])


LUNGHEZZA_CAROVANA, LARGHEZZA_CAROVANA = 7, 4     # dal retro (x = 0) al davanti (x = 6, libero per il mercante)


def _carovana_pezzi():
    p = []
    for x in (1, 4):                                    # le ruote: botole di quercia, i mozzi di staccionata
        p.append((x, 0, 0, "oak_trapdoor", {"facing": "north", "half": "bottom", **_BOTOLA}))
        p.append((x, 0, 3, "oak_trapdoor", {"facing": "south", "half": "bottom", **_BOTOLA}))
        for z in (1, 2):
            p.append((x, 0, z, "spruce_fence", {}))
    for x in range(1, 5):                               # il pianale di lastre con le sponde di botole d'abete
        p.append((x, 1, 0, "spruce_trapdoor", {"facing": "north", "half": "bottom", **_BOTOLA}))
        p.append((x, 1, 3, "spruce_trapdoor", {"facing": "south", "half": "bottom", **_BOTOLA}))
        for z in (1, 2):
            p.append((x, 1, z, "spruce_slab", {"type": "bottom", "waterlogged": "false"}))
    for z in (1, 2):
        p.append((0, 1, z, "spruce_trapdoor", {"facing": "west", "half": "bottom", **_BOTOLA}))
        p.append((5, 1, z, "spruce_trapdoor", {"facing": "east", "half": "bottom", **_BOTOLA}))
        p.append((1, 2, z, "spruce_stairs", _gradino("spruce", "east")))     # la panca del carrettiere
    for x, z in ((1, 0), (4, 0), (1, 3), (4, 3), (5, 3)):                    # i montanti e il braccio della lanterna
        p.append((x, 2, z, "spruce_fence", {}))
    p.append((5, 1, 3, "lantern", {"hanging": "true", "waterlogged": "false"}))
    # il carico
    p.append((2, 2, 1, "chest", {"facing": "west", "type": "single", "waterlogged": "false"}))
    p.append((2, 2, 2, "barrel", {"facing": "west", "open": "false"}))
    p.append((3, 2, 1, "hay_block", {"axis": "z"}))
    p.append((3, 2, 2, "hay_block", {"axis": "x"}))
    p.append((4, 2, 1, "hay_block", {"axis": "y"}))
    p.append((4, 2, 2, "hay_block", {"axis": "y"}))
    # il tendone a righe bianche e gialle: gradini di lana ai lati, lastre alte in mezzo
    for x in range(1, 5):
        lana = "white_wool" if x % 2 else "yellow_wool"
        p.append((x, 3, 0, "u:stairs", {"material": lana, "facing": "south", "half": "bottom", "shape": "straight"}))
        p.append((x, 3, 3, "u:stairs", {"material": lana, "facing": "north", "half": "bottom", "shape": "straight"}))
        for z in (1, 2):
            p.append((x, 3, z, "u:slab", {"material": lana, "type": "top"}))
    return tuple(p)


_CAROVANA = _carovana_pezzi()


def dimensioni_carovana(verso: str) -> tuple[int, int]:
    W, D = LUNGHEZZA_CAROVANA, LARGHEZZA_CAROVANA
    return (W, D) if verso in ("+x", "-x") else (D, W)


def carovana(verso: str = "+x") -> Disegno:
    """La carovana di Alessio (2026-12-02): un carro coperto con le ruote di botole di quercia, il pianale di lastre
    d'abete con le sponde di botole, la panca del carrettiere, il carico (baule, botte, fieno), il tendone a righe di
    lana bianca e gialla e una lanterna appesa al braccio davanti. 7 x 4 x 4: il davanti (x = 6, dove sta il mercante)
    guarda `verso`, la strada."""
    return _gira(f"carovana{verso}", LUNGHEZZA_CAROVANA, LARGHEZZA_CAROVANA, 4, _CAROVANA, _QUARTI[verso] - 3)


def posti_carovana(verso: str, x0: int, z0: int) -> list[tuple[float, float]]:
    """Dove stanno il mercante (davanti al carro) e i due lama (sul fianco), coordinate di mappa."""
    fuori = []
    for x, z in ((6.0, 1.5), (4.0, -0.6), (2.0, -0.6)):
        D = LARGHEZZA_CAROVANA
        for _ in range((_QUARTI[verso] - 3) % 4):    # come `_gira`, in coordinate continue (centri di cella)
            x, z = D - 1 - z, x
            D = LUNGHEZZA_CAROVANA if D == LARGHEZZA_CAROVANA else LARGHEZZA_CAROVANA
        fuori.append((x0 + x + 0.5, z0 + z + 0.5))
    return fuori


def pianifica(ris, tipo_strada: np.ndarray | None, citta: list, h: np.ndarray,
              cls: np.ndarray, occupato: np.ndarray | None, ver, seed: int = 0,
              densita: float = 1.0) -> dict:
    """Aggiunge a `ris` (un `arredi.Risultato`) pietre miliari, santelle e
    carovane lungo le strade fuori dai paesi, e i mercanti con i lama in
    `ris.animali`. Ritorna {tipo: quanti}."""
    from .fauna import Animale
    conteggio = {"miliare": 0, "santella": 0, "carovana": 0}
    if tipo_strada is None or densita <= 0:
        return conteggio
    H, W = h.shape
    rng = np.random.default_rng(seed * 7727 + 31)
    strada = tipo_strada > 0
    # `occupato` (di solito `protetto`) contiene GIA' le strade: toglierle, altrimenti
    # non resterebbe nessuna cella di strada da cui partire. Il margine dalla strada
    # lo controlla `libero` con la maschera `strada`.
    occ = np.zeros((H, W), bool) if occupato is None else (occupato & ~strada)
    occ |= np.isin(cls, M.ACQUA)
    # il paese e i suoi dintorni
    zz, xx = np.mgrid[0:H, 0:W]
    for c in citta:
        r = (c.lato or c.raggio) + MARGINE_PAESE
        occ |= (np.abs(zz - c.z) <= r) & (np.abs(xx - c.x) <= r)
    cache: dict[str, int] = {}

    def indice(nome: str, fabbrica) -> int:
        if nome not in cache:
            ris.modelli.append(fabbrica().modello(ver))
            cache[nome] = len(ris.modelli) - 1
        return cache[nome]

    def libero(x0: int, z0: int, dx: int, dz: int, margine: int = 1) -> bool:
        if x0 < 2 or z0 < 2 or x0 + dx >= W - 2 or z0 + dz >= H - 2:
            return False
        xa, za, xb, zb = x0 - margine, z0 - margine, x0 + dx + margine, z0 + dz + margine
        if occ[za:zb, xa:xb].any() or strada[za:zb, xa:xb].any():
            return False
        q = h[z0:z0 + dz, x0:x0 + dx]
        return int(q.max() - q.min()) <= 1

    def posa(tipo: str, x0: int, z0: int, dx: int, dz: int, modello: int) -> None:
        base = int(np.median(h[z0:z0 + dz, x0:x0 + dx]))
        ris.arredi.append(Arredo(tipo, x0, z0, dx, dz, base, modello))
        occ[max(0, z0 - 1):z0 + dz + 1, max(0, x0 - 1):x0 + dx + 1] = True

    zs, xs = np.nonzero(strada & ~occ)
    if zs.size == 0:
        return conteggio
    ordine = rng.permutation(zs.size)[:20000]
    miliari: list[tuple[int, int]] = []
    santelle: list[tuple[int, int]] = []
    carovane: list[tuple[int, int]] = []
    limite = {"carovana": max(1, int(round(H * W / 160_000 * densita)))}

    def lontano(p, lista, dist):
        return all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= dist * dist for q in lista)

    for k in ordine:
        z, x = int(zs[k]), int(xs[k])
        p = (x, z)
        dirs = list(DIREZIONI.items())
        rng.shuffle(dirs)
        for verso_str, (dx, dz) in dirs:
            # (dx, dz) e' la direzione dalla strada al sito
            toward_road = {"+x": "-x", "-x": "+x", "+z": "-z", "-z": "+z"}[verso_str]
            # santella: a 3 celle dalla strada, aperta verso di essa
            if lontano(p, santelle, DISTANZA_SANTELLE) and lontano(p, miliari, 12):
                # 5 lungo la strada e 3 di profondita': il centro a 3 celle, i gradini davanti a 2
                cx, cz = x + dx * 3, z + dz * 3
                ex, ez = (3, 5) if dx else (5, 3)
                if libero(cx - ex // 2, cz - ez // 2, ex, ez):
                    posa("santella", cx - ex // 2, cz - ez // 2, ex, ez,
                         indice(f"santella{toward_road}", lambda v=toward_road: santella(v)))
                    santelle.append(p)
                    conteggio["santella"] += 1
                    break
            # carovana: a una decina di blocchi, il fuoco verso la strada
            if (len(carovane) < limite["carovana"] and lontano(p, carovane, DISTANZA_CAROVANE)
                    and lontano(p, santelle, 40)):
                ex, ez = dimensioni_carovana(toward_road)
                cx, cz = x + dx * 9, z + dz * 9
                x0, z0 = cx - ex // 2, cz - ez // 2
                if libero(x0, z0, ex, ez, margine=2):
                    posa("carovana", x0, z0, ex, ez,
                         indice(f"carovana{toward_road}", lambda v=toward_road: carovana(v)))
                    base = float(np.median(h[z0:z0 + ez, x0:x0 + ex]))
                    punti = posti_carovana(toward_road, x0, z0)
                    for specie, (px, pz) in zip(("mercante", "lama_mercante", "lama_mercante"), punti):
                        ris.animali.append(Animale(x=px, y=base, z=pz, specie=specie,
                                                   seme=int(rng.integers(0, 2 ** 31 - 1))))
                    carovane.append(p)
                    conteggio["carovana"] += 1
                    break
            # miliare: a due celle, un pilastrino
            if lontano(p, miliari, DISTANZA_MILIARI) and lontano(p, santelle, 12):
                # il pilastrino a tre celle dalla strada, il cartello a due, rivolto verso di lei
                ax, az = x + dx * 2, z + dz * 2
                bx, bz = x + dx * 3, z + dz * 3
                mx, mz = min(ax, bx), min(az, bz)
                ex, ez = abs(bx - ax) + 1, abs(bz - az) + 1
                if libero(mx, mz, ex, ez):
                    posa("miliare", mx, mz, ex, ez,
                         indice(f"miliare{toward_road}", lambda v=toward_road: miliare(v)))
                    miliari.append(p)
                    conteggio["miliare"] += 1
                    break
    return conteggio
