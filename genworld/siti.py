"""Luoghi da scoprire: capanne di streghe, rovine sommerse, torri di segnalazione, labirinti
di siepi, arene, santuari, grotte di cristalli, capanni di pescatori, radure di funghi e un museo.

Tutti seguono la stessa regola: un SITO (tipo, centro, quota) scelto sul terreno da una
maschera, e un DISEGNO fatto di scatole ed ellissoidi di blocchi con un nome (`BLOCCHI`).
Aggiungere un luogo vuol dire scrivere la sua maschera, il suo disegno e un nome:
posa, indice per chunk, forzieri, spawner, creature e l'elenco in `luoghi.md` sono comuni.

Coordinate: i siti stanno in coordinate di MAPPA, le quote sono assolute; `y` del sito e' il
primo blocco libero sopra il terreno (il mare, per le rovine sommerse, e' sopra).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import mappa as M
from .torri import Combattente

FACCE = ("north", "south", "east", "west")


# --------------------------------------------------------------------------
# Blocchi
# --------------------------------------------------------------------------

def _tavola() -> dict[str, tuple[str, dict]]:
    t: dict[str, tuple[str, dict]] = {
        "aria": ("air", {}), "acqua": ("water", {"level": "0"}), "terra": ("dirt", {}),
        "erba": ("grass_block", {"snowy": "false"}),
        "ciottoli": ("cobblestone", {}), "pietra": ("stone", {}),
        "mattoni": ("stone_bricks", {"variant": "normal"}),
        "mattoni_c": ("stone_bricks", {"variant": "cracked"}),
        "mattoni_m": ("stone_bricks", {"variant": "mossy"}),
        "mattoni_s": ("stone_bricks", {"variant": "chiseled"}),
        "ciottoli_m": ("mossy_cobblestone", {}),
        "terreno_arato": ("farmland", {"moisture": "7"}),
        "grano": ("wheat", {"age": "7"}),
        "mattoni_rossi": ("brick_block", {}),
        "tronco_sc": ("log", {"axis": "y", "material": "oak", "stripped": "true"}),
        "cancello": ("fence_gate", {"material": "oak", "facing": "south", "in_wall": "false", "open": "false",
                                    "powered": "false"}),
        "vetro_sottile": ("glass_pane", {"north": "false", "south": "false", "east": "false", "west": "false"}),
        "vaso_papavero": ("flower_pot", {"plant": "poppy"}),
        "tronco_x": ("log", {"axis": "x", "material": "oak", "stripped": "false"}),
        "tronco_z": ("log", {"axis": "z", "material": "oak", "stripped": "false"}),
        "tegole": ("deepslate_tiles", {}),
        "lastra_tegole": ("slab", {"material": "deepslate_tile", "type": "bottom"}),
        "lastra_pietra": ("slab", {"material": "stone_brick", "type": "bottom"}),
        "vetro_giallo": ("stained_glass_pane", {"color": "yellow", "north": "false", "south": "false",
                                                "east": "false", "west": "false"}),
        "campana_app": ("bell", {"facing": "north", "attachment": "ceiling"}),
        "assi": ("planks", {"material": "oak"}),
        "assi_ab": ("planks", {"material": "spruce"}),
        "assi_ds": ("planks", {"material": "dark_oak"}),
        "tronco": ("log", {"axis": "y", "material": "oak", "stripped": "false"}),
        "albero_z": ("log", {"axis": "z", "material": "spruce", "stripped": "false"}),
        "tronco_ds": ("log", {"axis": "y", "material": "dark_oak", "stripped": "false"}),
        "tronco_ab": ("log", {"axis": "y", "material": "spruce", "stripped": "false"}),
        "lastra_ds": ("slab", {"material": "dark_oak", "type": "bottom"}),
        "lastra_ds_alta": ("slab", {"material": "dark_oak", "type": "top"}),
        "lastra": ("slab", {"material": "oak", "type": "bottom"}),
        "recinto_ds": ("fence", {"material": "dark_oak", "east": "false", "north": "false",
                                 "south": "false", "west": "false"}),
        "recinto": ("fence", {"material": "oak", "east": "false", "north": "false",
                              "south": "false", "west": "false"}),
        "vetro": ("glass", {}),
        "muretto": ("wall", {"material": "stone_brick", "up": "true", "north": "none",
                             "south": "none", "east": "none", "west": "none"}),
        "sbarre": ("bars", {"material": "iron", "north": "false", "south": "false",
                            "east": "false", "west": "false"}),
        "lanterna": ("lantern", {"material": "iron", "hanging": "false"}),
        "lanterna_app": ("lantern", {"material": "iron", "hanging": "true"}),
        "banco": ("crafting_table", {}), "libreria": ("bookshelf", {}),
        "calderone": ("cauldron", {"cauldron_liquid": "water", "level": "3"}),
        "alambicco": ("brewing_stand", {"has_bottle_0": "true", "has_bottle_1": "false",
                                        "has_bottle_2": "true"}),
        "barile": ("barrel", {"facing": "up", "open": "false"}),
        "candela": ("candle", {"color": "default", "candles": "3", "lit": "true"}),
        "tappeto": ("carpet", {"color": "red"}),
        "tappeto_nero": ("carpet", {"color": "black"}),
        "siepe": ("leaves", {"material": "oak", "distance": "1", "persistent": "true",
                             "check_decay": "false"}),
        "foglie_ab": ("leaves", {"material": "spruce", "distance": "1", "persistent": "true",
                                 "check_decay": "false"}),
        "prismarino": ("prismarine", {"variant": "normal"}),
        "prism_mattoni": ("prismarine", {"variant": "bricks"}),
        "prism_scuro": ("prismarine", {"variant": "dark"}),
        "lanterna_mare": ("sea_lantern", {}),
        "blocco_oro": ("gold_block", {}),
        "ametista": ("amethyst_block", {}),
        "ametista_madre": ("budding_amethyst", {}),
        "calcite": ("calcite", {}), "tufo": ("tuff", {}),
        "ossidiana": ("obsidian", {}),
        "muschio": ("moss_block", {}),
        "luminite": ("glowstone", {}),
        "fungo_gambo": ("mushroom_stem", {"north": "true", "south": "true", "east": "true",
                                          "west": "true", "up": "true", "down": "true"}),
        "fungo_rosso": ("red_mushroom_block", {"north": "true", "south": "true", "east": "true",
                                               "west": "true", "up": "true", "down": "true"}),
        "fungo_bruno": ("brown_mushroom_block", {"north": "true", "south": "true", "east": "true",
                                                 "west": "true", "up": "true", "down": "true"}),
        "lana": ("wool", {"color": "white"}),
        "fieno": ("hay_block", {"axis": "y"}),
        "arenaria": ("sandstone", {"variant": "normal"}),
        "arenaria_s": ("sandstone", {"variant": "smooth"}),
        "spawner": ("spawner", {}),
        "lastra_ab": ("slab", {"material": "spruce", "type": "bottom"}),
        "lastra_ab_alta": ("slab", {"material": "spruce", "type": "top"}),
        "recinto_ab": ("fence", {"material": "spruce", "east": "false", "north": "false",
                                 "south": "false", "west": "false"}),
        "tronco_ab_s": ("log", {"axis": "y", "material": "spruce", "stripped": "true"}),
        "ferro": ("iron_block", {}), "carbone": ("coal_block", {}),
        "fuoco": ("campfire", {"facing": "north", "lit": "true", "signal_fire": "true"}),
        "arenaria_t": ("sandstone", {"variant": "cut"}), "arenaria_c": ("sandstone", {"variant": "chiseled"}),
        "terra_arancio": ("stained_terracotta", {"color": "orange"}),
        "terra_blu": ("stained_terracotta", {"color": "blue"}),
        "lanterna_anima": ("soul_lantern", {"hanging": "false"}),
        "vaso_antico": ("decorated_pot", {"facing": "north", "cracked": "false"}),
        "teschio": ("head", {"mob": "skeleton", "rotation": "0", "no_drop": "false", "powered": "false"}),
        "ragnatela": ("cobweb", {}),
        "osso": ("bone_block", {"axis": "y"}),
        "tnt": ("tnt", {"unstable": "false", "underwater": "false"}),
        "piastra": ("pressure_plate", {"material": "stone", "powered": "false"}),
        "filo:x": ("tripwire", {"attached": "true", "disarmed": "false", "powered": "false", "suspended": "false",
                                "east": "true", "west": "true", "north": "false", "south": "false"}),
        "filo:z": ("tripwire", {"attached": "true", "disarmed": "false", "powered": "false", "suspended": "false",
                                "east": "false", "west": "false", "north": "true", "south": "true"}),
        "foglie_gl": ("leaves", {"material": "jungle", "distance": "1", "persistent": "true",
                                 "check_decay": "false"}),
        "bambu": ("bamboo", {"age": "0", "leaves": "none", "stage": "0"}),
        "smeraldo": ("emerald_block", {}),
        "sabbia": ("sand", {}), "ghiaia": ("gravel", {}),
        "oro_grezzo": ("raw_gold_block", {}),
        "tronco_ds_s": ("log", {"axis": "x", "material": "dark_oak", "stripped": "true"}),
        "barile_lato": ("barrel", {"facing": "east", "open": "false"}),
        "catena": ("chain", {"axis": "y"}),
        "corallo": ("coral_block", {"coral_type": "brain", "dead": "false"}),
        "alga": ("kelp", {"age": "0"}), "posidonia": ("seagrass", {}),
        "granito_l": ("granite", {"polished": "true"}),
        "magma": ("magma_block", {}),
        "terra_ruvida": ("coarse_dirt", {}), "andesite": ("andesite", {"polished": "false"}),
        "andesite_l": ("andesite", {"polished": "true"}),
        "botola_ab_chiusa": ("trapdoor", {"material": "spruce", "facing": "north", "half": "bottom",
                                          "open": "false", "powered": "false"}),
        "banner_b:2": ("banner", {"color": "white", "rotation": "2"}),
        "banner_b:6": ("banner", {"color": "white", "rotation": "6"}),
        "banner_b:10": ("banner", {"color": "white", "rotation": "10"}),
        "banner_b:15": ("banner", {"color": "white", "rotation": "15"}),
        "sbarre_ew": ("bars", {"material": "iron", "north": "false", "south": "false", "east": "true",
                               "west": "true"}),
        "sbarre_w": ("bars", {"material": "iron", "north": "false", "south": "false", "east": "false",
                              "west": "true"}),
        "sbarre_e": ("bars", {"material": "iron", "north": "false", "south": "false", "east": "true",
                              "west": "false"}),
        "catena_x": ("chain", {"axis": "x"}), "catena_z": ("chain", {"axis": "z"}),
        "tappeto_muschio": ("moss_carpet", {}),
        "felce": ("plant", {"plant_type": "fern"}),
        "fungo_r": ("red_mushroom", {}), "fungo_b": ("brown_mushroom", {}),
        "vaso_fungo": ("flower_pot", {"plant": "red_mushroom"}),
        "rotaia:ns": ("rail", {"shape": "north_south"}),
        "rotaia:ew": ("rail", {"shape": "east_west"}),
    }
    for f in FACCE:
        t[f"scala_alta:{f}"] = ("stairs", {"material": "oak", "facing": f, "half": "top", "shape": "straight"})
        t[f"porta_ab:{f}:lower"] = ("door", {"material": "spruce", "facing": f, "half": "lower", "hinge": "left",
                                            "open": "false", "powered": "false"})
        t[f"porta_ab:{f}:upper"] = ("door", {"material": "spruce", "facing": f, "half": "upper", "hinge": "left",
                                            "open": "false", "powered": "false"})
        for pt in ("head", "foot"):
            t[f"letto:{f}:{pt}"] = ("bed", {"color": "red", "facing": f, "part": pt, "occupied": "false"})
            t[f"letto_b:{f}:{pt}"] = ("bed", {"color": "white", "facing": f, "part": pt, "occupied": "false"})
        t[f"botola_ds:{f}"] = ("trapdoor", {"material": "dark_oak", "facing": f, "half": "bottom", "open": "true",
                                           "powered": "false"})
        t[f"fornace:{f}"] = ("furnace", {"facing": f, "lit": "false"})
        for m in ("lower", "upper"):
            t[f"porta_ds_r:{f}:{m}"] = ("door", {"material": "dark_oak", "facing": f, "half": m, "hinge": "right",
                                                "open": "false", "powered": "false"})
        t[f"scala_tegole:{f}"] = ("stairs", {"material": "deepslate_tile", "facing": f,
                                             "half": "bottom", "shape": "straight"})
        for m in ("lower", "upper"):
            t[f"porta_ds:{f}:{m}"] = ("door", {"material": "dark_oak", "facing": f, "half": m, "hinge": "left",
                                               "open": "false", "powered": "false"})
        t[f"scala_ds:{f}"] = ("stairs", {"material": "dark_oak", "facing": f,
                                         "half": "bottom", "shape": "straight"})
        t[f"scala_pietra:{f}"] = ("stairs", {"material": "stone_brick", "facing": f,
                                             "half": "bottom", "shape": "straight"})
        t[f"scala_assi:{f}"] = ("stairs", {"material": "oak", "facing": f,
                                           "half": "bottom", "shape": "straight"})
        t[f"pioli:{f}"] = ("ladder", {"facing": f, "waterlogged": "false"})
        t[f"torcia:{f}"] = ("torch", {"facing": f})
        t[f"forziere:{f}"] = ("chest", {"facing": f, "connection": "none", "material": "wood"})
        t[f"scala_ab:{f}"] = ("stairs", {"material": "spruce", "facing": f,
                                         "half": "bottom", "shape": "straight"})
        t[f"botola_ab:{f}"] = ("trapdoor", {"material": "spruce", "facing": f, "half": "bottom", "open": "true",
                                           "powered": "false"})
        t[f"affumicatore:{f}"] = ("smoker", {"facing": f, "lit": "false"})
        t[f"scala_arenaria:{f}"] = ("stairs", {"material": "sandstone", "facing": f, "half": "bottom",
                                               "shape": "straight"})
        t[f"gancio:{f}"] = ("tripwire_hook", {"facing": f, "attached": "true", "powered": "false"})
        t[f"distributore:{f}"] = ("dispenser", {"facing": f, "triggered": "false"})
        t[f"scala_mattoni_m:{f}"] = ("stairs", {"material": "mossy_stone_brick", "facing": f, "half": "bottom",
                                                "shape": "straight"})
        t[f"liana:{f}"] = ("vine", {"north": str(f == "north").lower(), "south": str(f == "south").lower(),
                                    "east": str(f == "east").lower(), "west": str(f == "west").lower(),
                                    "up": "false"})
        t[f"leva:{f}"] = ("lever", {"face": "wall", "facing": f, "powered": "false"})
        for m in ("lower", "upper"):
            t[f"porta_ferro:{f}:{m}"] = ("door", {"material": "iron", "facing": f, "half": m, "hinge": "left",
                                                  "open": "false", "powered": "false"})
        t[f"scala_pietra_alta:{f}"] = ("stairs", {"material": "stone_brick", "facing": f, "half": "top",
                                                 "shape": "straight"})
        for forma in ("straight", "outer_left", "outer_right"):
            t[f"scala_muschio:{f}:{forma}"] = ("stairs", {"material": "mossy_stone_brick", "facing": f,
                                                          "half": "bottom", "shape": forma})
        for lato in ("left", "right"):
            t[f"forziere_doppio:{f}:{lato}"] = ("chest", {"facing": f, "connection": lato, "material": "wood"})
        t[f"leggio:{f}"] = ("lectern", {"facing": f, "has_book": "false", "powered": "false"})
    return t


BLOCCHI = _tavola()


class Tavolozza:
    def __init__(self, scrittore) -> None:
        self.id = {k: scrittore.blocco(n, **pr) for k, (n, pr) in BLOCCHI.items()}
        self.id["aria"] = scrittore.id_aria
        self.aria = self.id["aria"]
        self.acqua = self.id["acqua"]
        self.bauli: list = []
        self.cache: dict = {}


# --------------------------------------------------------------------------
# Disegno
# --------------------------------------------------------------------------

class Disegno:
    """Elenco di primitive in coordinate di mappa e quote assolute."""

    def __init__(self) -> None:
        self.prim: list = []
        self.forzieri: list = []           # (x, y, z, tipo)
        self.spawner: list = []            # (x, y, z, mob)
        self.creature: list = []
        self.distributori: list = []       # (x, y, z): distributori di frecce delle trappole

    def b(self, x0, y0, z0, x1, y1, z1, k, vuoto=False):
        self.prim.append(("B", min(x0, x1), min(y0, y1), min(z0, z1),
                          max(x0, x1), max(y0, y1), max(z0, z1), k, vuoto))

    def p(self, x, y, z, k, vuoto=False):
        self.b(x, y, z, x, y, z, k, vuoto)

    def ell(self, cx, cy, cz, rx, ry, rz, k, vuoto=False):
        self.prim.append(("E", cx, cy, cz, rx, ry, rz, k, vuoto))

    def forziere(self, x, y, z, tipo, faccia):
        self.p(x, y, z, f"forziere:{faccia}")
        self.forzieri.append((x, y, z, tipo))


@dataclass
class Sito:
    tipo: str
    x: int
    z: int
    y: int
    seme: int = 0
    nome: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def mezzo(self) -> int:
        return TIPI[self.tipo]["mezzo"]

    def bbox(self) -> tuple[int, int, int, int]:
        m = self.mezzo + 2
        return self.x - m, self.z - m, self.x + m, self.z + m


def _rng(s: Sito) -> np.random.Generator:
    return np.random.default_rng(s.seme & 0x7FFFFFFF)


def _spazio(d: Disegno, s: Sito, r: int, alto: int, profondo: int = 6) -> None:
    """Pulisce l'ingombro da erba alta e alberi e riempie sotto fino al terreno."""
    d.b(s.x - r, s.y - profondo, s.z - r, s.x + r, s.y - 2, s.z + r, "terra", True)
    d.b(s.x - r, s.y - 1, s.z - r, s.x + r, s.y - 1, s.z + r, "erba")
    d.b(s.x - r, s.y, s.z - r, s.x + r, s.y + alto, s.z + r, "aria")


def _combattente(x, y, z, specie, seme, **kw) -> Combattente:
    return Combattente(x=x + 0.5, y=float(y), z=z + 0.5, specie=specie, seme=seme, **kw)


# --- 1. Capanna della strega ----------------------------------------------

NOMI_STREGHE = ("Mirtilla la Muschiosa", "Nonna Ortica", "Belladonna", "Zia Verbena",
                "Ginevra dei Funghi", "Madama Acetosella")


def disegna_strega(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 7, 9)
    p = y + 3                                    # piano della capanna, su palafitte
    for dx, dz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        d.b(x + dx, y - 3, z + dz, x + dx, p - 1, z + dz, "tronco_ds", True)
    d.b(x - 3, p, z - 3, x + 3, p, z + 3, "assi_ds")                       # pavimento
    d.b(x - 3, p + 1, z - 3, x + 3, p + 4, z + 3, "assi_ab")               # pareti
    d.b(x - 2, p + 1, z - 2, x + 2, p + 4, z + 2, "aria")
    for dx, dz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        d.b(x + dx, p + 1, z + dz, x + dx, p + 4, z + dz, "tronco_ds")
    d.b(x - 4, p + 5, z - 4, x + 4, p + 5, z + 4, "assi_ds")               # tetto a gradoni
    d.b(x - 3, p + 6, z - 3, x + 3, p + 6, z + 3, "assi_ds")
    d.b(x - 2, p + 7, z - 2, x + 2, p + 7, z + 2, "lastra_ds")
    d.b(x - 3, p + 5, z - 3, x + 3, p + 5, z + 3, "assi_ds")
    d.b(x - 2, p + 5, z - 2, x + 2, p + 5, z + 2, "assi_ds")
    d.b(x + 3, p + 1, z - 1, x + 3, p + 2, z, "aria")                       # la porta (aperta)
    d.b(x - 3, p + 2, z - 1, x - 3, p + 3, z, "vetro")                      # finestre
    d.b(x + 1, p + 2, z - 3, x + 2, p + 3, z - 3, "vetro")
    # la scaletta d'ingresso: quattro gradini che salgono verso ovest, a filo con il pavimento
    for k in range(4):
        d.p(x + 7 - k, y + k, z, "scala_ds:west")
        if k:
            d.b(x + 7 - k, y, z, x + 7 - k, y + k - 1, z, "assi_ds")
    # dentro
    d.p(x - 2, p + 1, z - 2, "calderone")
    d.p(x - 2, p + 1, z - 1, "alambicco")
    d.p(x - 2, p + 1, z + 1, "banco")
    d.p(x - 2, p + 1, z + 2, "libreria")
    d.p(x - 2, p + 2, z + 2, "libreria")
    d.p(x, p + 4, z, "lanterna_app")
    d.b(x - 1, p + 1, z - 1, x + 1, p + 1, z + 1, "tappeto_nero")
    d.forziere(x + 2, p + 1, z + 2, "mago_tesoro", "west")
    d.forziere(x + 2, p + 1, z - 2, "mago_stanza", "west")
    d.p(x + 4, p + 1, z + 1, "lanterna")
    d.creature.append(_combattente(x, p + 1, z, "strega", s.seme + 1, capo=True,
                                   nome=s.nome.replace("Capanna di ", ""), livello=1))
    d.creature.append(_combattente(x + 5, y, z + 3, "strega", s.seme + 2))
    return d


# --- 2. Rovina sommersa (con il guardiano anziano) -------------------------

def disegna_sommersa(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    # fondale spianato e sala 13x13x7 di prismarino con l'interno allagato
    d.b(x - 7, y - 2, z - 7, x + 7, y - 1, z + 7, "prismarino")
    d.b(x - 6, y, z - 6, x + 6, y + 7, z + 6, "prism_mattoni")
    d.b(x - 5, y + 1, z - 5, x + 5, y + 6, z + 5, "acqua")
    d.b(x - 1, y, z - 6, x + 1, y + 3, z - 6, "acqua")                      # l'ingresso a nord
    d.b(x - 1, y, z + 6, x + 1, y + 3, z + 6, "acqua")
    for dx, dz in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        d.b(x + dx, y, z + dz, x + dx, y + 9, z + dz, "prism_scuro")
        d.p(x + dx, y + 10, z + dz, "lanterna_mare")
    for dx, dz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        d.b(x + dx, y + 1, z + dz, x + dx, y + 4, z + dz, "prismarino")
        d.p(x + dx, y + 5, z + dz, "lanterna_mare")
    # la stanza del tesoro: un cubo d'oro al centro, otto blocchi attorno
    d.b(x - 1, y + 1, z - 1, x + 1, y + 2, z + 1, "prism_scuro")
    d.p(x, y + 3, z, "blocco_oro")
    d.forziere(x - 2, y + 1, z, "sommersa", "east")
    d.forziere(x + 2, y + 1, z, "sommersa", "west")
    seme = s.seme
    d.creature.append(_combattente(x, y + 3, z + 3, "guardiano_anziano", seme + 1, capo=True,
                                   nome="Il Guardiano Anziano"))
    for k, (dx, dz) in enumerate(((-4, -4), (4, 4), (-4, 4), (4, -4))):
        d.creature.append(_combattente(x + dx, y + 4, z + dz, "guardiano", seme + 10 + k))
    return d


# --- 3. Torre di segnalazione sulla costa -----------------------------------

def disegna_segnale(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 4, 20)
    d.b(x - 3, y, z - 3, x + 3, y, z + 3, "mattoni")
    d.b(x - 2, y + 1, z - 2, x + 2, y + 14, z + 2, "mattoni")
    d.b(x - 1, y + 1, z - 1, x + 1, y + 14, z + 1, "aria")
    d.b(x - 2, y + 15, z - 2, x + 2, y + 15, z + 2, "mattoni_s")
    d.b(x - 1, y + 15, z - 1, x + 1, y + 15, z + 1, "aria")                  # il botola/pozzetto
    d.b(x - 2, y + 16, z - 2, x + 2, y + 16, z + 2, "muretto")
    d.b(x - 1, y + 16, z - 1, x + 1, y + 16, z + 1, "aria")
    d.b(x - 1, y + 1, z + 1, x - 1, y + 15, z + 1, "pioli:north")
    d.b(x, y + 1, z - 2, x, y + 2, z - 2, "aria")                           # la porta
    d.p(x, y + 17, z, "lanterna")
    d.b(x, y + 15, z, x, y + 16, z, "luminite")
    for dy in (4, 8, 12):
        d.p(x, y + dy, z - 1, f"torcia:south")
    d.forziere(x + 1, y + 1, z - 1, "faro", "west")
    d.forziere(x, y + 16, z, "faro", "south")
    d.creature.append(_combattente(x, y + 1, z, "predone", s.seme + 1))
    return d


# --- 4. Labirinto di siepi --------------------------------------------------

def _labirinto(n: int, rng: np.random.Generator) -> np.ndarray:
    """Griglia (2n+1)^2: True = siepe. Percorso con DFS iterativa."""
    g = np.ones((2 * n + 1, 2 * n + 1), bool)
    pila = [(0, 0)]
    visti = {(0, 0)}
    g[1, 1] = False
    while pila:
        cx, cz = pila[-1]
        vicini = [(cx + dx, cz + dz) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))
                  if 0 <= cx + dx < n and 0 <= cz + dz < n and (cx + dx, cz + dz) not in visti]
        if not vicini:
            pila.pop()
            continue
        nx, nz = vicini[int(rng.integers(0, len(vicini)))]
        visti.add((nx, nz))
        g[1 + cz + nz, 1 + cx + nx] = False          # il passaggio fra le due celle
        g[1 + 2 * nz, 1 + 2 * nx] = False
        pila.append((nx, nz))
    return g


N_LABIRINTO = 8                                         # celle per lato: 17 x 17 blocchi


def disegna_labirinto(s: Sito) -> Disegno:
    d = Disegno()
    rng = _rng(s)
    n = N_LABIRINTO
    g = _labirinto(n, rng)
    lato = 2 * n + 1
    x0, z0 = s.x - lato // 2, s.z - lato // 2
    y = s.y
    d.b(x0 - 1, y - 6, z0 - 1, x0 + lato, y - 2, z0 + lato, "terra", True)
    d.b(x0 - 1, y - 1, z0 - 1, x0 + lato, y - 1, z0 + lato, "erba")
    d.b(x0 - 1, y, z0 - 1, x0 + lato, y + 4, z0 + lato, "aria")
    for iz in range(lato):
        riga = g[iz]
        ix = 0
        while ix < lato:                                 # tratti continui in una sola scatola
            if riga[ix]:
                j = ix
                while j + 1 < lato and riga[j + 1]:
                    j += 1
                d.b(x0 + ix, y, z0 + iz, x0 + j, y + 2, z0 + iz, "siepe")
                ix = j + 1
            else:
                ix += 1
    # ingresso a sud-ovest, tesoro al centro (la cella piu' lontana dall'ingresso)
    d.b(x0, y, z0 + 1, x0, y + 2, z0 + 1, "aria")
    cx, cz = x0 + lato // 2, z0 + lato // 2
    # la radura e' una piazza 5 x 5 (rifatta a mano in gioco sul concept): niente siepe, il selciato di mattoni
    # muschiosi, quattro paletti di staccionata con una lanterna sopra agli angoli, il forziere nel mezzo
    d.b(cx - 2, y, cz - 2, cx + 2, y + 2, cz + 2, "aria")
    d.b(cx - 2, y - 1, cz - 2, cx + 2, y - 1, cz + 2, "mattoni_m")
    d.forziere(cx, y, cz, "mago_tesoro", "south")
    for dx, dz in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
        d.p(cx + dx, y, cz + dz, "recinto")
        d.p(cx + dx, y + 1, cz + dz, "lanterna")
    d.creature.append(_combattente(cx + 1, y, cz - 1, "ragno_grotta", s.seme + 1))
    return d


# --- 5. Arena del Devastatore -------------------------------------------------

NOMI_DEVASTATORE = ("Brontolo il Devastatore", "Zanna Rossa", "Cornogrande", "il Rovinatore")
ARENE = ("Brontolo", "Zanna Rossa", "Cornogrande", "Rovina")      # `Arena di ...`


# le scale di muschio del concept (rifatte a mano in gioco): attorno a ogni colonna un anello 3 x 3 e attorno alla
# pedana centrale un anello 7 x 7; (dx, dz, verso, forma) dal centro, a quota y. Le forme sono quelle che il gioco ha
# scelto da solo piazzando le scale a mano (per questo non sono perfettamente simmetriche).
_SCALE_ARENA = (
    (-7, -7, "south", "outer_left"), (-7, -6, "east", "straight"), (-7, -5, "north", "outer_right"),
    (-7, 5, "east", "outer_right"), (-7, 6, "east", "straight"), (-7, 7, "north", "outer_right"),
    (-6, -7, "south", "straight"), (-6, -5, "north", "straight"), (-6, 5, "south", "straight"),
    (-6, 7, "north", "straight"), (-5, -7, "west", "outer_left"), (-5, -6, "west", "straight"),
    (-5, -5, "north", "outer_left"), (-5, 5, "south", "outer_right"), (-5, 6, "west", "straight"),
    (-5, 7, "west", "outer_right"), (-3, -3, "south", "outer_left"), (-3, -2, "east", "straight"),
    (-3, -1, "east", "straight"), (-3, 0, "east", "straight"), (-3, 1, "east", "straight"),
    (-3, 2, "east", "straight"), (-3, 3, "east", "outer_left"), (-2, -3, "south", "straight"),
    (-2, 3, "north", "straight"), (-1, -3, "south", "straight"), (-1, 3, "north", "straight"),
    (0, -3, "south", "straight"), (0, 3, "north", "straight"), (1, -3, "south", "straight"),
    (1, 3, "north", "straight"), (2, -3, "south", "straight"), (2, 3, "north", "straight"),
    (3, -3, "south", "outer_right"), (3, -2, "west", "straight"), (3, -1, "west", "straight"),
    (3, 0, "west", "straight"), (3, 1, "west", "straight"), (3, 2, "west", "straight"),
    (3, 3, "west", "outer_right"), (5, -7, "south", "outer_left"), (5, -6, "east", "straight"),
    (5, -5, "east", "outer_left"), (5, 5, "east", "outer_right"), (5, 6, "east", "straight"),
    (5, 7, "north", "outer_right"), (6, -7, "south", "straight"), (6, -5, "north", "straight"),
    (6, 5, "south", "straight"), (6, 7, "north", "straight"), (7, -7, "south", "outer_right"),
    (7, -6, "west", "straight"), (7, -5, "north", "outer_left"), (7, 5, "west", "outer_left"),
    (7, 6, "west", "straight"), (7, 7, "west", "outer_right"),
)


def disegna_arena(s: Sito) -> Disegno:
    """L'arena del concept (docs/concept/arena), con le modifiche fatte a mano in gioco il 2026-11-27: il muro
    d'anello merlato (lastre a denti alterni), otto pilastri scolpiti con la lanterna, un ingresso a sud con due
    spalle, l'architrave e le sbarre, la pedana centrale a gradini di muschio con il Devastatore, quattro colonne
    con la base a scale, una catena che le lega in cima e uno stendardo su ognuna, e due forzieri doppi a nord."""
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 13, 10, 10)
    d.b(x - 12, y - 1, z - 12, x + 12, y - 1, z + 12, "mattoni_m")
    d.b(x - 12, y, z - 12, x + 12, y + 3, z + 12, "mattoni")                 # muro d'anello
    d.b(x - 11, y, z - 11, x + 11, y + 4, z + 11, "aria")
    # i merli: una lastra ogni due celle sul filo del muro, lontano dai pilastri e dall'ingresso
    for t in (-10, -8, -6, -4, -2, 2, 4, 6, 8, 10):
        for px, pz in ((x + t, z - 12), (x + t, z + 12), (x - 12, z + t), (x + 12, z + t)):
            d.p(px, y + 4, pz, "lastra_pietra")
    # gli otto pilastri scolpiti (cinque alti) con la lanterna sopra; quello a sud e' l'architrave dell'ingresso
    for dx, dz in ((-12, -12), (12, -12), (-12, 12), (12, 12), (0, -12), (-12, 0), (12, 0)):
        d.b(x + dx, y, z + dz, x + dx, y + 4, z + dz, "mattoni_s")
        d.p(x + dx, y + 5, z + dz, "lanterna")
    d.b(x - 1, y, z + 12, x + 1, y + 2, z + 12, "aria")                       # un solo ingresso, a sud
    d.p(x, y + 3, z + 12, "mattoni")
    d.p(x, y + 4, z + 12, "lastra_pietra")
    # l'ingresso: due spalle profonde due, l'architrave, le sbarre ai lati e sopra, le torce fuori
    for dx in (-2, 2):
        d.b(x + dx, y, z + 10, x + dx, y + 3, z + 11, "mattoni")
    d.b(x - 2, y + 3, z + 10, x + 2, y + 3, z + 11, "mattoni")
    d.b(x - 1, y, z + 12, x - 1, y + 1, z + 12, "sbarre_w")
    d.b(x + 1, y, z + 12, x + 1, y + 1, z + 12, "sbarre_e")
    d.b(x - 1, y + 2, z + 12, x + 1, y + 2, z + 12, "sbarre_ew")
    for dx in (-2, 2):
        d.p(x + dx, y + 1, z + 13, "torcia:south")
    # le quattro colonne nell'arena: base a scale di muschio, catena che le lega in cima, uno stendardo ciascuna
    for dx, dz in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        d.b(x + dx, y, z + dz, x + dx, y + 4, z + dz, "mattoni")
    d.b(x - 5, y + 4, z - 6, x + 5, y + 4, z - 6, "catena_x")
    d.b(x - 5, y + 4, z + 6, x + 5, y + 4, z + 6, "catena_x")
    d.b(x - 6, y + 4, z - 5, x - 6, y + 4, z + 5, "catena_z")
    d.b(x + 6, y + 4, z - 5, x + 6, y + 4, z + 5, "catena_z")
    for (dx, dz), rot in zip(((-6, -6), (6, -6), (-6, 6), (6, 6)), (6, 10, 2, 15)):
        d.p(x + dx, y + 5, z + dz, f"banner_b:{rot}")
    for dx, dz, verso, forma in _SCALE_ARENA:
        d.p(x + dx, y, z + dz, f"scala_muschio:{verso}:{forma}")
    # la pedana centrale 5 x 5 di mattoni spaccati, con il rialzo 3 x 3 di lastre
    d.b(x - 2, y, z - 2, x + 2, y, z + 2, "mattoni_c")
    d.b(x - 1, y + 1, z - 1, x + 1, y + 1, z + 1, "lastra_pietra")
    # i due forzieri doppi (4 forzieri), contro il muro nord, il tesoro del boss
    for px, lato in ((x - 2, "right"), (x - 1, "left"), (x + 1, "right"), (x + 2, "left")):
        d.p(px, y, z - 11, f"forziere_doppio:south:{lato}")
        d.forzieri.append((px, y, z - 11, "boss_arena"))
    d.creature.append(_combattente(x, y + 2, z, "devastatore", s.seme + 1, capo=True,
                                   nome=NOMI_DEVASTATORE[s.seme % len(NOMI_DEVASTATORE)], livello=1))
    return d


# --- 6. Santuario -------------------------------------------------------------

def disegna_santuario(s: Sito) -> Disegno:
    """Il santuario dei pellegrini del concept (docs/concept/santuario): una cappella chiusa di mattoni di pietra 7 x 7
    col piede di ciottoli muschiosi, il tetto a capanna d'ardesia (bordato di pietra chiara sui timpani) col campanile
    a vela sopra la facciata, la campana e la croce; davanti il sagrato recintato con il sentiero, due panche, la
    fontanella, due lampioni a braccio e le candele; dentro la navata col tappeto rosso, l'altare col leggio e il baule
    dei pellegrini in (x, y + 1, z - 1) (`libri_pellegrini` lo cerca li'). La facciata guarda a sud (+z)."""
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 6, 16)
    # il pavimento sta a quota y (l'altare e il baule a y + 1), i muri da y + 1; il piede e' di ciottoli muschiosi
    d.b(x - 3, y, z - 3, x + 3, y, z + 3, "ciottoli_m")
    d.b(x - 2, y, z - 2, x + 2, y, z + 2, "assi_ab")
    for dy in range(1, 6):
        for dx in range(-3, 4):
            for dz in range(-3, 4):
                if max(abs(dx), abs(dz)) != 3:
                    continue
                if dy <= 0:
                    blocco = "ciottoli_m"                                         # un solo corso di zoccolo
                else:
                    blocco = "mattoni_m" if (dx * 3 + dz * 5 + dy) % 4 == 0 else "mattoni"
                d.p(x + dx, y + dy, z + dz, blocco)
    d.b(x - 2, y + 1, z - 2, x + 2, y + 5, z + 2, "aria")
    # il portale con l'arco sporgente, la porta, i gradini e le finestre
    for dx in (-1, 1):
        d.b(x + dx, y + 1, z + 4, x + dx, y + 3, z + 4, "mattoni")
    d.p(x, y + 3, z + 4, "scala_pietra:south")
    d.p(x, y + 3, z + 3, "mattoni")
    d.p(x, y + 1, z + 3, "porta_ds:south:lower")
    d.p(x, y + 2, z + 3, "porta_ds:south:upper")
    d.p(x, y, z + 4, "scala_pietra:north")                                       # il gradino dal sagrato
    for dz in (-2, 0, 2):
        for dx in (-3, 3):
            d.b(x + dx, y + 2, z + dz, x + dx, y + 3, z + dz, "vetro_giallo")
    for dx in (-2, 2):
        d.b(x + dx, y + 2, z + 3, x + dx, y + 3, z + 3, "vetro_giallo")
    # il tetto a capanna d'ardesia a 45 gradi: la cresta corre da nord a sud, i timpani (z = +-4) hanno il bordo chiaro
    for dz in range(-4, 5):
        bordo = abs(dz) == 4
        for k, dy in ((4, 5), (3, 6), (2, 7), (1, 8)):
            for sg in (-1, 1):
                f = "west" if sg < 0 else "east"
                d.p(x + sg * k, y + dy, z + dz, f"scala_pietra:{'east' if sg < 0 else 'west'}" if bordo
                    else f"scala_tegole:{'east' if sg < 0 else 'west'}")
        d.p(x, y + 8, z + dz, "mattoni" if bordo else "tegole")
        if not bordo:
            d.b(x - 2, y + 6, z + dz, x + 2, y + 6, z + dz, "mattoni" if abs(dz) == 3 else "tegole")
            d.b(x - 1, y + 7, z + dz, x + 1, y + 7, z + dz, "mattoni" if abs(dz) == 3 else "tegole")
    d.p(x, y + 6, z + 3, "vetro_giallo")                                          # la finestrella del timpano
    # il campanile a vela sopra la facciata, con la campana e la croce
    for dx in (-1, 1):
        d.b(x + dx, y + 9, z + 3, x + dx, y + 11, z + 3, "mattoni")
    d.b(x - 1, y + 12, z + 3, x + 1, y + 12, z + 3, "mattoni")
    d.p(x, y + 11, z + 3, "campana_app")
    d.b(x, y + 13, z + 3, x, y + 15, z + 3, "muretto")
    d.p(x - 1, y + 14, z + 3, "muretto")
    d.p(x + 1, y + 14, z + 3, "muretto")
    # dentro: la navata col tappeto, l'altare col leggio e le candele, il baule dei pellegrini, una lanterna
    d.b(x, y + 1, z, x, y + 1, z + 2, "tappeto")
    d.p(x, y + 1, z - 2, "leggio:south")
    d.p(x - 1, y + 1, z - 2, "candela")
    d.p(x + 1, y + 1, z - 2, "candela")
    d.forziere(x, y + 1, z - 1, "santuario", "south")
    d.p(x, y + 5, z, "lanterna_app")
    # le quattro panche d'abete (la schiena verso il centro e' il lato alto: guardano la navata), le due lanterne di fondo
    # e la finestra stretta alta tre sulla parete posteriore (concept: interno.jpg e retro.jpg)
    for dx in (-1, 1):
        for dz in (0, 2):
            d.p(x + dx, y + 1, z + dz, "scala_ab:west" if dx < 0 else "scala_ab:east")
    for dx in (-2, 2):
        d.p(x + dx, y + 5, z - 2, "lanterna_app")
    d.b(x, y + 2, z - 3, x, y + 4, z - 3, "vetro_giallo")
    # il sagrato: il sentiero e il selciato a quota del prato, il muretto con il varco, le panche, la fontanella,
    # i due lampioni a braccio e le candele alla soglia
    d.b(x - 4, y - 1, z + 4, x + 4, y - 1, z + 6, "ciottoli")
    d.b(x - 5, y, z + 6, x - 1, y + 1, z + 6, "muretto")
    d.b(x + 1, y, z + 6, x + 5, y + 1, z + 6, "muretto")
    d.b(x - 5, y, z + 4, x - 5, y + 1, z + 5, "muretto")
    d.b(x + 5, y, z + 4, x + 5, y + 1, z + 5, "muretto")
    d.p(x - 3, y, z + 4, "scala_ab:south")
    d.p(x + 3, y, z + 4, "scala_ab:south")
    d.p(x + 3, y, z + 5, "calderone")
    for sg in (-1, 1):
        d.b(x + sg * 4, y, z + 5, x + sg * 4, y + 3, z + 5, "recinto_ab")        # il lampione a braccio
        d.p(x + sg * 3, y + 3, z + 5, "recinto_ab")
        d.p(x + sg * 3, y + 2, z + 5, "lanterna_app")
    d.p(x - 2, y, z + 5, "candela")
    d.p(x + 2, y, z + 5, "candela")
    return d


def disegna_casa_albero(s: Sito) -> Disegno:
    """La casa sull'albero del concept (docs/concept/casa_albero): una grande quercia con il tronco 3 x 3 e le radici a
    contrafforte, la piattaforma d'abete 7 x 7 a quota y + 6 retta da puntoni a mensola, la capanna 5 x 5 d'assi di
    quercia con i cantonali di tronco, la porta d'abete a sud (+z) con la lanterna, tre finestre, il pilastro di
    tronco nel mezzo, il tetto a padiglione d'abete incastonato nella chioma, la ringhiera, la scala a pioli lungo il
    tronco, e dentro un letto rosso, un banco da lavoro e un baule; a terra le balle di fieno e le provviste."""
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 6, 18)
    # la chioma: un ellissoide di foglie attorno alla cima, poi scavato dal tetto della capanna
    d.ell(x, y + 14, z, 6, 4, 6, "siepe")
    # il tronco 3 x 3 fino alla piattaforma, poi 1 x 1 fino alla chioma
    d.b(x - 1, y, z - 1, x + 1, y + 6, z + 1, "tronco")
    d.b(x, y + 7, z, x, y + 15, z, "tronco")
    # le radici a contrafforte: un ciocco di tronco a terra sui quattro lati
    for dx, dz in ((-2, 0), (2, 0), (0, -2), (0, 2)):
        d.p(x + dx, y, z + dz, "tronco")
    # la piattaforma di assi d'abete 7 x 7 a quota y + 6 (con il foro della scala), il tronco la attraversa
    d.b(x - 3, y + 6, z - 3, x + 3, y + 6, z + 3, "assi_ab")
    d.b(x - 1, y + 6, z - 1, x + 1, y + 6, z + 1, "tronco")
    d.p(x, y + 6, z + 2, "aria")
    # i puntoni a mensola sotto la piattaforma: gradini di quercia rovesciati, dal tronco verso il bordo
    for f, dx, dz in (("west", 2, 0), ("east", -2, 0), ("north", 0, 2), ("south", 0, -2)):
        d.p(x + dx, y + 5, z + dz, f"scala_alta:{f}")
        d.p(x + dx * 3 // 2, y + 5, z + dz * 3 // 2, "tronco_z" if dx == 0 else "tronco_x")
    # la scala a pioli lungo il lato sud del tronco, dal suolo alla piattaforma
    d.b(x, y + 1, z + 2, x, y + 6, z + 2, "pioli:north")
    # la capanna 5 x 5: cantonali di tronco, pareti d'assi di quercia, finestre, porta a sud
    d.b(x - 2, y + 7, z - 2, x + 2, y + 9, z + 2, "assi")
    d.b(x - 1, y + 7, z - 1, x + 1, y + 9, z + 1, "aria")
    for dx, dz in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
        d.b(x + dx, y + 7, z + dz, x + dx, y + 9, z + dz, "tronco")
    d.b(x, y + 7, z, x, y + 9, z, "tronco")                                  # il pilastro: il tronco dentro la stanza
    for dx, dz in ((-2, 0), (2, 0), (0, -2)):
        d.p(x + dx, y + 8, z + dz, "vetro_sottile")
    d.p(x, y + 7, z + 2, "porta_ab:south:lower")                              # la porta d'abete, a sud
    d.p(x, y + 8, z + 2, "porta_ab:south:upper")
    d.p(x, y + 9, z + 3, "lanterna_app")
    d.p(x, y + 9, z + 2, "assi")
    # dentro: il letto rosso a ovest, il banco da lavoro e il baule a est
    d.p(x - 1, y + 7, z - 1, "letto:south:head")
    d.p(x - 1, y + 7, z, "letto:south:foot")
    d.p(x + 1, y + 7, z - 1, "banco")
    d.forziere(x + 1, y + 7, z, "casa_albero", "west")
    # il tetto a padiglione d'abete incastonato nella chioma: due anelli di gradini e una lastra in cima
    for k, r in ((10, 3), (11, 2)):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if max(abs(dx), abs(dz)) != r:
                    continue
                f = "south" if dz == -r else "north" if dz == r else "east" if dx == -r else "west"
                d.p(x + dx, y + k, z + dz, f"scala_ab:{f}")
    d.b(x - 1, y + 11, z - 1, x + 1, y + 11, z + 1, "assi_ab")
    d.p(x, y + 12, z, "lastra_ab")
    # la ringhiera di staccionata sul bordo della piattaforma, con il varco della scala davanti
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            if max(abs(dx), abs(dz)) == 3 and not (dx == 0 and dz == 3):
                d.p(x + dx, y + 7, z + dz, "recinto_ab")
    # a terra: tre balle di fieno, un baule e dei barili tra le radici
    for dx, dz, dy in ((-4, 2, 0), (-4, 3, 0), (-3, 3, 0), (-4, 2, 1)):
        d.p(x + dx, y + dy, z + dz, "fieno")
    d.p(x + 3, y, z + 3, "forziere:north")
    d.p(x + 4, y, z + 2, "barile")
    d.p(x + 4, y, z + 3, "barile")
    return d


def disegna_fattoria(s: Sito) -> Disegno:
    """La fattoria campestre del concept (docs/concept/fattoria): una casa 9 x 7 a due piani (zoccolo di pietra, piano
    alto di quercia scortecciata, tetto a due falde ripide d'abete con il comignolo di ciottoli), a sinistra il fienile
    aperto 6 x 7 su montanti con le balle di fieno e le botti, davanti al fienile il paddock 6 x 6 con il cancello e
    l'abbeveratoio, davanti alla casa l'orto di grano 5 x 4 con il canale d'acqua. La porta guarda a sud (+z)."""
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 8, 14)
    bx = x + 3                                           # il centro della casa: x - 1 .. x + 7, z - 6 .. z
    x0, x1, z0, z1 = bx - 4, bx + 4, z - 6, z
    d.b(x0, y - 1, z0, x1, y - 1, z1, "assi_ab")        # il pavimento a filo del prato
    for dx in range(-4, 5):
        for dz in range(-6, 1):
            bordo = dx in (-4, 4) or dz in (-6, 0)
            if not bordo:
                continue
            angolo = dx in (-4, 4) and dz in (-6, 0)
            for dy in range(0, 4):                       # il piano terra: pietra
                d.p(bx + dx, y + dy, z + dz, "mattoni" if (dx * 3 + dz * 5 + dy) % 4 == 0 else "ciottoli")
            for dy in range(5, 8):                       # il piano alto: quercia scortecciata e assi
                d.p(bx + dx, y + dy, z + dz, "tronco_sc" if angolo else "assi")
    d.b(x0, y + 4, z0, x1, y + 4, z1, "assi")            # il solaio
    d.p(bx - 3, y + 4, z - 5, "aria")                    # il foro della scala
    d.b(bx - 3, y, z - 5, bx - 3, y + 5, z - 5, "pioli:east")
    d.p(bx, y, z, "porta_ab:south:lower")                # la porta, a sud
    d.p(bx, y + 1, z, "porta_ab:south:upper")
    d.p(bx + 1, y, z, "aria")
    for dx in (-2, 2):                                   # le finestre
        d.p(bx + dx, y + 1, z, "vetro_sottile")
        d.p(bx + dx, y + 6, z, "vetro_sottile")
    for dz in (-4, -2):
        d.p(bx - 4, y + 6, z + dz, "vetro_sottile")
        d.p(bx + 4, y + 6, z + dz, "vetro_sottile")
    d.p(bx - 1, y, z + 1, "vaso_papavero")               # i vasi accanto alla porta
    d.p(bx + 1, y, z + 1, "vaso_papavero")
    # il tetto a due falde ripide d'abete: la cresta corre da nord a sud
    for dz in range(-6, 1):
        for k, dy in ((5, 7), (4, 8), (3, 9), (2, 10), (1, 11)):
            for sg in (-1, 1):
                d.p(bx + sg * k, y + dy, z + dz, f"scala_ab:{'east' if sg < 0 else 'west'}")
        d.p(bx, y + 11, z + dz, "assi_ab")
    for dz in (-6, 0):                                   # i timpani
        for k, top in ((3, 8), (2, 9), (1, 10), (0, 10)):
            for sg in (-1, 1) if k else (1,):
                d.b(bx + sg * k, y + 8, z + dz, bx + sg * k, y + top, z + dz, "assi")
    # il comignolo: una canna di ciottoli sul fianco, fino sopra il tetto
    d.b(bx + 5, y, z - 3, bx + 5, y + 12, z - 3, "ciottoli")
    # dentro: banco da lavoro, fornace, tavolo, due letti bianchi e un baule al piano alto
    d.p(bx - 3, y, z - 2, "banco")
    d.p(bx - 3, y, z - 3, "fornace:east")
    d.p(bx + 2, y, z - 1, "barile")
    d.p(bx + 2, y, z - 2, "barile")
    d.p(bx - 3, y + 5, z - 3, "letto_b:south:foot")
    d.p(bx - 3, y + 5, z - 2, "letto_b:south:head")
    d.p(bx + 2, y + 5, z - 3, "letto_b:south:foot")
    d.p(bx + 2, y + 5, z - 2, "letto_b:south:head")
    d.forziere(bx + 3, y + 5, z - 1, "fattoria", "west")
    d.p(bx, y + 3, z - 3, "lanterna_app")
    # il fienile a sinistra: montanti d'abete, tettoia di lastre, balle di fieno, botti e un baule
    fx0, fx1 = x - 7, x - 2
    for px, pz in ((fx0, z - 6), (fx1, z - 6), (fx0, z), (fx1, z), (fx0, z - 3), (fx1, z - 3)):
        d.b(px, y, pz, px, y + 3, pz, "recinto_ab")
    d.b(fx0, y + 4, z - 6, fx1, y + 4, z, "lastra_ab")
    d.b(fx0 + 1, y, z - 6, fx1 - 1, y + 3, z - 6, "assi_ab")                  # il fondo
    for dx, dz, dy in ((-6, -5, 0), (-5, -5, 0), (-4, -5, 0), (-6, -4, 0), (-5, -4, 0), (-6, -5, 1), (-5, -5, 1),
                       (-6, -3, 0)):
        d.p(x + dx, y + dy, z + dz, "fieno")
    d.p(x - 3, y, z - 5, "barile")
    d.p(x - 3, y, z - 4, "barile")
    d.p(x - 3, y, z - 2, "forziere:east")
    # il paddock 6 x 6 davanti al fienile: staccionata di quercia, cancello, abbeveratoio
    for px in range(fx0, fx1 + 1):
        d.p(px, y, z + 6, "recinto")
    for pz in range(z + 1, z + 7):
        d.p(fx0, y, pz, "recinto")
        d.p(fx1, y, pz, "recinto")
    d.p(x - 5, y, z + 6, "cancello")
    d.p(x - 6, y, z + 5, "calderone")
    # l'orto 5 x 4 davanti alla casa: filari di grano maturo e il canale d'acqua in mezzo
    for px in range(x + 2, x + 7):
        for pz in range(z + 3, z + 7):
            if px == x + 4:
                d.p(px, y - 1, pz, "acqua")
            else:
                d.p(px, y - 1, pz, "terreno_arato")
                d.p(px, y, pz, "grano")
    return d


def disegna_maniero(s: Sito) -> Disegno:
    """Il maniero rurale fortificato del concept (docs/concept/maniero): un corpo 9 x 9 a due piani (piano terra di pietra
    con le feritoie, piano nobile di pietra con le travi e le persiane di quercia scura, balconata sopra il portone),
    il tetto a padiglione d'ardesia, la torretta merlata 3 x 3 sull'angolo posteriore destro, il comignolo di mattoni
    rossi, e davanti la corte lastricata con il muretto e i vasi. Il portone doppio guarda a sud (+z)."""
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 7, 17)
    x0, x1, z0, z1 = x - 4, x + 4, z - 6, z + 2
    cz = z - 2                                            # il centro del corpo
    d.b(x0, y - 1, z0, x1, y - 1, z1, "ciottoli")
    for dx in range(-4, 5):
        for dz in range(-4, 5):
            if max(abs(dx), abs(dz)) != 4:
                continue
            angolo = abs(dx) == 4 and abs(dz) == 4
            for dy in range(0, 4):                        # il piano terra: pietra pesante
                d.p(x + dx, y + dy, cz + dz, "mattoni" if (dx * 3 + dz * 5 + dy) % 4 == 0 else "ciottoli")
            d.p(x + dx, y + 4, cz + dz, "assi_ds")        # la fascia di quercia fra i piani
            for dy in range(5, 9):                        # il piano nobile: pietra e travi di quercia scura
                trave = angolo or (abs(dx) == 4 and dz % 2 == 0) or (abs(dz) == 4 and dx % 2 == 0)
                d.p(x + dx, y + dy, cz + dz, "tronco_ds" if trave and dy in (5, 6) else
                    "tronco_ds" if angolo else "mattoni")
    d.b(x0, y + 4, z0, x1, y + 4, z1, "assi_ds")          # il solaio
    d.p(x - 3, y + 4, z + 1, "aria")
    d.b(x - 3, y, z + 1, x - 3, y + 4, z + 1, "pioli:east")
    # il portone doppio ad arco, le feritoie, le finestre con le persiane
    d.p(x, y, z + 2, "porta_ds:south:lower")
    d.p(x, y + 1, z + 2, "porta_ds:south:upper")
    d.p(x + 1, y, z + 2, "porta_ds_r:south:lower")
    d.p(x + 1, y + 1, z + 2, "porta_ds_r:south:upper")
    d.b(x - 1, y + 2, z + 2, x + 2, y + 2, z + 2, "mattoni_s")
    for dx in (-3, 3):
        d.p(x + dx, y + 2, z + 2, "sbarre")
    for dz in (-4, -1):
        d.p(x - 4, y + 2, z + dz, "sbarre")
        d.p(x + 4, y + 2, z + dz, "sbarre")
    for dx in (-3, 3):                                    # le finestre del piano nobile, con le persiane
        d.p(x + dx, y + 6, z + 2, "vetro_sottile")
        d.p(x + dx - 1, y + 6, z + 2, "botola_ds:south")
        d.p(x + dx + 1, y + 6, z + 2, "botola_ds:south")
    d.p(x, y + 5, z + 2, "aria")                          # l'uscita sulla balconata
    d.p(x, y + 6, z + 2, "aria")
    d.b(x - 1, y + 4, z + 3, x + 1, y + 4, z + 3, "lastra_pietra")                # la balconata a sbalzo
    d.b(x - 1, y + 5, z + 3, x + 1, y + 5, z + 3, "muretto")
    # il tetto a padiglione d'ardesia
    for r, dy in ((5, 9), (4, 10), (3, 11), (2, 12), (1, 13)):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if max(abs(dx), abs(dz)) != r:
                    continue
                f = "south" if dz == -r else "north" if dz == r else "east" if dx == -r else "west"
                d.p(x + dx, y + dy, cz + dz, f"scala_tegole:{f}")
    d.p(x, y + 13, cz, "tegole")
    # il comignolo di mattoni rossi
    d.b(x - 3, y + 9, cz - 3, x - 3, y + 14, cz - 3, "mattoni_rossi")
    # la torretta d'angolo 3 x 3, merlata, sopra il tetto
    tx, tz = x + 3, z - 5
    for dx in range(-1, 2):
        for dz in range(-1, 2):
            for dy in range(0, 13):
                if (dx, dz) == (0, 0):
                    d.p(tx, y + dy, tz, "aria")
                else:
                    d.p(tx + dx, y + dy, tz + dz, "mattoni" if (dx + dz + dy) % 5 else "ciottoli")
    for dx in range(-1, 2):
        for dz in range(-1, 2):
            if (dx, dz) != (0, 0) and (abs(dx) + abs(dz)) in (1, 2):
                d.p(tx + dx, y + 13, tz + dz, "mattoni" if abs(dx) + abs(dz) == 2 else "muretto")
    d.p(tx, y + 13, tz, "recinto")
    d.p(tx, y + 14, tz, "recinto")
    # dentro: cantina con barili e forzieri, grande sala col tappeto, il leggio, le librerie e il letto padronale
    for dz in (-5, -4):
        d.p(x - 3, y, z + dz, "barile")
    d.forziere(x - 2, y, z - 5, "maniero", "south")
    d.forziere(x - 2, y, z - 4, "maniero", "south")
    d.b(x, y + 5, z - 3, x, y + 5, z + 1, "tappeto")
    d.p(x - 3, y + 5, z - 5, "leggio:south")
    d.b(x - 3, y + 5, z - 4, x - 3, y + 6, z - 3, "libreria")
    d.p(x + 1, y + 5, z - 5, "letto:south:foot")
    d.p(x + 1, y + 5, z - 4, "letto:south:head")
    d.p(x, y + 8, cz, "lanterna_app")
    # la corte d'onore: selciato, muretto con il varco, vasi di papaveri, un palo con una balla di fieno
    d.b(x - 4, y - 1, z + 3, x + 4, y - 1, z + 6, "ciottoli")
    d.b(x - 4, y, z + 6, x - 1, y, z + 6, "muretto")
    d.b(x + 1, y, z + 6, x + 4, y, z + 6, "muretto")
    d.b(x - 4, y, z + 3, x - 4, y, z + 5, "muretto")
    d.b(x + 4, y, z + 3, x + 4, y, z + 5, "muretto")
    for dx in (-3, 3):
        d.p(x + dx, y, z + 4, "vaso_papavero")
    d.p(x - 2, y, z + 3, "vaso_papavero")
    d.p(x + 3, y, z + 5, "recinto")
    d.p(x + 2, y, z + 5, "fieno")
    return d


# --- 7. Grotta di cristalli ---------------------------------------------------

def disegna_grotta(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.extra["fondo"]                      # `y` = fondo della grotta
    sup = s.y
    rng = _rng(s)
    d.ell(x, y + 5, z, 15, 9, 15, "calcite")                   # il guscio, poi lo scavo
    d.ell(x, y + 5, z, 14, 8, 14, "aria")
    d.b(x - 10, y - 4, z - 10, x + 10, y - 3, z + 10, "tufo", True)
    d.ell(x, y, z, 8, 1.5, 8, "acqua")                         # il lago
    # ametista sulle pareti: punti presi sul guscio dell'ellissoide
    for _ in range(70):
        th = float(rng.random() * 2 * np.pi)
        ph = float(rng.random() * np.pi * 0.85)
        px = int(round(x + 15 * np.sin(ph) * np.cos(th)))
        pz = int(round(z + 15 * np.sin(ph) * np.sin(th)))
        py = int(round(y + 5 - 9 * np.cos(ph)))
        d.p(px, py, pz, "ametista_madre" if rng.random() < 0.3 else "ametista")
    d.b(x - 1, y + 1, z - 1, x + 1, y + 1, z + 1, "ametista")
    d.forziere(x, y + 2, z, "grotta", "south")
    # il pozzo d'accesso dalla superficie, con la scala a pioli
    d.b(x + 11, y + 4, z - 1, x + 12, sup + 2, z + 1, "aria")
    d.b(x + 13, y + 4, z - 1, x + 13, sup, z + 1, "ciottoli")
    d.b(x + 12, y + 4, z, x + 12, sup, z, "pioli:west")
    d.creature.append(_combattente(x - 3, y + 2, z + 3, "ragno_grotta", s.seme + 1))
    return d


# --- 8. Capanno di pescatori ---------------------------------------------------

def disegna_pesca(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 5, 7, 4)
    d.b(x - 3, y, z - 2, x + 3, y, z + 2, "assi")
    d.b(x - 3, y + 1, z - 2, x + 3, y + 3, z + 2, "assi_ab")
    d.b(x - 2, y + 1, z - 1, x + 2, y + 3, z + 1, "aria")
    d.b(x - 4, y + 4, z - 3, x + 4, y + 4, z + 3, "lastra")
    d.b(x - 3, y + 4, z - 2, x + 3, y + 4, z + 2, "assi")
    d.b(x + 3, y + 1, z, x + 3, y + 2, z, "aria")
    d.b(x - 3, y + 2, z - 2, x - 3, y + 2, z - 2, "vetro")
    d.forziere(x - 2, y + 1, z, "pesca", "east")
    d.p(x - 2, y + 1, z + 1, "barile")
    d.p(x - 2, y + 1, z - 1, "barile")
    d.p(x, y + 3, z, "lanterna_app")
    d.b(x + 4, y, z - 1, x + 9, y, z + 1, "assi")                              # il molo
    for t in (4, 8):
        d.b(x + t, y - 3, z - 1, x + t, y - 1, z - 1, "tronco", True)
        d.b(x + t, y - 3, z + 1, x + t, y - 1, z + 1, "tronco", True)
    d.p(x + 9, y + 1, z - 1, "recinto")
    d.p(x + 9, y + 1, z + 1, "recinto")
    d.p(x + 9, y + 2, z - 1, "lanterna")
    return d


# --- 9. Radura di funghi giganti ------------------------------------------------

def disegna_radura(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    rng = _rng(s)
    d.b(x - 8, y - 1, z - 8, x + 8, y - 1, z + 8, "muschio")
    d.b(x - 8, y, z - 8, x + 8, y + 12, z + 8, "aria")
    siti = [(0, 0)] + [(int(rng.integers(-6, 7)), int(rng.integers(-6, 7))) for _ in range(5)]
    for k, (dx, dz) in enumerate(siti):
        alto = 9 if k == 0 else int(rng.integers(4, 8))
        cappa = "fungo_rosso" if k % 2 == 0 else "fungo_bruno"
        d.b(x + dx, y, z + dz, x + dx, y + alto, z + dz, "fungo_gambo")
        r = 3 if k == 0 else 2
        d.b(x + dx - r, y + alto, z + dz - r, x + dx + r, y + alto, z + dz + r, cappa)
        d.b(x + dx - r + 1, y + alto + 1, z + dz - r + 1, x + dx + r - 1, y + alto + 1, z + dz + r - 1, cappa)
    d.forziere(x + 1, y, z + 1, "radura", "south")
    return d


def disegna_piramide(s: Sito) -> Disegno:
    from .piramidi import disegna_piramide as _f
    return _f(s)


def disegna_tempio_giungla(s: Sito) -> Disegno:
    from .templi import disegna_tempio_giungla as _f
    return _f(s)


def disegna_relitto(s: Sito) -> Disegno:
    from .relitti import disegna_relitto as _f
    return _f(s)


def disegna_rovine_sommerse(s: Sito) -> Disegno:
    from .relitti import disegna_rovine_sommerse as _f
    return _f(s)


def disegna_stonehenge(s: Sito) -> Disegno:
    from .stonehenge import disegna_stonehenge as _f
    return _f(s)


def disegna_casa_fungo(s: Sito) -> Disegno:
    """La casa fungo del concept (docs/concept/casa_fungo): una radura muschiosa 13 x 13 con funghetti e felci, il
    gambo cavo ottagonale 7 x 7 (vano 5 x 5) con la porta d'abete a sud sotto la pensilina e la lanterna, due finestre
    con le persiane; la cappella rossa a pois bianchi in tre ordini (11 x 11, 9 x 9, 5 x 5) con il comignolo di
    ciottoli e il falo' in cima. Dentro, su due piani: sotto l'erboristeria (alambicco su barile, calderone, banco da
    lavoro, affumicatore, due barili e il primo forziere, la scala a pioli); sopra, sotto la volta, la camera con il
    letto rosso, tre librerie, il leggio, i funghetti in vaso, la lanterna al colmo e il secondo forziere."""
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1                                       # la superficie del muschio
    rng = _rng(s)
    _spazio(d, s, 6, 13)
    d.b(x - 6, g, z - 6, x + 6, g, z + 6, "muschio")
    # la radura: felci e funghetti sparsi, un po' di staccionata rada
    for dx in range(-6, 7):
        for dz in range(-6, 7):
            if max(abs(dx), abs(dz)) <= 3:
                continue
            r = float(rng.random())
            if r < 0.14:
                d.p(x + dx, g + 1, z + dz, "felce")
            elif r < 0.22:
                d.p(x + dx, g + 1, z + dz, "fungo_r" if rng.random() < 0.5 else "fungo_b")
            elif r < 0.25:
                d.p(x + dx, g + 1, z + dz, "tappeto_muschio")
    for dx in (-6, -4, 4, 6):
        d.p(x + dx, g + 1, z - 6, "recinto")
        d.p(x + dx, g + 1, z + 6, "recinto")
    # il gambo: anello 7 x 7 senza gli spigoli, dal suolo al solaio del cappello; il vano 5 x 5 e' vuoto
    d.b(x - 2, g, z - 2, x + 2, g, z + 2, "assi_ab")                          # il pavimento
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            if max(abs(dx), abs(dz)) == 3 and not (abs(dx) == 3 and abs(dz) == 3):
                d.b(x + dx, g + 1, z + dz, x + dx, g + 5, z + dz, "fungo_gambo")
    d.b(x - 2, g + 1, z - 2, x + 2, g + 5, z + 2, "aria")
    # la porta d'abete a sud, la pensilina di mezze assi con la lanterna
    d.p(x, g + 1, z + 3, "porta_ab:south:lower")
    d.p(x, g + 2, z + 3, "porta_ab:south:upper")
    d.b(x - 1, g + 3, z + 4, x + 1, g + 3, z + 4, "lastra_ab")
    d.p(x, g + 2, z + 4, "lanterna_app")
    # due finestre (est e ovest), alte due, con le persiane aperte ai lati
    for sg, f in ((-1, "west"), (1, "east")):
        d.b(x + 3 * sg, g + 2, z, x + 3 * sg, g + 3, z, "vetro_sottile")
        for dz in (-1, 1):
            d.b(x + 4 * sg, g + 2, z + dz, x + 4 * sg, g + 3, z + dz, f"botola_ab:{f}")
    # il cappello: tre ordini sopra il vano; gli ordini bassi coprono anche l'anello del gambo (gronda)
    def cappa(r_max, dist_max, y0, y1):
        for dx in range(-r_max, r_max + 1):
            for dz in range(-r_max, r_max + 1):
                if max(abs(dx), abs(dz)) <= 2 or (dx * dx + dz * dz) ** 0.5 > dist_max:
                    continue
                for y in range(y0, y1 + 1):
                    pois = (dx * 7 + dz * 13 + y * 5) % 9 == 0
                    d.p(x + dx, y, z + dz, "fungo_gambo" if pois else "fungo_rosso")
    cappa(5, 5.6, g + 6, g + 7)
    cappa(4, 4.6, g + 8, g + 9)
    d.b(x - 2, g + 10, z - 2, x + 2, g + 10, z + 2, "fungo_rosso")
    d.p(x + 3, g + 10, z - 3, "ciottoli")                                      # il comignolo
    d.p(x + 3, g + 11, z - 3, "fuoco")
    # il solaio del soppalco (mezze assi in alto) col varco della scala
    d.b(x - 2, g + 5, z - 2, x + 2, g + 5, z + 2, "lastra_ab_alta")
    d.p(x - 2, g + 5, z - 2, "aria")
    d.b(x - 2, g + 1, z - 2, x - 2, g + 6, z - 2, "pioli:south")
    # piano terra: l'erboristeria e l'alchimia, un tappeto rosso al centro
    d.b(x - 1, g + 1, z, x + 1, g + 1, z + 1, "tappeto")
    d.p(x + 2, g + 1, z - 2, "barile")
    d.p(x + 2, g + 2, z - 2, "alambicco")
    d.p(x + 1, g + 1, z - 2, "calderone")
    d.p(x + 2, g + 1, z - 1, "banco")
    d.p(x + 2, g + 1, z, "affumicatore:west")
    d.p(x - 1, g + 1, z - 2, "barile")
    d.p(x, g + 1, z - 2, "barile")
    d.forziere(x - 2, g + 1, z + 1, "casa_fungo", "east")
    # il soppalco: letto rosso, tre librerie, leggio, vasi di funghetti, lanterna, il secondo forziere
    d.p(x + 1, g + 6, z + 2, "letto:north:foot")
    d.p(x + 1, g + 6, z + 1, "letto:north:head")
    d.b(x - 2, g + 6, z - 1, x - 2, g + 6, z + 1, "libreria")
    d.p(x - 2, g + 7, z - 1, "vaso_fungo")
    d.p(x - 2, g + 7, z + 1, "vaso_fungo")
    d.p(x, g + 6, z - 2, "leggio:south")
    d.p(x, g + 9, z, "lanterna_app")
    d.forziere(x + 2, g + 6, z - 2, "casa_fungo", "west")
    return d


# --- 12. Stazione ferroviaria con locomotiva a vapore --------------------------

# --- la stazione da un modello (templates/westernstrainstation.schem), se c'e' -----------------
FILE_STAZIONE = "westernstrainstation.schem"
RIGHE_BINARIO = range(2, 7)          # nel modello, le righe z del binario finto (scale e lastre)
CENTRO_MODELLO = (13, 4)             # (x, z) del modello dove passa il binario vero
_MODELLO_STAZIONE: list = []


def modello_stazione():
    """Il modello della stazione (di terzi) SOLO se lo si chiede con `GENWORLD_TEMPLATE_STAZIONE=1` e il
    file e' nella cartella dei template; di norma None: la stazione e la locomotiva sono le nostre,
    a blocchi (`_disegna_stazione_a_blocchi`, docs/concept/locomotiva). Il binario finto (scale e
    lastre) del modello e' tolto: i binari veri li posa `ferrovie.posa`."""
    import os
    if os.environ.get("GENWORLD_TEMPLATE_STAZIONE") != "1":
        return None
    if not _MODELLO_STAZIONE:
        from . import template as T
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "templates", FILE_STAZIONE)
        m = None
        if os.path.exists(p):
            try:
                m = T.carica(p)
                for z in RIGHE_BINARIO:
                    m.celle[:, 1:, z] = -1
            except Exception:
                m = None
        _MODELLO_STAZIONE.append(m)
    return _MODELLO_STAZIONE[0]


def quarti_stazione(asse: str, lato: int) -> int:
    """Di quanti quarti di giro si ruota il modello perche' il binario corra lungo `asse` e la
    sala stia dal lato `lato` (+1 / -1 di traverso)."""
    return {("x", 1): 0, ("x", -1): 2, ("z", 1): 3, ("z", -1): 1}[(asse, 1 if lato >= 0 else -1)]


def _punto_ruotato(p: tuple, dims: tuple, quarti: int) -> tuple:
    """Dove va a finire la cella (x, z) di un modello (dx, dz) ruotato come `Catalogo.celle`."""
    x, z = p
    dx, dz = dims
    for _ in range(quarti % 4):
        x, z = dz - 1 - z, x
        dx, dz = dz, dx
    return x, z


def posa_modello_stazione(out: np.ndarray, cat, ox: int, oz: int, y0: int, s: Sito,
                          h_c: np.ndarray, scrittore) -> None:
    """Posa la stazione del modello nel chunk (16, H, 16): `ox, oz` di MAPPA. Prima si prepara il
    terreno sotto l'ingombro (si scava dove e' piu' alto, si riempie di arenaria dove e' piu'
    basso), poi il modello, con il binario vero al posto di quello finto."""
    from . import template as T
    m = cat.modelli[0]
    q = quarti_stazione(s.extra.get("asse", "x"), s.extra.get("lato", 1))
    px, pz = _punto_ruotato(CENTRO_MODELLO, (m.dx, m.dz), q)
    x0, z0 = s.x - px, s.z - pz
    dx, dz = (m.dz, m.dx) if q % 2 else (m.dx, m.dz)
    H = out.shape[1]
    base = s.y - 1                                    # lo strato 0 del modello: sotto il binario
    aria = scrittore.id_aria
    pietra = scrittore.blocco("stone_bricks")
    for lx in range(max(0, x0 - ox), min(16, x0 + dx - ox)):
        for lz in range(max(0, z0 - oz), min(16, z0 + dz - oz)):
            suolo = int(h_c[lx, lz])                  # primo blocco libero sopra il terreno
            for y in range(base + 1, min(suolo, base + m.dy + 1)):
                if 1 <= y - y0 < H:
                    out[lx, y - y0, lz] = aria
            for y in range(suolo - 1, base):
                if 1 <= y - y0 < H:
                    out[lx, y - y0, lz] = pietra
    T.costruisci(out, y0, ox, oz, cat, 0, q, x0, z0, base)


def disegna_stazione(s: Sito) -> Disegno:
    if modello_stazione() is not None:
        d = Disegno()                 # tutto viene dal modello (`posa_modello_stazione`)
        d.carrelli = []
        return d
    return _disegna_stazione_a_blocchi(s)


def _disegna_stazione_a_blocchi(s: Sito) -> Disegno:
    """Il binario corre lungo `extra["asse"]` ("x" o "z") per il centro del sito. Dal lato -v
    (a nord / a ovest) c'e' la banchina con la sala d'attesa; dal lato +v un binario morto con la
    locomotiva, il tender e due carrelli. Coordinate locali: u lungo il binario, v di traverso."""
    d = Disegno()
    d.carrelli = []
    asse = s.extra.get("asse", "x")
    x, z, y = s.x, s.z, s.y            # y = il binario; la superficie della strada sta in y - 1

    def P(u, v):
        return (x + u, z + v) if asse == "x" else (x + v, z + u)

    def box(u0, v0, h0, u1, v1, h1, k, vuoto=False):
        (xa, za), (xb, zb) = P(u0, v0), P(u1, v1)
        d.b(xa, y + h0, za, xb, y + h1, zb, k, vuoto)

    def pt(u, v, h, k):
        box(u, v, h, u, v, h, k)

    ru = "rotaia:ns" if asse == "z" else "rotaia:ew"
    dietro = "east" if asse == "x" else "south"
    # spazio libero sopra tutto il sito
    box(-12, -10, 0, 12, 8, 9, "aria")
    # --- banchina su palafitte, raso la sede del binario
    box(-9, -4, -1, 9, -2, -1, "assi_ab")
    for u in range(-8, 9, 4):
        box(u, -4, -6, u, -4, -2, "tronco_ab", True)
        box(u, -2, -6, u, -2, -2, "tronco_ab", True)
    for u in range(-9, 10):
        if abs(u) > 1:                                            # la porta della sala resta libera
            pt(u, -4, 0, "recinto_ab")
    # --- sala d'attesa (u -6..6, v -9..-5)
    box(-6, -9, -1, 6, -5, -1, "assi_ab")
    box(-6, -9, 0, 6, -5, 4, "assi_ab")
    box(-5, -8, 0, 5, -6, 3, "aria")
    box(-7, -10, 5, 7, -4, 5, "lastra_ab")
    for u in (-6, 6):
        for v in (-9, -5):
            box(u, v, 0, u, v, 4, "tronco_ab_s")
    box(-1, -5, 0, 1, -5, 2, "aria")                             # la porta verso la banchina
    for u in (-4, 4):
        pt(u, -5, 2, "vetro")
        pt(u, -9, 2, "vetro")
    pt(0, -7, 4, "lanterna_app")
    box(-4, -8, 0, -3, -8, 0, "barile")
    pt(4, -8, 0, "banco")
    fx, fz = P(1, -8)                                              # il forziere dei bagagli, accanto ai barili
    d.forziere(fx, y, fz, "stazione_bagagli", "south" if asse == "x" else "east")
    # --- tettoia sopra la banchina
    box(-9, -4, 4, 9, -2, 4, "lastra_ab")
    for u in (-9, -4, 4, 9):
        box(u, -4, 1, u, -4, 3, "recinto_ab")
        pt(u, -3, 3, "lanterna_app")
    # --- binario morto con la locomotiva
    box(-11, 5, 0, 12, 5, 0, "aria")
    for u in range(-11, 13):
        pt(u, 5, 0, ru)
    box(-11, 5, -1, 12, 5, -1, "assi_ab", True)
    pt(-12, 5, 0, "tronco_ab_s")                                  # il respingente
    pt(-12, 5, 1, "lanterna")
    # locomotiva: u -9..0, v 4..6 (asse del binario v = 5)
    box(-9, 4, 1, -1, 6, 3, "carbone")                            # caldaia
    box(-9, 4, 2, -1, 6, 2, "ferro")                              # fascia di ferro
    box(-9, 5, 4, -1, 5, 4, "ferro")                              # cupola superiore
    box(-8, 5, 4, -8, 5, 7, "carbone")                            # ciminiera
    pt(-8, 5, 8, "fuoco")                                         # il fumo
    pt(-9, 5, 2, "lanterna")                                      # il faro
    for u in (-7, -5, -3, 0, 2):                                  # le ruote
        pt(u, 3, 0, "ferro")
        pt(u, 7, 0, "ferro")
    box(-10, 4, 0, -10, 6, 0, f"scala_ab:{dietro}")               # il cacciapietre
    box(0, 4, 1, 3, 6, 4, "assi_ab")                              # cabina
    box(1, 5, 1, 2, 5, 3, "aria")
    box(0, 4, 5, 3, 6, 5, "lastra_ab")
    for v in (4, 6):
        pt(1, v, 2, "vetro")
        pt(2, v, 2, "vetro")
    pt(1, 5, 3, "lanterna_app")
    box(4, 4, 1, 7, 6, 2, "assi_ab")                              # il tender: cassone d'assi (concept)
    box(5, 5, 2, 6, 5, 3, "carbone")                              # col carbone a mucchio
    pt(5, 5, 4, "carbone")
    for v in (3, 7):                                              # il pianale a fianco della caldaia
        box(-8, v, 1, -1, v, 1, "lastra_ab")
    # due carrelli attaccati dietro
    for u in (10, 12):
        px, pz = P(u, 5)
        d.carrelli.append((px, y, pz))
    return d


# --- 10. Mulino a vento ---------------------------------------------------------

def disegna_mulino(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 6, 18, 4)
    d.b(x - 3, y, z - 3, x + 3, y, z + 3, "ciottoli")
    d.b(x - 2, y + 1, z - 2, x + 2, y + 11, z + 2, "mattoni")
    d.b(x - 1, y + 1, z - 1, x + 1, y + 11, z + 1, "aria")
    d.b(x - 3, y + 12, z - 3, x + 3, y + 12, z + 3, "assi_ds")             # il tetto a gradoni, sopra il muro
    d.b(x - 2, y + 13, z - 2, x + 2, y + 13, z + 2, "assi_ds")
    d.b(x - 1, y + 14, z - 1, x + 1, y + 14, z + 1, "assi_ds")
    d.p(x, y + 15, z, "lastra_ds")
    d.b(x - 1, y + 1, z + 1, x - 1, y + 11, z + 1, "pioli:north")
    d.b(x, y + 1, z + 2, x, y + 2, z + 2, "aria")                          # la porta, a sud
    d.b(x - 1, y + 5, z - 2, x + 1, y + 6, z - 2, "vetro")
    # il concept (docs/concept/mulino_vento): due balconate d'ispezione di lastre di quercia scura con la ringhiera,
    # l'apice del tetto, l'ingresso con la tettoia e i gradini, i covoni, i barili e il carretto sulla rotaia
    for yb in (y + 5, y + 9):
        d.b(x - 3, yb, z - 3, x + 3, yb, z + 3, "lastra_ds")
        d.b(x - 3, yb + 1, z - 3, x - 3, yb + 1, z + 3, "recinto")
        d.b(x + 3, yb + 1, z - 3, x + 3, yb + 1, z + 3, "recinto")
        d.b(x - 3, yb + 1, z + 3, x + 3, yb + 1, z + 3, "recinto")
    d.p(x, y + 16, z, "tronco")                                             # la punta del tetto
    d.b(x - 1, y + 3, z + 3, x + 1, y + 3, z + 4, "lastra_ds")              # la tettoia sopra la porta
    for dy in (0, 1, 2):                                                     # i pali della tettoia: dal suolo
        d.p(x - 1, y + dy, z + 4, "recinto")
        d.p(x + 1, y + dy, z + 4, "recinto")
    d.p(x, y, z + 4, "scala_pietra:north")                                  # il gradino dal suolo alla base
    for dx, dz, dy in ((4, 2, 0), (4, 3, 0), (5, 2, 0), (4, 2, 1), (5, 3, 0)):      # a terra, fuori dalla base
        d.p(x + dx, y + dy, z + dz, "fieno")                                  # i covoni
    d.p(x - 4, y, z + 3, "barile")
    d.p(x - 4, y, z + 4, "barile")
    d.b(x + 2, y, z + 5, x + 6, y, z + 5, "rotaia:ew")                       # la rotaia del carretto
    # le pale, sul lato nord: un albero di tronco esce dalla parete oltre il tetto, e li' gira la croce di
    # staccionata con 4 vele a girante, tutte staccate dallo spiovente (il tetto arriva a z - 3)
    cy = y + 8
    zp = z - 5                                                                  # il piano delle pale
    d.b(x, cy, z - 3, x, cy, zp, "albero_z")                                    # l'albero: un tronco dalla parete al mozzo
    d.b(x - 6, cy, zp, x + 6, cy, zp, "recinto")                                # croce bilanciata, raggio 6
    d.b(x, cy - 6, zp, x, cy + 6, zp, "recinto")
    # 4 vele a girante asimmetrica per l'effetto di rotazione aerodinamica
    d.b(x + 1, cy + 1, zp - 1, x + 1, cy + 6, zp - 1, "lana")                   # pala alta (vela a destra)
    d.b(x + 1, cy - 1, zp - 1, x + 6, cy - 1, zp - 1, "lana")                   # pala destra (vela sotto)
    d.b(x - 1, cy - 6, zp - 1, x - 1, cy - 1, zp - 1, "lana")                   # pala bassa (vela a sinistra)
    d.b(x - 6, cy + 1, zp - 1, x - 1, cy + 1, zp - 1, "lana")                  # pala sinistra (vela sopra)
    # il traliccio delle vele: una seconda fila di staccionata accanto al braccio, sullo stesso piano
    d.b(x + 1, cy + 1, zp, x + 1, cy + 6, zp, "recinto")
    d.b(x + 1, cy - 2, zp, x + 6, cy - 2, zp, "recinto")
    d.b(x - 1, cy - 6, zp, x - 1, cy - 1, zp, "recinto")
    d.b(x - 6, cy + 2, zp, x - 1, cy + 2, zp, "recinto")
    # dentro: sacchi di grano e il forziere del mugnaio
    d.p(x - 1, y + 1, z - 1, "fieno")
    d.p(x + 1, y + 1, z - 1, "barile")
    d.forziere(x + 1, y + 1, z + 1, "mulino", "west")
    d.p(x, y + 8, z, "lanterna_app")
    return d


# --- 11. Museo ----------------------------------------------------------------------

def disegna_museo(s: Sito) -> Disegno:
    d = Disegno()
    x, z, y = s.x, s.z, s.y
    _spazio(d, s, 8, 8, 4)
    d.b(x - 7, y, z - 5, x + 7, y, z + 5, "arenaria_s")
    d.b(x - 7, y + 1, z - 5, x + 7, y + 5, z + 5, "arenaria")
    d.b(x - 6, y + 1, z - 4, x + 6, y + 4, z + 4, "aria")
    d.b(x - 8, y + 6, z - 6, x + 8, y + 6, z + 6, "arenaria_s")
    d.b(x - 7, y + 5, z - 5, x + 7, y + 5, z + 5, "arenaria_s")
    d.b(x - 1, y + 1, z + 5, x + 1, y + 3, z + 5, "aria")                       # ingresso a sud
    for dx in (-5, -3, 3, 5):                                                    # teche
        d.p(x + dx, y + 1, z - 3, "vetro")
        d.p(x + dx, y + 2, z - 3, "libreria")
    d.b(x - 6, y + 1, z - 4, x + 6, y + 1, z - 4, "libreria")
    d.b(x - 6, y + 2, z - 4, x + 6, y + 2, z - 4, "libreria")
    d.b(x - 2, y + 1, z, x + 2, y + 1, z, "tappeto")
    d.p(x, y + 4, z, "lanterna_app")
    d.p(x - 4, y + 4, z, "lanterna_app")
    d.p(x + 4, y + 4, z, "lanterna_app")
    d.p(x, y + 1, z - 2, "leggio:south")
    d.forziere(x - 6, y + 1, z + 3, "museo", "east")
    return d


# --------------------------------------------------------------------------
# Tipi e pianificazione
# --------------------------------------------------------------------------

@dataclass
class Contesto:
    cls: np.ndarray
    h: np.ndarray
    mare: int
    evita: np.ndarray | None
    citta: list


def _rilievo(h: np.ndarray, r: int) -> np.ndarray:
    from scipy.ndimage import maximum_filter, minimum_filter
    return maximum_filter(h, size=2 * r + 1) - minimum_filter(h, size=2 * r + 1)


def _bordo(m: np.ndarray, r: int) -> np.ndarray:
    m = m.copy()
    m[:r + 2, :] = False
    m[-(r + 2):, :] = False
    m[:, :r + 2] = False
    m[:, -(r + 2):] = False
    return m


def _m_strega(c: Contesto) -> np.ndarray:
    from scipy.ndimage import distance_transform_edt
    acqua = np.isin(c.cls, M.ACQUA)
    vicino = distance_transform_edt(~acqua) <= 16
    ok = (c.cls == M.FORESTA) & vicino & (_rilievo(c.h, 7) <= 3) & (c.h > c.mare + 1)
    return ok


def _m_sommersa(c: Contesto) -> np.ndarray:
    from scipy.ndimage import distance_transform_edt, maximum_filter
    marino = np.isin(c.cls, M.MARINO)
    costa = distance_transform_edt(marino)
    ok = (marino & (costa >= 30) & (maximum_filter(c.h, size=31) <= c.mare - 10)
          & (_rilievo(c.h, 12) <= 4) & (c.h >= c.mare - 30))
    return ok


def _m_fondale(prof_min: int, prof_max: int, costa_min: int, r: int, tol: int):
    """Il fondale del mare aperto: lontano dalla costa, piatto, fra `prof_min` e `prof_max` sotto il pelo."""
    def f(c: Contesto) -> np.ndarray:
        from scipy.ndimage import distance_transform_edt
        marino = np.isin(c.cls, M.MARINO)
        costa = distance_transform_edt(marino)
        return (marino & (costa >= costa_min) & (c.h <= c.mare - prof_min) & (c.h >= c.mare - prof_max)
                & (_rilievo(c.h, r) <= tol))
    return f


def _m_segnale(c: Contesto) -> np.ndarray:
    from scipy.ndimage import distance_transform_edt
    marino = np.isin(c.cls, M.MARINO)
    d = distance_transform_edt(~marino)
    terra = ~np.isin(c.cls, M.ACQUA)
    return terra & (d >= 3) & (d <= 7) & (_rilievo(c.h, 4) <= 2) & (c.h >= c.mare + 2)


def _m_piatto(classi, r, tol, quota_min=3):
    def f(c: Contesto) -> np.ndarray:
        return np.isin(c.cls, classi) & (_rilievo(c.h, r) <= tol) & (c.h >= c.mare + quota_min)
    return f


def _m_grotta(c: Contesto) -> np.ndarray:
    return np.isin(c.cls, (M.FORESTA, M.MONTAGNA, M.PRATERIA, M.PIANURA)) & (c.h >= c.mare + 14) \
        & (_rilievo(c.h, 3) <= 5)


def _m_pesca(c: Contesto) -> np.ndarray:
    from scipy.ndimage import distance_transform_edt
    acqua = np.isin(c.cls, M.ACQUA)
    d = distance_transform_edt(~acqua)
    terra = ~acqua
    return terra & (d >= 3) & (d <= 6) & (_rilievo(c.h, 5) <= 2) & (c.h >= c.mare + 1)


NOMI = {
    "strega": ("Capanna di {}", NOMI_STREGHE),
    "sommersa": ("Rovina sommersa {}", ("del Tridente", "dell'Anziano", "di Conchiglia", "dei Sospiri")),
    "segnale": ("Torre di segnalazione {}", ("del Gabbiano", "della Nebbia", "dello Scoglio", "del Vento", "di Punta Alta")),
    "labirinto": ("Labirinto {}", ("dei Rovi", "di Verdemuro", "del Giardiniere", "delle Mille Svolte")),
    "arena": ("Arena di {}", None),
    "santuario": ("Santuario {}", ("della Quiete", "del Viandante", "delle Candele", "dei Pellegrini",
                                    "della Luce", "del Silenzio", "della Sorgente")),
    "grotta": ("Grotta {}", ("dei Cristalli", "dell'Ametista", "del Lago Nascosto", "delle Gemme")),
    "pesca": ("Capanno {}", ("dei Pescatori", "di Riva Calma", "della Barca Rossa", "dell'Anguilla")),
    "radura": ("Radura {}", ("dei Funghi Giganti", "delle Lucciole", "del Cappello Rosso")),
    "museo": ("Museo {}", ("delle Meraviglie", "del Viandante")),
    "stazione": ("Stazione {}", ("Centrale",)),
    "mulino": ("Mulino {}", ("del Vento", "della Piana", "di Spighe", "del Mugnaio", "Alto")),
    "piramide": ("Piramide {}", ("del Faraone Dimenticato", "delle Sabbie", "del Sole Nero", "di Amenhotep",
                                 "dei Mille Scarabei")),
    "tempio_giungla": ("Tempio {}", ("dell'Idolo Verde", "delle Mille Liane", "del Sole Spezzato",
                                     "di Xibalba", "dei Guardiani Muti")),
    "relitto": ("Relitto {}", ("della Tempesta", "del Galeone Nero", "della Sirena Spezzata", "dell'Ultimo Viaggio",
                               "di Capitan Sale", "del Corno d'Oro")),
    "rovine_sommerse": ("Rovine sommerse {}", ("di Talassa", "dei Pesci d'Argento", "dell'Antica Marea",
                                                "di Nereo", "delle Conchiglie Mute")),
    "stonehenge": ("Cerchio {}", ("dei Giganti", "del Solstizio", "dei Druidi", "delle Pietre Cantanti",
                                  "di Avalon")),
    "casa_fungo": ("Casa fungo {}", ("del Sottobosco", "dell'Erborista", "dei Pois Bianchi", "della Strega Buona",
                                      "del Cappello Rosso", "delle Rugiade")),
    "casa_albero": ("Casa sull'albero {}", ("del Gufo", "dello Scoiattolo", "della Quercia Antica", "del Bosco Alto",
                                              "di Foglia Verde")),
    "fattoria": ("Fattoria {}", ("del Grano", "Campo Dorato", "dei Tre Fienili", "della Piana", "del Ruscello",
                                  "di Aia Vecchia")),
    "maniero": ("Maniero {}", ("del Colle", "di Pietraforte", "dei Venti", "di Torrealta", "del Vecchio Signore",
                                "di Rocca Chiara")),
}

TIPI: dict[str, dict] = {
    "strega":    {"mezzo": 8, "celle_per": 450_000, "maschera": _m_strega, "disegno": disegna_strega,
                  "nota": "capanna su palafitte, una strega e il suo bottino"},
    "sommersa":  {"mezzo": 9, "celle_per": 380_000, "maschera": _m_sommersa, "disegno": disegna_sommersa,
                  "nota": "tempio sul fondo del mare: guardiani e un Guardiano Anziano"},
    "segnale":   {"mezzo": 5, "celle_per": 300_000, "maschera": _m_segnale, "disegno": disegna_segnale,
                  "nota": "torre sulla costa con un predone e un forziere"},
    "labirinto": {"mezzo": 10, "celle_per": 420_000,
                  "maschera": _m_piatto((M.PIANURA, M.PRATERIA), 10, 2), "disegno": disegna_labirinto,
                  "nota": "labirinto di siepi: il tesoro e' nel mezzo"},
    "arena":     {"mezzo": 14, "celle_per": 500_000,
                  "maschera": _m_piatto((M.MONTAGNA, M.FORESTA, M.PRATERIA), 14, 6, 12),
                  "disegno": disegna_arena, "nota": "un devastatore a guardia di un tesoro"},
    "santuario": {"mezzo": 6, "celle_per": 200_000,
                  "maschera": _m_piatto((M.PIANURA, M.PRATERIA, M.FORESTA, M.DESERTO), 4, 2),
                  "disegno": disegna_santuario, "nota": "un altare con un forziere di pellegrini"},
    "grotta":    {"mezzo": 16, "celle_per": 480_000, "maschera": _m_grotta, "disegno": disegna_grotta,
                  "nota": "caverna di ametista con un lago, si entra dal pozzo con la scala"},
    "pesca":     {"mezzo": 8, "celle_per": 350_000, "maschera": _m_pesca, "disegno": disegna_pesca,
                  "nota": "capanno con molo"},
    "radura":    {"mezzo": 9, "celle_per": 400_000,
                  "maschera": _m_piatto((M.FORESTA,), 8, 3), "disegno": disegna_radura,
                  "nota": "funghi giganti e un forziere nascosto"},
    "mulino":    {"mezzo": 8, "celle_per": 330_000,
                  "maschera": _m_piatto((M.PIANURA, M.PRATERIA), 6, 2), "disegno": disegna_mulino,
                  "nota": "mulino a vento, con le pale rivolte a nord"},
    "stazione":  {"mezzo": 18, "celle_per": 0, "maschera": None, "disegno": disegna_stazione,
                  "nota": "stazione di legno con la locomotiva a vapore sul binario morto"},
    "piramide": {"mezzo": 12, "celle_per": 700_000, "maschera": _m_piatto((M.DESERTO,), 12, 3),
                 "disegno": disegna_piramide, "nota": "piramide del deserto con trappole, scheletri e una cripta"},
    "tempio_giungla": {"mezzo": 12, "celle_per": 650_000, "maschera": _m_piatto((M.FORESTA,), 12, 4),
                       "disegno": disegna_tempio_giungla,
                       "nota": "tempio a gradoni nella giungla, con trappole di frecce, un enigma a leve e un tesoro"},
    "relitto": {"mezzo": 12, "celle_per": 600_000, "maschera": _m_fondale(15, 45, 20, 12, 3),
                "disegno": disegna_relitto, "nota": "galeone affondato spezzato in due, tre forzieri e annegati"},
    "rovine_sommerse": {"mezzo": 10, "celle_per": 650_000, "maschera": _m_fondale(13, 40, 25, 10, 3),
                        "disegno": disegna_rovine_sommerse,
                        "nota": "borgo sommerso: padiglione, edicola e portico, tre forzieri e annegati"},
    "stonehenge": {"mezzo": 13, "celle_per": 900_000, "maschera": _m_piatto((M.PIANURA, M.PRATERIA), 13, 2),
                   "disegno": disegna_stonehenge,
                   "nota": "grande santuario megalitico con un altare e una camera druidica con due forzieri"},
    "casa_fungo": {"mezzo": 7, "celle_per": 420_000, "maschera": _m_piatto((M.FORESTA,), 7, 3),
                   "disegno": disegna_casa_fungo, "nota": "casa fungo abitabile nel bosco, su due piani"},
    "casa_albero": {"mezzo": 6, "celle_per": 380_000, "maschera": _m_piatto((M.FORESTA,), 6, 3),
                    "disegno": disegna_casa_albero, "nota": "casa sull'albero nel bosco"},
    "fattoria":  {"mezzo": 8, "celle_per": 420_000, "maschera": _m_piatto((M.PIANURA, M.PRATERIA), 8, 2),
                  "disegno": disegna_fattoria, "nota": "fattoria con fienile, paddock e orto"},
    "maniero":   {"mezzo": 7, "celle_per": 520_000, "maschera": _m_piatto((M.PRATERIA, M.MONTAGNA), 7, 3, 12),
                  "disegno": disegna_maniero, "nota": "maniero rurale fortificato sul colle"},
    "museo":     {"mezzo": 9, "celle_per": 0, "maschera": None, "disegno": disegna_museo,
                  "nota": "una sala con teche e uno scrigno; il curatore compra i reperti"},
}


# Tipi di sito che non si pianificano piu' (il disegno resta nel codice): il santuario dei pellegrini era un
# padiglione di pietra aperto in mezzo al prato, senza senso, e con lui la catena di libri dei pellegrini.
TIPI_SPENTI: frozenset = frozenset()


def pianifica(cls: np.ndarray, h: np.ndarray, livello_mare: int = 62,
              evita: np.ndarray | None = None, citta: list | None = None,
              densita: float = 1.0, seed: int = 0, tipi_spenti: frozenset | None = None) -> list[Sito]:
    H, W = cls.shape
    if densita <= 0:
        return []
    spenti = TIPI_SPENTI if tipi_spenti is None else tipi_spenti
    c = Contesto(cls=cls, h=h, mare=livello_mare, evita=evita, citta=citta or [])
    rng = np.random.default_rng(seed + 7070)
    fuori: list[Sito] = []
    usati: dict[str, set] = {}
    from scipy.ndimage import binary_dilation
    occ = evita.copy() if evita is not None else np.zeros((H, W), bool)
    for tipo, spec in TIPI.items():
        r = spec["mezzo"]
        if spec["maschera"] is None or tipo in spenti:
            continue
        quanti = int(max(1 if H * W >= 250_000 else 0, round(H * W / spec["celle_per"] * densita)))
        if quanti <= 0:
            continue
        ok = _bordo(spec["maschera"](c), r + 4) & ~binary_dilation(occ, iterations=r + 2)
        zz, xx = np.nonzero(ok)
        if zz.size == 0:
            continue
        presi = 0
        for k in rng.permutation(zz.size)[:6000]:
            x, z = int(xx[k]), int(zz[k])
            if any((x - s.x) ** 2 + (z - s.z) ** 2 < (r + s.mezzo + 40) ** 2 for s in fuori):
                continue
            y = int(np.median(h[z - 2:z + 3, x - 2:x + 3]))
            s = Sito(tipo=tipo, x=x, z=z, y=y, seme=int(rng.integers(0, 2 ** 31 - 1)))
            if tipo == "grotta":
                s.extra["fondo"] = max(int(livello_mare) - 18, y - 30)
            s.nome = _nome(tipo, rng, usati)
            fuori.append(s)
            occ[max(0, z - r - 1):z + r + 2, max(0, x - r - 1):x + r + 2] = True
            presi += 1
            if presi >= quanti:
                break
    # il museo sta vicino alla citta' piu' grande, a 40-70 blocchi dal centro
    if citta and densita > 0:
        s = _museo(c, rng, occ, fuori, usati)
        if s is not None:
            fuori.append(s)
    return fuori


def _nome(tipo: str, rng: np.random.Generator, usati: dict) -> str:
    fmt, lista = NOMI[tipo]
    if lista is None:
        lista = ARENE
    ok = [n for n in lista if n not in usati.setdefault(tipo, set())] or list(lista)
    n = ok[int(rng.integers(0, len(ok)))]
    usati[tipo].add(n)
    return fmt.format(n)


def _museo(c: Contesto, rng, occ, fuori, usati) -> Sito | None:
    H, W = c.cls.shape
    grandi = sorted(c.citta, key=lambda q: -getattr(q, "raggio", 0))
    for q in grandi[:3]:
        for _ in range(80):
            a = float(rng.random() * 2 * np.pi)
            d = float(rng.integers(getattr(q, "raggio", 20) + 12, getattr(q, "raggio", 20) + 40))
            x, z = int(q.x + np.cos(a) * d), int(q.z + np.sin(a) * d)
            r = TIPI["museo"]["mezzo"]
            if not (r + 8 < x < W - r - 8 and r + 8 < z < H - r - 8):
                continue
            if occ[z - r:z + r + 1, x - r:x + r + 1].any():
                continue
            if np.isin(c.cls[z - r:z + r + 1, x - r:x + r + 1], M.ACQUA).any():
                continue
            zona = c.h[z - r:z + r + 1, x - r:x + r + 1]
            if int(zona.max() - zona.min()) > 3 or int(zona.min()) < c.mare + 2:
                continue
            y = int(np.median(zona))
            s = Sito("museo", x, z, y, seme=int(rng.integers(0, 2 ** 31 - 1)))
            s.nome = _nome("museo", rng, usati)
            return s
    return None


def maschera(siti: list[Sito], forma: tuple[int, int], margine: int = 2) -> np.ndarray:
    occ = np.zeros(forma, bool)
    for s in siti:
        r = s.mezzo + margine
        occ[max(0, s.z - r):s.z + r + 1, max(0, s.x - r):s.x + r + 1] = True
    return occ


def indice_per_chunk(siti: list[Sito], passo: int = 16) -> dict:
    fuori: dict[tuple[int, int], list[int]] = {}
    for i, s in enumerate(siti):
        x0, z0, x1, z1 = s.bbox()
        for cz in range(z0 // passo, z1 // passo + 1):
            for cx in range(x0 // passo, x1 // passo + 1):
                fuori.setdefault((cx, cz), []).append(i)
    return fuori


# --------------------------------------------------------------------------
# Posa
# --------------------------------------------------------------------------

def disegna(s: Sito) -> Disegno:
    return TIPI[s.tipo]["disegno"](s)


def _applica(out: np.ndarray, tav: Tavolozza, ox: int, oz: int, y0: int, meta: int, p: tuple) -> None:
    H = out.shape[1]
    if p[0] == "B":
        _, x0, ya, z0, x1, yb, z1, k, vuoto = p
        a0, a1 = max(x0 - meta, ox), min(x1 - meta, ox + 15)
        b0, b1 = max(z0 - meta, oz), min(z1 - meta, oz + 15)
        if a0 > a1 or b0 > b1:
            return
        ya, yb = max(1, ya - y0), min(H - 1, yb - y0)
        if ya > yb:
            return
        sub = out[a0 - ox:a1 - ox + 1, ya:yb + 1, b0 - oz:b1 - oz + 1]
        if vuoto:
            libero = (sub == tav.aria) | (sub == tav.acqua)
            sub[libero] = tav.id[k]
        else:
            sub[...] = tav.id[k]
        return
    _, cx, cy, cz, rx, ry, rz, k, vuoto = p
    x0, x1 = max(int(cx - rx) - meta, ox), min(int(cx + rx) - meta, ox + 15)
    z0, z1 = max(int(cz - rz) - meta, oz), min(int(cz + rz) - meta, oz + 15)
    if x0 > x1 or z0 > z1:
        return
    ya, yb = max(1, int(cy - ry) - y0), min(H - 1, int(cy + ry) - y0)
    if ya > yb:
        return
    xs = (np.arange(x0, x1 + 1) + meta - cx)[:, None, None] / rx
    ys = (np.arange(ya, yb + 1) + y0 - cy)[None, :, None] / ry
    zs = (np.arange(z0, z1 + 1) + meta - cz)[None, None, :] / rz
    dentro = xs ** 2 + ys ** 2 + zs ** 2 <= 1.0
    sub = out[x0 - ox:x1 - ox + 1, ya:yb + 1, z0 - oz:z1 - oz + 1]
    if vuoto:
        dentro = dentro & ((sub == tav.aria) | (sub == tav.acqua))
    sub[dentro] = tav.id[k]


def posa(out: np.ndarray, tav: Tavolozza, ox: int, oz: int, y0: int, siti: list[Sito],
         quali: list[int], meta: int = 0) -> None:
    """Disegna i siti nel chunk (16, H, 16). I forzieri dentro il chunk vanno in `tav.bauli`
    in coordinate di MAPPA, come per le altre strutture."""
    for i in quali:
        s = siti[i]
        d = tav.cache.get(i)
        if d is None:
            d = tav.cache[i] = disegna(s)
        for p in d.prim:
            _applica(out, tav, ox, oz, y0, meta, p)
        for (x, y, z, tipo) in d.forzieri:
            if 0 <= x - meta - ox < 16 and 0 <= z - meta - oz < 16:
                tav.bauli.append((x, y, z, tipo))


def entita_blocco(siti: list[Sito], ox: int, oz: int, meta: int) -> list:
    from .dungeon import be_dispenser, be_spawner
    fuori = []
    for s in siti:
        for (x, y, z) in getattr(disegna(s), "distributori", ()):
            if ox <= x - meta < ox + 16 and oz <= z - meta < oz + 16:
                fuori.append(be_dispenser(x - meta, y, z - meta))
        for (x, y, z, mob) in disegna(s).spawner:
            if ox <= x - meta < ox + 16 and oz <= z - meta < oz + 16:
                fuori.append(be_spawner(x - meta, y, z - meta, mob))
    return fuori


def creature(siti: list[Sito], trofei: dict | None = None) -> list:
    """Le creature di tutti i siti, in coordinate di MAPPA (il motore le sposta). Il capo di un
    sito porta il trofeo di un incarico, se ce n'e' uno: `trofei` {(x, z) del sito: oggetto}."""
    fuori = []
    for s in siti:
        for c in disegna(s).creature:
            if c.capo and trofei and (s.x, s.z) in trofei:
                c.trofeo = trofei[(s.x, s.z)]
            fuori.append(c)
    return fuori


def carrelli(siti: list[Sito], meta: int) -> list:
    """I carrelli attaccati ai treni delle stazioni, in coordinate di GIOCO."""
    from .miniere import Carrello
    fuori = []
    for i, s in enumerate(siti):
        for k, (x, y, z) in enumerate(getattr(disegna(s), "carrelli", ())):
            fuori.append(Carrello(x=x - meta + 0.5, y=float(y) + 0.1, z=z - meta + 0.5,
                                  seme=s.seme + k * 31 + 5))
    return fuori


def forziere_principale(s: Sito, meta: int) -> tuple:
    """(x, y, z) di GIOCO del forziere del tesoro (il primo del disegno)."""
    x, y, z, _ = disegna(s).forzieri[0]
    return (x - meta, y, z - meta)


def ha_capo(s: Sito) -> bool:
    return any(c.capo for c in disegna(s).creature)


def libri_pellegrini(siti: list[Sito], meta: int) -> dict:
    """Il SENTIERO DEI PELLEGRINI: ogni santuario ha nel forziere un libro che indica il piu'
    vicino fra quelli non ancora visitati, in coordinate di GIOCO {posizione del forziere: Libro}."""
    from .luoghi import Libro, Luogo, _passi
    sant = [s for s in siti if s.tipo == "santuario"]
    if len(sant) < 2:
        return {}
    corrente = min(sant, key=lambda s: (s.x - meta) ** 2 + (s.z - meta) ** 2)   # parte dal piu' centrale
    resto = [s for s in sant if s is not corrente]
    ordine = [corrente]
    while resto:
        prossimo = min(resto, key=lambda s: (s.x - corrente.x) ** 2 + (s.z - corrente.z) ** 2)
        resto.remove(prossimo)
        ordine.append(prossimo)
        corrente = prossimo
    fuori = {}

    def luogo(s):
        return Luogo(s.nome, "santuario", s.x - meta, s.z - meta, s.y)

    for i, s in enumerate(ordine):
        pos = (s.x - meta, s.y + 1, s.z - 1 - meta)
        titolo = f"Pellegrini, tappa {i + 1}/{len(ordine)}"
        if i + 1 < len(ordine):
            n = ordine[i + 1]
            fuori[pos] = Libro(titolo, "Un pellegrino",
                               (f"Hai trovato {s.nome}. Riposa, bevi e prendi cio' che serve.",
                                f"La strada continua: {_passi(luogo(s), luogo(n))} sorge {n.nome}."))
        else:
            fuori[pos] = Libro(titolo, "Un pellegrino",
                               (f"Questo e' {s.nome}, l'ultima tappa del sentiero.",
                                "Chi arriva fin qui ha camminato abbastanza: il resto e' tuo."))
    return fuori


def luoghi(siti: list[Sito], meta: int) -> list:
    from .luoghi import Luogo
    return [Luogo(s.nome, s.tipo, s.x - meta, s.z - meta, s.y,
                  nota=TIPI[s.tipo]["nota"]) for s in siti]
