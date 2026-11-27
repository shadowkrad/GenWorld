"""Il castello monumentale regio del concept (docs/concept/castello_monumentale), disegnato da codice.

Sostituisce il vecchio modello `.schem` di terzi: cinta di 45 x 45 con camminamento di ronda e merli,
portale d'onore a sud (saracinesca e battenti di quercia scura), quattro torrioni cilindrici d'angolo
con cuspidi d'ardesia, cortile selciato con fontana e chiostro lungo le ali ovest ed est, e il mastio
19 x 19 su quattro livelli: atrio d'armi a scacchi, salone del trono, alloggi reali e caveau, tetto a
padiglione d'ardesia con il campanile.

Coordinate: x e z da 0 a 44 (il portale e' sul lato z = 44, a sud), y = 0 e' il selciato (la quota
del terreno spianato). Il mastio e' arretrato a nord: x 13..31, z 7..25.
"""
from __future__ import annotations

import math

from .arredi import Disegno

L = 45                      # lato della cinta
ALTEZZA = 34
MURA = 10                   # altezza della cortina (y 0..9, il camminamento sta a y = 9)
SPESSORE = 3
TORRIONE = 8                # diametro dei torrioni
ALTEZZA_TORRIONE = 18       # il fusto, y 0..17
MASTIO = (13, 31, 7, 25)    # x0, x1, z0, z1 (19 x 19)
PIANI = (6, 12, 18)         # i solai del mastio
CX = 22
FONTANA = (22, 34)

MATTONI = "stone_bricks"
SCOLPITI = "chiseled_stone_bricks"
ARDESIA = "deepslate_tiles"
SCALA_ARDESIA = "deepslate_tile_stairs"
SCALA_MATTONI = "stone_brick_stairs"
_FACCIA = {"n": "north", "s": "south", "e": "east", "w": "west"}


class _D:
    def __init__(self):
        self.d = Disegno("reggia", L, ALTEZZA, L)

    def p(self, x, y, z, nome, **pr):
        if 0 <= x < L and 0 <= y < ALTEZZA and 0 <= z < L:
            self.d.metti(x, y, z, nome, **pr)

    def box(self, x0, y0, z0, x1, y1, z1, nome, **pr):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1):
                    self.p(x, y, z, nome, **pr)

    def scala(self, x, y, z, nome, facing, half="bottom"):
        self.p(x, y, z, nome, facing=facing, half=half, shape="straight")

    def aria(self, x0, y0, z0, x1, y1, z1):
        self.box(x0, y0, z0, x1, y1, z1, "air")


def _h(a, b, c=0):
    return (a * 73856093 ^ b * 19349663 ^ c * 83492791) & 0xFFFF


def reggia() -> Disegno:
    g = _D()
    _cortile(g)
    _cinta(g)
    _portale(g)
    for cx, cz in ((3.5, 3.5), (L - 4.5, 3.5), (3.5, L - 4.5), (L - 4.5, L - 4.5)):
        _torrione(g, cx, cz)
    _chiostro(g)
    _fontana(g)
    _mastio(g)
    _arricchimenti(g)
    return g.d


def _libero(g: _D, x: int, y: int, z: int) -> bool:
    v = g.d.blocchi.get((x, y, z))
    return v is None or v[0] == "air"


def _arricchimenti(g: _D) -> None:
    """Fase 7 (docs/concept/arricchimento_bottini): i forzieri di servizio e d'armeria, i barili, i vasi antichi,
    gli scaffali e il leggio, dove c'e' posto (mai sopra un blocco gia' disegnato)."""
    cassa = dict(type="single", waterlogged="false")

    def metti(x, y, z, nome, **pr):
        if _libero(g, x, y, z):
            g.p(x, y, z, nome, **pr)

    x0, x1, z0, z1 = MASTIO
    # l'atrio d'armi (1o piano): una cassa d'armeria e i barili contro la parete ovest, vasi a est
    metti(x0 + 1, 1, z0 + 3, "chest", facing="east", **cassa)
    metti(x0 + 1, 1, z0 + 4, "barrel", facing="up", open="false")
    metti(x0 + 1, 1, z0 + 5, "barrel", facing="up", open="false")
    metti(x1 - 1, 1, z0 + 3, "decorated_pot", facing="west", cracked="false")
    metti(x1 - 1, 1, z0 + 4, "decorated_pot", facing="west", cracked="false")
    # la dispensa sotto il porticato del chiostro (ala ovest): cassa, barili, fieno
    metti(SPESSORE, 1, 30, "chest", facing="east", **cassa)
    metti(SPESSORE, 1, 29, "barrel", facing="up", open="false")
    metti(SPESSORE, 1, 31, "barrel", facing="up", open="false")
    metti(SPESSORE, 1, 28, "hay_block", axis="y")
    # la camera del capitano nel torrione di nord-ovest, sul primo solaio (y = 9): cassa, scaffale, leggio, barile
    metti(4, 10, 3, "chest", facing="west", **cassa)
    metti(3, 10, 2, "bookshelf")
    metti(3, 11, 2, "bookshelf")
    metti(3, 10, 5, "lectern", facing="north", has_book="false", powered="false")
    metti(5, 10, 4, "barrel", facing="up", open="false")


# --- il cortile selciato ---------------------------------------------------------------------

def _cortile(g: _D) -> None:
    for x in range(L):
        for z in range(L):
            r = _h(x, z) % 10
            g.p(x, 0, z, MATTONI if r < 7 else ("mossy_stone_bricks" if r < 8 else "cobblestone"))


# --- la cinta ------------------------------------------------------------------------------------

def _cinta(g: _D) -> None:
    lim = L - 1
    for x in range(L):
        for z in range(L):
            anello = min(x, z, lim - x, lim - z)
            if anello >= SPESSORE:
                continue
            for y in range(MURA - 1):
                g.p(x, y, z, SCOLPITI if (y == MURA - 2 and (x + z) % 5 == 0) else MATTONI)
            g.p(x, MURA - 1, z, MATTONI)                       # il camminamento
            if anello == 0 and (x + z) % 2 == 0:
                g.p(x, MURA, z, MATTONI)                        # i merli, dente alterno
    # la scalinata di ronda: lungo il lato interno della cortina nord (z = 3)
    for i in range(MURA - 1):
        x = 6 + i
        if i > 0:
            g.box(x, 0, 3, x, i - 1, 3, MATTONI)
        g.scala(x, i, 3, SCALA_MATTONI, "east")
    g.aria(15, MURA, 3, 15, MURA, 3)


def _portale(g: _D) -> None:
    z0, z1 = L - SPESSORE, L - 1
    g.aria(CX - 2, 1, z0, CX + 2, 5, z1)                                 # luce 5 x 5
    g.aria(CX - 2, 0, z0, CX + 2, 0, z1)
    for z in range(z0, z1 + 1):
        g.p(CX - 2, 5, z, SCALA_MATTONI, facing="east", half="top", shape="straight")
        g.p(CX + 2, 5, z, SCALA_MATTONI, facing="west", half="top", shape="straight")
    for x in range(CX - 2, CX + 3):
        g.p(x, 0, z0 + 1, "dark_oak_planks")                             # la soglia
    g.box(CX - 1, 5, z1, CX + 1, 5, z1, "iron_bars")                     # la saracinesca, sollevata
    for x in (CX - 2, CX + 2):
        for y in (1, 2, 3, 4):
            g.p(x, y, z0 + 1, "dark_oak_planks")                         # gli stipiti dei battenti
    for x in (CX - 1, CX, CX + 1):                                       # i battenti, chiusi
        g.p(x, 1, z0 + 1, "dark_oak_door", facing="south", half="lower", hinge="left", open="false", powered="false")
        g.p(x, 2, z0 + 1, "dark_oak_door", facing="south", half="upper", hinge="left", open="false", powered="false")
        for y in (3, 4):
            g.p(x, y, z0 + 1, "dark_oak_planks")


# --- i torrioni ---------------------------------------------------------------------------------

def _torrione(g: _D, cx: float, cz: float) -> None:
    raggio = TORRIONE / 2 - 0.2
    for x in range(L):
        for z in range(L):
            if abs(x - cx) > 4.5 or abs(z - cz) > 4.5:
                continue
            d = math.hypot(x - cx, z - cz)
            if d > raggio:
                continue
            guscio = d > raggio - 1.1
            for y in range(ALTEZZA_TORRIONE):
                if guscio:
                    g.p(x, y, z, SCOLPITI if y in (5, 11, 17) else MATTONI)
                elif y in (9, 14) or y == 0:
                    g.p(x, y, z, "spruce_planks" if y else MATTONI)
                elif y > 0:
                    g.p(x, y, z, "air")
    # le feritoie a croce, sui quattro punti cardinali, a due quote
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        x, z = int(round(cx + dx * (raggio - 0.4))), int(round(cz + dz * (raggio - 0.4)))
        for y in (7, 12):
            g.p(x, y, z, "air")
            g.p(x, y + 1, z, "air")
    # il cono d'ardesia, da y = 18, un anello pieno che si stringe, e il pinnacolo
    for k in range(7):
        r = raggio + 0.4 - k * 0.65
        if r < 0.5:
            break
        for x in range(L):
            for z in range(L):
                if abs(x - cx) <= 5 and abs(z - cz) <= 5 and math.hypot(x - cx, z - cz) <= r:
                    g.p(x, ALTEZZA_TORRIONE + k, z, ARDESIA)
    px, pz = int(round(cx)), int(round(cz))
    for y in range(ALTEZZA_TORRIONE + 7, ALTEZZA_TORRIONE + 10):
        g.p(px, y, pz, "dark_oak_fence")


# --- il chiostro, lungo le ali ovest ed est ------------------------------------------------------

def _chiostro(g: _D) -> None:
    for lato in (1, -1):
        interno = SPESSORE if lato == 1 else L - 1 - SPESSORE         # la faccia interna della cortina
        colonna = interno + 2 * lato
        sgrondo = lambda i: interno + lato * i                          # noqa: E731
        for z in range(9, L - 9):
            # il tetto a una falda: dalla cortina scende verso il cortile
            for i, y in ((0, 8), (1, 7), (2, 6)):
                if lato == 1:
                    g.scala(sgrondo(i), y, z, SCALA_ARDESIA, "west")
                else:
                    g.scala(sgrondo(i), y, z, SCALA_ARDESIA, "east")
            g.p(colonna, 5, z, MATTONI)                                  # la trave
        for z in range(9, L - 9, 4):
            for y in range(1, 5):
                g.p(colonna, y, z, SCOLPITI if y == 1 else MATTONI)     # le colonne
            if z + 2 < L - 9:
                g.p(colonna, 4, z + 2, "lantern", hanging="true")       # la lanterna sotto la trave
            g.p(colonna, 4, z + 1, SCALA_MATTONI, facing="south", half="top", shape="straight")
            g.p(colonna, 4, z + 3, SCALA_MATTONI, facing="north", half="top", shape="straight")


# --- la fontana ---------------------------------------------------------------------------------

def _fontana(g: _D) -> None:
    fx, fz = FONTANA
    for x in range(fx - 5, fx + 6):
        for z in range(fz - 5, fz + 6):
            d = max(abs(x - fx), abs(z - fz)) + 0.4 * min(abs(x - fx), abs(z - fz))   # un ottagono
            if d <= 2.6:
                g.p(x, 0, z, "water", level="0")
            elif d <= 3.6:
                g.p(x, 1, z, MATTONI)
                g.p(x, 0, z, MATTONI)
            elif d <= 4.8:
                g.p(x, 1, z, SCALA_MATTONI, facing="east" if x > fx and abs(x - fx) >= abs(z - fz) else
                    "west" if x < fx and abs(x - fx) >= abs(z - fz) else
                    "south" if z > fz else "north")
    for y in range(1, 4):
        g.p(fx, y, fz, MATTONI)
    g.p(fx, 4, fz, "stone_brick_slab", type="bottom")
    for dx, dz in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        g.p(fx + dx, 2, fz + dz, "lantern", hanging="false")
    for dx, dz in ((-6, 0), (6, 0), (0, -6), (0, 6)):                    # le aiuole di rose, bordate di botole
        x, z = fx + dx, fz + dz
        g.p(x, 0, z, "podzol")
        g.p(x, 1, z, "rose_bush", half="lower")
        g.p(x, 2, z, "rose_bush", half="upper")
        for ddx, ddz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            g.p(x + ddx, 1, z + ddz, "spruce_trapdoor", facing="south", half="bottom", open="false")


# --- il mastio -----------------------------------------------------------------------------------

def _mastio(g: _D) -> None:
    x0, x1, z0, z1 = MASTIO
    mx = (x0 + x1) // 2
    alt = PIANI[2]
    # i muri, alti 19, con i cantonali scolpiti e i marcapiani
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            perimetro = x in (x0, x1) or z in (z0, z1)
            angolo = x in (x0, x1) and z in (z0, z1)
            for y in range(alt + 1):
                if perimetro:
                    g.p(x, y, z, SCOLPITI if (angolo or y in PIANI) else MATTONI)
                elif y in PIANI:
                    g.p(x, y, z, "stone_bricks")
                elif y > 0:
                    g.p(x, y, z, "air")
    _atrio(g, x0, x1, z0, z1, mx)
    _salone(g, x0, x1, z0, z1, mx)
    _alloggi(g, x0, x1, z0, z1, mx)
    _finestre(g, x0, x1, z0, z1, mx)
    _tetto(g, x0, x1, z0, z1, mx)


def _atrio(g: _D, x0, x1, z0, z1, mx) -> None:
    # il pavimento a scacchi di calcite e ardesia lucida
    for x in range(x0 + 1, x1):
        for z in range(z0 + 1, z1):
            g.p(x, 0, z, "calcite" if (x + z) % 2 == 0 else "polished_deepslate")
    # i quattro pilastri
    for x, z in ((mx - 5, z0 + 5), (mx + 5, z0 + 5), (mx - 5, z1 - 4), (mx + 5, z1 - 4)):
        for y in range(1, PIANI[0]):
            g.p(x, y, z, MATTONI)
    # il portone del mastio, sul lato sud, e l'arco sopra
    g.aria(mx - 1, 1, z1, mx, 3, z1)
    for x in (mx - 1, mx):
        g.p(x, 1, z1, "dark_oak_door", facing="south", half="lower", hinge="left" if x == mx - 1 else "right",
            open="false", powered="false")
        g.p(x, 2, z1, "dark_oak_door", facing="south", half="upper", hinge="left" if x == mx - 1 else "right",
            open="false", powered="false")
    g.scala(mx - 2, 3, z1, SCALA_MATTONI, "east", half="top")
    g.scala(mx + 1, 3, z1, SCALA_MATTONI, "west", half="top")
    # la scalinata monumentale a est: sei gradini lungo il muro, verso nord, fino al salone
    xs = (x1 - 3, x1 - 2)
    for i in range(6):
        z = z1 - 2 - i
        for x in xs:
            if i > 0:
                g.box(x, 1, z, x, i, z, MATTONI)
            g.scala(x, 1 + i, z, SCALA_MATTONI, "north")
    for x in xs:                                                         # il varco nel solaio sopra la scala
        for z in range(z1 - 7, z1 - 1):
            g.p(x, PIANI[0], z, "air")
    g.p(x1 - 4, 1, z1 - 2, "lantern", hanging="false")
    g.p(x1 - 4, 1, z0 + 8, "lantern", hanging="false")


def _salone(g: _D, x0, x1, z0, z1, mx) -> None:
    y0 = PIANI[0] + 1                                                    # 7
    # la passatoia rossa fino al trono
    for z in range(z0 + 5, z1 - 1):
        g.p(mx, y0, z, "red_carpet")
        g.p(mx - 1, y0, z, "red_carpet")
    # la pedana e il trono: quarzo, oro, due stendardi blu
    for x in range(mx - 3, mx + 4):
        for z in (z0 + 2, z0 + 3):
            g.p(x, y0, z, "smooth_quartz")
    for x in range(mx - 2, mx + 3):
        g.p(x, y0, z0 + 4, "smooth_quartz_stairs", facing="south", half="bottom", shape="straight")
    g.scala(mx, y0 + 1, z0 + 2, "smooth_quartz_stairs", "south")
    g.p(mx - 1, y0 + 1, z0 + 2, "gold_block")
    g.p(mx + 1, y0 + 1, z0 + 2, "gold_block")
    for x in (mx - 3, mx + 3):
        g.p(x, y0 + 3, z0 + 1, "blue_wall_banner", facing="south")
    # il camino, a ovest: la cornice di mattoni, il fuoco dietro le sbarre
    for z in range(z0 + 7, z0 + 12):
        for y in range(y0, y0 + 4):
            g.p(x0 + 1, y, z, MATTONI)
    for z in range(z0 + 8, z0 + 11):
        for y in (y0, y0 + 1):
            g.p(x0 + 1, y, z, "air")
    g.p(x0 + 1, y0, z0 + 9, "campfire", facing="east", lit="true", signal_fire="false", waterlogged="false")
    for z in range(z0 + 8, z0 + 11):
        for y in (y0, y0 + 1):
            g.p(x0 + 2, y, z, "iron_bars")
    # il lampadario: catene dal solaio sopra e lanterne
    cz = (z0 + z1) // 2
    for y in (PIANI[1] - 1, PIANI[1] - 2):
        g.p(mx, y, cz, "chain", axis="y")
    g.p(mx, PIANI[1] - 3, cz, "lantern", hanging="true")


def _alloggi(g: _D, x0, x1, z0, z1, mx) -> None:
    y0 = PIANI[1] + 1                                                    # 13
    # il tramezzo con la grata, a x = mx
    for z in range(z0 + 1, z1):
        for y in range(y0, PIANI[2]):
            g.p(mx, y, z, MATTONI)
    for z in range(z0 + 6, z0 + 11):
        for y in range(y0 + 1, y0 + 4):
            g.p(mx, y, z, "iron_bars")
    # la camera reale, a ovest: letto a baldacchino, libreria, leggio
    bx, bz = x0 + 3, z0 + 3
    g.p(bx, y0, bz, "red_bed", facing="north", part="head", occupied="false")
    g.p(bx, y0, bz + 1, "red_bed", facing="north", part="foot", occupied="false")
    for dx, dz in ((-1, -1), (1, -1), (-1, 2), (1, 2)):
        for y in range(y0, y0 + 3):
            g.p(bx + dx, y, bz + dz, "dark_oak_fence")
    for dx in (-1, 0, 1):
        for dz in range(-1, 3):
            g.p(bx + dx, y0 + 3, bz + dz, "red_wool")
    for z in range(z0 + 6, z1 - 2):
        for y in range(y0, y0 + 3):
            g.p(x0 + 1, y, z, "bookshelf")
    g.p(x0 + 3, y0, z0 + 9, "lectern", facing="east", has_book="false", powered="false")
    # il caveau, a est: due forzieri e le cataste di oro e smeraldo
    g.p(x1 - 1, y0, z0 + 4, "chest", facing="west", type="single", waterlogged="false")
    g.p(x1 - 2, y0, z0 + 4, "chest", facing="west", type="single", waterlogged="false")
    for x, z, y, b in ((x1 - 1, z0 + 8, y0, "gold_block"), (x1 - 2, z0 + 8, y0, "gold_block"),
                       (x1 - 1, z0 + 8, y0 + 1, "gold_block"), (x1 - 1, z0 + 10, y0, "emerald_block"),
                       (x1 - 2, z0 + 11, y0, "emerald_block")):
        g.p(x, y, z, b)
    for x in (mx - 4, mx + 4):
        g.p(x, PIANI[2] - 1, (z0 + z1) // 2, "lantern", hanging="true")


def _finestre(g: _D, x0, x1, z0, z1, mx) -> None:
    vetro = dict(north="false", south="false", east="false", west="false")
    # le vetrate del salone (livello 2, y 8..10) su sud, ovest, est; le strette del livello 3 (y 14..16)
    for z in range(z0 + 3, z1 - 2, 4):
        for y in (8, 9, 10):
            g.p(x0, y, z, "blue_stained_glass_pane", **vetro)
            g.p(x1, y, z, "blue_stained_glass_pane", **vetro)
        for y in (14, 15, 16):
            if z > z0 + 3:
                g.p(x0, y, z, "blue_stained_glass_pane", **vetro)
                g.p(x1, y, z, "blue_stained_glass_pane", **vetro)
    for x in range(x0 + 3, x1 - 2, 4):
        if abs(x - mx) > 1:
            for y in (8, 9, 10):
                g.p(x, y, z1, "blue_stained_glass_pane", **vetro)
            for y in (14, 15, 16):
                g.p(x, y, z1, "blue_stained_glass_pane", **vetro)
        for y in (2, 3):
            g.p(x, y, z1, "iron_bars")                                   # le feritoie dell'atrio


def _tetto(g: _D, x0, x1, z0, z1, mx) -> None:
    base = PIANI[2] + 1                                                  # 19
    cz = (z0 + z1) // 2
    ax0, ax1, az0, az1 = x0 - 1, x1 + 1, z0 - 1, z1 + 1
    for k in range(6):
        y = base + k
        a, b, c, e = ax0 + k, ax1 - k, az0 + k, az1 - k
        nome = "dark_oak_stairs" if k == 0 else SCALA_ARDESIA
        for x in range(a, b + 1):
            g.scala(x, y, c, nome, "south")
            g.scala(x, y, e, nome, "north")
        for z in range(c + 1, e):
            g.scala(a, y, z, nome, "east")
            g.scala(b, y, z, nome, "west")
        for x, z, f in ((a, c, "south"), (b, c, "south"), (a, e, "north"), (b, e, "north")):
            g.p(x, y, z, ARDESIA)
    cima = base + 6
    for x in range(ax0 + 6, ax1 - 5):
        for z in range(az0 + 6, az1 - 5):
            g.p(x, cima - 1, z, ARDESIA)
    # il campanile: quattro pilastri, la campana, un tettuccio
    for dx, dz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        for y in range(cima, cima + 3):
            g.p(mx + dx, y, cz + dz, "stone_brick_wall", up="true", north="none", south="none", east="none", west="none")
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            g.p(mx + dx, cima + 3, cz + dz, "deepslate_tile_slab", type="bottom")
    g.p(mx, cima + 2, cz, "bell", facing="north", attachment="ceiling", powered="false")
    g.p(mx, cima + 4, cz, "dark_oak_fence")
    g.p(mx, cima + 5, cz, "dark_oak_fence")
    # i due abbaini dell'immagine, a sud e a nord
    for x in (mx - 4, mx + 4):
        for z in (az1 - 2,):
            g.box(x - 1, base, z - 1, x + 1, base + 1, z, MATTONI)
            g.p(x, base + 1, z, "blue_stained_glass_pane", north="false", south="false", east="false", west="false")


def modello_reggia(ver):
    """La reggia come `template.Modello` pronto per il catalogo dei castelli (vedi `monumenti`)."""
    m = reggia().modello(ver)
    m.stili = frozenset({"_escluso"})
    m.meta = {**getattr(m, "meta", {}), "affondo": 1}          # il selciato (strato 0) sta a livello del terreno
    return m
