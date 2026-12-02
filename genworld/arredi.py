"""Arredi urbani: lampioni, campana, fontana o pozzo, giardini, recinti, bazar.

Un lotto in cui non entra nessuna casa libera (vedi `template.assegna`) non
deve restare un buco nella fila, e una casa che sporge e viene tagliata dal
vicino non e' un rimedio: il vuoto si riempie con quello che riempie i vuoti
in un paese vero. Un giardino, un recinto per le bestie, un banco da mercato,
una piazzetta con un pozzo. E in ogni insediamento, indipendentemente dai
lotti, cio' che fa un paese di un gruppo di case: una campana (in Minecraft e'
anche il punto d'incontro degli abitanti), una fontana in citta' o un pozzo in
un borgo, i lampioni lungo le vie principali.

Come i template delle case, ogni arredo e' un `template.Modello`: un
parallelepipedo di celle con -1 dove non si tocca niente. Si disegnano qui in
codice, con i nomi di gioco dei blocchi (`minecraft:oak_fence`), e si
traducono UNA volta con PyMCTranslate; un blocco che il traduttore non
conosce solleva un errore invece di sparire in gioco - la trappola di
`universal_minecraft:oak_log`, che un mondo si scrive benissimo e non compare.
Cosi' la posa e' quella gia' collaudata delle case (`template.costruisci`), e
un arredo che sta a cavallo di due chunk viene ritagliato come loro.

Niente e' casuale senza seme: stessa mappa, stesso paese.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.ndimage import binary_dilation

from . import edifici as E
from . import strade as ST
from . import template as TM
from .citta import ACQUA, MERCI
from .fauna import CORTILE, Animale

# in che direzione guarda l'ingresso di un lotto: dove sta la strada.
# Riga/colonna del lotto (in coordinate locali) che confina con la via.
NORD, EST, SUD, OVEST = E.NORD, E.EST, E.SUD, E.OVEST


# --------------------------------------------------------------------------
# Un disegno a blocchi, da tradurre in Modello
# --------------------------------------------------------------------------

class Disegno:
    """Celle (x, y, z) -> (blocco di gioco, proprieta'). y=0 e' il primo strato
    sopra il terreno. Il resto della scatola resta -1: non si tocca."""

    def __init__(self, nome: str, dx: int, dy: int, dz: int, sotto: int = 0):
        self.nome = nome
        self.dim = (dx, dy, dz)
        self.blocchi: dict[tuple[int, int, int], tuple[str, tuple]] = {}
        # strati del disegno che stanno NEL terreno (il selciato di una piazzetta, il fondo di una vasca): il
        # primo strato sopra il terreno e' y = `sotto`, e chi posa abbassa la base di tanto (`Modello.meta["affondo"]`)
        self.sotto = sotto

    def metti(self, x: int, y: int, z: int, nome: str, **prop: str) -> None:
        dx, dy, dz = self.dim
        if not (0 <= x < dx and 0 <= y < dy and 0 <= z < dz):
            raise ValueError(f"{self.nome}: ({x},{y},{z}) fuori da {self.dim}")
        self.blocchi[(x, y, z)] = (nome, tuple(sorted(prop.items())))

    def incolla(self, altro: "Disegno", ox: int, oy: int, oz: int) -> None:
        for (x, y, z), v in altro.blocchi.items():
            if 0 <= ox + x < self.dim[0] and 0 <= oy + y < self.dim[1] \
                    and 0 <= oz + z < self.dim[2]:
                self.blocchi[(ox + x, oy + y, oz + z)] = v

    def con_legno(self, materiale: str | None) -> "Disegno":
        """Una copia col legno cambiato: `oak_*`, `spruce_*` e `dark_oak_*` diventano
        `<materiale>_*` (steccati, assi, gradini, cancelli, foglie). Con None
        ritorna la copia intatta."""
        nuovo = Disegno(self.nome, *self.dim, sotto=self.sotto)
        for pos, (nome, prop) in self.blocchi.items():
            if materiale:
                for vecchio in ("dark_oak_", "spruce_", "oak_"):
                    if nome.startswith(vecchio):
                        nome = materiale + "_" + nome[len(vecchio):]
                        break
            nuovo.blocchi[pos] = (nome, prop)
        if materiale:
            nuovo.nome = f"{self.nome}@{materiale}"
        return nuovo

    def _connetti(self) -> None:
        """Le staccionate si collegano ai vicini. Un mondo scritto a mano non
        ricalcola le forme dei blocchi al caricamento: una staccionata scritta
        senza collegamenti resta una fila di pali isolati."""
        def e_recinto(pos) -> bool:
            v = self.blocchi.get(pos)
            return v is not None and (v[0].endswith("_fence") or v[0].endswith("_fence_gate"))

        for (x, y, z), (nome, prop) in list(self.blocchi.items()):
            if not nome.endswith("_fence"):
                continue
            p = dict(prop)
            p.update({"east": str(e_recinto((x + 1, y, z))).lower(),
                      "west": str(e_recinto((x - 1, y, z))).lower(),
                      "south": str(e_recinto((x, y, z + 1))).lower(),
                      "north": str(e_recinto((x, y, z - 1))).lower(),
                      "waterlogged": "false"})
            self.blocchi[(x, y, z)] = (nome, tuple(sorted(p.items())))

    def modello(self, ver) -> TM.Modello:
        self._connetti()
        chiavi = sorted(set(self.blocchi.values()))
        indice = {k: i for i, k in enumerate(chiavi)}
        tavolozza: list[tuple[str, dict]] = []
        for nome, prop in chiavi:
            if nome.startswith("u:"):
                # gia' un nome universale (gradini e lastre di lana, che in Java hanno solo il nome universale):
                # lo scrittore del mondo li traduce come quelli del banco del mercato
                tavolozza.append((nome[2:], dict(prop)))
                continue
            # `_traduci_o_ripara`: la catena si chiama `chain` fino alla 1.21.x e `iron_chain` dopo
            base, p, tradotto = TM._traduci_o_ripara(ver, nome, dict(prop))
            if not tradotto:
                raise ValueError(f"{self.nome}: PyMCTranslate non traduce "
                                 f"{nome} {dict(prop)}")
            tavolozza.append((base, p))
        dx, dy, dz = self.dim
        celle = np.full((dx, dy, dz), -1, np.int32)
        for pos, v in self.blocchi.items():
            celle[pos] = indice[v]
        return TM.Modello(nome=self.nome, celle=celle, tavolozza=tavolozza,
                          meta={"affondo": self.sotto} if self.sotto else {})


_FOGLIE = {"distance": "1", "persistent": "true", "waterlogged": "false"}
_FIORI = ("poppy", "dandelion", "cornflower", "azure_bluet", "oxeye_daisy",
          "allium", "red_tulip", "pink_tulip", "lily_of_the_valley", "blue_orchid")
_MURETTO = {"up": "true", "north": "none", "south": "none", "east": "none",
            "west": "none"}


def _acqua() -> tuple[str, dict]:
    return "water", {"level": "0"}


# --------------------------------------------------------------------------
# Arredi di misura fissa
# --------------------------------------------------------------------------

PASSO_LAMPIONI_PAESE = 9         # celle fra due lampioni dentro un abitato
PASSO_LAMPIONI_CAMPAGNA = 15     # e fuori, lungo le strade fra i paesi


def lampione() -> Disegno:
    """Il lampione del concept (docs/concept/arredi): zoccolo di muretto di mattoni di pietra (Alessio, 2026-12-02),
    palo d'abete, un cappello di assi e la lanterna sopra. 1 x 5 x 1."""
    d = Disegno("lampione", 1, 5, 1)
    d.metti(0, 0, 0, "stone_brick_wall", **_MURETTO)
    d.metti(0, 1, 0, "spruce_fence")
    d.metti(0, 2, 0, "spruce_fence")
    d.metti(0, 3, 0, "spruce_planks")
    d.metti(0, 4, 0, "lantern", hanging="false", waterlogged="false")
    return d


# Le lampade di rame di una citta': i bulbi di rame (accesi) dal nuovo
# all'ossidato, verdi. Il livello (0 nuova .. 3 ossidata) lo decide la
# posizione: una via e' fatta di lampioni messi in anni diversi. Le lanterne di
# rame vere (1.21.9 in su) hanno il loro blocco; prima ci sono solo i bulbi.
LANTERNE_RAME = ("copper_bulb", "exposed_copper_bulb",
                 "weathered_copper_bulb", "oxidized_copper_bulb")
LANTERNE_RAME_VERE = ("copper_lantern", "exposed_copper_lantern",
                      "weathered_copper_lantern", "oxidized_copper_lantern")
VERSIONE_LANTERNE_RAME = (1, 21, 9)


def lampione_a_braccio(verso: str = "+x", rame: int = -1, rame_vero: bool = False) -> Disegno:
    """Il lampione di strada: un palo di staccionata scura alto cinque e un
    braccio orizzontale, sempre di staccionata, da cui pende la lanterna.
    Staccionata e non tronco: i lampioni sono sottili, come quelli del
    riferimento dato in gioco, e un tronco pieno li faceva sembrare pilastri.

    Con `rame` da 0 a 3 la lanterna e' di rame, nuovo (0) o ossidato (3): la
    lanterna di rame vera se `rame_vero`, altrimenti un bulbo di rame acceso.

    `verso` e' dove sta il braccio rispetto al palo: "+x", "-x", "+z", "-z". Si
    sceglie quello che porta la lanterna sopra la strada. L'ingombro e' 2x1 o
    1x2 - il palo da una parte, la lanterna dall'altra - e il disegno si
    posa con `x, z` all'angolo minimo.
    """
    lungo_x = verso[1] == "x"
    nome = ("lampione_a_braccio" if rame < 0
            else f"lampione_a_braccio_rame{rame}{'v' if rame_vero else ''}")
    d = Disegno(nome, 2 if lungo_x else 1, 5, 1 if lungo_x else 2)
    positivo = verso[0] == "+"
    pal = (0 if positivo else 1)
    arm = 1 - pal

    def cella(i: int, y: int) -> tuple[int, int, int]:
        return (i, y, 0) if lungo_x else (0, y, i)

    d.metti(*cella(pal, 0), "stone_brick_wall", **_MURETTO)       # lo zoccolo di muretto (Alessio, 2026-12-02)
    for y in range(1, 5):
        d.metti(*cella(pal, y), "dark_oak_fence")
    d.metti(*cella(arm, 4), "dark_oak_fence")
    if rame < 0:
        d.metti(*cella(arm, 3), "lantern", hanging="true", waterlogged="false")
    elif rame_vero:
        d.metti(*cella(arm, 3), LANTERNE_RAME_VERE[min(rame, 3)], hanging="true",
                waterlogged="false")
    else:
        d.metti(*cella(arm, 3), LANTERNE_RAME[min(rame, 3)], lit="true",
                powered="false")
    return d


def campana() -> Disegno:
    """La campana di piazza come l'ha rifatta Alessio (2026-12-02): due zoccoli di muretto di mattoni di pietra con un
    palo d'abete sopra ciascuno, una trave di staccionata d'abete da cui pende la campana, e sopra due lastre d'abete ai
    lati e una lastra di pietra (alta) in mezzo. 3 x 4 x 1.

    Qualunque campana e' un punto d'incontro per gli abitanti in Minecraft;
    e' anche il segnale d'allarme di un paese.
    """
    d = Disegno("campana", 3, 4, 1)
    for x in (0, 2):
        d.metti(x, 0, 0, "stone_brick_wall", **_MURETTO)
        d.metti(x, 1, 0, "spruce_fence")
        d.metti(x, 3, 0, "spruce_slab", type="bottom", waterlogged="false")
    for x in range(3):
        d.metti(x, 2, 0, "spruce_fence")
    d.metti(1, 1, 0, "bell", attachment="ceiling", facing="north", powered="false")
    d.metti(1, 3, 0, "stone_brick_slab", type="top", waterlogged="false")
    return d


def _ottagono(r: int, taglio: int):
    """Le celle (dx, dz) dal centro di un ottagono: quadrato di raggio `r` con
    gli angoli smussati (somma dei moduli oltre `taglio`)."""
    return {(dx, dz) for dx in range(-r, r + 1) for dz in range(-r, r + 1)
            if abs(dx) + abs(dz) <= taglio}


def fontana() -> Disegno:
    """La fontana della piazza: bacino ottagonale e due piatti sovrapposti.

    Dal riferimento dato in gioco (uno screenshot): vasca bassa di mattoni
    con un orlo di pietra scura, un pilastro centrale, due piatti
    che si stringono verso l'alto, le tende d'acqua che cadono dall'orlo e
    una guglia in cima. 9 x 9 x 9.

    L'acqua vera sta solo nel bacino, chiusa da un orlo pieno. I due piatti
    sono UN solo strato (un anello di mattoni con dentro vetro azzurro, senza
    un fondo di pietra sotto): prima erano due strati di pietra e la fontana
    risultava pesante. Le tende e la guglia sono vetro azzurro, non acqua: un
    blocco d'acqua scritto a mano e circondato d'aria si mette a scorrere alla
    prima occasione e allaga la piazza, il vetro sta fermo e si legge allo
    stesso modo da lontano.
    """
    d = Disegno("fontana", 9, 9, 9)
    c = 4
    vetro = "blue_stained_glass"

    def mattone(x: int, y: int, z: int) -> None:
        h = (x * 73856093) ^ (z * 19349663) ^ (y * 83492791)
        r = h % 100
        nome = ("mossy_stone_bricks" if r < 22 else
                "cracked_stone_bricks" if r < 34 else "stone_bricks")
        d.metti(x, y, z, nome)

    def orlo(cella, forma):
        dx, dz = cella
        return any((dx + a, dz + b) not in forma
                   for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))

    nome, prop = _acqua()
    # bacino: pavimento e orlo di mattoni, dentro l'acqua
    bacino = _ottagono(4, 6)
    for dx, dz in bacino:
        x, z = c + dx, c + dz
        if orlo((dx, dz), bacino):
            mattone(x, 0, z)
            d.metti(x, 1, z, "stone_brick_slab", type="bottom", waterlogged="false")
        else:
            d.metti(x, 0, z, nome, **prop)

    def piatto(r, taglio, y):
        """Un solo strato: anello di mattoni, vetro dentro."""
        forma = _ottagono(r, taglio)
        for dx, dz in forma:
            x, z = c + dx, c + dz
            if orlo((dx, dz), forma):
                mattone(x, y, z)
            elif (dx, dz) != (0, 0):
                d.metti(x, y, z, vetro)

    # pilastro centrale, con qualche mattone scolpito
    for y in range(0, 7):
        d.metti(c, y, c, "chiseled_stone_bricks" if y in (1, 3, 5) else "stone_bricks")
    piatto(3, 4, 3)                     # il piatto basso, a y=3
    piatto(2, 3, 6)                     # il piatto alto, a y=6
    # tende: sotto il piatto basso e fra i due piatti
    for dx, dz in ((2, 0), (-2, 0), (0, 2), (0, -2), (2, 1), (2, -1), (-2, 1),
                   (-2, -1), (1, 2), (-1, 2), (1, -2), (-1, -2)):
        for y in (1, 2):
            d.metti(c + dx, y, c + dz, vetro)
    for dx, dz in ((2, 0), (-2, 0), (0, 2), (0, -2), (1, 1), (1, -1), (-1, 1), (-1, -1)):
        for y in (4, 5):
            d.metti(c + dx, y, c + dz, vetro)
    # guglia
    d.metti(c, 7, c, vetro)
    # in cima un parafulmine: la fontana e' il punto piu' alto della piazza
    d.metti(c, 8, c, "lightning_rod", facing="up", powered="false",
            waterlogged="false")
    return d


def fontana_piccola() -> Disegno:
    """L'abbeveratoio come l'ha rifatto Alessio (2026-12-02): l'acqua al centro con il fondo di ciottoli muschiosi
    (nel terreno), dietro una fila di mattoni di pietra con la colonna e un pulsante di pietra sul davanti, ai lati e
    davanti gradini di ciottoli muschiosi rivolti verso la vasca. 3 x 2 x 3 sopra il terreno, uno strato sotto."""
    d = Disegno("fontana_piccola", 3, 3, 3, sotto=1)
    nome, prop = _acqua()
    d.metti(1, 0, 1, "mossy_cobblestone")
    for x in range(3):
        d.metti(x, 1, 0, "stone_bricks")
    d.metti(1, 1, 1, nome, **prop)

    def gradino(x, z, verso, forma="straight"):
        d.metti(x, 1, z, "mossy_cobblestone_stairs", facing=verso, half="bottom", shape=forma, waterlogged="false")
    gradino(0, 1, "east")
    gradino(2, 1, "west")
    gradino(0, 2, "north", "outer_right")
    gradino(1, 2, "north")
    gradino(2, 2, "north", "outer_left")
    d.metti(1, 2, 0, "stone_bricks")
    d.metti(1, 2, 1, "stone_button", face="wall", facing="south", powered="false")
    return d


def pozzo() -> Disegno:
    """Il pozzo pubblico come l'ha rifatto Alessio (2026-12-02): ciottoli agli angoli, sui lati quattro gradini di
    mattoni di pietra muschiosi rivolti verso l'acqua al centro, quattro pali d'abete e un tetto di lastre d'abete con
    due lanterne appese, davanti e dietro. 3 x 4 x 3. E' la fontana dei borghi."""
    d = Disegno("pozzo", 3, 4, 3)
    nome, prop = _acqua()
    for x, z in ((0, 0), (2, 0), (0, 2), (2, 2)):
        d.metti(x, 0, z, "cobblestone")
    for x, z, verso in ((1, 0, "south"), (0, 1, "east"), (2, 1, "west"), (1, 2, "north")):
        d.metti(x, 0, z, "mossy_stone_brick_stairs", facing=verso, half="bottom", shape="straight",
                waterlogged="false")
    d.metti(1, 0, 1, nome, **prop)
    for x, z in ((0, 0), (2, 0), (0, 2), (2, 2)):
        d.metti(x, 1, z, "spruce_fence")
        d.metti(x, 2, z, "spruce_fence")
    for x in range(3):
        for z in range(3):
            # al centro la lastra e' doppia, come nel mondo di Alessio
            d.metti(x, 3, z, "spruce_slab", type="double" if (x, z) == (1, 1) else "bottom", waterlogged="false")
    for z in (0, 2):
        d.metti(1, 2, z, "lantern", hanging="true", waterlogged="false")
    return d


# I colori degli stendardi delle citta': ognuna ne ha uno, scelto dal suo numero
COLORI_STENDARDI = ("red", "blue", "green", "purple", "orange", "cyan", "yellow",
                    "magenta")


def stendardo(colore: str = "red") -> Disegno:
    """Un palo scuro con un traversino e due stendardi, uno per lato, nei
    colori della citta'. 1 x 5 x 3: l'asta al centro, gli stendardi a z=0 e z=2."""
    d = Disegno(f"stendardo_{colore}", 1, 5, 3)
    for y in range(3):
        d.metti(0, y, 1, "dark_oak_fence")
    d.metti(0, 3, 1, "dark_oak_planks")
    d.metti(0, 4, 1, "lantern", hanging="false", waterlogged="false")
    d.metti(0, 3, 0, f"{colore}_wall_banner", facing="north")
    d.metti(0, 3, 2, f"{colore}_wall_banner", facing="south")
    return d


def braciere() -> Disegno:
    """Il braciere di piazza come l'ha rifatto Alessio (2026-12-02): un basamento di ciottoli 3 x 3 col fuoco acceso
    incassato in mezzo, sopra un recinto basso di sbarre di ferro tutt'intorno, e a terra quattro botole di quercia
    aperte sui quattro lati, come sportelli. 5 x 2 x 5 (il basamento e' il 3 x 3 centrale) - di notte la piazza si
    legge da lontano."""
    d = Disegno("braciere", 5, 2, 5)
    for x in range(1, 4):
        for z in range(1, 4):
            d.metti(x, 0, z, "cobblestone")
    d.metti(2, 0, 2, "campfire", facing="east", lit="true", signal_fire="false", waterlogged="false")
    anello = {(x, z) for x in range(1, 4) for z in range(1, 4)} - {(2, 2)}
    for x, z in anello:
        d.metti(x, 1, z, "iron_bars", waterlogged="false",
                **{lato: str((x + a, z + b) in anello).lower()
                   for lato, (a, b) in (("east", (1, 0)), ("west", (-1, 0)), ("south", (0, 1)), ("north", (0, -1)))})
    for x, z, verso, meta in ((2, 0, "north", "top"), (0, 2, "west", "bottom"), (4, 2, "east", "bottom"),
                              (2, 4, "south", "top")):
        d.metti(x, 0, z, "oak_trapdoor", facing=verso, half=meta, open="true", powered="false", waterlogged="false")
    return d


def panchina() -> Disegno:
    """La panchina come l'ha rifatta Alessio (2026-12-02): tre gradini d'abete affiancati, lo schienale a nord, e ai due
    capi una botola di quercia aperta per bracciolo. 5 x 1 x 1 (il sedile e' da x = 1 a 3)."""
    d = Disegno("panchina", 5, 1, 1)
    for x in range(1, 4):
        d.metti(x, 0, 0, "spruce_stairs", facing="north", half="bottom", shape="straight",
                waterlogged="false")
    d.metti(0, 0, 0, "oak_trapdoor", facing="west", half="bottom", open="true", powered="false", waterlogged="false")
    d.metti(4, 0, 0, "oak_trapdoor", facing="east", half="bottom", open="true", powered="false", waterlogged="false")
    return d


# --------------------------------------------------------------------------
# Riempitivi: prendono la misura del lotto
# --------------------------------------------------------------------------

def _lato_strada(verso: int, w: int, d: int):
    """Le celle di bordo del lotto dal lato della via, e il verso del cancello.
    (Riga z=0 se la strada e' a nord, colonna x=0 se e' a ovest, ecc.)"""
    if verso == NORD:
        return [(x, 0) for x in range(w)], "north", "x"
    if verso == SUD:
        return [(x, d - 1) for x in range(w)], "south", "x"
    if verso == OVEST:
        return [(0, z) for z in range(d)], "west", "z"
    return [(w - 1, z) for z in range(d)], "east", "z"


def _perimetro(w: int, d: int):
    return [(x, z) for x in range(w) for z in range(d)
            if x in (0, w - 1) or z in (0, d - 1)]


def giardino(w: int, d: int, verso: int, rng: np.random.Generator) -> Disegno:
    """Siepe bassa tutt'intorno con un varco sul lato della strada, fiori e
    qualche cespuglio di bacche dentro, un lampione se c'e' spazio."""
    g = Disegno("giardino", w, 5, d)
    lato, _, _ = _lato_strada(verso, w, d)
    centro = len(lato) // 2
    varco = {lato[centro], lato[max(0, centro - 1)]}
    for (x, z) in _perimetro(w, d):
        if (x, z) in varco:
            continue
        angolo = x in (0, w - 1) and z in (0, d - 1)
        foglia = "flowering_azalea_leaves" if rng.random() < 0.25 else "oak_leaves"
        g.metti(x, 0, z, foglia, **_FOGLIE)
        if angolo:
            g.metti(x, 1, z, foglia, **_FOGLIE)
    for x in range(1, w - 1):
        for z in range(1, d - 1):
            r = rng.random()
            if r < 0.55:
                g.metti(x, 0, z, _FIORI[int(rng.integers(0, len(_FIORI)))])
            elif r < 0.66:
                g.metti(x, 0, z, "sweet_berry_bush", age="3")
            elif r < 0.70:
                g.metti(x, 0, z, "pumpkin" if rng.random() < 0.6 else "jack_o_lantern",
                        facing=("north", "south", "east", "west")[int(rng.integers(0, 4))])
    # un alveare su un palo in un angolo, fra i fiori: le api ci vengono da sole
    if w >= 6 and d >= 6 and rng.random() < 0.5:
        g.metti(1, 0, 1, "oak_fence")
        g.metti(1, 1, 1, "beehive", facing="south", honey_level="0")
    if w >= 8 and d >= 8:
        g.incolla(lampione(), w // 2, 0, d // 2)
    return g


def recinto(w: int, d: int, verso: int, rng: np.random.Generator
            ) -> tuple[Disegno, list[tuple[float, float]]]:
    """Steccato con un cancello sul lato della strada, fieno e un abbeveratoio
    dentro. Ritorna anche le posizioni (locali) dove stanno le bestie."""
    g = Disegno("recinto", w, 2, d)
    lato, facing, _ = _lato_strada(verso, w, d)
    cancello = lato[len(lato) // 2]
    for (x, z) in _perimetro(w, d):
        if (x, z) == cancello:
            g.metti(x, 0, z, "oak_fence_gate", facing=facing, in_wall="false",
                    open="false", powered="false")
        else:
            g.metti(x, 0, z, "oak_fence")
    interni = [(x, z) for x in range(1, w - 1) for z in range(1, d - 1)]
    rng.shuffle(interni)
    occupate: set[tuple[int, int]] = set()
    if len(interni) >= 3:
        for (x, z) in interni[:2]:
            g.metti(x, 0, z, "hay_block", axis="y")
            occupate.add((x, z))
        x, z = interni[2]
        g.metti(x, 0, z, "water_cauldron", level="3")
        occupate.add((x, z))
    liberi = [c for c in interni if c not in occupate]
    return g, [(x + 0.5, z + 0.5) for (x, z) in liberi[:max(1, min(4, len(liberi) // 3))]]


def piazzetta(w: int, d: int, verso: int, rng: np.random.Generator) -> Disegno:
    """Il selciato di Alessio (2026-12-02): il lotto lastricato a filo del terreno, bordo di mattoni di pietra e
    ciottoli dentro, una felce in vaso a ogni angolo. Su un lotto di almeno 7 x 7 ci stanno sopra il pozzo al centro e
    due panchine, una per parte, con una candela sul sedile di mezzo."""
    g = Disegno("piazzetta", w, 5, d, sotto=1)
    for x in range(w):
        for z in range(d):
            bordo = x in (0, w - 1) or z in (0, d - 1)
            g.metti(x, 0, z, "stone_bricks" if bordo else "cobblestone")
    if w >= 7 and d >= 7:
        g.incolla(pozzo(), (w - 3) // 2, 1, (d - 3) // 2)
        for z in (1, d - 2):
            g.incolla(panchina(), (w - 5) // 2, 1, z)
            g.metti((w - 5) // 2 + 2, 2, z, "candle", candles="2", lit="true", waterlogged="false")
    for x, z in ((0, 0), (w - 1, 0), (0, d - 1), (w - 1, d - 1)):
        g.metti(x, 1, z, "potted_fern")
    return g


# --------------------------------------------------------------------------
# Pianificazione
# --------------------------------------------------------------------------

@dataclass
class Arredo:
    tipo: str
    x: int                  # angolo minimo, coordinate di mappa
    z: int
    larghezza: int
    profondita: int
    base: int               # quota del primo strato (primo blocco libero)
    modello: int            # indice in `Risultato.modelli`


@dataclass
class Risultato:
    arredi: list[Arredo] = field(default_factory=list)
    modelli: list = field(default_factory=list)
    banchi: list = field(default_factory=list)     # bazar: `Banco` nuovi
    animali: list = field(default_factory=list)    # bestie dei recinti


def indice_per_chunk(arredi: list[Arredo], passo: int = 16) -> dict:
    """Ogni arredo e' registrato in TUTTI i chunk che il suo ingombro tocca."""
    fuori: dict[tuple[int, int], list[int]] = {}
    for i, a in enumerate(arredi):
        for cz in range(a.z // passo, (a.z + a.profondita - 1) // passo + 1):
            for cx in range(a.x // passo, (a.x + a.larghezza - 1) // passo + 1):
                fuori.setdefault((cx, cz), []).append(i)
    return fuori


def maschera(arredi: list[Arredo], shape: tuple[int, int], margine: int = 0) -> np.ndarray:
    H, W = shape
    m = np.zeros(shape, bool)
    for a in arredi:
        m[max(0, a.z - margine):min(H, a.z + a.profondita + margine),
          max(0, a.x - margine):min(W, a.x + a.larghezza + margine)] = True
    return m


def statistiche(r: Risultato) -> dict:
    tipi: dict[str, int] = {}
    for a in r.arredi:
        tipi[a.tipo] = tipi.get(a.tipo, 0) + 1
    tipi["bazar"] = len(r.banchi)
    return tipi


def pianifica(edifici: list, scelte: dict, citta: list, h: np.ndarray, cls: np.ndarray,
              vie: np.ndarray | None, tipo_strada: np.ndarray | None,
              muro: np.ndarray | None, campi: np.ndarray | None, banchi: list,
              seed: int = 0, densita: float = 1.0, versione=(1, 21, 4),
              evita: np.ndarray | None = None, legno=None,
              liberi: list | None = None) -> Risultato:
    """Arreda i lotti rimasti senza casa e gli spazi civici dei paesi.

    `scelte` e' `{indice edificio: (modello, rotazione)}` (vedi
    `template.assegna`): i lotti che non ci sono restano senza casa. `evita` e'
    una maschera in piu' (per esempio la zona del vulcano). `densita` scala i
    lampioni e la probabilita' del bazar; 0 spegne tutto. `legno(x, z)` da' il
    materiale del posto (vedi `biomi.legno_di`) o None per il rovere.
    """
    ris = Risultato()
    if densita <= 0 or not citta:
        return ris
    rng = np.random.default_rng(seed * 4093 + 17)
    H, W = h.shape
    ver = TM.traduttore(versione)
    rame_vero = tuple(versione) >= VERSIONE_LANTERNE_RAME
    cache: dict[str, int] = {}

    def materiale(x: int, z: int):
        return legno(x, z) if legno is not None else None

    def indice(nome: str, fabbrica, mat=None) -> int:
        chiave = nome if not mat else f"{nome}@{mat}"
        if chiave not in cache:
            ris.modelli.append(fabbrica().con_legno(mat).modello(ver))
            cache[chiave] = len(ris.modelli) - 1
        return cache[chiave]

    # occupato: dove un arredo civico NON puo' stare
    occ = np.zeros((H, W), bool)
    for e in edifici:
        x0, z0, x1, z1 = e.ingombro_tetto()
        occ[max(0, z0 - 1):z1 + 1, max(0, x0 - 1):x1 + 1] = True
    for b in banchi:
        # solo il banco: il margine di rispetto lo mette `libero`, e un banco
        # che si tirava dietro il proprio margine non lasciava piu' posto a
        # una fontana in una piazza di undici celle
        occ[max(0, b.z):b.z1, max(0, b.x):b.x1] = True
    if muro is not None:
        occ |= muro > 0
    if campi is not None:
        occ |= campi > 0
    occ |= np.isin(cls, ACQUA)
    if evita is not None:
        occ |= evita
    strada = (tipo_strada > 0) if tipo_strada is not None else np.zeros((H, W), bool)
    # la piazza e' selciato: ci si puo' stare. Il resto della carreggiata no.
    carreggiata = strada & (tipo_strada != ST.LASTRICATO) if tipo_strada is not None \
        else np.zeros((H, W), bool)

    def libero(x0: int, z0: int, dx: int, dz: int, margine: int = 1) -> bool:
        xa, za = max(0, x0 - margine), max(0, z0 - margine)
        xb, zb = min(W, x0 + dx + margine), min(H, z0 + dz + margine)
        if x0 < 1 or z0 < 1 or x0 + dx >= W or z0 + dz >= H:
            return False
        if occ[za:zb, xa:xb].any() or carreggiata[z0:z0 + dz, x0:x0 + dx].any():
            return False
        q = h[z0:z0 + dz, x0:x0 + dx]
        return int(q.max() - q.min()) <= 1

    def _sotto(modello: int) -> int:
        """Gli strati del modello che vanno nel terreno (`Disegno.sotto`): la base si abbassa di tanto."""
        return int(ris.modelli[modello].meta.get("affondo", 0))

    def posa(tipo: str, x0: int, z0: int, dx: int, dz: int, modello: int,
             base: int | None = None) -> None:
        if base is None:
            base = int(np.median(h[z0:z0 + dz, x0:x0 + dx]))
        base -= _sotto(modello)
        ris.arredi.append(Arredo(tipo, x0, z0, dx, dz, base, modello))
        occ[max(0, z0 - 1):z0 + dz + 1, max(0, x0 - 1):x0 + dx + 1] = True

    def cerca(cx: int, cz: int, dx: int, dz: int, r_min: int, r_max: int) -> tuple[int, int] | None:
        """Il punto libero piu' vicino a (cx, cz), per anelli."""
        for r in range(r_min, r_max + 1):
            scelte_r = []
            for ox in range(-r, r + 1):
                for oz in range(-r, r + 1):
                    if max(abs(ox), abs(oz)) != r:
                        continue
                    x0, z0 = cx + ox - dx // 2, cz + oz - dz // 2
                    if libero(x0, z0, dx, dz):
                        scelte_r.append((x0, z0))
            if scelte_r:
                return scelte_r[int(rng.integers(0, len(scelte_r)))]
        return None

    # 1) piazza: fontana (citta') o pozzo (borgo), poi la campana
    for c in citta:
        pz, px = c.piazza
        # una citta' vuole la fontana; se in piazza non ce n'e' il posto (i
        # banchi del mercato le stanno sul bordo) si ripiega sul pozzo
        opzioni = ([("fontana", 9, fontana), ("fontana", 5, fontana_piccola),
                    ("pozzo", 3, pozzo)] if c.raggio >= 24
                   else [("pozzo", 3, pozzo)])
        r_campana = 2
        for civico, dx, fabbrica in opzioni:
            p = cerca(px, pz, dx, dx, 0, 8)
            if p is not None:
                posa(civico, p[0], p[1], dx, dx,
                     indice(fabbrica.__name__, fabbrica, materiale(px, pz)))
                r_campana = dx // 2 + 2          # la campana accanto, non sotto la fontana
                break
        q = cerca(px, pz, 3, 1, r_campana, 12)
        if q is not None:
            posa("campana", q[0], q[1], 3, 1,
                 indice("campana", campana, materiale(px, pz)))
        # due bracieri accesi attorno alla piazza
        for _ in range(2):
            # il braciere di Alessio e' 5 x 5 con le botole attorno: prima si cercava una cella sola
            q = cerca(px, pz, 5, 5, r_campana, 12)
            if q is not None:
                posa("braciere", q[0], q[1], 5, 5, indice("braciere", braciere))
        # due stendardi nei colori della citta' ai lati della piazza
        colore = COLORI_STENDARDI[(c.x * 31 + c.z * 17) % len(COLORI_STENDARDI)]
        for _ in range(2):
            q = cerca(px, pz, 1, 3, r_campana, 12)
            if q is not None:
                posa("stendardo", q[0], q[1], 1, 3,
                     indice(f"stendardo_{colore}", lambda col=colore: stendardo(col)))

    # 2) lotti senza casa. Con `liberi` (i lotti interni delle citta', `Citta.liberi`) sono solo quelli: ogni
    # lotto di `edifici` ha la sua casa, del template o nostra, e un giardino posato li' riempiva i vuoti della
    # casa (zucche e bacche sotto la tettoia della fucina, Italia v5). Senza `liberi`, come prima: i lotti
    # che non hanno un template.
    banchi_nuovi = 0
    vuoti = (list(liberi) if liberi is not None
             else [e for i, e in enumerate(edifici) if i not in scelte])
    for e in vuoti:
        if e.palafitta:
            continue
        interno = liberi is not None             # un lotto interno non da' sulla strada: niente banco
        w, d = e.larghezza, e.profondita
        # dove passa una strada o c'e' acqua l'arredio non si disegna (verrebbe
        # posato sopra la carreggiata): si tolgono quelle celle. Se mancano
        # piu' di un terzo del lotto, o e' dentro la zona del vulcano, si lascia
        # com'e'.
        inutile = (strada[e.z:e.z + d, e.x:e.x + w]
                   | np.isin(cls[e.z:e.z + d, e.x:e.x + w], ACQUA))
        if inutile.mean() > 1 / 3 or (evita is not None
                                      and evita[e.z:e.z + d, e.x:e.x + w].any()):
            continue
        cx, cz = e.x + w // 2, e.z + d // 2
        c = min(citta, key=lambda c: (c.x - cx) ** 2 + (c.z - cz) ** 2)
        t = float(np.hypot(c.x - cx, c.z - cz)) / max(c.raggio, 1)
        r = rng.random()
        base = e.base
        bdx, bdz = E.Banco.misure(e.porta)
        if (not interno and w >= bdx and d >= bdz and t < 0.6 and r < 0.4 * min(densita, 1.0)
                and banchi_nuovi < 6):
            bx, bz = e.x + (w - bdx) // 2, e.z + (d - bdz) // 2
            q = h[bz:bz + bdz, bx:bx + bdx]
            ris.banchi.append(E.Banco(x=bx, z=bz, base=int(q.min()),
                                      verso=e.porta,
                                      merce=MERCI[banchi_nuovi % len(MERCI)],
                                      seme=int(rng.integers(0, 2 ** 31 - 1))))
            banchi_nuovi += 1
            continue
        bestie: list[tuple[float, float]] = []
        if t < 0.5 and min(w, d) >= 7 and r < 0.75:
            tipo, disegno = "piazzetta", piazzetta(w, d, e.porta, rng)
        elif t >= 0.5 and r < 0.35:
            tipo = "recinto"
            disegno, bestie = recinto(w, d, e.porta, rng)
        else:
            tipo, disegno = "giardino", giardino(w, d, e.porta, rng)
        modello = disegno.con_legno(materiale(cx, cz)).modello(ver)
        if inutile.any():
            # `inutile` e' (z, x), le celle sono (x, y, z)
            modello.celle = np.where(inutile.T[:, None, :], -1, modello.celle)
            bestie = [(lx, lz) for lx, lz in bestie if not inutile[int(lz), int(lx)]]
        ris.modelli.append(modello)
        ris.arredi.append(Arredo(tipo, e.x, e.z, w, d, base - _sotto(len(ris.modelli) - 1), len(ris.modelli) - 1))
        if bestie:
            specie = CORTILE[int(rng.integers(0, len(CORTILE)))]
            for (lx, lz) in bestie:
                ris.animali.append(Animale(x=e.x + lx, y=float(base), z=e.z + lz,
                                           specie=specie,
                                           seme=int(rng.integers(0, 2 ** 31 - 1))))
        occ[e.z:e.z + d, e.x:e.x + w] = True

    # 3) lampioni lungo TUTTE le strade: fitti in paese, piu' radi in campagna,
    # cosi' di notte una strada si segue da un lampione al successivo. Si scorre
    # il bordo in ordine di mappa e se ne prende uno ogni `passo` celle: su una
    # strada dritta viene fuori una fila regolare su un lato solo.
    if strada.any():
        bordo = binary_dilation(strada, iterations=1) & ~strada & ~occ
        zz, xx = np.nonzero(bordo)
        centri = [(c.z, c.x, c.raggio * 1.1) for c in citta]
        lampioni: list[tuple[int, int]] = []
        griglia: dict[tuple[int, int], list[tuple[int, int]]] = {}
        for z, x in zip(zz.tolist(), xx.tolist()):
            if occ[z, x]:
                continue                      # un lampione appena posato ha preso il posto
            in_paese = any((z - cz) ** 2 + (x - cx) ** 2 <= r * r for cz, cx, r in centri)
            passo = PASSO_LAMPIONI_PAESE if in_paese else PASSO_LAMPIONI_CAMPAGNA
            gz, gx = z // 16, x // 16
            if any((x - lx) ** 2 + (z - lz) ** 2 < passo * passo
                   for dz_ in (-1, 0, 1) for dx_ in (-1, 0, 1)
                   for lx, lz in griglia.get((gz + dz_, gx + dx_), ())):
                continue
            # il braccio va sopra la strada: dalla parte in cui c'e' la carreggiata
            if x + 1 < W and strada[z, x + 1]:
                verso, px, pz, dx, dz = "+x", x, z, 2, 1
            elif x > 0 and strada[z, x - 1]:
                verso, px, pz, dx, dz = "-x", x - 1, z, 2, 1
            elif z + 1 < H and strada[z + 1, x]:
                verso, px, pz, dx, dz = "+z", x, z, 1, 2
            else:
                verso, px, pz, dx, dz = "-z", x, z - 1, 1, 2
            if px < 0 or pz < 0:
                continue
            lampioni.append((x, z))
            griglia.setdefault((gz, gx), []).append((x, z))
            # in citta' (non in campagna) meta' dei lampioni ha la lanterna di
            # rame, a ossidazione diversa da un lampione all'altro
            rame = (((x * 7 + z * 3) % 4) if in_paese and (x + 2 * z) % 2 == 0
                    else -1)
            posa("lampione", px, pz, dx, dz,
                 indice(f"lampione{verso}{rame}{'v' if rame_vero else ''}",
                        lambda v=verso, r=rame: lampione_a_braccio(v, r, rame_vero),
                        materiale(x, z) if rame < 0 else None),
                 base=int(h[z, x]))
    return ris
