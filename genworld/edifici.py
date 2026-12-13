"""Edifici parametrici.

Un edificio e' una funzione di pochi parametri - larghezza, profondita', piani,
palette, orientamento - non un modello copiato. Cosi' la varieta' e' infinita e
la coerenza col bioma viene gratis: capanna di tronchi in foresta, casa di
arenaria nel deserto, abete e pietra in montagna.

La PALAFITTA non e' una tipologia a parte ma un modificatore: si attiva quando
il sedime cade sull'acqua. Si piantano i pali dal fondale, si stende la
piattaforma, e da li' in su costruisce lo stesso identico generatore di casa,
che non sa nemmeno di stare sull'acqua. E' il pezzo di progetto piu' elegante
di tutto il programma: un villaggio lacustre viene fuori senza scrivere codice
per i villaggi lacustri.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

import numpy as np

from .mappa import (DESERTO, FORESTA, MONTAGNA, NEVE, PIANURA, PRATERIA,
                    SPIAGGIA)

NORD, EST, SUD, OVEST = range(4)
DIREZIONE = {NORD: "north", EST: "east", SUD: "south", OVEST: "west"}
OPPOSTO = {NORD: SUD, SUD: NORD, EST: OVEST, OVEST: EST}


@dataclass(frozen=True)
class Palette:
    """I materiali di uno stile costruttivo."""
    muro: tuple           # (nome, proprieta')
    telaio: tuple
    pavimento: tuple
    tetto: str            # materiale delle scale del tetto
    basamento: tuple
    legno: str            # materiale di porte, staccionate, botole
    muro_pt: tuple | None = None      # il muro del piano terra, se diverso da quello dei piani alti
    bordo_tetto: str | None = None    # le scale lungo la gronda, se di un materiale diverso dalla falda


def _planks(m): return ("planks", {"material": m})
def _log(m, stripped="false"): return ("log", {"axis": "y", "material": m, "stripped": stripped})


PALETTE = {
    "bosco": Palette(_planks("oak"), _log("oak"), _planks("oak"), "oak",
                     ("cobblestone", {}), "oak"),
    "montagna": Palette(("stone_bricks", {"variant": "normal"}), _log("spruce"),
                        _planks("spruce"), "spruce", ("cobblestone", {}), "spruce"),
    "deserto": Palette(("sandstone", {"variant": "normal"}), ("sandstone", {"variant": "normal"}),
                       _planks("birch"), "birch",
                       ("sandstone", {"variant": "normal"}), "birch"),
    "prato": Palette(_planks("oak"), _log("spruce"), _planks("spruce"), "spruce",
                     ("cobblestone", {}), "oak"),
    "savana": Palette(("mud_bricks", {}), _log("acacia", stripped="true"),
                      _planks("acacia"), "acacia", ("packed_mud", {}), "acacia"),
    "giungla": Palette(_planks("bamboo"), _log("jungle", stripped="true"),
                       _planks("bamboo"), "bamboo", _planks("jungle"), "bamboo"),
    "palude": Palette(_planks("mangrove"), _log("dark_oak"),
                      _planks("mangrove"), "dark_oak", ("mud_bricks", {}), "mangrove"),
    "nobile": Palette(("stone_bricks", {"variant": "normal"}), _log("dark_oak"),
                      _planks("spruce"), "deepslate_tile", ("polished_andesite", {}), "dark_oak"),
}

# Le tipologie che hanno un concept approvato (docs/concept/<tipo>/scheda.md) usano SEMPRE la palette
# del concept, qualunque sia lo stile del luogo: le varianti di bioma si aggiungono una per una, ognuna
# con la sua immagine e la sua scheda, mai come sostituzione automatica.
PALETTE["concept_rurale"] = Palette(_planks("spruce"), _log("spruce"), _planks("spruce"),
                                    "dark_oak", ("cobblestone", {}), "spruce")
PALETTE["concept_bottega"] = Palette(
    ("sandstone", {"variant": "smooth"}), _log("oak"), _planks("oak"), "deepslate_tile",
    ("stone_bricks", {"variant": "normal"}), "oak",
    muro_pt=("stone_bricks", {"variant": "normal"}), bordo_tetto="deepslate_brick")
PALETTE["concept_ranch"] = Palette(_planks("oak"), _log("oak"), _planks("oak"), "oak",
                                   ("cobblestone", {}), "oak", bordo_tetto="cobblestone")
PALETTE["concept_graticcio"] = Palette(
    ("calcite", {}), _log("dark_oak"), _planks("dark_oak"), "spruce", ("cobblestone", {}), "dark_oak",
    muro_pt=("cobblestone", {}), bordo_tetto="dark_oak")
PALETTE["concept_locanda"] = Palette(
    _planks("spruce"), _log("dark_oak"), _planks("spruce"), "dark_oak", ("cobblestone", {}), "spruce",
    muro_pt=("cobblestone", {}))
PALETTE["concept_fucina"] = Palette(
    ("stone_bricks", {"variant": "normal"}), _log("dark_oak"), _planks("dark_oak"), "deepslate_tile",
    ("cobblestone", {}), "dark_oak", bordo_tetto="deepslate_brick")
PALETTE["concept_patrizio"] = Palette(
    ("calcite", {}), _log("dark_oak"), ("stone_bricks", {"variant": "normal"}), "deepslate_tile",
    ("stone_bricks", {"variant": "normal"}), "dark_oak")
PALETTE["concept_baita"] = Palette(
    _planks("spruce"), _log("spruce"), _planks("spruce"), "spruce", ("cobblestone", {}), "spruce")
PALETTE["concept_deserto"] = Palette(
    ("sandstone", {"variant": "smooth"}), ("sandstone", {"variant": "cut"}), ("sandstone", {"variant": "smooth"}),
    "sandstone", ("sandstone", {}), "birch")
PALETTE["concept_savana"] = Palette(
    _planks("acacia"), _log("acacia"), _planks("acacia"), "acacia", ("packed_mud", {}), "acacia")
PALETTE["concept_pescatore"] = Palette(
    _planks("spruce"), _log("spruce"), _planks("spruce"), "spruce", _planks("spruce"), "spruce")
PALETTE["concept_palude"] = Palette(
    _planks("dark_oak"), _log("dark_oak"), _planks("dark_oak"), "dark_oak", ("mossy_cobblestone", {}), "dark_oak")
PALETTE_CONCEPT = {"palude": "concept_palude", "palude_capanno": "concept_palude",
                   "pescatore": "concept_pescatore", "pescatore_capanno": "concept_pescatore",
                   "savana": "concept_savana", "deserto": "concept_deserto", "baita": "concept_baita", "rurale": "concept_rurale", "bottega": "concept_bottega", "ranch": "concept_ranch",
                   "graticcio": "concept_graticcio", "locanda": "concept_locanda", "fucina": "concept_fucina",
                   "patrizio": "concept_patrizio"}


def stile_effettivo(ed) -> str:
    """Lo stile da cui prendere i materiali: quello del concept se la tipologia ne ha uno."""
    return PALETTE_CONCEPT.get(getattr(ed, "tipologia", ""), ed.stile)


TIPOLOGIE = (
    "rurale", "bottega", "ranch", "graticcio", "baita", "locanda",
    "deserto", "pescatore", "mulino", "patrizio", "savana", "giungla",
    "palude", "fucina", "fornaio",
)

PALETTE_PER_CLASSE = {
    FORESTA: "bosco", PRATERIA: "prato", PIANURA: "prato",
    MONTAGNA: "montagna", NEVE: "montagna",
    DESERTO: "deserto", SPIAGGIA: "deserto",
}

PALETTE_PER_BIOMA = {
    "savanna": "savana",
    "jungle": "giungla",
    "bamboo_jungle": "giungla",
    "sparse_jungle": "giungla",
    "mangrove_swamp": "palude",
    "swamp": "palude",
    "desert": "deserto",
    "badlands": "deserto",
    "taiga": "montagna",
    "snowy_taiga": "montagna",
    "giant_spruce_taiga": "montagna",
    "mountains": "montagna",
    "gravelly_mountains": "montagna",
    "snowy_slopes": "montagna",
    "frozen_peaks": "montagna",
    "jagged_peaks": "montagna",
    "stony_peaks": "montagna",
    "dark_forest": "bosco",
    "forest": "bosco",
    "birch_forest": "bosco",
    "plains": "prato",
    "sunflower_plains": "prato",
    "meadow": "prato",
    "snowy_tundra": "montagna",
}


# il lotto minimo della casa del fornaio (fornai.LUNGO, FONDO): (fronte, profondita')
LOTTO_FORNAIO = (11, 10)
# il lotto minimo del palazzo patrizio (palazzi.LUNGO, FONDO): (fronte, profondita')
LOTTO_PATRIZIO = (15, 13)
# il lotto minimo della casa a graticcio disegnata a mano (graticci.LOTTO_CASA): (fronte, profondita')
LOTTO_GRATICCIO = (16, 17)


def scegli_tipologia(mestiere: str = "", classe: int = -1, bioma: str | None = None,
                     piani: int = 1, larghezza: int = 8, profondita: int = 8,
                     palafitta: bool = False, in_citta: bool = False,
                     rng: np.random.Generator | None = None) -> str:
    """Sceglie la tipologia costruttiva procedurale ideale in base al contesto."""
    # 1. Mestieri dedicati
    if mestiere in ("fabbro", "armaiolo", "corazzaio"):
        return "fucina"
    if palafitta or mestiere == "pescatore":
        return "pescatore"

    # 2. Biomi caratteristici
    if bioma:
        b = bioma.lower()
        if "savanna" in b:
            return "savana"
        if "jungle" in b or "bamboo" in b:
            return "giungla"
        if "swamp" in b or "mangrove" in b:
            return "palude"
        if "desert" in b or "badlands" in b:
            return "deserto"
        if any(m in b for m in ("mountains", "taiga", "snow", "peaks")):
            return "baita"

    # 3. Macro-classi geografiche
    if classe in (DESERTO, SPIAGGIA):
        return "deserto"
    if classe in (MONTAGNA, NEVE):
        return "baita"

    # 4. Citta' murata densa
    if in_citta:
        # il palazzo di Alessio vuole 15 di fronte (`larghezza`) e 13 di profondita'; ha la sua altezza, non
        # guarda i `piani`; e' un edificio raro, non uno per ogni lotto grande, e non toglie posto alle botteghe
        if (not mestiere and larghezza >= LOTTO_PATRIZIO[0] and profondita >= LOTTO_PATRIZIO[1]
                and (rng is None or rng.random() < 0.4)):
            return "patrizio"
        if mestiere:
            return "bottega"
        # il fornaio (fornai.py: 11 di fronte x 10): uno ogni tanto, non in ogni lotto che lo regge
        if larghezza >= LOTTO_FORNAIO[0] and profondita >= LOTTO_FORNAIO[1] and rng is not None and rng.random() < 0.12:
            return "fornaio"
        # nei lotti grandi la casa a graticcio disegnata da Alessio (graticci.py: almeno 16 x 17)
        if min(larghezza, profondita) >= LOTTO_GRATICCIO[0] and max(larghezza, profondita) >= LOTTO_GRATICCIO[1]:
            return "graticcio"
        if piani >= 2:
            return "graticcio"
        return "bottega" if (rng and rng.random() < 0.4) else "graticcio"

    # 5. Villaggi aperti e borgate di campagna
    r = float(rng.random()) if rng is not None else 0.5
    if r < 0.25:
        return "ranch"
    if r < 0.45:
        return "mulino"
    if r < 0.60:
        return "locanda"
    if r < 0.70:
        return "fornaio"
    return "rurale"


@dataclass
class Edificio:
    """Un edificio pianificato, in coordinate della mappa."""
    x: int                 # angolo minimo
    z: int
    larghezza: int         # lungo x
    profondita: int        # lungo z
    base: int              # quota del pavimento
    piani: int = 1
    altezza_piano: int = 4
    porta: int = NORD
    stile: str = "prato"
    palafitta: bool = False
    fondale: int = 0       # quota del fondale, per i pali
    gronda: int = 1        # di quanto il tetto sporge oltre i muri
    mestiere: str = ""     # "" = abitazione, altrimenti bottega
    seme: int = 0
    villaggio: int = -1    # a quale insediamento appartiene (indice del sito)
    tipologia: str = "rurale"  # una delle 14 tipologie procedurali
    usa_template_concept: bool = False  # se True, posa il template esatto .nbt da templates/concept/ se disponibile
    # (x0, z0, x1, z1) di TUTTO quello che la casa posa, pozzo e bancarella compresi (vedi `ingombri.margini`)
    riserva: tuple | None = None

    @property
    def gronda_tetto(self) -> int:
        """Di quanto il tetto sporge oltre i muri. La baita del concept ha le falde che scendono fin quasi a terra
        (la gronda arriva a un blocco dal suolo): tre blocchi di sporgenza con la pendenza di 45 gradi."""
        return max(self.gronda, 3) if getattr(self, "tipologia", "") == "baita" else self.gronda

    @property
    def sbalzo(self) -> int:
        """Di quanto i piani alti sporgono dal piano terra, per lato: la bottega del concept ha il primo
        piano che aggetta su mensole. Allarga anche il tetto, che poggia sul piano alto."""
        return 1 if getattr(self, "tipologia", "") in ("bottega", "graticcio") and self.piani >= 2 else 0

    @property
    def x1(self) -> int: return self.x + self.larghezza
    @property
    def z1(self) -> int: return self.z + self.profondita
    @property
    def falde(self) -> int:
        """Quanti gradini di falda: il tetto e' a due acque, e la pendenza e'
        di un blocco per blocco - la sola che in Minecraft non lasci buchi.

        La campata deve essere DISPARI, altrimenti le due falde si incontrano
        su due file e il colmo non esiste: resta una scanalatura lunga quanto
        la casa. Quando viene pari si accorcia la gronda di un lato, che e'
        uno sfalsamento di un blocco che non si nota, al contrario del
        solco sul colmo, che si nota da lontano.
        """
        luce = min(self.larghezza, self.profondita)
        if getattr(self, "tipologia", "") in ("baita", "pescatore_capanno", "palude_capanno"):
            # la baita ha la porta sulla testata: il colmo corre perpendicolare alla facciata e le due falde
            # scendono sui fianchi, quindi la campata e' la larghezza del fronte
            luce = self.larghezza if self.porta in (NORD, SUD) else self.profondita
        celle = luce + 2 * self.sbalzo + 2 * self.gronda_tetto
        if celle % 2 == 0:
            celle -= 1
        return celle // 2 + 1

    @property
    def colmo(self) -> int:
        return self.base + self.piani * self.altezza_piano + self.falde

    def ingombro_tetto(self) -> tuple[int, int, int, int]:
        """Riquadro che il tetto occupa: i muri piu' la gronda.

        E' questo, non il sedime, l'ingombro vero di una casa vista
        dall'alto - ed e' quello che va tenuto libero quando se ne mette
        un'altra accanto.
        """
        if self.riserva is not None:
            return self.riserva
        g = self.gronda_tetto + self.sbalzo
        return (self.x - g, self.z - g, self.x1 + g, self.z1 + g)


class TavolozzaEdilizia:
    """Id dei blocchi da costruzione, risolti sul livello aperto."""

    def __init__(self, scrittore):
        s = scrittore
        self.aria = s.id_aria
        self._s = s
        self.blocco = {}
        for nome, p in PALETTE.items():
            self.blocco[(nome, "muro")] = s.blocco(p.muro[0], **p.muro[1])
            self.blocco[(nome, "telaio")] = s.blocco(p.telaio[0], **p.telaio[1])
            self.blocco[(nome, "pavimento")] = s.blocco(p.pavimento[0], **p.pavimento[1])
            self.blocco[(nome, "basamento")] = s.blocco(p.basamento[0], **p.basamento[1])
            self.blocco[(nome, "palo")] = s.blocco(
                "log", axis="y", material=p.legno, stripped="true")
            pt = p.muro_pt or p.muro
            self.blocco[(nome, "muro_pt")] = s.blocco(pt[0], **pt[1])
        self.vetro = s.blocco("glass_pane", north="false", south="false",
                              east="false", west="false")
        self.vetro_pieno = s.blocco("glass")
        self.torcia = s.blocco("torch", facing="up")

    def scala(self, materiale: str, verso: int, meta: str = "bottom") -> int:
        return self._s.blocco("stairs", facing=DIREZIONE[verso], half=meta,
                              material=materiale, shape="straight")

    def porta(self, materiale: str, verso: int, meta: str) -> int:
        return self._s.blocco("door", facing=DIREZIONE[verso], half=meta,
                              hinge="left", material=materiale,
                              open="false", powered="false")

    def b(self, nome: str, **proprieta: str) -> int:
        """Un blocco qualunque, per l'arredo."""
        return self._s.blocco(nome, **proprieta)

    def staccionata(self, materiale: str) -> int:
        return self._s.blocco("fence", material=materiale, north="false",
                              south="false", east="false", west="false")

    def cancello(self, materiale: str, verso: int) -> int:
        return self._s.blocco("fence_gate", material=materiale, facing=DIREZIONE[verso],
                              in_wall="false", open="false", powered="false")

    def botola(self, materiale: str, verso: int = NORD, meta: str = "bottom", aperta: bool = True) -> int:
        return self._s.blocco("trapdoor", material=materiale, facing=DIREZIONE[verso],
                              half=meta, open="true" if aperta else "false", powered="false")

    def trave(self, materiale: str, asse: str) -> int:
        """Un tronco COLTO DI TRAVERSO. E' mezzo mestiere del graticcio: il
        montante e' un tronco in piedi, il corrente e' lo stesso tronco
        sdraiato, e finche' erano tutti in piedi le facciate restavano
        quadretti di assi tutti uguali."""
        return self._s.blocco("log", axis=asse, material=materiale,
                              stripped="false")


# --------------------------------------------------------------------------
# Costruzione da Template Concept NBT (Voxel esatto da visualizzatore/concept)
# --------------------------------------------------------------------------

_CACHE_MODELLI_CONCEPT: dict[str, Any] = {}
_CACHE_CATALOGHI_CONCEPT: dict[tuple[int, str], Any] = {}


def costruisci_da_template_concept(out: np.ndarray, y0: int, ox: int, oz: int,
                                   ed: Edificio, tav: TavolozzaEdilizia,
                                   cartella_template: str = "templates/concept") -> bool:
    """Posa un modello esatto .nbt Structure Block se presente per la tipologia dell'edificio.

    Ritorna True se il template e' stato trovato e posato nel chunk, False altrimenti.
    """
    import os
    from . import template as TM

    tipo = getattr(ed, "tipologia", "rurale")
    percorso_nbt = os.path.join(cartella_template, f"{tipo}.nbt")
    if not os.path.isfile(percorso_nbt):
        return False

    if percorso_nbt not in _CACHE_MODELLI_CONCEPT:
        try:
            m = TM.carica(percorso_nbt)
            _CACHE_MODELLI_CONCEPT[percorso_nbt] = m
        except Exception as e:
            print(f"Errore caricamento template concept {percorso_nbt}: {e}")
            return False
    else:
        m = _CACHE_MODELLI_CONCEPT[percorso_nbt]

    chiave_cat = (id(tav._s), percorso_nbt)
    if chiave_cat not in _CACHE_CATALOGHI_CONCEPT:
        cat = TM.Catalogo([m], tav._s)
        _CACHE_CATALOGHI_CONCEPT[chiave_cat] = cat
    else:
        cat = _CACHE_CATALOGHI_CONCEPT[chiave_cat]

    porta_modello = m.porta if m.porta is not None else 0
    porta_ed = getattr(ed, "porta", NORD)
    quarti = (porta_ed - porta_modello) % 4

    ix, iz = m.ingombro(quarti)
    px = ed.x + (ed.larghezza - ix) // 2
    pz = ed.z + (ed.profondita - iz) // 2
    base_c = ed.base - m.affondo

    stile = stile_effettivo(ed)
    id_basamento = tav.blocco.get((stile, "basamento"), tav.aria)

    TM.fondazione(out, y0, ox, oz, cat, 0, quarti, px, pz, base_c,
                  id_basamento, tav.aria)
    TM.costruisci(out, y0, ox, oz, cat, 0, quarti, px, pz, base_c)
    return True


# --------------------------------------------------------------------------
# Costruzione
# --------------------------------------------------------------------------

def costruisci(out: np.ndarray, y0: int, ox: int, oz: int,
               ed: Edificio, tav: TavolozzaEdilizia) -> None:
    """Stampa un edificio dentro l'array di chunk (16, H, 16)."""
    usa_nbt = (getattr(ed, "usa_template_concept", False) or
               os.environ.get("GENWORLD_CONCEPT_NBT", "").strip().lower() in ("1", "true", "yes"))
    if usa_nbt:
        if costruisci_da_template_concept(out, y0, ox, oz, ed, tav):
            return

    H = out.shape[1]
    stile = stile_effettivo(ed)
    pal = PALETTE[stile]
    rng = np.random.default_rng(ed.seme)

    def posa(gx: int, gy: int, gz: int, blocco: int) -> None:
        lx, lz, ly = gx - ox, gz - oz, gy - y0
        if 0 <= lx < 16 and 0 <= lz < 16 and 0 <= ly < H:
            out[lx, ly, lz] = blocco

    def vuota(gx: int, gy: int, gz: int) -> None:
        posa(gx, gy, gz, tav.aria)

    def leggi(gx: int, gy: int, gz: int):
        lx, lz, ly = gx - ox, gz - oz, gy - y0
        if 0 <= lx < 16 and 0 <= lz < 16 and 0 <= ly < H:
            return out[lx, ly, lz]
        return None

    m = tav.blocco[(stile, "muro")]
    telaio = tav.blocco[(stile, "telaio")]
    pavimento = tav.blocco[(stile, "pavimento")]
    basamento = tav.blocco[(stile, "basamento")]
    palo = tav.blocco[(stile, "palo")]

    x0, z0 = ed.x, ed.z
    x1, z1 = ed.x1 - 1, ed.z1 - 1

    if getattr(ed, "tipologia", "") == "pescatore":
        from .pescatori import posa_pescatore
        if posa_pescatore(posa, tav, ed):          # la palafitta di Alessio ha i suoi pali e il suo tavolato
            return

    # --- palafitta: pali dal fondale e piattaforma -----------------------
    if ed.palafitta:
        for gx in range(x0 - 1, x1 + 2):
            for gz in range(z0 - 1, z1 + 2):
                bordo = gx in (x0 - 1, x1 + 1) or gz in (z0 - 1, z1 + 1)
                angolo_palo = ((gx - x0) % 3 == 0) and ((gz - z0) % 3 == 0)
                if bordo or angolo_palo:
                    for gy in range(ed.fondale, ed.base):
                        posa(gx, gy, gz, palo)
                posa(gx, ed.base - 1, gz, pavimento)
    else:
        # Fondazione, non pavimento. Il lotto e' spianato, ma il raccordo
        # lascia il bordo un po' piu' basso: con un solo strato a base-1 la
        # casa appoggiava su un'aria di uno o due blocchi lungo un lato. Qui
        # si scende finche' non si trova del pieno, al massimo sei blocchi.
        for gx in range(x0, x1 + 1):
            for gz in range(z0, z1 + 1):
                posa(gx, ed.base - 1, gz, basamento)
                for giu in range(2, 8):
                    sotto_di_qui = leggi(gx, ed.base - giu, gz)
                    if sotto_di_qui is None or sotto_di_qui != tav.aria:
                        break
                    posa(gx, ed.base - giu, gz, basamento)

    if getattr(ed, "tipologia", "") == "fornaio":
        from .fornai import posa_fornaio            # il concept di Gemini (11 x 10); nei lotti piccoli la casa comune
        if posa_fornaio(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "patrizio":
        from .palazzi import posa_palazzo          # il palazzo rifatto a mano da Alessio (15 x 13)
        if posa_palazzo(posa, tav, ed):
            return
        _costruisci_patrizio(posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "savana":
        _costruisci_savana(posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "pescatore":
        _costruisci_pescatore(out, y0, ox, oz, posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "palude":
        _costruisci_palude(out, y0, ox, oz, posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "giungla":
        _costruisci_giungla(posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "mulino":
        from .mulini import posa_mulino_abitativo
        if posa_mulino_abitativo(posa, tav, ed):
            return
        _costruisci_mulino(posa, vuota, tav, pal, ed)
        return
    if getattr(ed, "tipologia", "") == "bottega":
        from .botteghe import costruisci_bottega
        if costruisci_bottega(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "ranch":
        from .tenute import posa_ranch
        if posa_ranch(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "baita":
        from .baite import posa_baita
        if posa_baita(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "deserto":
        from .deserti import posa_riad
        if posa_riad(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "locanda":
        from .locande import posa_locanda
        if posa_locanda(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "graticcio":
        from .graticci import posa_graticcio
        if posa_graticcio(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "fucina":
        from .fucine import posa_fucina
        if posa_fucina(posa, tav, ed):
            return
    if getattr(ed, "tipologia", "") == "rurale":
        from .casette import costruisci_rurale
        costruisci_rurale(posa, vuota, tav, pal, ed)
        return

    altezza = ed.piani * ed.altezza_piano

    # --- muri a graticcio -------------------------------------------------
    # La facciata non e' una parete di assi. E' un telaio di legno riempito di
    # muratura: montanti verticali ogni tre o quattro blocchi, un corrente
    # orizzontale a ogni solaio, e in mezzo il tamponamento. Senza il telaio
    # si ottiene una scatola, ed e' quello che si vedeva dall'alto.
    is_concept_rurale = getattr(ed, "tipologia", "") == "rurale"
    is_concept_bottega = getattr(ed, "tipologia", "") == "bottega"
    is_concept_ranch = getattr(ed, "tipologia", "") == "ranch"
    is_concept_graticcio = getattr(ed, "tipologia", "") == "graticcio"
    is_concept_locanda = getattr(ed, "tipologia", "") == "locanda"
    is_concept_fucina = getattr(ed, "tipologia", "") == "fucina"
    is_concept_baita = getattr(ed, "tipologia", "") == "baita"
    is_concept_deserto = getattr(ed, "tipologia", "") == "deserto"
    is_capanno = getattr(ed, "tipologia", "") in ("pescatore_capanno", "palude_capanno")
    is_palude_capanno = getattr(ed, "tipologia", "") == "palude_capanno"
    is_pietra_sotto = is_concept_bottega or is_concept_graticcio or is_concept_locanda   # piano terra in muratura
    muro_pt = tav.blocco.get((stile, "muro_pt"), m)
    passo_montante = 3 if min(ed.larghezza, ed.profondita) >= 8 else 4
    if is_concept_graticcio or is_concept_locanda or is_concept_baita or is_capanno:
        passo_montante = 4               # moduli larghi 3 fra i montanti
    legno_travi = "dark_oak" if is_concept_locanda else pal.legno         # le travi a contrasto
    corrente_x = tav.trave(legno_travi, "x")
    corrente_z = tav.trave(legno_travi, "z")

    sb = ed.sbalzo
    for piano in range(ed.piani):
        y_base = ed.base + piano * ed.altezza_piano
        # il piano alto sporge di `sb` su ogni lato: il suo rettangolo e' piu' largo del piano terra
        e = sb if piano >= 1 else 0
        xa, xb, za, zb = x0 - e, x1 + e, z0 - e, z1 + e
        orig_x, orig_z = (xa, za) if is_concept_graticcio else (x0, z0)
        if is_concept_fucina:
            _muri_fucina(posa, vuota, tav, pal, ed, x0, x1, z0, z1)
            continue
        for k in range(ed.altezza_piano):
            gy = y_base + k
            ultimo = k == ed.altezza_piano - 1
            for gx in range(xa, xb + 1):
                for gz in range(za, zb + 1):
                    sul_bordo = gx in (xa, xb) or gz in (za, zb)
                    if not sul_bordo:
                        vuota(gx, gy, gz)
                        continue
                    angolo = gx in (xa, xb) and gz in (za, zb)
                    if angolo and is_pietra_sotto and piano == 0:
                        posa(gx, gy, gz, tav.b("stone_bricks", variant="chiseled" if is_concept_bottega
                                               else "normal"))
                    elif angolo:
                        posa(gx, gy, gz, telaio)
                    elif ultimo and is_concept_deserto:
                        posa(gx, gy, gz, tav.b("sandstone", variant="cut"))       # la fascia sotto la terrazza
                    elif ultimo:
                        # il corrente corre nel verso del muro su cui sta
                        posa(gx, gy, gz,
                             corrente_x if gz in (za, zb) else corrente_z)
                    elif (k < 2 and piano == 0 and getattr(ed, "tipologia", "") in ("rurale", "baita")) \
                            or (k == 0 and piano == 0):
                        if is_concept_rurale and (gx * 7 + gz * 13 + gy * 5) % 6 == 0:
                            posa(gx, gy, gz, tav.b("mossy_cobblestone"))
                        else:
                            posa(gx, gy, gz, basamento)   # zoccolo di pietra (2 blocchi per rurale come da concept)
                    elif is_pietra_sotto and piano == 0:
                        # piano terra in pietra, nessun montante di legno (la bottega ha qualche mattone crepato)
                        if is_concept_bottega and (gx * 7 + gz * 13 + gy * 5) % 9 == 0:
                            posa(gx, gy, gz, tav.b("stone_bricks", variant="cracked"))
                        else:
                            posa(gx, gy, gz, muro_pt)
                    elif not is_concept_deserto and ((gz in (za, zb) and (gx - orig_x) % passo_montante == 0)
                                                     or (gx in (xa, xb) and (gz - orig_z) % passo_montante == 0)):
                        posa(gx, gy, gz, telaio)      # montante
                    elif is_concept_graticcio and k < ed.altezza_piano - 1 and _croce_graticcio(
                            gx, gz, k, xa, xb, za, zb, passo_montante) is not None:
                        posa(gx, gy, gz, tav.b("planks", material="dark_oak")
                             if _croce_graticcio(gx, gz, k, xa, xb, za, zb, passo_montante) == "centro"
                             else _croce_scala(tav, pal, gx, gz, k, za, zb, xa, xb, passo_montante))
                    elif is_concept_bottega and (gx * 5 + gz * 11 + gy * 3) % 11 == 0:
                        posa(gx, gy, gz, tav.b("calcite"))     # le macchie chiare dell'intonaco
                    elif is_concept_baita:
                        # pareti a tronchi orizzontali scortecciati, come nel concept
                        posa(gx, gy, gz, tav.b("log", axis="x" if gz in (za, zb) else "z", material="spruce",
                                               stripped="true"))
                    elif is_concept_rurale and k == ed.altezza_piano - 2:
                        posa(gx, gy, gz, tav.b("log", axis="x" if gz in (za, zb) else "z",
                                               material="spruce", stripped="true"))
                    else:
                        posa(gx, gy, gz, m)
        if sb and piano == 0:
            _mensole_sbalzo(posa, tav, pal, x0, x1, z0, z1, ed.base + ed.altezza_piano - 1, passo_montante,
                            corrente_x, corrente_z)
        # solaio fra i piani, col vano scala aperto
        if piano < ed.piani - 1:
            for gx in range(x0 + 1, x1):
                for gz in range(z0 + 1, z1):
                    if (gx, gz) == (x0 + 1, z0 + 1):
                        continue          # il buco per la scala
                    posa(gx, y_base + ed.altezza_piano - 1, gz, pavimento)

    # --- porta -----------------------------------------------------------
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    if ed.porta == NORD:   px, pz = cx, z0
    elif ed.porta == SUD:  px, pz = cx, z1
    elif ed.porta == OVEST: px, pz = x0, cz
    else:                  px, pz = x1, cz

    # --- finestre --------------------------------------------------------
    # Finestre incassate fra i montanti con persiane / scuri in botole.
    is_rurale = getattr(ed, "tipologia", "") == "rurale"
    inferriata = tav.b("bars", material="iron", north="false", south="false", east="false", west="false")
    for piano in range(ed.piani):
        gy = ed.base + piano * ed.altezza_piano + 1
        vetro = inferriata if (is_concept_bottega and piano == 0) else tav.vetro
        if is_concept_fucina or is_concept_deserto:
            continue                                         # niente finestre generiche (la fucina e' aperta)
        e = sb if piano >= 1 else 0
        xa, xb, za, zb = x0 - e, x1 + e, z0 - e, z1 + e
        orig_x, orig_z = (xa, za) if is_concept_graticcio else (x0, z0)
        for gx in range(xa + 1, xb):
            if (gx - orig_x) % passo_montante == 0:
                continue
            if is_concept_graticcio and not _vano_graticcio(gx - orig_x, piano, passo_montante, xb - xa):
                continue
            if (is_concept_locanda or is_concept_baita or is_capanno) and (gx - orig_x) % passo_montante != 2:
                continue
            for gz in (za, zb):
                if (gx, gz) == (px, pz):
                    continue
                # Per la rurale compatta (<=9) la facciata col portico resta pulita ai lati della porta
                if is_rurale and gz == pz and ed.larghezza <= 9:
                    continue
                # Finestra 1x2 per campata (evita l'effetto serra a vetrata continua)
                if is_rurale and ((gx - x0) % passo_montante != 1):
                    continue
                posa(gx, gy, gz, vetro)
                posa(gx, gy + 1, gz, vetro)
                if (is_concept_bottega or is_concept_locanda) and piano >= 1:
                    _fioriera(posa, tav, pal, gx, gy, gz, 0, -1 if gz == za else 1)
                # Persiane / scuri in legno aperti ai lati
                if getattr(ed, "tipologia", "") in ("rurale", "graticcio", "baita", "locanda", "pescatore_capanno", "palude_capanno"):
                    if gx - 1 >= xa:
                        posa(gx - 1, gy, gz + (-1 if gz == za else 1), tav.botola(pal.legno, verso=NORD if gz == za else SUD))
                    if gx + 1 <= xb:
                        posa(gx + 1, gy, gz + (-1 if gz == za else 1), tav.botola(pal.legno, verso=NORD if gz == za else SUD))
        for gz in range(za + 1, zb):
            if (gz - orig_z) % passo_montante == 0:
                continue
            if is_concept_graticcio and not _vano_graticcio(gz - orig_z, piano, passo_montante, zb - za):
                continue
            if (is_concept_locanda or is_concept_baita or is_capanno) and (gz - orig_z) % passo_montante != 2:
                continue
            for gx in (xa, xb):
                if (gx, gz) == (px, pz):
                    continue
                if is_rurale and gx == px and ed.profondita <= 9:
                    continue
                if is_rurale and ((gz - z0) % passo_montante != 1):
                    continue
                posa(gx, gy, gz, vetro)
                posa(gx, gy + 1, gz, vetro)
                if (is_concept_bottega or is_concept_locanda) and piano >= 1:
                    _fioriera(posa, tav, pal, gx, gy, gz, -1 if gx == xa else 1, 0)
                # Persiane / scuri in legno aperti ai lati
                if getattr(ed, "tipologia", "") in ("rurale", "graticcio", "baita", "locanda", "pescatore_capanno", "palude_capanno"):
                    if gz - 1 >= za:
                        posa(gx + (-1 if gx == xa else 1), gy, gz - 1, tav.botola(pal.legno, verso=OVEST if gx == xa else EST))
                    if gz + 1 <= zb:
                        posa(gx + (-1 if gx == xa else 1), gy, gz + 1, tav.botola(pal.legno, verso=OVEST if gx == xa else EST))

    if not is_concept_fucina:
        posa(px, ed.base, pz, tav.porta(pal.legno, OPPOSTO[ed.porta], "lower"))
        posa(px, ed.base + 1, pz, tav.porta(pal.legno, OPPOSTO[ed.porta], "upper"))
    if is_concept_locanda:
        _portone_locanda(posa, ed, tav, pal, px, pz)
    if is_concept_graticcio:
        # portale ad arco in pietra squadrata: chiave sopra la porta e spalle di scale rovesciate ai lati
        posa(px, ed.base + 2, pz, tav.b("stone_bricks", variant="normal"))
        lungo_z = ed.porta in (OVEST, EST)
        for lato in (-1, 1):
            gx, gz = (px, pz + lato) if lungo_z else (px + lato, pz)
            verso = (NORD if lato < 0 else SUD) if lungo_z else (OVEST if lato < 0 else EST)
            posa(gx, ed.base + 2, gz, tav.scala("stone_brick", verso, meta="top"))
    elif not is_concept_locanda:
        posa(px, ed.base + 2, pz, telaio)      # architrave

    if is_concept_deserto:
        _terrazza_deserto(posa, vuota, tav, pal, ed)
        _arreda(posa, ed, tav, pal, rng)
        return

    # --- tetto a due falde ------------------------------------------------
    cima = ed.base + altezza
    lungo_x = ed.larghezza >= ed.profondita
    if is_concept_baita or is_capanno:
        lungo_x = ed.porta in (OVEST, EST)     # la porta sta sotto la testata del tetto, non sotto una falda
    g = ed.gronda_tetto
    passi = ed.falde

    # estremi della falda, in coordinate di gronda
    sb_t = ed.sbalzo                     # i muri alti sono piu' larghi di quelli del piano terra
    if lungo_x:
        a0, a1 = x0 - sb_t - g, x1 + sb_t + g    # lungo il colmo
        b0, b1 = z0 - sb_t - g, z1 + sb_t + g    # lungo la pendenza
    else:
        a0, a1 = z0 - sb_t - g, z1 + sb_t + g
        b0, b1 = x0 - sb_t - g, x1 + sb_t + g
    if (b1 - b0) % 2 == 1:
        b1 -= 1                          # campata dispari: vedi `falde`

    for k in range(passi):
        # La falda comincia SOTTO il filo di gronda, non sopra: alzandola di
        # un blocco - com'era - restava una feritoia aperta fra la testa del
        # muro e la falda, lungo tutti e due i lati lunghi. Da dentro si
        # vedeva il cielo, da fuori sembrava una casa non finita.
        gy = cima - g + k
        q0, q1 = b0 + k, b1 - k
        if q0 > q1:
            break
        for a in range(a0, a1 + 1):
            for q, verso in ((q0, SUD if lungo_x else EST),
                             (q1, NORD if lungo_x else OVEST)):
                if q0 == q1:
                    # il colmo: una trave nel verso del colmo, non due scale
                    # che si scontrano
                    gx, gz = (a, q) if lungo_x else (q, a)
                    if is_concept_rurale:
                        posa(gx, gy, gz, tav.b("planks", material="dark_oak"))
                    elif is_concept_bottega:
                        posa(gx, gy, gz, tav.b("deepslate_tiles"))
                    elif is_concept_graticcio:
                        posa(gx, gy, gz, tav.b("slab", material="spruce", type="top", waterlogged="false"))
                    elif is_concept_locanda:
                        posa(gx, gy, gz, tav.b("planks", material="dark_oak"))
                    elif is_palude_capanno:
                        if (gx * 5 + gz * 3) % 3 == 0:
                            posa(gx, gy, gz, tav.b("moss_block"))
                            posa(gx, gy + 1, gz, tav.b("red_mushroom" if (gx + gz) % 2 else "brown_mushroom"))
                        else:
                            posa(gx, gy, gz, tav.b("slab", material="dark_oak", type="top", waterlogged="false"))
                    elif is_concept_baita or is_capanno:
                        posa(gx, gy, gz, tav.b("slab", material="spruce", type="top", waterlogged="false"))
                    elif is_concept_fucina:
                        posa(gx, gy, gz, tav.b("deepslate_tiles"))
                    else:
                        posa(gx, gy, gz, corrente_x if lungo_x else corrente_z)
                    continue
                gx, gz = (a, q) if lungo_x else (q, a)
                materiale_falda = pal.bordo_tetto if (k == 0 and pal.bordo_tetto) else pal.tetto
                posa(gx, gy, gz, tav.scala(materiale_falda, verso))
                if is_palude_capanno and k % 2 == 1 and q0 < q1 - 1 and (gx + gz + k) % 3:
                    posa(gx, gy + 1, gz, tav.b("moss_carpet"))
                if is_concept_baita and k % 2 == 1 and q0 < q1 - 1:
                    # la neve a strisce sugli spioventi: uno strato sopra un gradino si' e uno no
                    posa(gx, gy + 1, gz, tav.b("snow", layers="2"))
        # timpano: il muro triangolare alle due testate, sotto la falda
        if q0 < q1:
            for a in (a0 + g, a1 - g):
                for q in range(q0 + 1, q1):
                    gx, gz = (a, q) if lungo_x else (q, a)
                    if g > 1 and (gy < cima or not ((z0 if lungo_x else x0) - sb_t <= q <= (z1 if lungo_x else x1) + sb_t)):
                        continue     # una gronda lunga scende sotto la cima dei muri: il timpano sta solo sopra, dentro i muri
                    # finestrella 1x1 nel timpano per la casetta rurale come nel concept
                    if getattr(ed, "tipologia", "") == "rurale" and k == passi - 2 and q == (q0 + q1) // 2:
                        posa(gx, gy, gz, tav.vetro)
                    else:
                        posa(gx, gy, gz, m)
        # NIENTE svuotamento del sottotetto. C'era, e alla prima falda -
        # quella che passa esattamente sul filo dei muri - cancellava il
        # corrente di testa lungo tutti e due i lati lunghi: la casa restava
        # senza l'ultimo corso, con il tetto appoggiato sul vuoto. Sotto la
        # falda c'e' gia' aria, perche' l'interno dei muri e' stato svuotato
        # mentre li si alzava.

    if is_concept_bottega and passi >= 4:
        _abbaino_bottega(posa, ed, tav, lungo_x, g, passi, cima, a0, a1, b0, b1)
    if is_concept_locanda and passi >= 4:
        for scarto in (-3, 3):
            _abbaino_bottega(posa, ed, tav, lungo_x, g, passi, cima, a0, a1, b0, b1, scarto=scarto,
                             tetto="dark_oak", telaio="dark_oak")

    # Sottogronda a scale rovesciate per dare spessore alla gronda come nel concept
    if g > 0 and getattr(ed, "tipologia", "") in ("rurale", "baita", "graticcio"):
        gy_sotto = cima - g
        for a in range(a0, a1 + 1):
            gx0, gz0 = (a, b0) if lungo_x else (b0, a)
            gx1, gz1 = (a, b1) if lungo_x else (b1, a)
            posa(gx0, gy_sotto, gz0, tav.scala(pal.tetto, SUD if lungo_x else EST, meta="top"))
            posa(gx1, gy_sotto, gz1, tav.scala(pal.tetto, NORD if lungo_x else OVEST, meta="top"))

    # --- comignolo realistico (tecnica template: botole attorno al campfire) -
    # Canna in ciottoli che buca la falda, sormontata da campfire
    # avvolto sui 4 lati da botole in legno aperte
    if ed.larghezza >= 6 and ed.profondita >= 6 and not is_concept_rurale and not is_concept_bottega \
            and not is_concept_ranch and not is_concept_graticcio and not is_concept_fucina \
            and not is_concept_baita and not is_capanno:
        fx = x0 + 1 if ed.porta != OVEST else x1 - 1
        fz = z0 + 1 if ed.porta != NORD else z1 - 1
        gola = cima + passi + 1
        for gy in range(ed.base, gola):
            posa(fx, gy, fz, basamento)
        # Fuoco da campo alla sommità
        posa(fx, gola, fz, tav.b("campfire", facing="north", lit="true",
                                     signal_fire="false", waterlogged="false"))
        # 4 botole aperte attorno al campfire per formare il comignolo
        posa(fx, gola, fz - 1, tav.botola(pal.legno, verso=NORD, meta="bottom", aperta=True))
        posa(fx, gola, fz + 1, tav.botola(pal.legno, verso=SUD, meta="bottom", aperta=True))
        posa(fx - 1, gola, fz, tav.botola(pal.legno, verso=OVEST, meta="bottom", aperta=True))
        posa(fx + 1, gola, fz, tav.botola(pal.legno, verso=EST, meta="bottom", aperta=True))

    # --- interni ---------------------------------------------------------
    if not is_concept_fucina:
        _arreda(posa, ed, tav, pal, rng)

    if (is_concept_rurale or is_concept_graticcio or is_concept_fucina or is_concept_baita
            or is_palude_capanno) and ed.larghezza >= 5 \
            and ed.profondita >= 6:
        _camino_rurale(posa, ed, tav, pal, lungo_x, g, passi, cima, b0,
                       mattoni=is_concept_graticcio or is_concept_fucina, forgia=is_concept_fucina)

    # --- dettagli --------------------------------------------------------
    if ed.tipologia not in ("rurale", "graticcio", "locanda", "fucina", "pescatore_capanno"):
        if rng.random() < 0.6:
            in_x = 1 if ed.porta == OVEST else (-1 if ed.porta == EST else 0)
            in_z = 1 if ed.porta == NORD else (-1 if ed.porta == SUD else 0)
            posa(px + in_x, ed.base + 1, pz + in_z, tav.aria)
        # torcia accanto alla porta
        dx = 1 if ed.porta in (NORD, SUD) else 0
        dz = 0 if ed.porta in (NORD, SUD) else 1
        posa(px + dx, ed.base + 2, pz + dz, tav.torcia)

    # --- allestimento specifico della tipologia procedurale ---------------
    _allestisci_tipologia(posa, vuota, ed, tav, pal, rng)


COLORI_LETTO = ("red", "white", "blue", "yellow", "green", "brown")

# Il banco di lavoro di ogni mestiere, piu' quello che ci sta attorno.
# In Minecraft il banco non e' decorazione: e' il "posto di lavoro" che un
# abitante rivendica, quindi metterlo giusto non e' un vezzo, e' quello che
# fa funzionare la bottega.
BOTTEGA = {
    "fabbro":        ("smithing_table", ("anvil", "furnace", "cauldron")),
    "armaiolo":      ("grindstone",     ("anvil", "furnace")),
    "corazzaio":     ("blast_furnace",  ("anvil", "cauldron")),
    "falegname":     ("fletching_table", ("crafting_table", "barrel")),
    "scalpellino":   ("stonecutter",    ("crafting_table",)),
    "macellaio":     ("smoker",         ("cauldron", "barrel")),
    "fruttivendolo": ("composter",      ("barrel", "hay_block")),
    "pescatore":     ("barrel",         ("cauldron", "barrel")),
    "pastore":       ("loom",           ("wool", "barrel")),
    "libraio":       ("lectern",        ("bookshelf", "bookshelf")),
    "cartografo":    ("cartography_table", ("bookshelf", "barrel")),
    "conciatore":    ("cauldron",       ("barrel", "cauldron")),
    "speziale":      ("brewing_stand",  ("bookshelf", "cauldron")),
}

# Come si posa ciascun blocco d'arredo: alcuni vogliono proprieta', e senza
# quelle non arrivano in gioco. E' la regola di `oak_log`, applicata
# all'arredamento.
def _arredo(tav: TavolozzaEdilizia, nome: str, verso: int = NORD) -> int:
    d = DIREZIONE[verso]
    if nome in ("smithing_table", "fletching_table", "crafting_table",
                "cartography_table", "bookshelf"):
        return tav.b(nome)
    if nome == "anvil":
        return tav.b("anvil", facing=d, damage="0")
    if nome == "grindstone":
        return tav.b("grindstone", face="floor", facing=d)
    if nome in ("furnace", "blast_furnace", "smoker"):
        return tav.b(nome, facing=d, lit="false")
    if nome == "composter":
        return tav.b("composter", level="0")
    if nome == "barrel":
        return tav.b("barrel", facing="up", open="false")
    if nome in ("loom", "stonecutter", "lectern"):
        if nome == "lectern":
            return tav.b("lectern", facing=d, has_book="false", powered="false")
        return tav.b(nome, facing=d)
    if nome == "cauldron":
        return tav.b("cauldron", level="0")
    if nome == "brewing_stand":
        return tav.b("brewing_stand", has_bottle_0="false",
                     has_bottle_1="false", has_bottle_2="false")
    if nome == "hay_block":
        return tav.b("hay_block", axis="y")
    if nome == "wool":
        return tav.b("wool", color="white")
    return tav.b(nome)


def _arreda(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette,
            rng: np.random.Generator) -> None:
    """Mette dentro quello che rende una casa una casa, o una bottega.

    Finche' gli edifici erano gusci vuoti la differenza non si vedeva
    dall'alto, e infatti nessuno se n'era accorto - ma entrarci dentro era
    entrare in una scatola. Qui non si arreda a caso: il letto sta lontano
    dalla porta, il focolare contro un muro, la scala in un angolo sotto il
    buco nel solaio, e il banco del mestiere dove lo vede chi entra.
    """
    ix0, iz0 = ed.x + 1, ed.z + 1
    ix1, iz1 = ed.x1 - 2, ed.z1 - 2
    if ix1 - ix0 < 2 or iz1 - iz0 < 2:
        return                    # troppo piccola per arredarla

    colore = COLORI_LETTO[rng.integers(0, len(COLORI_LETTO))]
    scala_su = tav.b("ladder", facing="south")

    for piano in range(ed.piani):
        y = ed.base + piano * ed.altezza_piano
        ultimo = piano == ed.piani - 1

        # scala verso il piano sopra, nell'angolo del buco nel solaio
        if not ultimo:
            for k in range(ed.altezza_piano):
                posa(ix0, y + k, iz0, scala_su)

        # letto lontano dalla porta: testa nell'angolo opposto
        if rng.random() < (0.9 if ultimo else 0.4):
            posa(ix1, y, iz1, tav.b("bed", facing="south", occupied="false",
                                    part="head", color=colore))
            posa(ix1, y, iz1 - 1, tav.b("bed", facing="south", occupied="false",
                                        part="foot", color=colore))

        if piano == 0:
            if ed.mestiere in BOTTEGA:
                banco, attorno = BOTTEGA[ed.mestiere]
                # il banco guarda chi entra: sta sul muro opposto alla porta
                posa(ix0 + 1, y, iz1, _arredo(tav, banco, NORD))
                for k, nome in enumerate(attorno):
                    gx = ix0 + 2 + k
                    if gx <= ix1:
                        posa(gx, y, iz1, _arredo(tav, nome, NORD))
                posa(ix1, y, iz0, tav.b("chest", facing="south", type="single"))
            else:
                # abitazione: focolare e banco contro il muro sud
                posa(ix0 + 1, y, iz1, tav.b("furnace", facing="north",
                                            lit="false"))
                posa(ix0 + 2, y, iz1, tav.b("crafting_table"))
                posa(ix1, y, iz0, tav.b("chest", facing="south", type="single"))
        elif rng.random() < 0.5:
            posa(ix0 + 1, y, iz1, tav.b("bookshelf"))

        # luce: una torcia sul pavimento basta, e non serve un muro a reggerla
        posa(ix0 + 1, y, iz0 + 1, tav.torcia)
        if ix1 - ix0 >= 4 and rng.random() < 0.5:
            posa(ix1 - 1, y, iz1 - 1, tav.torcia)



def _cancello(tav, mat: str, verso: int) -> int:
    if hasattr(tav, "cancello"):
        return tav.cancello(mat, verso)
    return tav.b("fence_gate")


def recinto_ranch(ed: Edificio) -> tuple[int, int, int, int, bool]:
    """Il recinto cavalli del ranch: (rx0, rx1, rz0, rz1, lungo_x). Largo 8 e profondo 5 (interno 6 x 3),
    sul fianco lungo della casa, dalla parte opposta alla porta. Lo usano anche i cavalli (`fauna`). Nel disegno a mano
    di Alessio (lotto da 17 in su, `tenute.py`) e' il suo recinto."""
    from .tenute import disegno_ranch, recinto_disegno
    if disegno_ranch(ed):
        return (*recinto_disegno(ed), True)
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    if ed.larghezza >= ed.profondita:
        rz0 = z1 + 1 if ed.porta != SUD else z0 - 5
        return x0, min(x1, x0 + 7), rz0, rz0 + 4, True
    rx0 = x1 + 1 if ed.porta != EST else x0 - 5
    return rx0, rx0 + 4, z0, min(z1, z0 + 7), False


def _allestisci_ranch(posa, vuota, ed: Edificio, tav: TavolozzaEdilizia,
                      pal: Palette, rng: np.random.Generator) -> None:
    """Ranch del concept: recinto cavalli con cancello e, dentro, una tettoia di 3 x 6 su quattro pali, con
    due balle di fieno, un baule, una lanterna e l'abbeveratoio."""
    stacc = tav.staccionata(pal.legno)
    rx0, rx1, rz0, rz1, lungo_x = recinto_ranch(ed)

    for gx in range(rx0, rx1 + 1):
        for gz in range(rz0, rz1 + 1):
            if gx in (rx0, rx1) or gz in (rz0, rz1):
                # cancello al centro del lato esterno
                if gx == (rx0 + rx1) // 2 and gz in (rz0, rz1):
                    posa(gx, ed.base, gz, _cancello(tav, pal.legno, ed.porta))
                else:
                    posa(gx, ed.base, gz, stacc)

    def cella(i: int, j: int) -> tuple[int, int]:
        """i lungo il lato lungo del recinto, j di traverso, dall'angolo (rx0, rz0), 1 = primo interno."""
        return (rx0 + i, rz0 + j) if lungo_x else (rx0 + j, rz0 + i)

    lungo = (rx1 - rx0 if lungo_x else rz1 - rz0) - 1          # celle interne lungo il lato lungo
    # la tettoia: copertura di lastre di quercia a base + 3, travi di staccionata sul perimetro, quattro pali
    for i in range(1, lungo + 1):
        for j in range(1, 4):
            gx, gz = cella(i, j)
            perimetro = i in (1, lungo) or j in (1, 3)
            posa(gx, ed.base + 3, gz, stacc if perimetro else tav.b("slab", material=pal.legno, type="bottom",
                                                                    waterlogged="false"))
    for i, j in ((1, 1), (lungo, 1), (1, 3), (lungo, 3)):
        gx, gz = cella(i, j)
        for gy in (ed.base, ed.base + 1, ed.base + 2):
            posa(gx, gy, gz, stacc)
    # dentro: fieno, baule, abbeveratoio e una lanterna appesa alla copertura
    for j in (1, 2):
        gx, gz = cella(lungo - 1, j)
        posa(gx, ed.base, gz, tav.b("hay_block", axis="y"))
    gx, gz = cella(lungo, 2)
    posa(gx, ed.base, gz, tav.b("chest", facing="west" if lungo_x else "north", type="single"))
    gx, gz = cella(lungo - 1, 3)
    posa(gx, ed.base, gz, tav.b("cauldron", level="3"))
    gx, gz = cella(lungo - 2, 2)
    posa(gx, ed.base + 2, gz, tav.b("lantern", hanging="true"))


def _allestisci_mulino(posa, ed: Edificio, tav: TavolozzaEdilizia,
                       pal: Palette, rng: np.random.Generator) -> None:
    """Il mulino si costruisce tutto in `_costruisci_mulino`."""
    return


def _costruisci_mulino(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio) -> None:
    """Il mulino del concept (docs/concept/mulino): una torre 7 x 7 con il piano terra di mattoni di pietra e il piano
    alto di assi e tronchi di quercia scura, il tetto a piramide di quercia scura con la guglia e la bandiera; sul
    fianco sinistro l'albero di tronco d'abete con la croce di pale (staccionata e vele di lana bianca, raggio 5),
    staccate dal tetto. Se il lotto e' largo 13 o piu' c'e' il granaio d'abete aperto davanti, con balle di fieno,
    baule e barile; se davanti alla torre ci sono 5 blocchi o piu' il campicello di grano con l'acqua."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    def asse(u_asse: bool) -> str:
        """L'asse (x o z del mondo) lungo cui corre la direzione u (o v)."""
        ux = abs(P(1, 0)[0] - P(0, 0)[0]) == 1
        return "x" if ux == u_asse else "z"

    B = tav.b
    mattone = B("stone_bricks", variant="normal")
    crepato = B("stone_bricks", variant="cracked")
    ciottolo = B("cobblestone")
    quercia_assi = B("planks", material="dark_oak")
    quercia_tronco = B("log", axis="y", material="dark_oak", stripped="false")
    abete_assi = B("planks", material="spruce")
    abete_tronco = B("log", axis="y", material="spruce", stripped="false")
    col_granaio = Uw >= 13
    Tw = Td = min(7, Uw, Vl)
    tu0 = 0 if col_granaio else (Uw - Tw) // 2
    tv0 = Vl - Td
    tu1, tv1 = tu0 + Tw - 1, tv0 + Td - 1
    pu = tu0 + Tw // 2
    # --- la torre: piano terra di pietra (4), piano alto di quercia scura (3) ---------------------------------------
    for u in range(tu0, tu1 + 1):
        for v in range(tv0, tv1 + 1):
            bordo = u in (tu0, tu1) or v in (tv0, tv1)
            angolo = u in (tu0, tu1) and v in (tv0, tv1)
            for y in range(7):
                if not bordo:
                    metti(u, v, y, tav.aria)
                elif y < 4:
                    metti(u, v, y, ciottolo if (angolo or y == 0) else (crepato if (u * 3 + v * 5 + y) % 7 == 0 else mattone))
                elif angolo:
                    metti(u, v, y, quercia_tronco)
                else:
                    metti(u, v, y, quercia_assi)
    for u in range(tu0, tu1 + 1):
        for v in range(tv0, tv1 + 1):
            metti(u, v, 4, quercia_assi if not (u in (tu0, tu1) and v in (tv0, tv1)) else quercia_tronco)
    # porta, finestre, lanterna
    for meta, dy in (("lower", 0), ("upper", 1)):
        metti(pu, tv0, dy, tav.porta("dark_oak", OPPOSTO[ed.porta], meta))
    for v in (tv0 + 2, tv1 - 2):
        metti(tu1, v, 2, tav.vetro)
    metti(tu0 + 1, tv0, 2, tav.vetro)
    metti(tu1 - 1, tv0, 2, tav.vetro)
    for u in (tu0 + 2, tu1 - 2):
        for y in (5,):
            metti(u, tv0, y, tav.vetro)
            metti(u, tv1, y, tav.vetro)
    for v in (tv0 + 2, tv1 - 2):
        metti(tu1, v, 5, tav.vetro)
    # --- il tetto a piramide di quercia scura, con il cornicione a sbalzo, la guglia e la bandiera ---------------------
    for k, (lo, hi) in enumerate(((-1, 1), (0, 0), (1, -1), (2, -2))):
        a0u, a1u = tu0 + lo, tu1 - lo
        a0v, a1v = tv0 + lo, tv1 - lo
        if a0u > a1u or a0v > a1v:
            break
        y = 7 + k
        for u in range(a0u, a1u + 1):
            for v in range(a0v, a1v + 1):
                bordo = u in (a0u, a1u) or v in (a0v, a1v)
                if not bordo:
                    metti(u, v, y, quercia_assi)
                    continue
                if v == a0v:
                    d = verso(0, 1)
                elif v == a1v:
                    d = verso(0, -1)
                elif u == a0u:
                    d = verso(1, 0)
                else:
                    d = verso(-1, 0)
                metti(u, v, y, tav.scala("dark_oak", d))
    cu, cv = (tu0 + tu1) // 2, (tv0 + tv1) // 2
    for y in (10, 11):
        metti(cu, cv, y, quercia_tronco)
    for y in (12, 13):
        metti(cu, cv, y, tav.staccionata("spruce"))
    metti(cu + 1, cv, 13, B("wool", color="white"))
    # --- l'albero e la croce di pale sul fianco sinistro --------------------------------------------------------------
    cy = 6
    hub_u = tu0 - 3
    fuori_u = tu0 - 1
    alb = B("log", axis=asse(True), material="spruce", stripped="false")
    for u in range(hub_u, fuori_u + 1):
        metti(u, cv, cy, alb)
    stacc = tav.staccionata("spruce")
    lana = B("wool", color="white")
    R = 5
    for d in range(1, R + 1):
        for a_, c_ in ((d, 0), (-d, 0), (0, d), (0, -d)):
            metti(hub_u, cv + c_, cy + a_, stacc)
    for d in range(1, R + 1):
        for a_, c_ in ((d, 1), (-1, d), (-d, -1), (1, -d)):
            metti(hub_u, cv + c_, cy + a_, lana)
    # --- il sentiero di ciottoli dalla porta -----------------------------------------------------------------------
    for v in range(0, tv0):
        metti(pu, v, -1, ciottolo)
        if v % 2:
            metti(pu + 1, v, -1, ciottolo)
    metti(tu1 + 1, tv0 - 1, 0, B("barrel", facing="up", open="false"))
    metti(tu0 - 1, tv0 - 1, 0, B("chest", facing=DIREZIONE[verso(0, -1)], type="single"))
    # --- il granaio d'abete, aperto davanti, a destra della torre ---------------------------------------------------
    if col_granaio:
        gu0, gu1 = tu1 + 2, min(Uw - 1, tu1 + 6)
        gv0, gv1 = tv0, min(Vl - 1, tv0 + 4)
        for u in range(gu0, gu1 + 1):
            for v in range(gv0, gv1 + 1):
                metti(u, v, -1, abete_assi)
                for y in range(0, 3):
                    metti(u, v, y, tav.aria)
        for u in (gu0, gu1):
            for v in (gv0, gv1):
                for y in range(0, 3):
                    metti(u, v, y, abete_tronco)
        for u in range(gu0 + 1, gu1):
            for y in range(0, 3):
                metti(u, gv1, y, abete_assi)
        for v in range(gv0 + 1, gv1):
            for y in range(0, 3):
                metti(gu1, v, y, mattone if y < 2 else abete_assi)
        for y in range(0, 3):
            metti(gu0, gv0 + 2, y, tav.aria)
        for u in range(gu0 - 1, gu1 + 2):
            for v in range(gv0 - 1, gv1 + 1):
                dv = v - gv0
                if dv in (-1, 0):
                    metti(u, v, 3, tav.scala("spruce", verso(0, 1)))
                elif dv == 1:
                    metti(u, v, 4, tav.scala("spruce", verso(0, 1)))
                elif dv == 2:
                    metti(u, v, 5, B("slab", material="spruce", type="bottom", waterlogged="false"))
                elif dv == 3:
                    metti(u, v, 4, tav.scala("spruce", verso(0, -1)))
                else:
                    metti(u, v, 3, tav.scala("spruce", verso(0, -1)))
        for u, v, y in ((gu0 + 1, gv1 - 1, 0), (gu0 + 2, gv1 - 1, 0), (gu0 + 1, gv1 - 1, 1), (gu0 + 1, gv1 - 2, 0)):
            metti(u, v, y, B("hay_block", axis="y"))
        metti(gu1 - 1, gv0 + 1, 0, B("chest", facing=DIREZIONE[verso(0, -1)], type="single"))
        metti(gu0 + 2, gv0 + 1, 0, B("barrel", facing="up", open="false"))
        if gu1 + 1 < Uw:
            for y in range(0, 4):
                metti(gu1 + 1, gv0 + 2, y, B("ladder", facing=DIREZIONE[verso(1, 0)], waterlogged="false"))
    # --- il campicello di grano davanti a sinistra, con l'acqua e il recinto -----------------------------------------
    fv = tv0 - 1
    if fv >= 4:
        fu1 = max(pu - 2, 3)
        for u in range(0, fu1 + 1):
            for v in range(0, fv + 1):
                bordo = u in (0, fu1) or v in (0, fv)
                if bordo:
                    metti(u, v, 0, tav.staccionata("spruce"))
                elif (u, v) == ((fu1) // 2, (fv + 1) // 2):
                    metti(u, v, -1, B("water"))
                else:
                    metti(u, v, -1, B("farmland", moisture="7"))
                    metti(u, v, 0, B("wheat", age="7"))
        metti(fu1, fv // 2, 0, tav.cancello("spruce", verso(1, 0)))


def _allestisci_fucina(posa, ed: Edificio, tav: TavolozzaEdilizia,
                       pal: Palette, rng: np.random.Generator) -> None:
    """Fucina del concept: la forgia, il camino e gli arredi stanno in `_camino_rurale` / `_forgia`, perche'
    dipendono da dove sale il camino; qui restano le lanterne appese alla trave."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    alto = ed.base + ed.altezza_piano - 2
    # una lanterna appesa alla trave di mezzo del lato opposto al retro, sul lato della porta
    px, pz, dx, dz, lx, lz = _facciata(ed)
    posa(px + 2 * lx, alto, pz + 2 * lz, tav.b("lantern", hanging="true"))
    _arredi_fucina(posa, ed, tav)


def _arredi_fucina(posa, ed: Edificio, tav: TavolozzaEdilizia) -> None:
    """Gli arredi del retrofit di Gemini (docs/concept/fucina/interno.jpg) lungo il muro di fondo, lontano dalla
    forgia accanto al camino: i barili del carbone, il banco da lavoro con la lanterna, due forzieri del ferro, una
    seconda mola e il pozzetto di lava incassato nel pavimento con l'orlo di mattoni di pietra."""
    px, pz, dx, dz, lx, lz = _facciata(ed)
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    B = tav.b
    dentro = _FACCIA_DA_VETTORE[(-dx, -dz)]
    verso_porta = _FACCIA_DA_VETTORE[(dx, dz)]

    def cella(u: int, v: int) -> tuple[int, int]:
        return px + lx * u - dx * v, pz + lz * u - dz * v

    def libera(gx: int, gz: int) -> bool:
        return x0 + 1 <= gx <= x1 - 1 and z0 + 1 <= gz <= z1 - 1

    vmax = 0
    while libera(*cella(0, vmax + 1)):
        vmax += 1
    umin = umax = 0
    while libera(*cella(umin - 1, 1)):
        umin -= 1
    while libera(*cella(umax + 1, 1)):
        umax += 1
    if vmax < 5 or umax - umin < 6:
        return

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = cella(u, v)
        if libera(gx, gz):
            posa(gx, base + y, gz, blocco)

    # la forgia sta contro un muro di testata (quello con il camino): se e' il muro di fondo, gli arredi vanno sul
    # fianco opposto al lato dove la forgia si allunga; altrimenti vanno sul fondo
    lungo_x = ed.larghezza >= ed.profondita
    forgia_sul_fondo = (ed.porta in (EST, OVEST)) == lungo_x
    lato_forgia = -1 if ed.porta == SUD else 1 if lungo_x else (-1 if ed.porta == OVEST else 1)
    if forgia_sul_fondo:
        # prova il fianco u = umin o u = umax, quello lontano da dove si allunga la forgia
        gx_a, gz_a = cella(umin, 1)
        gx_b, gz_b = cella(umax, 1)
        asse = gz_a if lungo_x else gx_a
        asse_b = gz_b if lungo_x else gx_b
        scelta = umin if (asse - asse_b) * lato_forgia < 0 else umax
        segno = 1 if scelta == umin else -1

        def punto(t: int, d: int) -> tuple[int, int]:
            return scelta + segno * d, vmax - 1 - t
        lunghezza = vmax - 3
    else:
        def punto(t: int, d: int) -> tuple[int, int]:
            return umin + 2 + t, vmax - d
        lunghezza = umax - umin - 3

    def m(t: int, d: int, y: int, blocco: int) -> None:
        metti(*punto(t, d), y, blocco)

    if lunghezza < 4:
        return
    m(0, 0, 0, B("barrel", facing="up", open="false"))
    m(0, 0, 1, B("barrel", facing="up", open="false"))
    m(1, 0, 0, B("barrel", facing="up", open="false"))
    m(2, 0, 0, B("crafting_table"))
    m(2, 0, 1, B("lantern", hanging="false"))
    m(3, 0, 0, B("chest", facing=verso_porta, type="single", waterlogged="false"))
    m(3, 1, 0, B("grindstone", face="floor", facing=dentro))
    # il pozzetto di lava: incassato nel pavimento, con un orlo basso di pietra
    pt, pd = 2, 2
    gx, gz = cella(*punto(pt, pd))
    if libera(gx, gz):
        posa(gx, base - 1, gz, B("lava", level="0"))
    for dt, dd in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        gx, gz = cella(*punto(pt + dt, pd + dd))
        if libera(gx, gz):
            posa(gx, base - 1, gz, B("stone_bricks", variant="normal"))     # l'orlo, a filo del pavimento


def _muri_fucina(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio,
                 x0: int, x1: int, z0: int, z1: int) -> None:
    """La tettoia della fucina: quattro pilastri massicci di quercia scura (e uno a meta' dei lati lunghi), la
    trave tutt'attorno in cima, il retro e i fianchi di pietra (i fianchi bassi), il davanti aperto, il pavimento
    di terra battuta e ghiaia."""
    base, alt = ed.base, ed.altezza_piano
    pilastro = tav.b("log", axis="y", material=pal.legno, stripped="false")
    trave_x, trave_z = tav.trave(pal.legno, "x"), tav.trave(pal.legno, "z")
    pietra = tav.b("stone_bricks", variant="normal")
    crepata = tav.b("stone_bricks", variant="cracked")
    zoccolo = tav.b("cobblestone")
    # il retro e' il lato opposto alla porta
    retro = {NORD: ("z", z1), SUD: ("z", z0), OVEST: ("x", x1), EST: ("x", x0)}[ed.porta]
    lungo_x = ed.larghezza >= ed.profondita
    meta_x, meta_z = (x0 + x1) // 2, (z0 + z1) // 2
    for gx in range(x0, x1 + 1):
        for gz in range(z0, z1 + 1):
            # il pavimento: terra battuta, ghiaia e qualche ciottolo, al posto della fondazione
            h = (gx * 7 + gz * 13) % 7
            posa(gx, base - 1, gz, tav.b("gravel") if h == 0 else (zoccolo if h == 1 else tav.b("coarse_dirt")))
            bordo = gx in (x0, x1) or gz in (z0, z1)
            if not bordo:
                for k in range(alt):
                    vuota(gx, base + k, gz)
                continue
            angolo = gx in (x0, x1) and gz in (z0, z1)
            medio = ((gx == meta_x and gz in (z0, z1) and lungo_x) or (gz == meta_z and gx in (x0, x1) and not lungo_x))
            for k in range(alt):
                gy = base + k
                if k == alt - 1:
                    posa(gx, gy, gz, pilastro if angolo else (trave_x if gz in (z0, z1) else trave_z))
                elif angolo or medio:
                    posa(gx, gy, gz, pilastro)
                else:
                    sul_retro = (gz == retro[1]) if retro[0] == "z" else (gx == retro[1])
                    sul_davanti = (gz == (z0 if ed.porta == NORD else z1)) if ed.porta in (NORD, SUD) \
                        else (gx == (x0 if ed.porta == OVEST else x1))
                    if sul_retro:
                        posa(gx, gy, gz, crepata if (gx * 5 + gz * 11 + k) % 9 == 0 else pietra)
                    elif sul_davanti:
                        vuota(gx, gy, gz)                         # il davanti e' aperto
                    elif k < 2:
                        posa(gx, gy, gz, zoccolo if k == 0 else pietra)   # i fianchi, bassi
                    else:
                        vuota(gx, gy, gz)


def _forgia(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette, cella, a_in: int, passo: int,
            q_c: int, lato: int) -> None:
    """La forgia di mattoni davanti alla canna del camino: l'altoforno acceso nella cappa, la vasca di tempra
    accanto, l'incudine su un ceppo di quercia al centro, la mola, due barili, un baule."""
    base = ed.base
    verso_stanza = (EST if passo > 0 else OVEST) if ed.larghezza >= ed.profondita \
        else (SUD if passo > 0 else NORD)
    dir_ = DIREZIONE[verso_stanza]
    gx, gz = cella(a_in + passo, q_c)
    posa(gx, base, gz, tav.b("blast_furnace", facing=dir_, lit="true"))
    posa(gx, base + 1, gz, tav.b("brick_block"))                    # la cappa
    gx, gz = cella(a_in + passo, q_c - lato)
    posa(gx, base, gz, tav.b("cauldron", level="3"))                # la vasca di tempra
    gx, gz = cella(a_in + 3 * passo, q_c)
    posa(gx, base, gz, tav.b("log", axis="y", material=pal.legno, stripped="false"))
    posa(gx, base + 1, gz, tav.b("anvil", facing="north", damage="0"))    # l'incudine sul ceppo
    gx, gz = cella(a_in + 3 * passo, q_c - 2 * lato)
    posa(gx, base, gz, tav.b("grindstone", face="floor", facing="north"))
    for k, off in enumerate((2, 3)):
        gx, gz = cella(a_in + passo, q_c + off * lato)
        posa(gx, base, gz, tav.b("barrel", facing="up", open="false") if k == 0 else tav.b("chest", facing=dir_, type="single"))


def _allestisci_patrizio(posa, ed: Edificio, tav: TavolozzaEdilizia,
                         pal: Palette, rng: np.random.Generator) -> None:
    """Palazzetto nobiliare: colonne monumentali d'ingresso e balconcino."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    cx = (x0 + x1) // 2
    cz = (z0 + z1) // 2
    colonna = tav.blocco[(ed.stile, "basamento")]
    # Balconcino al primo piano sopra la porta
    if ed.porta == NORD:
        posa(cx - 1, ed.base + ed.altezza_piano, z0 - 1, tav.staccionata(pal.legno))
        posa(cx, ed.base + ed.altezza_piano, z0 - 1, tav.staccionata(pal.legno))
        posa(cx + 1, ed.base + ed.altezza_piano, z0 - 1, tav.staccionata(pal.legno))
    elif ed.porta == SUD:
        posa(cx - 1, ed.base + ed.altezza_piano, z1 + 1, tav.staccionata(pal.legno))
        posa(cx, ed.base + ed.altezza_piano, z1 + 1, tav.staccionata(pal.legno))
        posa(cx + 1, ed.base + ed.altezza_piano, z1 + 1, tav.staccionata(pal.legno))


def _allestisci_baita(posa, ed: Edificio, tav: TavolozzaEdilizia,
                      pal: Palette, rng: np.random.Generator) -> None:
    """Baita del concept: accanto alla porta un portico di legno con la legnaia, la ringhiera di staccionata e la
    lanterna. Il portico e' una tettoia di lastre d'abete su due pali, profonda due blocchi e larga tre."""
    px, pz, dx, dz, lx, lz = _facciata(ed)
    mezza = (ed.larghezza if lx else ed.profondita) // 2
    if mezza < 4:
        return
    base = ed.base
    palo = tav.staccionata("spruce")
    lastra = tav.b("slab", material="spruce", type="bottom", waterlogged="false")
    for lat in (2, 3, 4):
        for d in (1, 2):
            gx, gz = px + lat * lx + d * dx, pz + lat * lz + d * dz
            posa(gx, base + 3, gz, lastra)                       # la copertura
    for lat in (2, 4):                                          # i due pali sul bordo esterno
        for gy in (base, base + 1, base + 2):
            posa(px + lat * lx + 2 * dx, gy, pz + lat * lz + 2 * dz, palo)
    for lat in (3,):                                            # la ringhiera fra i pali
        posa(px + lat * lx + 2 * dx, base, pz + lat * lz + 2 * dz, palo)
    # la legnaia: tronchi sdraiati lungo il muro, due alti e tre lunghi
    asse = "x" if lx else "z"
    for lat in (2, 3, 4):
        for gy in (base, base + 1):
            posa(px + lat * lx + dx, gy, pz + lat * lz + dz,
                 tav.b("log", axis=asse, material="spruce", stripped="true"))
    posa(px + 3 * lx + 2 * dx, base + 2, pz + 3 * lz + 2 * dz, tav.b("lantern", hanging="true"))


def _allestisci_savana(posa, ed: Edificio, tav: TavolozzaEdilizia,
                       pal: Palette, rng: np.random.Generator) -> None:
    """Savana: pergolato in acacia sulla terrazza piana."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    y_tetto = ed.base + ed.piani * ed.altezza_piano
    stacc = tav.staccionata("acacia")
    posa(x0 + 1, y_tetto, z0 + 1, stacc)
    posa(x1 - 1, y_tetto, z0 + 1, stacc)
    posa(x0 + 1, y_tetto + 1, z0 + 1, tav.b("hay_block", axis="y"))
    posa(x1 - 1, y_tetto + 1, z0 + 1, tav.b("hay_block", axis="y"))


def _allestisci_giungla(posa, ed: Edificio, tav: TavolozzaEdilizia,
                        pal: Palette, rng: np.random.Generator) -> None:
    """La capanna della giungla si costruisce tutta in `_costruisci_giungla`."""
    return


def _costruisci_giungla(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio) -> None:
    """La capanna della giungla del concept (docs/concept/giungla): una capanna di bambu e assi di giungla su una
    piattaforma a quota base + 4, retta da quattro grossi tronchi 2 x 2 (i due di dietro salgono come alberi con la
    chioma), con la veranda di tavole e la ringhiera di bambu con le lanterne, la scala a pioli lungo un montante, il
    tetto di fogliame con la gronda di bambu, rampicanti e felci in vaso. Lotto 9 x 9."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    def chioma(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    B = tav.b
    tronco = B("log", axis="y", material="jungle", stripped="false")
    assi = B("planks", material="jungle")
    bambu = B("planks", material="bamboo")
    mosaico = B("bamboo_mosaic")
    ringhiera = tav.staccionata("bamboo")
    foglia = B("leaves", material="jungle", distance="1", persistent="true")
    D = 4                                                         # quota della piattaforma
    # --- la chioma dei due alberi di dietro (prima, cosi la capanna la sovrascrive) ----------------------------
    for cu in (1, Uw - 2):
        cv = Vl - 2
        for dy, r in ((8, 3), (9, 3), (10, 2), (11, 1)):
            for du in range(-r, r + 1):
                for dv in range(-r, r + 1):
                    if abs(du) + abs(dv) <= r + 1 and -1 <= cu + du <= Uw and 0 <= cv + dv <= Vl:
                        chioma(cu + du, cv + dv, dy, foglia)
    # --- i quattro tronchi 2 x 2: davanti alla quota della piattaforma, dietro alti come alberi -----------------
    for cu in (0, Uw - 2):
        for cv, alto in ((1, D), (Vl - 3, 11)):
            for du in range(2):
                for dv in range(2):
                    for y in range(0, alto + 1):
                        metti(cu + du, cv + dv, y, tronco)
    # --- la piattaforma e la ringhiera di bambu con il varco per la scala --------------------------------------------
    for u in range(Uw):
        for v in range(1, Vl):
            metti(u, v, D, assi)
    scala_u = 3
    for u in range(Uw):
        for v in range(1, Vl):
            if (u in (0, Uw - 1) or v in (1, Vl - 1)) and not (v == 1 and u == scala_u):
                if not (u in (0, Uw - 1) and v >= Vl - 3):        # dove passano i tronchi di dietro non c'e ringhiera
                    metti(u, v, D + 1, ringhiera)
    for u in (0, Uw - 1):
        metti(u, 1, D + 2, B("lantern", hanging="false"))
    # --- la scala a pioli lungo un montante -----------------------------------------------------------------------
    for y in range(0, D):
        metti(scala_u, 1, y, tronco)                              # il montante a cui si appoggia
    for y in range(0, D + 2):
        metti(scala_u, 0, y, B("ladder", facing=DIREZIONE[verso(0, -1)], waterlogged="false"))
    # --- la capanna: pareti di bambu e assi di giungla, 7 x 5, sopra la piattaforma ---------------------------------
    hu0, hu1 = 1, Uw - 2
    hv0, hv1 = 3, Vl - 2
    for u in range(hu0, hu1 + 1):
        for v in range(hv0, hv1 + 1):
            interno = hu0 < u < hu1 and hv0 < v < hv1
            for y in range(D + 1, D + 4):
                if interno:
                    metti(u, v, y, tav.aria)
                    continue
                angolo = u in (hu0, hu1) and v in (hv0, hv1)
                metti(u, v, y, tronco if angolo else (mosaico if y == D + 3 else bambu if y == D + 2 else assi))
    pu = (hu0 + hu1) // 2
    for meta, dy in (("lower", 1), ("upper", 2)):
        metti(pu, hv0, D + dy, tav.porta("jungle", OPPOSTO[ed.porta], meta))
    for u in (hu0 + 1, hu1 - 1):
        for y in (D + 2, D + 3):
            metti(u, hv0, y, tav.vetro)
    for y in (D + 2, D + 3):
        metti(hu1, hv0 + 2, y, tav.vetro)
    metti(hu0 + 2, hv0 - 1, D + 4, B("lantern", hanging="true"))
    # --- il tetto: gronda di lastre di bambu a sbalzo, fogliame a gradoni, colmo di mosaico -------------------------
    for u in range(0, Uw):
        for v in range(2, Vl):
            if v in (2, Vl - 1) or u in (0, Uw - 1):
                metti(u, v, D + 4, B("slab", material="bamboo", type="bottom", waterlogged="false"))
    for u in range(hu0, hu1 + 1):
        for v in range(hv0, hv1 + 1):
            metti(u, v, D + 4, bambu)
            metti(u, v, D + 5, foglia)
    for u in range(hu0 + 1, hu1):
        for v in range(hv0 + 1, hv1):
            metti(u, v, D + 6, foglia)
    for u in range(hu0 + 1, hu1):
        metti(u, (hv0 + hv1) // 2, D + 7, mosaico)
    # --- rampicanti sui tronchi di davanti, felci in vaso, baule e banco sulla veranda ------------------------------
    for cu, lato in ((0, "east"), (Uw - 2, "west")):
        u = cu + (2 if lato == "east" else -1)
        for y in (1, 2, 3):
            kw = {"north": "false", "south": "false", "east": "false", "west": "false", "up": "false"}
            kw["west" if lato == "east" else "east"] = "true"
            metti(u, 1, y, B("vine", **kw))
    metti(hu1 - 1, hv0 - 1, D + 1, B("chest", facing=DIREZIONE[verso(0, -1)], type="single"))
    metti(hu1 - 2, hv0 - 1, D + 1, B("barrel", facing="up", open="false"))
    metti(hu0, hv0 - 1, D + 1, B("flower_pot", plant="fern"))
    metti(hu0 + 1, hv0 - 1, D + 1, B("flower_pot", plant="fern"))
    metti(hu1, hv0 - 1, D + 1, B("crafting_table"))


def _allestisci_palude(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette, rng: np.random.Generator) -> None:
    """La palafitta della palude si costruisce tutta in `_costruisci_palude`."""
    return


def _costruisci_palude(out, y0: int, ox: int, oz: int, posa, vuota, tav: TavolozzaEdilizia, pal: Palette,
                       ed: Edificio) -> None:
    """La palafitta della palude del concept (docs/concept/palude): una capanna di legno scuro con il piede di
    ciottoli muschiosi e il tetto coperto di muschio e funghi, su una veranda di tavole retta da grossi pali che escono
    dall'acqua; sulla veranda la ringhiera, il calderone, il banco da alchimia con i barili e una lanterna; una scaletta
    a pioli scende in acqua a sinistra davanti. Lotto 9 x 10: la capanna 6 x 6 in fondo a destra."""
    import dataclasses
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    B = tav.b
    assi = B("planks", material="dark_oak")
    palo = B("log", axis="y", material="dark_oak", stripped="false")
    ringhiera = tav.staccionata("dark_oak")
    fondale = ed.fondale if 0 < ed.fondale < base - 1 else base - 5
    Vh = min(6, Vl - 3)                                           # la capanna e' 6 x 6, in fondo
    Uh = min(6, Uw - 2)
    u0h = Uw - Uh - 0                                             # a destra
    v0h = Vl - Vh
    # la capanna: un edificio a se', con la sua palette (porta verso il lato della veranda)
    gx0, gz0 = P(u0h, v0h)
    gx1, gz1 = P(Uw - 1, Vl - 1)
    capanna = dataclasses.replace(ed, x=min(gx0, gx1), z=min(gz0, gz1), larghezza=abs(gx1 - gx0) + 1,
                                  profondita=abs(gz1 - gz0) + 1, tipologia="palude_capanno", piani=1,
                                  palafitta=False)
    costruisci(out, y0, ox, oz, capanna, tav)
    # la veranda: tavolato su tutto il lotto (sotto la capanna e davanti), a base - 1
    for u in range(Uw):
        for v in range(Vl):
            metti(u, v, -1, assi)
    # i pali: agli angoli, a meta' dei lati e sotto la capanna; il primo davanti a sinistra regge la scaletta
    pali = [(0, 0), (Uw - 1, 0), (0, Vl - 1), (Uw - 1, Vl - 1), (0, Vl // 2), (Uw - 1, Vl // 2), (Uw // 2, 0),
            (Uw // 2, Vl - 1), (u0h, v0h), (Uw // 2, v0h)]
    for u, v in pali:
        gx, gz = P(u, v)
        for gy in range(fondale, base):
            posa(gx, gy, gz, palo)
    # la ringhiera, sul bordo della veranda, con il varco della scaletta e senza la capanna
    scala_u = 1
    for u in range(Uw):
        for v in range(Vl):
            sul_bordo = u in (0, Uw - 1) or v in (0, Vl - 1)
            sotto_capanna = u >= u0h and v >= v0h
            if sul_bordo and not sotto_capanna and (u, v) not in pali and not (v == 0 and u == scala_u):
                metti(u, v, 0, ringhiera)
    # i pali portano anche in alto agli angoli della ringhiera (montanti)
    for u, v in ((0, 0), (Uw - 1, 0)):
        metti(u, v, 0, palo)
        metti(u, v, 1, palo)
    # la scaletta a pioli che scende in acqua, a sinistra davanti
    for y in range(fondale - base + 1, 0):
        metti(scala_u, -1, y, B("ladder", facing=DIREZIONE[verso(0, -1)], waterlogged="false"))
    for y in range(fondale - base, -1):
        metti(scala_u, 0, y, palo)                                # il palo che la regge
    # sulla veranda: il calderone a sinistra, il banco d'alchimia con i barili davanti alla capanna, la lanterna
    metti(1, 2, 0, B("cauldron", level="3"))
    metti(u0h + 1, v0h - 2, 0, B("barrel", facing="up", open="false"))
    metti(u0h + 1, v0h - 2, 1, B("brewing_stand", has_bottle_0="true", has_bottle_1="false", has_bottle_2="true"))
    metti(u0h + 2, v0h - 2, 0, B("barrel", facing="up", open="false"))
    metti(Uw - 2, v0h - 1, 0, B("barrel", facing="up", open="false"))
    metti(Uw - 2, v0h - 2, 0, B("barrel", facing="up", open="false"))
    metti(Uw - 1, 0, 2, B("lantern", hanging="false"))            # sul montante dell'angolo


def _costruisci_pescatore(out, y0: int, ox: int, oz: int, posa, vuota, tav: TavolozzaEdilizia, pal: Palette,
                          ed: Edificio) -> None:
    """Il capanno del pescatore del concept (docs/concept/pescatore): un capanno di assi d'abete 7 x 7 con il tetto a
    capanna (la porta sotto la testata) su una piattaforma di tavole retta da grossi pali di tronco, con davanti una
    striscia di piattaforma con barili, baule e calderone e un molo di 3 passi di larghezza che porta alla riva, con la
    ringhiera di staccionata e la lanterna sul palo di testa. Il lotto e' 9 di fronte e 13 di profondita'; il capanno e'
    in fondo (sull'acqua), il molo davanti (verso la riva)."""
    import dataclasses
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    Vh = min(Vl - 6, 7) if Vl >= 13 else max(Vl - 5, 5)           # profondita' del capanno
    v_capanno = Vl - Vh                                          # dove comincia il capanno, dal fronte

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    B = tav.b
    assi = B("planks", material="spruce")
    palo = B("log", axis="y", material="spruce", stripped="false")
    ringhiera = tav.staccionata("spruce")
    fondale = ed.fondale if 0 < ed.fondale < base - 1 else base - 5
    # la piattaforma del capanno e della striscia davanti (9 x (Vh + 2)) e il molo (5 x 4 + il resto)
    v_piatt = v_capanno - 2                                      # la striscia davanti al capanno
    dock = range(v_piatt)                                        # i passi del molo, dalla riva alla piattaforma
    u_molo = (Uw // 2 - 2, Uw // 2 + 2)                          # il molo: 5 largo, 3 camminabili
    for u in range(Uw):
        for v in range(v_piatt, Vl):
            metti(u, v, -1, assi)
    for u in range(u_molo[0], u_molo[1] + 1):
        for v in dock:
            metti(u, v, -1, assi)
    # i grossi pali di tronco, dal fondale fin sopra il tavolato: agli angoli, a meta' dei lati e ai capi del molo
    pali = [(0, v_piatt), (Uw - 1, v_piatt), (0, Vl - 1), (Uw - 1, Vl - 1), (0, (v_piatt + Vl) // 2),
            (Uw - 1, (v_piatt + Vl) // 2), (Uw // 2, Vl - 1), (u_molo[0], 0), (u_molo[1], 0),
            (u_molo[0], v_piatt - 1), (u_molo[1], v_piatt - 1)]
    for u, v in pali:
        gx, gz = P(u, v)
        for gy in range(fondale, base + 1):
            posa(gx, gy, gz, palo)
    # la ringhiera: sul bordo della piattaforma davanti e sui lati (non dove c'e' il capanno), e ai lati del molo
    for u in range(Uw):
        for v in range(v_piatt, v_capanno):
            if (u in (0, Uw - 1) or v == v_piatt) and (u, v) not in pali and not (
                    v == v_piatt and u_molo[0] < u < u_molo[1]):
                metti(u, v, 0, ringhiera)
    for v in range(v_capanno, Vl):
        for u in (0, Uw - 1):
            if (u, v) not in pali:
                metti(u, v, 0, ringhiera)
    for v in dock:
        for u in (u_molo[0], u_molo[1]):
            if (u, v) not in pali:
                metti(u, v, 0, ringhiera)
    # il palo di testa del molo, alto tre, con la lanterna in cima
    for y in range(0, 3):
        metti(u_molo[0], 0, y, ringhiera)
    metti(u_molo[0], 0, 3, B("lantern", hanging="false"))
    # sulla striscia davanti: barili (due in piedi e uno coricato), il baule e il calderone con l'acqua
    metti(Uw - 2, v_capanno - 1, 0, B("barrel", facing="up", open="false"))
    metti(Uw - 3, v_capanno - 1, 0, B("barrel", facing="up", open="false"))
    metti(Uw - 2, v_capanno - 2, 0, B("barrel", facing=DIREZIONE[verso(0, -1)], open="false"))
    metti(1, v_capanno - 1, 0, B("chest", facing=DIREZIONE[verso(0, -1)], type="single"))
    metti(1, v_capanno - 2, 0, B("cauldron", level="3"))
    # il capanno: un edificio a se' (7 x Vh), con la sua palette e la porta verso il molo
    ux0, ux1 = 1, Uw - 2
    gx0, gz0 = P(ux0, v_capanno)
    gx1, gz1 = P(ux1, Vl - 1)
    capanno = dataclasses.replace(ed, x=min(gx0, gx1), z=min(gz0, gz1), larghezza=abs(gx1 - gx0) + 1,
                                  profondita=abs(gz1 - gz0) + 1, tipologia="pescatore_capanno", piani=1,
                                  palafitta=False)
    costruisci(out, y0, ox, oz, capanno, tav)


def _allestisci_pescatore(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette, rng: np.random.Generator) -> None:
    """Il capanno del pescatore si costruisce tutto in `_costruisci_pescatore`."""
    return


def _costruisci_patrizio(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio) -> None:
    """Il palazzo patrizio del concept (docs/concept/patrizio): un loggiato aperto ad archi sul fronte con la
    porta rientrata, un solo piano nobile a intonaco con quattro balconcini fioriti e persiane scure, una cornice
    con merli di pietra, un tetto a padiglione d'ardesia dalla sommita' piatta di terracotta arancione con due
    abbaini di pietra e un comignolo. Le quote sono quelle di `base`: loggiato 0..3, solaio 4, piano nobile
    5..8, cornice 9, merli e primo giro di tegole 10, sommita' a 13."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Ul = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita      # il fronte del lotto
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza      # la profondita' del lotto
    Uw, Vd = min(Ul, 13), min(Vl, 13)                                    # il palazzo e' 13 x 13
    ou, ov = (Ul - Uw) // 2, Vl - Vd                                     # centrato, in fondo: davanti la piazza

    def P(u: int, v: int) -> tuple[int, int]:
        """(u, v) del palazzo -> (x, z) di mondo: u lungo il fronte, v dal fronte verso il retro."""
        u, v = u + ou, v + ov                       # dal palazzo al lotto
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    # il rettangolo del PALAZZO in coordinate di mondo (il lotto e' piu' grande: davanti c'e' la piazzetta)
    bx0, bx1 = sorted((P(0, 0)[0], P(Uw - 1, Vd - 1)[0]))
    bz0, bz1 = sorted((P(0, 0)[1], P(Uw - 1, Vd - 1)[1]))
    B = tav.b
    pietra = B("stone_bricks", variant="normal")
    crepata = B("stone_bricks", variant="cracked")
    crema = B("sandstone", variant="smooth")
    calcite = B("calcite")
    pilastro = B("smooth_stone")
    uscita, ingresso = verso(0, -1), verso(0, 1)           # verso fuori e verso dentro, dal fronte
    # --- pianta: cinque pilastri e quattro campate sul fronte ----------------------------------------
    pilastri = [round(i * (Uw - 1) / 4) for i in range(5)]
    campate = [(pilastri[i] + 1, pilastri[i + 1] - 1) for i in range(4)]       # (primo, ultimo) u di ogni campata
    porta_u = campate[2][0]                                                       # il portone: sotto la terza campata
    # --- il vuoto, i muri del piano terra e il solaio ----------------------------------------------------
    for u in range(Uw):
        for v in range(Vd):
            gx, gz = P(u, v)
            for y in range(0, 9):
                vuota(gx, base + y, gz)
    for u in range(Uw):
        for v in range(3, Vd):
            bordo = u in (0, Uw - 1) or v in (3, Vd - 1)
            for y in range(4):
                if not bordo:
                    continue
                if v == 3 and 0 < u < Uw - 1:
                    metti(u, v, y, crema)                      # il fondo del loggiato, a intonaco caldo
                else:
                    h = (u * 7 + v * 13 + y * 5) % 9
                    metti(u, v, y, crepata if h == 0 else pietra)
    for u in range(Uw):                                       # il solaio, che e' anche il cordolo del fronte
        for v in range(Vd):
            metti(u, v, 4, pietra)
    vano = (1, 4)                                              # il buco della scala a pioli
    metti(*vano, 4, tav.aria)
    for y in range(0, 5):
        metti(vano[0], vano[1], y, B("ladder", facing=DIREZIONE[verso(1, 0)]))
    # pilastri (1 largo, 2 profondi) con gli archi di gradini rovesciati sopra ogni campata
    for u in pilastri:
        for v in (0, 1):
            for y in range(4):
                metti(u, v, y, pilastro)
    for primo, ultimo in campate:
        metti(primo, 0, 3, tav.scala("stone_brick", verso(-1, 0), meta="top"))
        metti(ultimo, 0, 3, tav.scala("stone_brick", verso(1, 0), meta="top"))
        metti((primo + ultimo) // 2, 1, 3, B("lantern", hanging="true"))
    # il portone a due battenti, rientrato sotto la terza campata
    for k, hinge in enumerate(("left", "right")):
        for meta, dy in (("lower", 0), ("upper", 1)):
            metti(porta_u + k, 3, dy, B("door", facing=DIREZIONE[ingresso], half=meta, hinge=hinge,
                                        material="dark_oak", open="false", powered="false"))
    # finestre dei fianchi del piano terra
    for v in (6, 9):
        if v < Vd - 1:
            for u in (0, Uw - 1):
                metti(u, v, 1, tav.vetro)
                metti(u, v, 2, tav.vetro)
    # --- il piano nobile: intonaco chiaro con fasce crema ------------------------------------------------
    for u in range(Uw):
        for v in range(Vd):
            if not (u in (0, Uw - 1) or v in (0, Vd - 1)):
                continue
            for y in range(5, 9):
                fascia = y in (5, 8)
                metti(u, v, y, crema if fascia else calcite)
    # finestre alte con persiane scure e balconcini: una per campata sul fronte, qualcuna sui fianchi
    for i, (primo, ultimo) in enumerate(campate):
        metti(primo, 0, 6, tav.vetro)
        metti(primo, 0, 7, tav.vetro)
        for du in (-1, 1):                                       # le persiane, fuori dal muro ai lati
            for y in (6, 7):
                metti(primo + du, -1, y, tav.botola("dark_oak", verso=uscita, aperta=True))
        if i < 3:                                                # il balconcino: piastra, ringhiera, fioriera
            for du in (0, 1):
                metti(primo + du, -1, 4, B("slab", material="stone_brick", type="top", waterlogged="false"))
            metti(primo + 1, -1, 5, B("bars", material="iron", north="false", south="false", east="false",
                                      west="false"))
            metti(primo, -1, 5, B("dirt"))
            metti(primo, -1, 6, B("plant", plant_type=("poppy", "dandelion", "cornflower")[i]))
    for v in (3, 6, 9):                                          # finestre sui fianchi e sul retro
        if v < Vd - 1:
            for u in (0, Uw - 1):
                metti(u, v, 6, tav.vetro)
                metti(u, v, 7, tav.vetro)
    for u in (3, 6, 9):
        if u < Uw - 1:
            metti(u, Vd - 1, 6, tav.vetro)
            metti(u, Vd - 1, 7, tav.vetro)
    # il quarto balconcino sul fianco: una finestra con piastra, ringhiera e fioriera fuori
    for dv in (1, 2):
        metti(Uw, dv, 4, B("slab", material="stone_brick", type="top", waterlogged="false"))
    metti(Uw, 2, 5, B("bars", material="iron", north="false", south="false", east="false", west="false"))
    metti(Uw, 1, 5, B("dirt"))
    metti(Uw, 1, 6, B("plant", plant_type="poppy"))
    metti(Uw - 1, 1, 6, tav.vetro)
    metti(Uw - 1, 1, 7, tav.vetro)
    # --- gli interni dal retrofit di Gemini (docs/concept/patrizio/interno.jpg) -------------------------------------
    if Vd >= 12 and Uw >= 12:
        fondo = Vd - 2
        # piano terra: la dispensa (forzieri e barili) a sinistra, la fontanella a nicchia in fondo, lo scalone a destra
        for dv in (5, 6):
            metti(1, dv, 0, B("barrel", facing="up", open="false"))
            metti(2, dv, 0, B("chest", facing=ingresso, type="single", waterlogged="false"))
        for du in (5, 6):
            metti(du, fondo, 0, pietra)
            metti(du, fondo, 1, B("wall", material="stone_brick", up="true", north="none", south="none", east="none",
                                  west="none"))
            metti(du, fondo - 1, 0, B("cauldron", level="3"))
        metti(5, fondo, 2, B("lantern", hanging="false"))
        for i in range(4):                                           # lo scalone: quattro gradini verso il retro
            for du in (Uw - 3, Uw - 2):
                metti(du, 5 + i, i, tav.scala("stone_brick", ingresso))
                metti(du, 5 + i, 4, tav.aria)                           # il vano nel solaio
        for dv in (4, 5, 6, 7, 8):                                  # la balaustra sul bordo dell'apertura
            metti(Uw - 4, dv, 5, B("wall", material="stone_brick", up="true", north="none", south="none",
                                   east="none", west="none"))
        for du in (Uw - 3, Uw - 2):
            metti(du, 4, 5, B("wall", material="stone_brick", up="true", north="none", south="none", east="none",
                              west="none"))
        # piano nobile: il tappeto rosso, il camino, gli scaffali, il seggio, e la camera padronale
        for du in range(4, Uw - 4):
            for dv in range(5, fondo):
                metti(du, dv, 5, B("carpet", color="red"))
        for du in (5, 6, 7):
            for y in (5, 6, 7):
                metti(du, fondo, y, pietra)
        metti(6, fondo - 1, 5, B("campfire", facing=uscita, lit="true", signal_fire="false", waterlogged="false"))
        metti(6, fondo - 2, 5, tav.scala("stone_brick", uscita))      # il seggio d'onore davanti al fuoco
        for dv in range(fondo - 3, fondo + 1):
            for y in (5, 6):
                metti(Uw - 2, dv, y, B("bookshelf"))
        for y in (5, 6):
            metti(Uw - 3, fondo, y, B("bookshelf"))
        metti(1, fondo, 5, B("bed", color="red", facing=ingresso, part="head", occupied="false"))
        metti(1, fondo - 1, 5, B("bed", color="red", facing=ingresso, part="foot", occupied="false"))
        for y in (5, 6):
            metti(0 + 2, fondo, y, B("fence", material="dark_oak", north="false", south="false", east="false",
                                     west="false"))
        metti(2, fondo - 1, 5, B("chest", facing=ingresso, type="single", waterlogged="false"))
        metti(2, fondo - 3, 5, B("lectern", facing=uscita, has_book="false", powered="false"))
        metti(2, fondo - 2, 6, B("lantern", hanging="false"))
    # --- cornice e merli ------------------------------------------------------------------------------------
    for u in range(Uw):
        for v in range(Vd):
            if not (u in (0, Uw - 1) or v in (0, Vd - 1)):
                continue
            metti(u, v, 9, crema)
            if (u + v) % 2 == 0 or (u in (0, Uw - 1) and v in (0, Vd - 1)):
                metti(u, v, 10, pietra)
    # --- il tetto a padiglione, in coordinate di mondo (e' simmetrico) ---------------------------------------
    def tegola(verso_: str, forma: str = "straight") -> int:
        return B("stairs", material=pal.tetto, facing=verso_, half="bottom", shape=forma, waterlogged="false")

    for i in range(1, 5):
        y = base + 9 + i
        a0, a1, b0, b1 = bx0 + i, bx1 - i, bz0 + i, bz1 - i
        if a0 > a1 or b0 > b1:
            break
        for gx in range(a0, a1 + 1):
            for gz in range(b0, b1 + 1):
                if not (gx in (a0, a1) or gz in (b0, b1)):
                    continue
                if gz == b0 and gx == a0:
                    blocco = tegola("south", "outer_left")
                elif gz == b0 and gx == a1:
                    blocco = tegola("south", "outer_right")
                elif gz == b1 and gx == a0:
                    blocco = tegola("east", "outer_left")
                elif gz == b1 and gx == a1:
                    blocco = tegola("north", "outer_left")
                elif gz == b0:
                    blocco = tegola("south")
                elif gz == b1:
                    blocco = tegola("north")
                elif gx == a0:
                    blocco = tegola("east")
                else:
                    blocco = tegola("west")
                posa(gx, y, gz, blocco)
    cima = B("stained_terracotta", color="orange")
    for gx in range(bx0 + 5, bx1 - 4):                            # la sommita' piatta, dentro l'ultimo giro
        for gz in range(bz0 + 5, bz1 - 4):
            posa(gx, base + 13, gz, cima)
    # --- due abbaini di pietra sullo spiovente del fronte -----------------------------------------------------
    for u in (round(Uw * 0.25), round(Uw * 0.75)):
        for du in (-1, 1):
            metti(u + du, 2, 11, pietra)
        metti(u, 2, 11, tav.vetro)
        for du in (-1, 0, 1):
            metti(u + du, 2, 12, B("slab", material="stone_brick", type="bottom", waterlogged="false"))
    # --- la piazzetta davanti con la fontana sull'angolo sinistro --------------------------------------------------
    if ov >= 7:
        for u in range(-ou, Uw + ou):
            for v in range(-ov, 0):
                h = (u * 5 + v * 11) % 7
                metti(u, v, -1, B("stone_bricks", variant="normal") if h == 0 else B("smooth_stone"))
                for y in range(0, 4):
                    metti(u, v, y, tav.aria)               # sgombra l'erba alta e le cose rimaste
        for u in range(1, 6):                                    # la vasca 5 x 5, a due blocchi dal fronte
            for v in range(-7, -2):
                bordo = u in (1, 5) or v in (-7, -3)
                metti(u, v, 0, pietra if bordo else B("water"))
        metti(3, -5, 0, pilastro)                                # il pilastrino al centro
        metti(3, -5, 1, pilastro)
        metti(3, -5, 2, B("water"))                              # e il getto

    # --- il comignolo, sul retro a sinistra ------------------------------------------------------------------------
    cu, cv = 2, Vd - 3
    for y in range(5, 14):
        metti(cu, cv, y, pietra)
    metti(cu, cv, 14, B("campfire", facing="north", lit="true", signal_fire="false", waterlogged="false"))
    for du, dv in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        metti(cu + du, cv + dv, 14, tav.botola("dark_oak", verso=verso(du, dv), aperta=True))


def _costruisci_savana(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio) -> None:
    """La dimora della savana del concept (docs/concept/savana): un cubo d'assi d'acacia 9 x 7 con grandi
    cantonali di tronco, il tetto piano come terrazza (quota base + 4) col parapetto di lastre grigie, la tenda
    arancione e gialla su quattro pali e un orto di meloni, la scala a pioli esterna sul fianco destro; davanti, a
    sinistra, il recinto del bestiame (9 x 4 col lotto da 11) con le balle di fieno e un melone, e un sentiero libero
    fino alla porta."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita
    Vl = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza
    Vb = min(Vl, 7)                                    # il corpo di casa e' profondo 7
    ov = Vl - Vb                                       # il resto, davanti, e' il recinto

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, w: int, y: int, blocco: int) -> None:
        """(u, w): w e' la profondita' dal fronte del CORPO DI CASA (negativa davanti, nel recinto)."""
        gx, gz = P(u, w + ov)
        posa(gx, base + y, gz, blocco)

    B = tav.b
    assi = B("planks", material="acacia")
    tronco = B("log", axis="y", material="acacia", stripped="false")
    zoccolo = B("packed_mud")
    lastra = B("slab", material="smooth_stone", type="bottom", waterlogged="false")
    uscita = verso(0, -1)
    porta_u = Uw - 3                                   # la porta e' a destra del centro, il recinto a sinistra
    # --- il vuoto e il pavimento del corpo di casa, il recinto ----------------------------------------------------
    for u in range(Uw):
        for w in range(Vb):
            for y in range(0, 7):
                metti(u, w, y, tav.aria)
    # --- i muri: zoccolo di fango compresso, assi d'acacia, cantonali di tronco, trave sotto la terrazza ---------
    for u in range(Uw):
        for w in range(Vb):
            if not (u in (0, Uw - 1) or w in (0, Vb - 1)):
                continue
            angolo = u in (0, Uw - 1) and w in (0, Vb - 1)
            for y in range(4):
                if angolo:
                    metti(u, w, y, tronco)
                elif y == 0:
                    metti(u, w, y, zoccolo)
                elif y == 3:
                    metti(u, w, y, B("log", axis="x" if w in (0, Vb - 1) else "z", material="acacia",
                                     stripped="false"))
                else:
                    metti(u, w, y, assi)
    # --- il pavimento della terrazza e il parapetto di lastre grigie, cantonali di tronco alti due --------------
    for u in range(Uw):
        for w in range(Vb):
            metti(u, w, 4, assi)
            if u in (0, Uw - 1) or w in (0, Vb - 1):
                if u in (0, Uw - 1) and w in (0, Vb - 1):
                    metti(u, w, 5, tronco)
                    metti(u, w, 6, tronco)
                else:
                    metti(u, w, 5, lastra)
    # --- la scala a pioli esterna sul fianco destro, con l'imbocco aperto nel parapetto ---------------------------
    metti(Uw - 1, 3, 5, tav.aria)
    for y in range(0, 6):
        metti(Uw, 3, y, B("ladder", facing=DIREZIONE[verso(1, 0)], waterlogged="false"))
    # --- la tenda 3 x 4 nell'angolo in fondo a sinistra: quattro pali, telo a strisce arancione e gialla -----------
    for du in range(3):
        for dv in range(4):
            u, w = 1 + du, 2 + dv
            metti(u, w, 7, B("wool", color="orange" if dv % 2 == 0 else "yellow"))
            if du in (0, 2) and dv in (0, 3):
                for y in (5, 6):
                    metti(u, w, y, tav.staccionata("acacia"))
    # --- l'orto di meloni sulla terrazza, a destra: terra irrigata, un po' d'acqua, due meloni ------------------
    for u in range(5, 8):
        for w in range(2, 5):
            metti(u, w, 4, B("water") if (u, w) == (6, 3) else B("farmland", moisture="7"))
    metti(5, 2, 5, B("melon"))
    metti(7, 4, 5, B("melon"))
    # --- porta, finestre con le persiane, lanterna ------------------------------------------------------------------
    for meta, dy in (("lower", 0), ("upper", 1)):
        metti(porta_u, 0, dy, tav.porta("acacia", OPPOSTO[ed.porta], meta))
    metti(porta_u, -1, 2, B("lantern", hanging="true"))
    for w in (2, 4):
        for y in (1, 2):
            metti(0, w, y, tav.vetro)
            metti(-1, w, y, tav.botola("acacia", verso=verso(-1, 0), aperta=True))
    for y in (1, 2):
        metti(2, Vb - 1, y, tav.vetro)
        metti(Uw - 3, Vb - 1, y, tav.vetro)
    # --- il recinto del bestiame davanti a sinistra (se il lotto e' profondo abbastanza) --------------------------------
    if ov >= 3:
        for u in range(5):
            for w in range(-ov, 0):
                metti(u, w, -1, B("coarse_dirt"))
                bordo = u in (0, 4) or w in (-ov, -1)
                if bordo:
                    if (u, w) == (4, -2):
                        metti(u, w, 0, tav.cancello("acacia", verso(1, 0)))
                    else:
                        metti(u, w, 0, tav.staccionata("acacia"))
        metti(1, -ov + 1, 0, B("hay_block", axis="y"))
        metti(2, -ov + 1, 0, B("hay_block", axis="y"))
        metti(3, -2, 0, B("melon"))
    # un barile e un baule accanto alla porta, a destra del sentiero
    metti(Uw - 1, -1, 0, B("barrel", facing="up", open="false"))
    metti(porta_u - 1, -1, 0, B("barrel", facing="up", open="false"))


def _terrazza_deserto(posa, vuota, tav: TavolozzaEdilizia, pal: Palette, ed: Edificio) -> None:
    """La dimora del deserto del concept: cubo d'arenaria liscia con il tetto piano praticabile come terrazza (quota
    base + 4), il parapetto a gradoni con quattro cantonali e le torce, la scaletta esterna sul fianco destro, il
    baldacchino rosso e giallo su quattro pali di betulla con il tappeto sotto, i vasi di cactus, il portale con la
    tettoia di legno e la lanterna, le persiane aperte alle finestre."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base
    front = {NORD: "n", SUD: "s", OVEST: "w", EST: "e"}[ed.porta]
    Uw = ed.larghezza if ed.porta in (NORD, SUD) else ed.profondita        # il fronte
    Vd = ed.profondita if ed.porta in (NORD, SUD) else ed.larghezza        # la profondita'

    def P(u: int, v: int) -> tuple[int, int]:
        if front == "n":
            return x0 + u, z0 + v
        if front == "s":
            return x1 - u, z1 - v
        if front == "w":
            return x0 + v, z1 - u
        return x1 - v, z0 + u

    def verso(du: int, dv: int) -> int:
        ax, az = P(0, 0)
        bx, bz = P(du, dv)
        dx, dz = bx - ax, bz - az
        return (EST if dx > 0 else OVEST) if dx else (SUD if dz > 0 else NORD)

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = P(u, v)
        posa(gx, base + y, gz, blocco)

    B = tav.b
    liscia = B("sandstone", variant="smooth")
    taglio = B("sandstone", variant="cut")
    lastra = B("slab", material="sandstone", type="bottom", waterlogged="false")
    uscita, dentro = verso(0, -1), verso(0, 1)
    # il pavimento della terrazza, sul solaio
    for u in range(Uw):
        for v in range(Vd):
            metti(u, v, 4, liscia)
    # il parapetto a gradoni: scale e lastre a turno, un cantonale con la torcia a ogni angolo
    scala_stretta = (Uw - 1, 5)                                  # dove la scaletta esterna sbarca sulla terrazza
    for u in range(Uw):
        for v in range(Vd):
            if not (u in (0, Uw - 1) or v in (0, Vd - 1)):
                continue
            if u in (0, Uw - 1) and v in (0, Vd - 1):
                metti(u, v, 5, taglio)
                metti(u, v, 6, B("torch", facing="up"))
            elif (u + v) % 2 == 0:
                verso_in = verso(0, 1) if v == 0 else (verso(0, -1) if v == Vd - 1 else (verso(1, 0) if u == 0
                                                                                           else verso(-1, 0)))
                metti(u, v, 5, tav.scala("sandstone", verso_in))
            else:
                metti(u, v, 5, lastra)
    metti(scala_stretta[0], scala_stretta[1], 5, tav.aria)        # l'imbocco della scaletta
    # la scaletta esterna a giorno sul fianco destro: cinque gradini pieni, dal suolo alla terrazza
    for k in range(5):
        for y in range(k):
            metti(Uw, 1 + k, y, liscia)
        metti(Uw, 1 + k, k, tav.scala("sandstone", dentro))
    # il baldacchino 3 x 4 in un angolo della terrazza: quattro pali, tappeto sotto, tendalino a strisce sopra
    ru0, rv0 = 1, Vd - 5
    for du in range(3):
        for dv in range(4):
            u, v = ru0 + du, rv0 + dv
            metti(u, v, 7, B("wool", color="red" if dv % 2 == 0 else "yellow"))
            if (du in (0, 2)) and (dv in (0, 3)):
                for y in (5, 6):
                    metti(u, v, y, tav.staccionata("birch"))
            else:
                metti(u, v, 5, B("carpet", color="red" if (du + dv) % 2 == 0 else "yellow"))
    # vasi di cactus sulla terrazza
    for u, v in ((Uw - 2, 1), (Uw - 3, 3), (Uw - 2, 3)):
        metti(u, v, 5, B("flower_pot", plant="cactus"))
    # il portale: tettoia di lastre di legno chiaro su due pali, con la lanterna, e un vaso a lato
    porta_u = (Uw - 1) // 2
    for du in (-1, 0, 1):
        for d in (1, 2):
            metti(porta_u + du, -d, 3, B("slab", material="birch", type="top", waterlogged="false"))
    for du in (-1, 1):
        for y in (0, 1, 2):
            metti(porta_u + du, -2, y, tav.staccionata("birch"))
    metti(porta_u + 1, -1, 2, B("lantern", hanging="true"))
    metti(porta_u + 3, -1, 0, B("flower_pot", plant="cactus"))
    # finestre: vetro nel muro e persiana aperta fuori, due sul fronte e due sul fianco sinistro
    for u in (1, Uw - 2):
        for y in (1, 2):
            metti(u, 0, y, tav.vetro)
            metti(u, -1, y, tav.botola("birch", verso=uscita, aperta=True))
    for v in (3, 6):
        if v < Vd - 1:
            for y in (1, 2):
                metti(0, v, y, tav.vetro)
                metti(-1, v, y, tav.botola("birch", verso=verso(-1, 0), aperta=True))


def _facciata(ed: Edificio) -> tuple[int, int, int, int, int, int]:
    """(px, pz, dx, dz, lx, lz): la porta sul suo muro, il verso verso fuori e quello lungo la facciata."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    if ed.porta == NORD:
        return cx, z0, 0, -1, 1, 0
    if ed.porta == SUD:
        return cx, z1, 0, 1, 1, 0
    if ed.porta == OVEST:
        return x0, cz, -1, 0, 0, 1
    return x1, cz, 1, 0, 0, 1


def _portone_locanda(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette, px: int, pz: int) -> None:
    """Il portone a due battenti di quercia: la seconda porta accanto alla prima, con la cerniera dall'altra parte."""
    _px, _pz, dx, dz, lx, lz = _facciata(ed)
    verso = DIREZIONE[OPPOSTO[ed.porta]]
    for meta, dy in (("lower", 0), ("upper", 1)):
        posa(px, ed.base + dy, pz, tav.b("door", facing=verso, half=meta, hinge="left", material="oak",
                                        open="false", powered="false"))
        posa(px + lx, ed.base + dy, pz + lz, tav.b("door", facing=verso, half=meta, hinge="right",
                                                  material="oak", open="false", powered="false"))


def _allestisci_locanda(posa, ed: Edificio, tav: TavolozzaEdilizia,
                        pal: Palette, rng: np.random.Generator) -> None:
    """Locanda del concept: tavolata e botti dentro; fuori l'insegna a sbalzo con la lanterna, due tavoli con
    le panche e un barile accanto al portone."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    _interni_locanda(posa, ed, tav, pal)
    px, pz, dx, dz, lx, lz = _facciata(ed)
    mezza = (ed.larghezza if lx else ed.profondita) // 2
    # l'insegna: un braccio di staccionata sopra la porta a sinistra, con la lanterna appesa
    lat = -2
    sx, sz = px + lat * lx + dx, pz + lat * lz + dz
    posa(sx, ed.base + 2, sz, tav.staccionata("oak"))
    posa(sx, ed.base + 1, sz, tav.b("lantern", hanging="true"))
    # barili e tavoli all'aperto, uno per lato del portone
    for lato in (-1, 1):
        if mezza < 4:
            continue
        bx, bz = px + 2 * lato * lx + 2 * dx, pz + 2 * lato * lz + 2 * dz
        posa(bx, ed.base, bz, tav.b("barrel", facing="up"))
        for d in (2, 3):
            tx, tz = px + 3 * lato * lx + d * dx, pz + 3 * lato * lz + d * dz
            posa(tx, ed.base, tz, tav.staccionata(pal.legno))
            posa(tx, ed.base + 1, tz, tav.b("carpet", color="brown"))
            # le panche: scale che guardano il tavolo, da un lato solo
        panca_x, panca_z = px + 4 * lato * lx + 2 * dx, pz + 4 * lato * lz + 2 * dz
        verso = {(1, 0): EST, (-1, 0): OVEST, (0, 1): SUD, (0, -1): NORD}[(-lato * lx, -lato * lz)]
        posa(panca_x, ed.base, panca_z, tav.scala(pal.legno, verso))


_FACCIA_DA_VETTORE = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}


def _interni_locanda(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette) -> None:
    """Gli interni della locanda dal retrofit di Gemini (docs/concept/locanda/interno.jpg): la taverna con il camino di
    pietra e il fuoco, il bancone con lo scaffale di botti, due tavoli con le panche e le candele, la scala d'abete che
    sale al piano delle camere (nell'angolo nord-ovest, dove il solaio ha gia' il vano), e al primo piano tre camere con
    il letto bianco, il forziere e il banco da lavoro con la lanterna. Tutto e' relativo alla porta: u e' laterale, v e'
    la profondita' verso l'interno."""
    px, pz, dx, dz, lx, lz = _facciata(ed)
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base, alt = ed.base, ed.altezza_piano
    B = tav.b
    dentro = _FACCIA_DA_VETTORE[(-dx, -dz)]                  # il verso dalla porta verso il fondo

    def cella(u: int, v: int) -> tuple[int, int]:
        return px + lx * u - dx * v, pz + lz * u - dz * v

    def libera(gx: int, gz: int) -> bool:
        return x0 + 1 <= gx <= x1 - 1 and z0 + 1 <= gz <= z1 - 1

    # le dimensioni interne nel sistema (u, v)
    vmax = 0
    while libera(*cella(0, vmax + 1)):
        vmax += 1
    umin = umax = 0
    while libera(*cella(umin - 1, 1)):
        umin -= 1
    while libera(*cella(umax + 1, 1)):
        umax += 1
    # la scala: quattro gradini lungo il muro nord da (x0 + 1, z0 + 1) verso est, il primo al livello del solaio
    scala_xz = {(x0 + 1 + i, z0 + 1) for i in range(4)}
    if ed.piani >= 2 and x1 - x0 >= 7:
        for i in range(4):
            gx, gz = x0 + 1 + i, z0 + 1
            posa(gx, base + 3 - i, gz, tav.scala("spruce", OVEST))
            if i in (1, 2):
                posa(gx, base + alt - 1, gz, tav.aria)       # il vano nel solaio, dove si passa di testa
        posa(x0 + 1, base + alt, z0 + 2, tav.b("fence", material="spruce", north="false", south="false",
                                              east="false", west="false"))   # il montante della ringhiera
    else:
        scala_xz = set()

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = cella(u, v)
        if libera(gx, gz) and (gx, gz) not in scala_xz:
            posa(gx, base + y, gz, blocco)

    if vmax < 5 or umax - umin < 5:
        return
    # il camino di pietra con il fuoco, nell'angolo in fondo a sinistra
    for du in (0, 1, 2):
        for y in range(0, 3):
            metti(umin + du, vmax, y, B("cobblestone"))
    metti(umin + 1, vmax - 1, 0, B("campfire", facing=dentro, lit="true", signal_fire="false",
                                   waterlogged="false"))
    metti(umin, vmax - 1, 0, B("cobblestone"))
    metti(umin + 2, vmax - 1, 0, B("cobblestone"))
    # il bancone a L e lo scaffale di botti sul fondo a destra
    for u in range(umax - 4, umax):
        metti(u, vmax - 2, 0, B("planks", material="spruce"))
    for v in range(vmax - 2, vmax - 5, -1):
        metti(umax - 4, v, 0, B("planks", material="spruce"))
    metti(umax - 3, vmax - 3, 1, B("lantern", hanging="false"))
    for u in range(umax - 3, umax + 1):
        metti(u, vmax, 0, B("barrel", facing="up", open="false"))
        metti(u, vmax, 1, B("barrel", facing="up", open="false"))
    # due tavoli di lastre con le candele e le panche, a sinistra
    for v in (3, 6):
        if v > vmax - 3:
            continue
        for du in (3, 4):
            metti(umin + du, v, 0, B("slab", material="spruce", type="bottom", waterlogged="false"))
        metti(umin + 3, v, 1, B("candle", candles="2", lit="true", waterlogged="false"))
        for du, f in ((2, "east"), (5, "west")):
            metti(umin + du, v, 0, tav.scala("spruce", EST if f == "east" else OVEST))
    # il piano delle camere: tre letti bianchi contro il fondo, ognuno col forziere e il banco con la lanterna
    if ed.piani >= 2:
        y = alt + 1                                          # sopra il solaio
        camere = (umin + 1, (umin + umax) // 2, umax - 1)
        for i, u in enumerate(camere):
            metti(u, vmax, y, B("bed", color="white", facing=dentro, part="head", occupied="false"))
            metti(u, vmax - 1, y, B("bed", color="white", facing=dentro, part="foot", occupied="false"))
            metti(u + 1, vmax, y, B("chest", facing=_FACCIA_DA_VETTORE[(dx, dz)], type="single", waterlogged="false"))
            metti(u + 1, vmax - 1, y, B("crafting_table"))
            metti(u + 1, vmax - 1, y + 1, B("lantern", hanging="false"))
        for u in (camere[0] + 2, camere[1] + 2):
            if umin + 2 < u < umax - 1:
                for v in range(vmax - 3, vmax + 1):          # le pareti divisorie fra le camere
                    for yy in range(y, y + 3):
                        metti(u, v, yy, B("planks", material="spruce"))


def _pozzo(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette) -> None:
    """Il pozzo del concept, sul fianco della casa e staccato di due blocchi dal muro: un anello di ciottoli
    3 x 3 alto uno con l'acqua al centro, quattro pali di staccionata d'abete alti due ai quattro angoli, un
    cupolino di scale e lastre d'abete a base + 3 e dal centro del cupolino una staccionata che scende verso
    l'acqua (la catena)."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    if ed.porta in (NORD, SUD):
        cx = x0 - 4
        cz = z0 + 2 if ed.porta == NORD else z1 - 2
    else:
        cz = z0 - 4
        cx = x0 + 2 if ed.porta == OVEST else x1 - 2
    base = ed.base
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            if (dx, dz) == (0, 0):
                posa(cx, base, cz, tav.b("water"))
            else:
                posa(cx + dx, base, cz + dz, tav.b("cobblestone"))
    palo = tav.staccionata("spruce")
    for dx, dz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        for gy in (base + 1, base + 2):
            posa(cx + dx, gy, cz + dz, palo)
        posa(cx + dx, base + 3, cz + dz, tav.b("slab", material="spruce", type="bottom", waterlogged="false"))
    for verso, (dx, dz) in ((NORD, (0, -1)), (SUD, (0, 1)), (OVEST, (-1, 0)), (EST, (1, 0))):
        # le scale salgono verso il centro: il dorso alto e' dalla parte del colmo
        posa(cx + dx, base + 3, cz + dz, tav.scala("spruce", OPPOSTO[verso]))
    posa(cx, base + 3, cz, tav.b("slab", material="spruce", type="top", waterlogged="false"))
    posa(cx, base + 2, cz, palo)               # la catena


def _allestisci_graticcio(posa, ed: Edificio, tav: TavolozzaEdilizia,
                          pal: Palette, rng: np.random.Generator) -> None:
    """Graticcio: quasi tutto e' gia' in `costruisci` (sbalzo e mensole, croci, camino di mattoni); qui il pozzo."""
    _pozzo(posa, ed, tav, pal)


def _allestisci_deserto(posa, ed: Edificio, tav: TavolozzaEdilizia,
                        pal: Palette, rng: np.random.Generator) -> None:
    """Deserto: terrazza in arenaria con muretti e vasi d'ombra."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    posa(x0 + 1, ed.base, z0 + 1, tav.b("flower_pot", plant="cactus", update="false"))


def _allestisci_bottega(posa, ed: Edificio, tav: TavolozzaEdilizia,
                        pal: Palette, rng: np.random.Generator) -> None:
    """Bottega artigiana: bancone di vendita con botte e mercanzie."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    posa(x1 - 1, ed.base, z0 + 1, tav.b("barrel", facing="up"))
    if ed.larghezza < 7 and ed.profondita < 7:
        return
    _interni_bottega(posa, ed, tav)
    # la bancarella davanti alla bottega: bancone, tendalino a strisce rosse e bianche, due pali
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    if ed.porta == NORD:
        px, pz, dx, dz, lx, lz = cx, z0, 0, -1, 1, 0
    elif ed.porta == SUD:
        px, pz, dx, dz, lx, lz = cx, z1, 0, 1, 1, 0
    elif ed.porta == OVEST:
        px, pz, dx, dz, lx, lz = x0, cz, -1, 0, 0, 1
    else:
        px, pz, dx, dz, lx, lz = x1, cz, 1, 0, 0, 1
    mezza = (ed.larghezza if lx else ed.profondita) // 2
    laterali = [lat for lat in (2, 3, 4) if lat < mezza]
    for lat in laterali:
        cx_, cz_ = px + lat * lx, pz + lat * lz
        banco = (cx_ + dx, cz_ + dz)
        posa(banco[0], ed.base, banco[1], tav.b("planks", material="oak"))
        posa(banco[0], ed.base + 1, banco[1], tav.b("slab", material="smooth_stone", type="bottom",
                                                    waterlogged="false"))
        colore = "red" if lat % 2 == 0 else "white"
        posa(cx_ + 2 * dx, ed.base + 2, cz_ + 2 * dz, tav.b("wool", color=colore))
        posa(banco[0], ed.base + 2, banco[1], tav.b("wool", color=colore))
    if laterali:
        for lat in (laterali[0], laterali[-1]):
            for gy in (ed.base, ed.base + 1):
                posa(px + lat * lx + 2 * dx, gy, pz + lat * lz + 2 * dz, tav.staccionata(pal.legno))


def _interni_bottega(posa, ed: Edificio, tav: TavolozzaEdilizia) -> None:
    """Gli interni della bottega dal retrofit di Gemini (docs/concept/bottega/interno.jpg), relativi alla porta: sotto
    la fornace, il banco da lavoro e la mola in fondo a sinistra, il bancone a L di quercia con la lastra liscia e le
    casse e i barili delle merci; la scala di quercia lungo il muro nord (dove il solaio ha il vano); sopra il letto
    rosso con il comodino fiorito, il camino di mattoni con il fuoco, il tavolo con la panca e l'armadio."""
    px, pz, dx, dz, lx, lz = _facciata(ed)
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base, alt = ed.base, ed.altezza_piano
    B = tav.b
    dentro = _FACCIA_DA_VETTORE[(-dx, -dz)]
    verso_porta = _FACCIA_DA_VETTORE[(dx, dz)]

    def cella(u: int, v: int) -> tuple[int, int]:
        return px + lx * u - dx * v, pz + lz * u - dz * v

    def libera(gx: int, gz: int) -> bool:
        return x0 + 1 <= gx <= x1 - 1 and z0 + 1 <= gz <= z1 - 1

    vmax = 0
    while libera(*cella(0, vmax + 1)):
        vmax += 1
    umin = umax = 0
    while libera(*cella(umin - 1, 1)):
        umin -= 1
    while libera(*cella(umax + 1, 1)):
        umax += 1
    if vmax < 5 or umax - umin < 5:
        return
    scala_xz: set[tuple[int, int]] = set()
    if ed.piani >= 2 and x1 - x0 >= 7:
        lungo_x = ed.porta in (EST, OVEST)            # la scala corre lungo un muro di fianco, mai sul fondo o sulla porta
        for i in range(4):
            gx, gz = (x0 + 1 + i, z0 + 1) if lungo_x else (x0 + 1, z0 + 1 + i)
            scala_xz.add((gx, gz))
            posa(gx, base + 3 - i, gz, tav.scala("oak", OVEST if lungo_x else NORD))
            if i in (1, 2):
                posa(gx, base + alt - 1, gz, tav.aria)

    # lo specchio: se l'angolo della scala e' in fondo a sinistra, la fornace va a destra
    d0 = abs(cella(umin, vmax)[0] - (x0 + 1)) + abs(cella(umin, vmax)[1] - (z0 + 1))
    d1 = abs(cella(umax, vmax)[0] - (x0 + 1)) + abs(cella(umax, vmax)[1] - (z0 + 1))
    specchio = d0 < d1

    def metti(u: int, v: int, y: int, blocco: int) -> None:
        gx, gz = cella(umin + umax - u if specchio else u, v)
        if libera(gx, gz) and (gx, gz) not in scala_xz:
            posa(gx, base + y, gz, blocco)

    # piano terra: fornace, banco e mola in fondo a sinistra
    metti(umin, vmax, 0, B("furnace", facing=verso_porta, lit="true"))
    metti(umin + 1, vmax, 0, B("furnace", facing=verso_porta, lit="false"))
    metti(umin, vmax - 1, 0, B("crafting_table"))
    metti(umin + 1, vmax - 1, 0, B("grindstone", face="floor", facing=dentro))
    # il bancone a L di vendita e le merci
    for u in range(umin + 1, umin + 4):
        metti(u, 3, 0, B("planks", material="oak"))
        metti(u, 3, 1, B("slab", material="smooth_stone", type="bottom", waterlogged="false"))
    for v in (1, 2):
        metti(umin + 3, v, 0, B("planks", material="oak"))
        metti(umin + 3, v, 1, B("slab", material="smooth_stone", type="bottom", waterlogged="false"))
    metti(umin, 1, 0, B("barrel", facing="up", open="false"))
    metti(umin + 1, 1, 0, B("chest", facing=verso_porta, type="single", waterlogged="false"))
    metti(umin + 2, 1, 0, B("barrel", facing="up", open="false"))
    metti(umin + 2, 2, 1, B("lantern", hanging="false"))
    # primo piano: il letto rosso a destra, il comodino fiorito e l'armadio; il camino a sinistra con il tavolo
    if ed.piani >= 2:
        y = alt + 1
        metti(umax, vmax, y, B("bed", color="red", facing=dentro, part="head", occupied="false"))
        metti(umax, vmax - 1, y, B("bed", color="red", facing=dentro, part="foot", occupied="false"))
        metti(umax - 1, vmax, y, B("barrel", facing="up", open="false"))
        metti(umax - 1, vmax - 1, y, B("flower_pot", plant="poppy"))
        metti(umax - 1, vmax - 2, y, B("chest", facing=verso_porta, type="single", waterlogged="false"))
        for yy in range(y, y + 3):
            metti(umin, vmax, yy, B("brick_block"))
            metti(umin + 1, vmax, yy, B("brick_block"))
        metti(umin, vmax - 1, y, B("campfire", facing=dentro, lit="true", signal_fire="false", waterlogged="false"))
        for u in (umin + 2, umin + 3):
            metti(u, vmax - 3, y, B("slab", material="oak", type="bottom", waterlogged="false"))
        metti(umin + 2, vmax - 4, y, tav.scala("oak", {(1, 0): EST, (-1, 0): OVEST, (0, 1): SUD, (0, -1): NORD}[(-dx, -dz)]))


def _mensole_sbalzo(posa, tav: TavolozzaEdilizia, pal: Palette, x0: int, x1: int, z0: int, z1: int,
                    gy: int, passo: int, corrente_x: int, corrente_z: int) -> None:
    """Sotto il primo piano che sporge: una trave di quercia tutt'attorno, a livello del solaio, e sotto la
    trave una mensola (scala rovesciata) in corrispondenza di ogni montante e agli angoli."""
    for gx in range(x0 - 1, x1 + 2):
        for gz in range(z0 - 1, z1 + 2):
            if not (gx in (x0 - 1, x1 + 1) or gz in (z0 - 1, z1 + 1)):
                continue
            angolo = gx in (x0 - 1, x1 + 1) and gz in (z0 - 1, z1 + 1)
            if angolo:
                posa(gx, gy, gz, tav.b("log", axis="y", material=pal.legno, stripped="false"))
                continue
            posa(gx, gy, gz, corrente_x if gz in (z0 - 1, z1 + 1) else corrente_z)
            sul_montante = ((gz in (z0 - 1, z1 + 1) and (gx - x0) % passo == 0)
                            or (gx in (x0 - 1, x1 + 1) and (gz - z0) % passo == 0))
            if sul_montante:
                verso = SUD if gz == z0 - 1 else (NORD if gz == z1 + 1 else (EST if gx == x0 - 1 else OVEST))
                posa(gx, gy - 1, gz, tav.scala(pal.legno, verso, meta="top"))


def _vano_graticcio(rel: int, piano: int, passo: int, larghezza: int) -> bool:
    """Una finestra 1x2 al centro del modulo (colonna 2 fra due montanti); ai piani alti un modulo si' e uno
    no, gli altri hanno la croce di travi. `rel` e' la distanza dall'angolo del piano."""
    if rel % passo != 2:
        return False
    return piano == 0 or (rel // passo) % 2 == 1


def _croce_graticcio(gx: int, gz: int, k: int, xa: int, xb: int, za: int, zb: int, passo: int):
    """Se la cella (gx, gz) a quota k del piano, su una parete del piano alto, appartiene alla croce di
    Sant'Andrea di un modulo largo 3 e alto 3: "centro" per il blocco pieno, "angolo" per le quattro scale,
    None per il resto (resta intonaco). I moduli con la finestra non hanno croce."""
    lungo_z = gz in (za, zb)                       # parete lungo x
    pos, a0, a1 = (gx, xa, xb) if lungo_z else (gz, za, zb)
    rel = pos - a0
    c = rel % passo
    if not (1 <= c <= 3) or rel - c + passo > a1 - a0:     # il modulo deve avere il montante a destra
        return None
    if (rel // passo) % 2 == 1:                            # i moduli dispari hanno la finestra
        return None
    if (c, k) == (2, 1):
        return "centro"
    return "angolo" if (c in (1, 3) and k in (0, 2)) else None


def _croce_scala(tav: TavolozzaEdilizia, pal: Palette, gx: int, gz: int, k: int, za: int, zb: int,
                 xa: int, xb: int, passo: int) -> int:
    """Una scala di un braccio della croce: dorso verso il centro del modulo, rovesciata in alto."""
    lungo_x = gz in (za, zb)
    pos, a0 = (gx, xa) if lungo_x else (gz, za)
    c = (pos - a0) % passo
    if lungo_x:
        verso = EST if c == 1 else OVEST
    else:
        verso = SUD if c == 1 else NORD
    return tav.scala(pal.legno, verso, meta="top" if k == 2 else "bottom")


def _fioriera(posa, tav: TavolozzaEdilizia, pal: Palette, gx: int, gy: int, gz: int,
              dx: int, dz: int) -> None:
    """Una fioriera sotto la finestra, fuori dal muro: terra, un fiore sopra e davanti una botola in piedi
    (la cassetta di legno dell'immagine). (dx, dz) e' il verso verso l'esterno."""
    posa(gx + dx, gy, gz + dz, tav.b("dirt"))
    fiori = ("poppy", "cornflower", "dandelion")
    posa(gx + dx, gy + 1, gz + dz, tav.b("plant", plant_type=fiori[(gx + gz) % 3]))
    verso = NORD if dz < 0 else (SUD if dz > 0 else (OVEST if dx < 0 else EST))
    posa(gx + 2 * dx, gy, gz + 2 * dz, tav.botola(pal.legno, verso=verso, meta="bottom", aperta=True))


def _abbaino_bottega(posa, ed: Edificio, tav: TavolozzaEdilizia, lungo_x: bool, g: int, passi: int,
                     cima: int, a0: int, a1: int, b0: int, b1: int, scarto: int = 0,
                     tetto: str = "deepslate_tile", telaio: str = "oak") -> None:
    """L'abbaino della bottega, sullo spiovente verso la strada: una finestra incorniciata di legno
    nella falda e una piccola tettoia di lastre d'ardesia sopra. Dietro c'e' il sottotetto."""
    k = passi - 3
    if lungo_x:
        q = b1 - k if ed.porta == SUD else b0 + k
    else:
        q = b1 - k if ed.porta == EST else b0 + k
    gy = cima - g + k
    a_c = (a0 + a1) // 2 + scarto
    cella = (lambda a: (a, q)) if lungo_x else (lambda a: (q, a))
    for a in (a_c - 1, a_c + 1):
        gx, gz = cella(a)
        posa(gx, gy, gz, tav.b("planks", material=telaio))
    gx, gz = cella(a_c)
    posa(gx, gy, gz, tav.vetro)
    for a in (a_c - 1, a_c, a_c + 1):
        gx, gz = cella(a)
        posa(gx, gy + 1, gz, tav.b("slab", material=tetto, type="bottom", waterlogged="false"))


def _camino_rurale(posa, ed: Edificio, tav: TavolozzaEdilizia, pal: Palette, lungo_x: bool,
                   g: int, passi: int, cima: int, b0: int, mattoni: bool = False,
                   forgia: bool = False) -> None:
    """Il camino del concept: una canna di ciottoli lungo il muro di testata, vicino al colmo, che esce
    dalla falda larga 2 x 2 e si restringe a 1 x 1 sotto il cappello (fuoco da campo fra quattro botole
    in piedi). Dentro la casa e' una canna 1 x 1 addossata al muro di testata, dal pavimento in su."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    porta = ed.porta
    if lungo_x:
        a_in, passo = (x1 - 1, -1) if porta != EST else (x0 + 1, 1)
        lato = -1 if porta == SUD else 1
    else:
        a_in, passo = (z1 - 1, -1) if porta != SUD else (z0 + 1, 1)
        lato = -1 if porta == OVEST else 1
    q_colmo = b0 + passi - 1                       # la riga del colmo, nell'asse della pendenza
    q_c = q_colmo + lato                           # la riga accanto: lo spiovente piu' alto
    y_colmo = cima - g + passi - 1
    y_spiovente = y_colmo - 1

    def cella(a: int, q: int) -> tuple[int, int]:
        return (a, q) if lungo_x else (q, a)

    pietra = tav.b("brick_block") if mattoni else tav.b("cobblestone")
    # la canna dal pavimento fino a un blocco sopra il colmo
    gx, gz = cella(a_in, q_c)
    for gy in range(ed.base, y_colmo + 2):
        posa(gx, gy, gz, pietra)
    # il corpo largo 2 x 2 sopra la falda: parte dal colmo e dallo spiovente, dove le scale lo reggono
    for a, q, da in ((a_in + passo, q_c, y_spiovente), (a_in, q_colmo, y_colmo),
                     (a_in + passo, q_colmo, y_colmo)):
        gx, gz = cella(a, q)
        for gy in range(da, y_colmo + 2):
            posa(gx, gy, gz, pietra)
    if forgia:
        _forgia(posa, ed, tav, pal, cella, a_in, passo, q_c, lato)
    # restringimento e cappello
    gx, gz = cella(a_in, q_c)
    posa(gx, y_colmo + 2, gz, pietra)
    posa(gx, y_colmo + 3, gz, tav.b("campfire", facing="north", lit="true",
                                    signal_fire="false", waterlogged="false"))
    for verso, (dx, dz) in ((NORD, (0, -1)), (SUD, (0, 1)), (OVEST, (-1, 0)), (EST, (1, 0))):
        if mattoni:      # il cappello di mattoni: scale che salgono verso fuori, a collare del fuoco
            posa(gx + dx, y_colmo + 3, gz + dz, tav.scala("brick", verso))
        else:
            posa(gx + dx, y_colmo + 3, gz + dz, tav.botola(pal.legno, verso=verso, meta="bottom", aperta=True))


def _allestisci_rurale(posa, ed: Edificio, tav: TavolozzaEdilizia,
                       pal: Palette, rng: np.random.Generator) -> None:
    """Casetta rurale rustica identica al concept art:
    - Portico coperto davanti alla porta con gradino in ciottoli e lanterna appesa a catena
    - Catasta di legna da ardere appoggiata al muro laterale
    - Orticello recintato con colture e acqua a raso terra
    """
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    base = ed.base

    # 1. Portico coperto e lanterna all'ingresso
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    porta = ed.porta
    if porta == NORD:
        px, pz, dx, dz, lat_x, lat_z = cx, z0, 0, -1, 1, 0
    elif porta == SUD:
        px, pz, dx, dz, lat_x, lat_z = cx, z1, 0, 1, 1, 0
    elif porta == OVEST:
        px, pz, dx, dz, lat_x, lat_z = x0, cz, -1, 0, 0, 1
    else:  # EST
        px, pz, dx, dz, lat_x, lat_z = x1, cz, 1, 0, 0, 1

    # Marciapiede/veranda d'ingresso in ciottoli a raso terra (largo 3, profondo 2)
    for d in (1, 2):
        for lat in (-1, 0, 1):
            posa(px + d * dx + lat * lat_x, base - 1, pz + d * dz + lat * lat_z, tav.b("cobblestone"))
    # Vano frontale perfettamente libero da ostacoli per mostrare e rendere accessibile la porta
    for d in (1, 2):
        posa(px + d * dx, base, pz + d * dz, tav.aria)
        posa(px + d * dx, base + 1, pz + d * dz, tav.aria)
    # Paletti laterali anteriori della tettoia (a d=2, alti 3 blocchi)
    palo_l = tav.staccionata(pal.legno)
    for gy in (base, base + 1, base + 2):
        posa(px + 2 * dx - lat_x, gy, pz + 2 * dz - lat_z, palo_l)
        posa(px + 2 * dx + lat_x, gy, pz + 2 * dz + lat_z, palo_l)
    # Tettoietta continua del portico in legno a quota base + 3
    tettoia = tav.scala("spruce", OPPOSTO[porta])      # sale verso il muro: la falda del portico
    for d in (1, 2):
        for lat in (-1, 0, 1):
            posa(px + d * dx + lat * lat_x, base + 3, pz + d * dz + lat * lat_z, tettoia)
    # Lanterna appesa sotto il tetto del portico sopra l'architrave (base + 2)
    posa(px + 2 * dx, base + 2, pz + 2 * dz, tav.b("lantern", hanging="true"))

    # 2. Catasta di legna da ardere sul lato destro (in primo piano rispetto all'orto)
    if porta == NORD:
        legna_x = x1 + 1
        legna_z = z0 + 1
        trave_legna = tav.b("log", axis="z", material="spruce", stripped="true")
        posa(legna_x, base, legna_z, trave_legna)
        posa(legna_x, base, legna_z + 1, trave_legna)
        posa(legna_x, base + 1, legna_z, trave_legna)
        posa(legna_x, base + 1, legna_z + 1, tav.b("slab", material="spruce", type="bottom"))
        
        # 3. Orticello recintato subito dopo la legnaia
        ox0, ox1 = x1 + 1, x1 + 5
        oz0, oz1 = z0 + 3, z0 + 7
    elif porta == SUD:
        legna_x = x0 - 1
        legna_z = z1 - 2
        trave_legna = tav.b("log", axis="z", material="spruce", stripped="true")
        posa(legna_x, base, legna_z, trave_legna)
        posa(legna_x, base, legna_z + 1, trave_legna)
        posa(legna_x, base + 1, legna_z, trave_legna)
        posa(legna_x, base + 1, legna_z + 1, tav.b("slab", material="spruce", type="bottom"))
        ox0, ox1 = x0 - 5, x0 - 1
        oz0, oz1 = z1 - 7, z1 - 3
    else:
        legna_x = x0 + 1
        legna_z = z1 + 1
        trave_legna = tav.b("log", axis="x", material="spruce", stripped="true")
        posa(legna_x, base, legna_z, trave_legna)
        posa(legna_x + 1, base, legna_z, trave_legna)
        posa(legna_x, base + 1, legna_z, trave_legna)
        posa(legna_x + 1, base + 1, legna_z, tav.b("slab", material="spruce", type="bottom"))
        ox0, ox1 = x0 + 3, x0 + 7
        oz0, oz1 = z1 + 1, z1 + 5

    stacc = tav.staccionata(pal.legno)
    for ox in range(ox0, ox1 + 1):
        for oz in range(oz0, oz1 + 1):
            bordo_orto = ox in (ox0, ox1) or oz in (oz0, oz1)
            if bordo_orto:
                if ox == (ox0 + ox1) // 2 and oz == oz1:
                    canc = tav.cancello(pal.legno, SUD) if hasattr(tav, "cancello") else tav.b("fence_gate", material=pal.legno, facing="south")
                    posa(ox, base, oz, canc)
                else:
                    posa(ox, base, oz, stacc)
            else:
                if ox == ox0 + 2:
                    posa(ox, base - 1, oz, tav.b("water"))
                else:
                    posa(ox, base - 1, oz, tav.b("farmland", moisture="7"))
                    posa(ox, base, oz, tav.b("wheat", age="7") if oz % 2 == 0 else tav.b("carrots", age="7"))


def _allestisci_tipologia(posa, vuota, ed: Edificio, tav: TavolozzaEdilizia,
                          pal: Palette, rng: np.random.Generator) -> None:
    t = getattr(ed, "tipologia", "rurale")
    if t == "ranch":
        _allestisci_ranch(posa, vuota, ed, tav, pal, rng)
    elif t == "mulino":
        _allestisci_mulino(posa, ed, tav, pal, rng)
    elif t == "fucina":
        _allestisci_fucina(posa, ed, tav, pal, rng)
    elif t == "patrizio":
        _allestisci_patrizio(posa, ed, tav, pal, rng)
    elif t == "baita":
        _allestisci_baita(posa, ed, tav, pal, rng)
    elif t == "savana":
        _allestisci_savana(posa, ed, tav, pal, rng)
    elif t == "giungla":
        _allestisci_giungla(posa, ed, tav, pal, rng)
    elif t == "palude":
        _allestisci_palude(posa, ed, tav, pal, rng)
    elif t == "pescatore":
        _allestisci_pescatore(posa, ed, tav, pal, rng)
    elif t == "locanda":
        _allestisci_locanda(posa, ed, tav, pal, rng)
    elif t == "graticcio":
        _allestisci_graticcio(posa, ed, tav, pal, rng)
    elif t == "deserto":
        _allestisci_deserto(posa, ed, tav, pal, rng)
    elif t == "bottega":
        _allestisci_bottega(posa, ed, tav, pal, rng)
    elif t == "rurale":
        _allestisci_rurale(posa, ed, tav, pal, rng)

# --------------------------------------------------------------------------
# Banchi del mercato
# --------------------------------------------------------------------------

@dataclass
class Banco:
    """Un chiosco di mercato: quattro pali di tronco, un tendone a scacchi, il bancone con la
    merce, un forziere e una lanterna. Largo 5 lungo il bancone e profondo 3."""
    x: int
    z: int
    base: int
    verso: int = NORD          # da che parte si serve il cliente
    merce: str = "frutta"
    seme: int = 0

    LUNGHEZZA = 6          # il banco di 5 e il cavalletto della merce a fianco
    PROFONDITA = 5

    @staticmethod
    def misure(verso: int) -> tuple[int, int]:
        """(dimensione in x, dimensione in z) del chiosco: il bancone corre lungo x se il
        cliente sta a nord o a sud, lungo z altrimenti."""
        if verso in (NORD, SUD):
            return Banco.LUNGHEZZA, Banco.PROFONDITA
        return Banco.PROFONDITA, Banco.LUNGHEZZA

    def cornice(self):
        from .banchi import cornice
        return cornice(self)

    def posto_venditore(self) -> tuple[float, float]:
        from .banchi import posto_venditore
        return posto_venditore(self)

    @property
    def x1(self) -> int: return self.x + self.misure(self.verso)[0]
    @property
    def z1(self) -> int: return self.z + self.misure(self.verso)[1]


MERCE = {
    "frutta":  (("melon", {}), ("pumpkin", {}), ("hay_block", {"axis": "y"})),
    "carne":   (("smoker", {"facing": "north", "lit": "false"}),
                ("cauldron", {"level": "0"}), ("campfire", {"facing": "north",
                 "lit": "true", "signal_fire": "false", "waterlogged": "false"})),
    "pesce":   (("barrel", {"facing": "up", "open": "false"}),
                ("cauldron", {"level": "0"}),
                ("barrel", {"facing": "up", "open": "false"})),
    "verdura": (("composter", {"level": "0"}), ("hay_block", {"axis": "y"}),
                ("composter", {"level": "0"})),
}
# i tendoni sono a scacchi di tre colori, come nei mercati dei villaggi
# Il tendone del concept (docs/concept/banchi): a scacchi bianco e un colore, uno per merce.
TENDA = {"frutta": ("red", "white"), "carne": ("red", "white"),
         "pesce": ("blue", "white"), "verdura": ("yellow", "white")}


def costruisci_banco(out: np.ndarray, y0: int, ox: int, oz: int,
                     b: Banco, tav: TavolozzaEdilizia) -> None:
    """Un chiosco di mercato dentro l'array di chunk: 6 per 5, alto 6 (e' il disegno a mano di `banchi.py`).

    Quattro pali di abete, la parete di fondo con le librerie, il bancone di quercia con il vasetto, botti e forziere dietro,
    il tendone a due falde a righe (del colore della merce), la lanterna e a fianco il cavalletto con la merce."""
    from .banchi import disegna

    H = out.shape[1]

    def posa(gx, gy, gz, blocco):
        lx, lz, ly = gx - ox, gz - oz, gy - y0
        if 0 <= lx < 16 and 0 <= lz < 16 and 0 <= ly < H:
            out[lx, ly, lz] = blocco

    def vuoto(gx, gy, gz):
        lx, lz, ly = gx - ox, gz - oz, gy - y0
        return 0 <= lx < 16 and 0 <= lz < 16 and 0 <= ly < H and out[lx, ly, lz] == tav.aria

    disegna(posa, vuoto, tav, b, TENDA.get(b.merce, TENDA["frutta"]), b.merce)


def indice_banchi(banchi: list[Banco], passo: int = 16) -> dict:
    fuori: dict[tuple[int, int], list[int]] = {}
    for i, b in enumerate(banchi):
        for cz in range((b.z - 1) // passo, (b.z1 + 1) // passo + 1):
            for cx in range((b.x - 1) // passo, (b.x1 + 1) // passo + 1):
                fuori.setdefault((cx, cz), []).append(i)
    return fuori


def posto_di_lavoro(out: np.ndarray, y0: int, ox: int, oz: int,
                    ed: "Edificio", tav: TavolozzaEdilizia, cella: tuple | None = None) -> None:
    """Mette il banco del mestiere dentro una casa di template.

    Una casa disegnata a mano non sa niente dei nostri mestieri, ma il banco
    non e' arredamento: in Minecraft e' il **posto di lavoro** che l'abitante
    rivendica, e senza quello il fabbro che ci abita dentro resta un
    disoccupato con il cappello da fabbro.

    Si cerca una cella d'aria al piano terra con del pieno sotto, partendo dal
    centro e allargandosi: cosi' il banco finisce in mezzo alla stanza se c'e'
    una stanza, e non finisce dentro un muro se non c'e'.
    """
    nome = BOTTEGA.get(ed.mestiere)
    if not nome:
        return
    banco = _arredo(tav, nome[0], NORD)
    H = out.shape[1]
    if cella is not None:
        # una cella gia' scelta dentro la casa (vedi `template.posti_in_piedi`): niente ricerca
        wx, wy, wz = cella
        lx, ly, lz = wx - ox, wy - y0, wz - oz
        if 0 <= lx < 16 and 0 <= lz < 16 and 1 <= ly < H and out[lx, ly, lz] == tav.aria:
            out[lx, ly, lz] = banco
        return
    cx, cz = (ed.x + ed.x1) // 2, (ed.z + ed.z1) // 2
    ly = ed.base - y0
    if not (1 <= ly < H):
        return
    for r in range(0, max(ed.larghezza, ed.profondita) // 2 + 1):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if max(abs(dx), abs(dz)) != r:
                    continue
                lx, lz = cx + dx - ox, cz + dz - oz
                if not (0 <= lx < 16 and 0 <= lz < 16):
                    continue
                if out[lx, ly, lz] != tav.aria:
                    continue
                if out[lx, ly - 1, lz] == tav.aria:
                    continue
                out[lx, ly, lz] = banco
                return


def punto_lavoro(ed: Edificio) -> tuple[float, float, float]:
    """Dove sta l'abitante, dentro la sua casa: in mezzo alla stanza."""
    # la casetta rurale ha il pavimento di ciottoli un blocco sopra la quota di base: ci si cammina da base + 1
    rialzo = 1.0 if getattr(ed, "tipologia", "") == "rurale" else 0.0
    return ((ed.x + ed.x1) / 2.0, float(ed.base) + rialzo, (ed.z + ed.z1) / 2.0)


def ingombro(ed: Edificio, margine: int = 2) -> tuple[int, int, int, int]:
    """Riquadro (x0, z0, x1, z1) che l'edificio puo' toccare, gronda inclusa."""
    m = margine + ed.gronda_tetto
    x0, z0, x1, z1 = ed.x - m, ed.z - m, ed.x1 + m, ed.z1 + m
    if ed.riserva is not None:          # un pozzo o un orto oltre la gronda non deve uscire tagliato dal chunk
        x0, z0 = min(x0, ed.riserva[0]), min(z0, ed.riserva[1])
        x1, z1 = max(x1, ed.riserva[2]), max(z1, ed.riserva[3])
    return (x0, z0, x1, z1)
