"""Il veliero d'alto mare del concept (docs/concept/navi), disegnato da codice.

Sostituisce i modelli `.schem` di navi di terzi: scafo di quercia scura lungo 25 (con il bompresso)
e largo 7, tre blocchi sotto il pelo dell'acqua; ponte d'abete a quota mare + 1; stiva sottocoperta
con barili, balle di fieno e una cassa; boccaporto 2 x 2 con la scala a pioli; cassero di poppa con la
cabina del capitano (cuccetta, tavolo cartografico, leggio, cassa); due alberi con pennoni e vele di
lana, sartie di catena.

Il modello porta l'aria dentro lo scafo sotto la linea di galleggiamento: posato in mare, scava la
stiva nell'acqua (vedi `monumenti._nave`: stessa convenzione, `linea_acqua` e' lo strato dell'ultimo
blocco d'acqua).

Coordinate: x lungo la nave (la prua a x = 0), y in alto (strato 0 = chiglia), z di traverso (centro 3).
"""
from __future__ import annotations

from .arredi import Disegno

LUNGHEZZA = 25
ALTEZZA = 19
LARGHEZZA = 7
PESCAGGIO = 3                      # strati sotto il pelo dell'acqua (0, 1, 2)
LINEA_ACQUA = PESCAGGIO - 1        # lo strato dell'ultimo blocco d'acqua
PONTE = PESCAGGIO                  # lo strato del ponte di coperta
X_SCAFO = 2                        # dove comincia lo scafo (davanti c'e' il bompresso)
X_PARATIA = 12                     # la paratia che divide la stiva
X_BOCCAPORTO = (13, 14)
X_CASSERO = 19                     # dove comincia il cassero di poppa
X_TRINCHETTO, X_MAESTRA = 8, 16
C = 3                              # asse della nave (z)

# mezza larghezza dello scafo al ponte, per x: la prua affusolata e la poppa che si stringe
_MEZZA = {2: 0, 3: 1, 4: 1, 5: 2, 6: 2, 23: 3, 24: 2}


def mezza(x: int) -> int:
    return _MEZZA.get(x, 3)


def _strato(x: int, y: int) -> int:
    """Mezza larghezza dello scafo allo strato `y`: piu' stretta in fondo."""
    return max(0, mezza(x) - (PESCAGGIO - 1 - y)) if y < PESCAGGIO else mezza(x)


def veliero() -> Disegno:
    d = Disegno("veliero", LUNGHEZZA, ALTEZZA, LARGHEZZA)
    scuro, ponte = "dark_oak_planks", "spruce_planks"

    # --- lo scafo: il fondo pieno, i fianchi di quercia scura, dentro l'aria (la stiva)
    for x in range(X_SCAFO, LUNGHEZZA):
        for y in range(PESCAGGIO):
            hw = _strato(x, y)
            for z in range(C - hw, C + hw + 1):
                lato = abs(z - C) == hw
                if y == 0 or lato or x in (X_SCAFO, LUNGHEZZA - 1):
                    d.metti(x, y, z, scuro)
                else:
                    d.metti(x, y, z, "air")
    # la chiglia: un tronco scortecciato lungo l'asse, sul fondo
    for x in range(X_SCAFO, LUNGHEZZA):
        d.metti(x, 0, C, "stripped_dark_oak_log", axis="x")
    # --- il ponte di coperta e il parapetto
    for x in range(X_SCAFO, LUNGHEZZA):
        hw = mezza(x)
        for z in range(C - hw, C + hw + 1):
            d.metti(x, PONTE, z, ponte)
        if x >= X_SCAFO + 1:
            for z in (C - hw, C + hw):
                if x < X_CASSERO:
                    d.metti(x, PONTE + 1, z, "spruce_fence")
    # la prua chiusa: il parapetto fra le due murate
    for x in (X_SCAFO + 1, X_SCAFO + 2):
        d.metti(x, PONTE + 1, C, "spruce_fence")
    # --- il bompresso: tronchi d'abete che escono dalla prua, in salita
    for x in range(0, X_SCAFO + 2):
        d.metti(x, PONTE + (1 if x < 2 else 0), C, "spruce_log", axis="x")

    # --- la stiva: paratia, barili a prua, fieno e cassa a poppa, lanterne, scala
    for z in range(C - 3, C + 4):
        for y in (1, 2):
            if abs(z - C) <= mezza(X_PARATIA) - 1:
                d.metti(X_PARATIA, y, z, scuro)
    for x, z in ((4, 3), (5, 2), (6, 4), (7, 2), (8, 4), (9, 3), (10, 2), (10, 4), (11, 3)):
        if abs(z - C) <= mezza(x) - 1:
            d.metti(x, 1, z, "barrel", facing="up", open="false")
    d.metti(7, 2, 2, "barrel", facing="up", open="false")
    d.metti(10, 2, 4, "barrel", facing="up", open="false")
    for x, z in ((16, 2), (16, 3), (17, 2), (17, 4), (18, 3), (18, 4)):
        d.metti(x, 1, z, "hay_block", axis="y")
    d.metti(16, 2, 3, "hay_block", axis="y")
    d.metti(17, 2, 2, "hay_block", axis="y")
    d.metti(15, 1, 4, "chest", facing="west", type="single", waterlogged="false")
    d.metti(15, 1, 2, "barrel", facing="up", open="false")
    for x in (7, 16):
        d.metti(x, 2, C, "lantern", hanging="true")
    # il boccaporto 2 x 2 (botole d'abete chiuse, a filo del ponte) e la scala di sotto
    for x in X_BOCCAPORTO:
        for z in (C, C + 1):
            d.metti(x, PONTE, z, "spruce_trapdoor", facing="north", half="top", open="false")
    for y in (1, 2):
        d.metti(X_PARATIA + 1, y, C, "ladder", facing="east")
    d.metti(X_PARATIA + 1, PONTE, C, "spruce_trapdoor", facing="north", half="top", open="false")

    # --- il cassero di poppa e la cabina del capitano (alta due, tetto = ponte del cassero)
    top = PONTE + 3
    for x in range(X_CASSERO, LUNGHEZZA):
        hw = mezza(x)
        for z in range(C - hw, C + hw + 1):
            lato = abs(z - C) == hw
            d.metti(x, top, z, ponte)
            for y in (PONTE + 1, PONTE + 2):
                if lato or x in (X_CASSERO, LUNGHEZZA - 1):
                    d.metti(x, y, z, scuro)
                else:
                    d.metti(x, y, z, "air")
        for z in (C - hw, C + hw):
            d.metti(x, top + 1, z, "spruce_fence")
    d.metti(LUNGHEZZA - 1, top + 1, C, "spruce_fence")
    # la porta, sul fronte della cabina, che guarda il ponte (la prua)
    d.metti(X_CASSERO, PONTE + 1, C, "spruce_door", facing="west", half="lower", hinge="left",
            open="false", powered="false")
    d.metti(X_CASSERO, PONTE + 2, C, "spruce_door", facing="west", half="upper", hinge="left",
            open="false", powered="false")
    # dentro: cuccetta, tavolo cartografico, leggio, cassa, lanterna
    y = PONTE + 1
    d.metti(X_CASSERO + 1, y, C - 2, "red_bed", facing="east", part="foot", occupied="false")
    d.metti(X_CASSERO + 2, y, C - 2, "red_bed", facing="east", part="head", occupied="false")
    d.metti(X_CASSERO + 4, y, C + 2, "cartography_table")
    d.metti(X_CASSERO + 3, y, C + 2, "lectern", facing="south", has_book="false", powered="false")
    d.metti(X_CASSERO + 4, y, C - 2, "chest", facing="west", type="single", waterlogged="false")
    d.metti(X_CASSERO + 3, PONTE + 2, C, "lantern", hanging="true")
    # la scala a pioli dal ponte al cassero, fuori dalla cabina (addossata al muro d'ingresso)
    for yy in range(PONTE + 1, top + 1):
        d.metti(X_CASSERO - 1, yy, C - 2, "ladder", facing="west")
    # il timone (un barile come cassa del timone) e il fanale di poppa su un palo
    d.metti(LUNGHEZZA - 3, top + 1, C, "barrel", facing="up", open="false")
    d.metti(LUNGHEZZA - 1, top + 2, C, "spruce_fence")
    d.metti(LUNGHEZZA - 1, top + 3, C, "lantern", hanging="false")

    # --- gli alberi, i pennoni, le vele
    _albero(d, X_TRINCHETTO, cima=PONTE + 11, pennoni=((PONTE + 5, 2), (PONTE + 9, 2)))
    _albero(d, X_MAESTRA, cima=PONTE + 14, pennoni=((PONTE + 6, 3), (PONTE + 11, 3)))
    # la coffa di vedetta sulla maestra: un anello di botole attorno all'albero
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            if (dx, dz) != (0, 0):
                d.metti(X_MAESTRA + dx, PONTE + 12, C + dz, "spruce_trapdoor", facing="north",
                        half="bottom", open="false")
    # le sartie: catene dai pennoni bassi fino al ponte, ai due lati
    for x, mz, ylow in ((X_TRINCHETTO, 2, PONTE + 5), (X_MAESTRA, 3, PONTE + 6)):
        for z in (C - mz, C + mz):
            for y in range(PONTE + 2, ylow):
                d.metti(x, y, z, "chain", axis="y")
    return d


def _albero(d: Disegno, x: int, cima: int, pennoni: tuple) -> None:
    for y in range(PONTE, cima + 1):
        d.metti(x, y, C, "spruce_log", axis="y")
    for (y, mz) in pennoni:
        for z in range(C - mz, C + mz + 1):
            if z != C:
                d.metti(x, y, z, "spruce_fence")
        # la vela: tre strati sotto il pennone, gonfia al centro (un blocco avanti a prua)
        for riga in range(1, 4):
            for z in range(C - mz, C + mz + 1):
                gonfia = 1 if (abs(z - C) <= mz - 1 and riga == 2) else 0
                colore = "light_gray_wool" if riga == 3 else "white_wool"
                xx = x - 1 - gonfia
                if xx >= 0 and (xx, y - riga, z) not in d.blocchi:
                    d.metti(xx, y - riga, z, colore)


def modello_veliero(ver):
    """Il veliero come `template.Modello` pronto per il catalogo delle navi (vedi `monumenti`)."""
    m = veliero().modello(ver)
    m.linea_acqua = LINEA_ACQUA
    m.stili = frozenset({"_escluso"})
    return m
