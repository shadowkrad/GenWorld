"""La casa del fornaio del concept di Gemini (docs/concept/fornaio, 2026-12-12): 11 di fronte x 10.

Scritta qui regione per regione dalle immagini e dalla scheda, non copiata da un mondo:

* **corpo** (x 0..7): bottega di pietra al piano terra con il doppio portone a sinistra e la vetrina col banco e le torte sotto
  il tendalino arancio e bianco; sopra l'alloggio a graticcio, col timpano sinistro che sporge sul portone e la fioriera
  sulla destra; tetto d'abete bordato di quercia scura;
* **forno** (x 8..10, sul retro): la cupola di mattoni a gradoni con la bocca accesa sul fianco e la canna fumaria col comignolo;
* **legnaia** (x 8..10, sul davanti): la tettoia che scende dal muro, i ceppi d'abete, i covoni e il barile.

Il disegno e' scritto con la facciata a SUD (x verso est, la strada a z = 9, y = 0 il primo blocco sopra il suolo) e poi
girato nel riferimento locale degli altri disegni: porta a NORD, v = 0 il bordo del lotto sulla strada. In un lotto piu'
piccolo di 11 x 10 il fornaio non si posa e resta la casa parametrica."""

from __future__ import annotations

from functools import lru_cache

from .botteghe import _ruota
from .deserti import (LANTERNA, LANTERNA_APPESA, STACCIONATA, _b, _Celle, botola, lastra, porta, scala, tronco)

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 11, 10

MATTONE = _b("brick_block")
PIETRA = _b("stone_bricks", variant="normal")
CIOTTOLO = _b("cobblestone")
CALCITE = _b("calcite")
BIANCA = _b("stained_terracotta", color="white")
ABETE = _b("planks", material="spruce")
ROVERE = _b("planks", material="oak")
VETRO_X = _b("glass_pane", north="false", south="false", east="true", west="true")
VETRO_Z = _b("glass_pane", north="true", south="true", east="false", west="false")
TORTA = _b("cake", bites="0")
BARILE = _b("barrel", facing="up")
COVONE = _b("hay_block", axis="y")
MONTANTE = tronco("y")


def _pietra(x, y, z):
    """La muratura del piano terra: mattoni di pietra macchiati di ciottoli, sempre uguali nello stesso punto."""
    return CIOTTOLO if (x * 3 + y * 5 + z * 7) % 4 == 0 else PIETRA


def _intonaco(a, y):
    """Le specchiature chiare: calcite con qualche riquadro di terracotta bianca."""
    return BIANCA if (a * 2 + y) % 5 == 0 else CALCITE


def _tetto(z):
    """La quota delle falde principali (colmo est-ovest, doppio, a z = 3..4)."""
    return 7 + min(z, 7 - z)


def _disegna() -> dict:
    d = _Celle()

    # ===== il suolo ==============================================================================================
    for x in range(11):
        for z in range(10):
            d.p(x, -1, z, _pietra(x, 0, z) if z >= 7 else _b("coarse_dirt") if x >= 8 else ROVERE)

    # ===== piano terra: pietra, pilastri d'abete =================================================================
    for x in range(8):
        for z in range(7):
            if x in (0, 7) or z in (0, 6):
                for y in range(4):
                    d.p(x, y, z, _pietra(x, y, z))
    for x, z in ((0, 0), (7, 0), (0, 6), (3, 6), (7, 6)):
        d.riempi(x, x, 0, 3, z, z, MONTANTE)
    d.riempi(7, 7, 0, 3, 1, 4, MATTONE)                                  # il muro del fuoco, addossato al forno
    # il doppio portone, la soglia e la lanterna
    for x, cardine in ((1, "right"), (2, "left")):
        d.p(x, 0, 6, porta("south", "lower", cardine))
        d.p(x, 1, 6, porta("south", "upper", cardine))
        d.p(x, 0, 7, lastra("stone_brick"))
    d.p(3, 3, 7, LANTERNA_APPESA)
    # la vetrina, il banco con le due torte
    d.aria(4, 6, 1, 2, 6, 6)
    d.riempi(4, 6, 3, 3, 6, 6, tronco("x"))
    for x in (4, 5, 6):
        d.p(x, 0, 7, lastra("spruce", "top"))
    d.p(5, 1, 7, TORTA)
    d.p(6, 1, 7, TORTA)
    # il tendalino inclinato a strisce e i suoi due pali
    for x in range(4, 8):
        colore = _b("wool", color="orange" if x % 2 == 0 else "white")
        d.p(x, 4, 7, colore)
        d.p(x, 3, 8, colore)
    for x in (4, 7):
        d.riempi(x, x, 0, 2, 8, 8, STACCIONATA)

    # ===== solaio e piano alto a graticcio ========================================================================
    d.riempi(1, 6, 4, 4, 1, 5, ABETE)
    for z in (0, 6):
        d.riempi(0, 7, 4, 4, z, z, tronco("x"))
    for x in (0, 7):
        d.riempi(x, x, 4, 4, 1, 5, tronco("z"))
    for y in (5, 6, 7):
        for x in range(8):
            for z in (0, 6):
                d.p(x, y, z, _intonaco(x, y))
        for z in range(7):
            for x in (0, 7):
                d.p(x, y, z, _intonaco(z, y))
    for x in (0, 3, 7):
        for z in (0, 6):
            d.riempi(x, x, 5, 7, z, z, MONTANTE)
    for x in (0, 7):
        d.riempi(x, x, 5, 7, 3, 3, MONTANTE)
        for y in range(8, 11):                                           # i timpani laterali
            for z in range(1, 7):
                if y < _tetto(z):
                    d.p(x, y, z, MONTANTE if z in (3, 4) else _intonaco(z, y))
        d.riempi(x, x, 7, 7, 1, 5, tronco("z"))
    # il timpano sinistro che sporge sul portone
    d.riempi(0, 3, 4, 4, 7, 7, tronco("x"))
    d.riempi(1, 2, 4, 4, 6, 6, ABETE)
    d.aria(1, 2, 5, 7, 6, 6)
    for y in (5, 6, 7):
        for x in (0, 3):
            d.p(x, y, 7, MONTANTE)
        for x in (1, 2):
            d.p(x, y, 7, _intonaco(x, y))
    for y in (5, 6):
        for x in (1, 2):
            d.p(x, y, 7, VETRO_X)
        for x in (0, 3):
            d.p(x, y, 8, botola("south", True))
    # la finestra di destra con gli scuri e la fioriera dei papaveri
    for x in (5, 6):
        d.p(x, 6, 6, VETRO_X)
        d.p(x, 5, 7, _b("grass_block", snowy="false"))
        d.p(x, 5, 8, botola("south", True))
        d.p(x, 6, 7, _b("plant", plant_type="poppy"))
    for x in (4, 7):
        d.p(x, 6, 7, botola("south", True))
    # le finestre sui fianchi e sul retro
    d.p(0, 6, 2, VETRO_Z)
    d.p(7, 6, 5, VETRO_Z)
    for z in (4, 6):
        d.p(8, 6, z, botola("east", True))
    for x in (2, 5):
        d.p(x, 6, 0, VETRO_X)

    # ===== il tetto ===============================================================================================
    for z in range(8):
        y, verso = _tetto(z), "north" if z >= 4 else "south"
        for x in range(9):
            legno = "dark_oak" if x in (0, 8) or z in (0, 7) else "spruce"
            d.p(x, y, z, scala(legno, verso))
    for x, y, verso in ((0, 8, "east"), (1, 9, "east"), (2, 9, "west"), (3, 8, "west")):    # la falda del timpano
        for z in range(4, 9):
            if z >= 7 or _tetto(z) <= y:
                d.p(x, y, z, scala("dark_oak" if z == 8 else "spruce", verso))
    for x in (1, 2):
        d.p(x, 8, 7, _intonaco(x, 8))

    # ===== il forno a cupola e la canna fumaria (x 8..10, z 0..4) ==================================================
    d.riempi(8, 10, 0, 2, 0, 4, MATTONE)
    for z in range(5):
        d.p(10, 3, z, scala("brick", "west"))
    for x in (8, 9):
        d.p(x, 3, 0, scala("brick", "south"))
        d.p(x, 3, 4, scala("brick", "north"))
    d.riempi(8, 9, 3, 3, 1, 3, MATTONE)
    d.p(9, 4, 1, scala("brick", "south"))
    d.p(9, 4, 2, scala("brick", "west"))
    d.p(9, 4, 3, scala("brick", "north"))
    d.p(10, 0, 2, _b("campfire", facing="east", lit="true", signal_fire="false"))         # la bocca, sul fianco
    d.p(10, 1, 2, _b("smoker", facing="east", lit="true"))
    d.riempi(8, 8, 4, 10, 2, 2, MATTONE)
    d.p(8, 11, 2, _b("campfire", facing="south", lit="true", signal_fire="false"))
    for x, z, verso in ((9, 2, "east"), (7, 2, "west"), (8, 1, "north"), (8, 3, "south")):
        d.p(x, 11, z, botola(verso, True))

    # ===== la legnaia, i covoni e il barile (x 8..10, z 5..9) ======================================================
    for z in range(5, 9):
        d.p(8, 4, z, scala("spruce", "west"))
        d.p(9, 3, z, scala("spruce", "west"))
        d.p(10, 3, z, lastra("spruce"))
    for z in (5, 8):
        d.riempi(10, 10, 0, 2, z, z, STACCIONATA)
    d.riempi(8, 9, 0, 0, 5, 7, tronco("z"))
    d.riempi(8, 8, 1, 1, 5, 7, tronco("z"))
    d.p(9, 1, 6, tronco("z"))
    d.p(8, 0, 8, COVONE)
    d.p(8, 1, 8, COVONE)
    d.p(9, 0, 8, BARILE)

    # ===== dentro: il laboratorio ==================================================================================
    for z, forno in ((1, "smoker"), (2, "smoker"), (3, "furnace")):
        d.p(6, 0, z, _b(forno, facing="west", lit="true"))
    d.p(1, 0, 1, BARILE)
    d.p(1, 1, 1, BARILE)
    d.p(1, 0, 2, COVONE)
    d.p(1, 0, 3, _b("cauldron", cauldron_liquid="water", level="3"))
    d.p(2, 0, 1, _b("composter", level="0"))                             # il posto di lavoro del contadino
    d.p(3, 0, 1, _b("chest", material="wood", facing="south", connection="none"))
    d.p(3, 0, 3, _b("crafting_table"))
    d.p(4, 0, 3, lastra("smooth_stone", "top"))
    d.p(4, 1, 3, TORTA)
    d.p(3, 3, 3, LANTERNA_APPESA)

    # ===== dentro: l'alloggio ======================================================================================
    for z in (1, 3):
        d.p(1, 5, z, _b("bed", color="orange", facing="west", part="head", occupied="false"))
        d.p(2, 5, z, _b("bed", color="orange", facing="west", part="foot", occupied="false"))
    d.riempi(4, 4, 5, 6, 1, 1, _b("bookshelf"))
    d.p(5, 5, 1, _b("chest", material="wood", facing="south", connection="none"))
    d.p(6, 5, 1, STACCIONATA)
    d.p(6, 6, 1, LANTERNA)
    for x in (3, 4, 5):
        for z in (3, 4):
            d.p(x, 5, z, _b("carpet", color="orange"))
    # i pioli fino all'alloggio, contro il muro ovest
    d.riempi(1, 1, 0, 4, 4, 4, _b("ladder", facing="east", waterlogged="false"))
    return d.c


@lru_cache(maxsize=1)
def _locale() -> tuple:
    """Il disegno nel riferimento locale: (tavolozza, [(u, v, yy, tipo)]) con la facciata sul lato v = 0."""
    pal: list = []
    indice: dict = {}
    celle = []
    for (x, y, z), b in _disegna().items():
        if b is None:
            continue
        nome, prop = b
        prop = _ruota(nome, dict(prop), 2)
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in indice:
            indice[chiave] = len(pal)
            pal.append((nome, prop))
        celle.append((LUNGO - 1 - x, FONDO - 1 - z, y, indice[chiave]))
    return tuple(pal), tuple(celle)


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


def disegno_fornaio(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per la casa del fornaio (11 di fronte x 10)."""
    return _mondo(ed) is not None


def posa_fornaio(posa, tav, ed) -> bool:
    """Posa il fornaio nel lotto di `ed`; falso se il lotto e' piu' piccolo (resta la casa parametrica)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    pal, celle = _locale()
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in pal]
    for u, v, yy, k in celle:
        gx, gz = mondo(u, v)
        posa(gx, ed.base + yy, gz, ids[k])
    return True
