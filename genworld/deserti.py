"""La dimora del deserto del concept: un Riad / Casbah arabo-moresco di 14 x 12 (docs/concept/deserto, 2026-12-06).

Non viene da un mondo rifatto a mano ma dall'immagine e dalla scheda (`concept.jpg`, `interno.jpg`, `scheda.md`): per questo
la costruzione e' scritta qui, regione per regione come nella scheda, e non e' una tabella di dati. Un impianto a L attorno
a un cortile murato:

* **ala Ovest** (8 x 12): la sala del Riad, con lo zoccolo di mattoni di fango, le pareti d'arenaria liscia, il tetto
  a terrazza con il parapetto merlato e la pergola d'ombra in abete; dentro l'alcova con il letto turchese, la libreria
  e i forzieri;
* **torretta del vento** (*Badgir*, 6 x 6, alta fino a 15) sul retro dell'ala Ovest: feritoie su tutti i lati, la loggia con i forzieri,
  la cupola a gradoni d'abete con il blocco di terracotta turchese e il pinnacolo;
* **ala Est** (6 x 6, bassa, di mattoni di fango): la cucina con il fumatoio, il forno, il banco e il calderone, un portico a
  due archi sul cortile;
* **cortile murato** (6 x 6) con il portale ad arco, la vasca quadrata con la colonnina, i vasi di cactus e la scala
  esterna che sale alle terrazze.

Il disegno e' scritto con la facciata a SUD (z = 11, quella del portale) e poi girato nel riferimento locale degli altri
disegni a mano: porta a NORD, u verso est lungo la facciata, v verso l'interno (v = 0 e' il bordo del lotto sulla strada)
e yy sopra il pavimento (il pavimento e il suolo di sabbia stanno a yy = -1). Si posa dove sta il lotto, come
`baite.py`: in un lotto piu' piccolo di 14 x 12 resta la dimora compatta di prima (`edifici._terrazza_deserto`)."""

from __future__ import annotations

from functools import lru_cache

from .botteghe import _ruota

NORD, EST, SUD, OVEST = range(4)
LUNGO, FONDO = 14, 12


# --- i blocchi -------------------------------------------------------------------------------------------------------

def _b(nome, **prop):
    return (nome, prop)


ARENARIA = _b("sandstone", variant="smooth")          # le pareti d'arenaria liscia
TAGLIATA = _b("sandstone", variant="cut")             # i cantonali e gli archi
INCISA = _b("sandstone", variant="chiseled")          # la fascia sotto il cordolo
GREZZA = _b("sandstone", variant="normal")
FANGO = _b("mud_bricks")                              # lo zoccolo, l'ala Est e la cinta del cortile
TURCHESE = _b("stained_terracotta", color="cyan")
SABBIA = _b("sand", variant="normal")


def scala(materiale, verso, meta="bottom", forma="straight"):
    return _b("stairs", material=materiale, facing=verso, half=meta, shape=forma)


def lastra(materiale, tipo="bottom"):
    return _b("slab", material=materiale, type=tipo)


def tronco(asse, materiale="spruce"):
    return _b("log", material=materiale, axis=asse, stripped="false")


ABETE = _b("planks", material="spruce")
STACCIONATA = _b("fence", material="spruce", north="false", east="false", south="false", west="false")


def botola(verso, aperta, meta="bottom"):
    return _b("trapdoor", material="spruce", facing=verso, half=meta, open=str(aperta).lower())


def porta(verso, meta, cerniera="left"):
    return _b("door", material="spruce", facing=verso, half=meta, hinge=cerniera, open="false")


def tappeto(colore):
    return _b("carpet", color=colore)


MURETTO = _b("wall", material="sandstone", north="none", east="none", south="none", west="none", up="true")
LANTERNA = _b("lantern", material="iron", hanging="false")
LANTERNA_APPESA = _b("lantern", material="iron", hanging="true")
ACQUA = _b("water")


def letto(verso, parte):
    return _b("bed", color="cyan", facing=verso, part=parte, occupied="false")


class _Celle:
    """Le celle del disegno (x, y, z) -> blocco, scritte con la facciata a SUD."""

    def __init__(self):
        self.c: dict[tuple[int, int, int], tuple] = {}

    def p(self, x, y, z, b):
        self.c[(x, y, z)] = b

    def riempi(self, x0, x1, y0, y1, z0, z1, b):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.c[(x, y, z)] = b

    def aria(self, x0, x1, y0, y1, z0, z1):
        self.riempi(x0, x1, y0, y1, z0, z1, None)

    def guscio(self, x0, x1, y0, y1, z0, z1, b):
        """Le sole pareti (il bordo di ogni piano), non il pavimento ne' il tetto."""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                for z in range(z0, z1 + 1):
                    if x in (x0, x1) or z in (z0, z1):
                        self.c[(x, y, z)] = b


# --- il disegno ------------------------------------------------------------------------------------------------------

def _disegna() -> dict:
    d = _Celle()

    # il suolo: sabbia su tutto il lotto, e dove si cammina d'arenaria liscia
    d.riempi(0, 13, -1, -1, 0, 11, ARENARIA)

    # ===== ala Ovest: la sala del Riad (x 0..7, z 0..11), pareti y 0..3, tetto a terrazza y 4 ======================
    d.guscio(0, 7, 0, 3, 0, 11, ARENARIA)
    d.guscio(0, 7, 0, 0, 0, 11, FANGO)                                    # lo zoccolo di mattoni di fango
    for x in (0, 7):                                                      # i cantonali d'arenaria tagliata
        for z in (0, 11):
            d.riempi(x, x, 1, 3, z, z, TAGLIATA)
    for x in range(0, 8):                                                 # la fascia marcapiano sotto il cordolo
        for z in (0, 11):
            d.p(x, 3, z, INCISA if x % 2 == 0 else GREZZA)
    for z in range(1, 11):
        for x in (0, 7):
            d.p(x, 3, z, INCISA if z % 2 == 0 else GREZZA)
    for x in (2, 5):                                                      # le teste delle travi, a filo del muro
        d.p(x, 3, 11, tronco("z"))
        d.p(x, 3, 0, tronco("z"))
    for z in (3, 8):
        d.p(0, 3, z, tronco("x"))
        d.p(7, 3, z, tronco("x"))
    d.riempi(0, 7, 4, 4, 0, 11, ARENARIA)                                 # il tetto a terrazza
    d.aria(1, 6, 0, 3, 1, 10)                                             # la sala dentro

    # la facciata a sud: due finestre moresche con la griglia di abete e l'ingresso ad arco
    for x in (1, 6):
        d.p(x, 1, 11, botola("south", True))
        d.p(x, 2, 11, botola("south", True))
        d.p(x, 3, 11, TAGLIATA)
    d.aria(3, 3, 0, 2, 11, 11)
    d.p(3, 0, 11, porta("south", "lower", "left"))
    d.p(3, 1, 11, porta("south", "upper", "left"))
    d.p(2, 2, 11, scala("sandstone", "east", "top"))                      # l'arco ribassato: due gradini capovolti
    d.p(4, 2, 11, scala("sandstone", "west", "top"))
    d.p(3, 2, 11, TAGLIATA)                                               # la chiave dell'arco
    d.p(5, 1, 11, botola("south", True))
    d.p(5, 2, 11, botola("south", True))

    # sul fianco ovest una finestra a griglia (mashrabiya)
    d.p(0, 1, 5, botola("west", True))
    d.p(0, 2, 5, botola("west", True))

    # il parapetto merlato della terrazza (y 5) e la pergola d'ombra a ovest
    for x in range(0, 8):
        d.p(x, 5, 11, ARENARIA if x % 2 == 0 else lastra("sandstone"))
    for z in range(6, 11):
        d.p(0, 5, z, ARENARIA if z % 2 == 0 else lastra("sandstone"))
        d.p(7, 5, z, ARENARIA if z % 2 == 0 else lastra("sandstone"))
    for z in range(0, 6):
        d.p(0, 5, z, lastra("sandstone"))
        d.p(7, 5, z, lastra("sandstone"))
    # la pergola 4 x 4 (x 1..4, z 6..9), alta due blocchi, con la copertura a graticcio di botole
    for x, z in ((1, 6), (4, 6), (1, 9), (4, 9)):
        d.riempi(x, x, 5, 6, z, z, STACCIONATA)
    for x in range(1, 5):
        for z in range(6, 10):
            d.p(x, 7, z, botola("south", False, "top"))
    for x in (2, 3):
        d.p(x, 5, 9, STACCIONATA)
    d.p(4, 5, 8, STACCIONATA)
    d.p(4, 5, 7, STACCIONATA)
    for x in (5, 6):                                                      # il tappeto turchese davanti alla torretta
        for z in range(6, 10):
            d.p(x, 5, z, tappeto("cyan"))
    d.p(6, 5, 6, _b("flower_pot", plant="dead_bush", update="false"))
    d.p(3, 6, 8, LANTERNA_APPESA)
    d.p(1, 5, 7, _b("decorated_pot"))
    d.p(1, 5, 8, _b("flower_pot", plant="cactus", update="false"))

    # la scala a pioli dalla sala alla terrazza (foro in (6, 4, 10))
    d.p(6, 4, 10, None)
    d.riempi(6, 6, 0, 4, 10, 10, _b("ladder", facing="west", waterlogged="false"))

    # dentro la sala: l'alcova con il letto turchese, la libreria, il leggio, i forzieri, l'anfora
    d.p(1, 0, 1, letto("south", "foot"))
    d.p(1, 0, 2, letto("south", "head"))
    d.riempi(6, 6, 0, 1, 1, 2, _b("bookshelf"))
    d.p(5, 0, 1, _b("lectern", facing="south", has_book="false"))
    d.p(6, 0, 3, _b("chest", material="wood", facing="west", connection="none"))
    d.p(5, 0, 2, _b("chest", material="wood", facing="north", connection="none"))
    d.p(2, 0, 9, _b("decorated_pot"))
    d.p(3, 3, 5, LANTERNA_APPESA)
    d.p(5, 2, 1, LANTERNA)
    for x, z, col, f in ((3, 6, "cyan", "south"), (4, 6, "orange", "west"), (3, 7, "orange", "east"), (4, 7, "cyan", "north")):
        d.p(x, -1, z, _b("glazed_terracotta", color=col, facing=f))      # il mosaico a terracotta smaltata
    d.p(2, 0, 1, _b("flower_pot", plant="dead_bush", update="false"))

    # ===== la torretta del vento (x 1..6, z 0..5): pareti y 5..10, cornice y 11, cupola y 12..13, pinnacolo y 14..15 =====
    d.guscio(1, 6, 5, 10, 0, 5, ARENARIA)
    for x in (1, 6):
        for z in (0, 5):
            d.riempi(x, x, 5, 10, z, z, TAGLIATA)
    d.aria(2, 5, 5, 10, 1, 4)
    for x in range(1, 7):                                                 # la fascia incisa alla base e sotto la cornice
        for z in (0, 5):
            for y in (5, 6, 10):
                d.p(x, y, z, INCISA if x % 2 == 0 else TAGLIATA)
    for z in range(1, 5):
        for x in (1, 6):
            for y in (5, 6, 10):
                d.p(x, y, z, INCISA if z % 2 == 0 else TAGLIATA)
    # le feritoie del vento: due per lato, alte tre blocchi, con lo stecco d'abete dentro
    for x in (2, 4):
        for z in (0, 5):
            d.riempi(x, x, 7, 9, z, z, STACCIONATA)
    for z in (2, 4):
        for x in (1, 6):
            d.riempi(x, x, 7, 9, z, z, STACCIONATA)
    # i posatoi: teste di trave che sporgono di un blocco fra le feritoie (non a nord: sarebbe fuori dal lotto)
    for x in (3, 5):
        d.p(x, 8, 6, tronco("z"))
    for z in (1, 3):
        d.p(0, 8, z, tronco("x"))
    for z in (2, 4):
        d.p(7, 8, z, tronco("x"))
    # l'ingresso dalla terrazza, a sud
    d.aria(3, 3, 5, 6, 5, 5)
    d.p(3, 5, 5, porta("south", "lower", "right"))
    d.p(3, 6, 5, porta("south", "upper", "right"))
    # la finestrella a nord
    d.p(3, 6, 0, botola("north", True))
    # la loggia: tappeto turchese, due forzieri, lanterna
    for x in (3, 4):
        for z in (2, 3):
            d.p(x, 5, z, tappeto("cyan"))
    d.p(2, 5, 1, _b("chest", material="wood", facing="east", connection="none"))
    d.p(5, 5, 1, _b("chest", material="wood", facing="west", connection="none"))
    d.p(5, 6, 1, LANTERNA)
    # la cornice (soffitto della loggia) e la cupola a gradoni
    d.riempi(1, 6, 11, 11, 0, 5, lastra("smooth_sandstone", "top"))
    d.riempi(2, 5, 12, 12, 1, 4, ABETE)
    for x in range(2, 6):
        d.p(x, 12, 1, scala("spruce", "north"))
        d.p(x, 12, 4, scala("spruce", "south"))
    for z in range(2, 4):
        d.p(2, 12, z, scala("spruce", "west"))
        d.p(5, 12, z, scala("spruce", "east"))
    d.p(2, 12, 1, scala("spruce", "north", "bottom", "outer_left"))
    d.p(5, 12, 1, scala("spruce", "north", "bottom", "outer_right"))
    d.p(2, 12, 4, scala("spruce", "south", "bottom", "outer_right"))
    d.p(5, 12, 4, scala("spruce", "south", "bottom", "outer_left"))
    d.riempi(3, 4, 13, 13, 2, 3, ABETE)
    d.p(3, 13, 2, scala("spruce", "north", "bottom", "outer_left"))
    d.p(4, 13, 2, scala("spruce", "north", "bottom", "outer_right"))
    d.p(3, 13, 3, scala("spruce", "south", "bottom", "outer_right"))
    d.p(4, 13, 3, scala("spruce", "south", "bottom", "outer_left"))
    d.p(3, 14, 2, TURCHESE)
    d.p(3, 15, 2, MURETTO)

    # ===== ala Est: la cucina (x 8..13, z 0..5), pareti y 0..2, tetto y 3 ========================================
    d.guscio(8, 13, 0, 2, 0, 5, FANGO)
    d.riempi(8, 13, 3, 3, 0, 5, ARENARIA)
    d.aria(9, 12, 0, 2, 1, 4)
    for x in (9, 11):                                                     # le teste delle travi sotto il cordolo
        d.p(x, 2, 5, tronco("z"))
        d.p(x, 2, 0, tronco("z"))
    for z in (1, 3):
        d.p(13, 2, z, tronco("x"))
    # il portico a due archi sul cortile (z = 5): ingresso a x = 9 e a x = 12
    for x in (9, 12):
        d.aria(x, x, 0, 1, 5, 5)
        d.p(x, 2, 5, scala("sandstone", "south", "top"))
    d.p(9, 0, 5, porta("south", "lower", "right"))
    d.p(9, 1, 5, porta("south", "upper", "right"))
    for x in (8, 10, 11, 13):
        d.riempi(x, x, 0, 1, 5, 5, ARENARIA)
    # il parapetto basso del tetto
    for x in range(10, 14):
        d.p(x, 4, 0, lastra("sandstone"))
    for z in range(0, 5):
        d.p(13, 4, z, lastra("sandstone"))
    d.p(13, 4, 5, lastra("sandstone"))
    for x in range(10, 13):
        d.p(x, 4, 5, lastra("sandstone"))
    # dentro: fumatoio, forno, banco da lavoro, calderone contro il muro nord; la catasta di barili
    d.p(9, 0, 1, _b("smoker", facing="south", lit="false"))
    d.p(10, 0, 1, _b("furnace", facing="south", lit="false"))
    d.p(11, 0, 1, _b("crafting_table"))
    d.p(12, 0, 1, _b("cauldron", level="3", cauldron_liquid="water"))
    d.p(12, 0, 3, _b("barrel", facing="up", open="false"))
    d.p(12, 0, 4, _b("barrel", facing="up", open="false"))
    d.p(12, 1, 4, _b("barrel", facing="north", open="false"))
    d.p(12, 0, 2, _b("barrel", facing="west", open="false"))
    d.p(10, 2, 3, LANTERNA_APPESA)

    # ===== il cortile murato (x 8..13, z 6..11) ================================================================
    d.riempi(8, 13, -1, -1, 6, 11, ARENARIA)
    for x in range(8, 14):                                                # la cinta a sud, chiusa
        d.riempi(x, x, 0, 1, 11, 11, FANGO)
        d.p(x, 2, 11, lastra("smooth_sandstone", "bottom"))
    for z in range(6, 11):                                                # e a est
        d.riempi(13, 13, 0, 1, z, z, FANGO)
        d.p(13, 2, z, lastra("smooth_sandstone", "bottom"))
    # il portale d'ingresso ad arco moresco nel muro est, vicino all'angolo sud-est (varco a z = 9..10, come nel concept)
    d.aria(13, 13, 0, 2, 9, 10)
    d.riempi(13, 13, 0, 3, 11, 11, ARENARIA)
    d.riempi(13, 13, 0, 3, 8, 8, ARENARIA)
    d.p(13, 3, 8, TAGLIATA)
    d.p(13, 3, 11, TAGLIATA)
    d.p(13, 2, 9, scala("sandstone", "south", "top"))
    d.p(13, 2, 10, scala("sandstone", "north", "top"))
    d.riempi(13, 13, 3, 3, 9, 10, TAGLIATA)
    d.riempi(13, 13, 4, 4, 8, 11, lastra("smooth_sandstone", "bottom"))
    # la scala esterna larga due: sale a nord lungo il muro dell'ala Ovest (x 8..9, z 10..7) fino al tetto dell'ala Est
    for i, z in enumerate((10, 9, 8, 7)):
        for x in (8, 9):
            if i > 0:
                d.riempi(x, x, 0, i - 1, z, z, ARENARIA)
            d.p(x, i, z, scala("sandstone", "north"))
    for x in (8, 9):
        d.riempi(x, x, 0, 3, 6, 6, ARENARIA)
    # la vasca quadrata incassata 3 x 3 al centro (x 10..12, z 7..9), con la colonnina d'arenaria
    for x in range(10, 13):
        for z in range(7, 10):
            d.p(x, -1, z, ACQUA)
    d.p(11, -1, 8, ARENARIA)
    d.p(11, 0, 8, ARENARIA)
    d.p(11, 1, 8, lastra("sandstone"))
    for x, z in ((10, 7), (12, 7), (10, 9), (12, 9)):
        d.p(x, 0, z, lastra("sandstone"))
    # i vasi di cactus e di azalea nel cortile
    d.p(12, 0, 10, _b("flower_pot", plant="cactus", update="false"))
    d.p(10, 0, 10, _b("flower_pot", plant="azalea_bush"))
    d.p(12, 0, 6, _b("flower_pot", plant="cactus", update="false"))
    return d.c


@lru_cache(maxsize=1)
def _locale() -> tuple:
    """Il disegno nel riferimento locale: (blocchi, file) come nelle altre tabelle a mano."""
    celle = _disegna()
    pal: list = []
    indice: dict = {}
    griglia: dict = {}
    for (x, y, z), b in celle.items():
        if b is None:
            continue
        nome, prop = b
        u, v = 13 - x, 11 - z                       # la facciata a sud diventa il lato v = 0
        prop = _ruota(nome, dict(prop), 2)
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in indice:
            indice[chiave] = len(pal)
            pal.append((nome, prop))
        griglia[(u, y, v)] = indice[chiave]
    file = []
    for (u, y, v) in sorted(griglia, key=lambda t: (t[1], t[2], t[0])):
        k = griglia[(u, y, v)]
        if file and file[-1][4] == k and file[-1][3] == y and file[-1][2] == v and file[-1][1] == u - 1:
            file[-1][1] = u
        else:
            file.append([u, u, v, y, k])
    return tuple(pal), tuple(tuple(r) for r in file)


# --- la posa ---------------------------------------------------------------------------------------------------------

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


def disegno_riad(ed) -> bool:
    """Vero se il lotto di `ed` e' abbastanza grande per il Riad (14 di fronte x 12)."""
    return _mondo(ed) is not None


def posa_riad(posa, tav, ed) -> bool:
    """Posa il Riad nel lotto di `ed`; falso se il lotto e' piu' piccolo (resta la dimora compatta)."""
    m = _mondo(ed)
    if m is None:
        return False
    quarti, mondo = m
    pal, file = _locale()
    ids = [tav.b(nome, **_ruota(nome, prop, quarti)) for nome, prop in pal]
    for ua, ub, v, yy, k in file:
        for u in range(ua, ub + 1):
            gx, gz = mondo(u, v)
            posa(gx, ed.base + yy, gz, ids[k])
    return True
