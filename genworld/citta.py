"""Citta': pianta regolare, mura, fosso, isolati, lotti sulla strada.

Una citta' e' il contrario di un mucchio di case: prima esiste il **vuoto** -
piazza, assi, circonvallazione - e le case vengono dopo, appoggiate a quel
vuoto, ognuna con la facciata verso la strada che la serve.

La pianta e' **regolare**: un quadrato con due assi che si incrociano nella
piazza e, nelle citta', una cinta con quattro porte, il fosso e un ponte per
ogni porta. Una versione precedente, a maglia organica (punti sparsi,
triangolati), dava isolati di ogni forma ma anche citta' "incasinate e non
ordinate" - cosi' le definiva chi le guardava in gioco - con mura che
seguivano un contorno a caso.

E soprattutto **il terreno si adatta alla citta', non il contrario**: dove la
pianta passa sopra un fiume o una collina il terreno viene spianato e il fiume
sparisce; la citta' non si deforma per rispettare l'ambiente. Le copie di
`cls` e `livello` che `pianifica` restituisce sono la mappa dopo questo
cambiamento.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

import numpy as np

from scipy.ndimage import binary_dilation

from . import edifici as E
from . import ingombri as IG
from .mappa import (ACQUA, CRATERE, FIUME, FORESTA, MARINO, MONTAGNA, NEVE,
                    PIANURA, PRATERIA, SPIAGGIA, VULCANO, DESERTO)

ABITABILI = (PIANURA, PRATERIA, FORESTA, SPIAGGIA)

# larghezza della carreggiata per rango
VICOLO, SECONDARIA, ASSE = 1, 2, 3
LARGHEZZA = {VICOLO: 1, SECONDARIA: 2, ASSE: 3}

# oltre questo raggio un insediamento e' una citta': ha mura e piazza vera
RAGGIO_CITTA = 30

# Chi sta dove. Una citta' non e' un dormitorio: le botteghe stanno sulla
# piazza e sulle vie principali, gli artigiani rumorosi e puzzolenti un po'
# piu' in la', e chi lavora la terra o il pesce sta al bordo, vicino a quello
# che lavora. E' la ragione per cui i mestieri hanno dato i nomi alle vie di
# mezza Europa.
BOTTEGHE_CENTRO = ("libraio", "cartografo", "speziale", "fruttivendolo",
                   "macellaio", "fabbro")
BOTTEGHE_MEDIO = ("armaiolo", "corazzaio", "falegname", "scalpellino",
                  "conciatore", "pastore")
BOTTEGHE_BORDO = ("fruttivendolo", "pastore", "falegname")


def _mestiere(t: float, sull_acqua: bool, rng: np.random.Generator) -> str:
    """Il mestiere di una casa, dedotto da dove sta.

    Ritorna "" per una semplice abitazione: una citta' fatta di sole botteghe
    e' un centro commerciale, non una citta'.
    """
    if sull_acqua:
        return "pescatore"
    if t < 0.3:
        quota, elenco = 0.55, BOTTEGHE_CENTRO
    elif t < 0.65:
        quota, elenco = 0.35, BOTTEGHE_MEDIO
    else:
        quota, elenco = 0.20, BOTTEGHE_BORDO
    if rng.random() > quota:
        return ""
    return elenco[int(rng.integers(0, len(elenco)))]


@dataclass
class Citta:
    z: int
    x: int
    raggio: int
    piazza: tuple[int, int]
    porte: list[tuple[int, int]] = field(default_factory=list)
    murata: bool = False
    edifici: int = 0
    lato: int = 0
    # la pianta: quadrato (predefinito), rettangolo, ovale o tondo. `lato` e' la
    # mezza estensione piu' lunga; `lz` e `lx` le due mezze estensioni (0 = lato)
    forma: str = "quadrato"
    lz: int = 0
    lx: int = 0
    # i lotti interni, che non toccano nessuna strada: niente casa, ci vanno giardini, orti, recinti e piazzette (`arredi`)
    liberi: list = field(default_factory=list)
    # indice del sito (in `siti` di `pianifica`) da cui e' nata: serve a darle il nome giusto
    sito: int = -1
    nome: str = ""
    bioma: str = ""                 # la famiglia di case del posto: una chiave di `CARATTERE`, o ""

    @property
    def raggio_piazza(self) -> int:
        """Raggio del lastricato tondo della piazza."""
        return dati_piazza(self.lato, self.murata)[0]

    @property
    def e_citta(self) -> bool:
        return self.murata


# --------------------------------------------------------------------------
# Pianta regolare
# --------------------------------------------------------------------------
#
# Una citta' si progetta PRIMA e il mondo si adatta, non il contrario: dove
# la pianta passa sopra un fiume, una collina o un laghetto, il terreno viene
# spianato e il fiume sparisce sotto la citta'. E' il verso giusto - chi
# costruisce una citta' non la deforma per rispettare un ruscello - e toglie
# alla radice tutta la famiglia di difetti nata dal verso opposto (case che
# scartano lotti in riva all'acqua, cinte a pezzi, sponde da ripuntellare).
#
# La pianta e' un QUADRATO con lo stesso schema ovunque:
#
#   * due assi larghi tre celle che si incrociano nella piazza (11x11);
#   * se ci sono le mura, una via di circonvallazione a ridosso della cinta;
#   * i lotti riempiono gli isolati che i due assi e la circonvallazione
#     lasciano liberi, con la facciata verso la strada.
#
# Una citta' ha in piu' la cinta (tre celle di spessore, torri agli angoli, ai
# lati delle porte e a meta' dei lati), il fosso e il ponte: gli assi escono
# dalle quattro porte, attraversano il fosso e li' diventano ponte. Un
# villaggio ha la stessa pianta, piu' piccola, senza cinta.

SPESSORE_MURA = 3
SEMILARGHEZZA_PORTA = 2       # il portale e' largo 5: due pilastri e tre di passaggio
LARGHEZZA_FOSSO = 3
PROFONDITA_FOSSO = 3          # di quanto il fondo sta sotto la piana
MARGINE_RACCORDO = 10         # fascia in cui la piana sfuma nel terreno vero
PENDENZA_RACCORDO = 0.5       # quote per cella di scarpata: 1 blocco ogni 2
FASCIA_RACCORDO = 56          # fin dove puo' arrivare una scarpata (dislivello ~28)
SALTO_MASSIMO = 20            # dislivello (5-95 percentile) oltre cui il sito e' troppo aspro
MARINO_MASSIMO = 0.12         # quota di mare ammessa dentro la piana
# Distanza libera fra le piane (cinta e fossato compresi) di due abitati. Due citta'
# murate una attaccata all'altra - viste in gioco - non hanno senso: fra due
# cinte ci sta una campagna intera.
DISTANZA_FRA_CITTA_MURATE = 40
DISTANZA_FRA_ABITATI = 12
DISTANZA_DAL_VULCANO = 28        # dal bordo della piana: la scarpata arriva lontano e non deve tagliare un cono
SPOSTAMENTO_MASSIMO = 60      # di quanto un sito puo' spostarsi per trovare posto
PIAZZA = 5                    # mezzo lato della piazza
MIN_LOTTI_VILLAGGIO = 4       # sulle mappe grandi i lotti sono 12 e 16: vedi `lotti`
MIN_LOTTI_CITTA = 4


LATI_VILLAGGIO = (38, 30, 24, 20)
LATI_CITTA = (52, 44, 36)       # 6 in piu' del 2026-12-02 (Alessio): piazza piu' larga e piu' case di misure diverse


# --------------------------------------------------------------------------
# Forme della pianta
# --------------------------------------------------------------------------
#
# La pianta resta sempre la stessa (due assi che si incrociano nella piazza, una
# circonvallazione dentro la cinta, i lotti negli isolati); cambia solo il
# CONTORNO. Una forma e' fissata per ogni citta' al momento della scelta, mai
# deformata dopo - le prime piante organiche venivano tutte scombussolate.
#
# `_metrica` da' la distanza dal contorno IN BLOCCHI, rimessa nella scala di
# `lato`: D <= lato e' l'interno, D in lato+1..lato+3 la cinta, e cosi' via,
# esattamente come con il quadrato (per cui coincide con la distanza di
# Chebyshev di prima). Cosi' piana, raccordo, fosso, cinta e strade fuori porta
# funzionano per ogni forma senza saperlo.

FORME = ("quadrato", "rettangolo", "ovale", "tondo")
PESI_FORME_MISTE = (0.40, 0.20, 0.20, 0.20)
RAPPORTI_ALLUNGAMENTO = (0.65, 0.75)
LATO_MIN_ALLUNGATA = 36          # sotto, un rettangolo o un ovale non ha posto per i lotti


@dataclass(frozen=True)
class Forma:
    tipo: str = "quadrato"
    lz: int = 0          # mezza estensione lungo z (nord-sud)
    lx: int = 0          # mezza estensione lungo x (est-ovest)


def forma_quadrata(lato: int) -> Forma:
    return Forma("quadrato", lato, lato)


def scegli_forma(forme: str, lato: int, murata: bool, rng: np.random.Generator) -> Forma:
    """La forma di una citta'. `forme` e' "quadrato" (sempre), "miste" (a sorte) o
    il nome di una forma. Solo le citta' murate cambiano forma: un villaggio senza
    cinta e' gia' un quadrato di case. Rettangolo e ovale servono lato >= 36."""
    if forme == "quadrato" or not murata:
        return forma_quadrata(lato)
    if forme == "miste":
        tipo = FORME[int(rng.choice(len(FORME), p=PESI_FORME_MISTE))]
    elif forme in FORME:
        tipo = forme
    else:
        raise ValueError(f"forma sconosciuta: {forme!r}")
    if tipo in ("rettangolo", "ovale") and lato < LATO_MIN_ALLUNGATA:
        tipo = "quadrato" if tipo == "rettangolo" else "tondo"
    if tipo in ("quadrato", "tondo"):
        return Forma(tipo, lato, lato)
    corta = int(round(lato * RAPPORTI_ALLUNGAMENTO[int(rng.integers(0, len(RAPPORTI_ALLUNGAMENTO)))]))
    return Forma(tipo, corta, lato) if rng.random() < 0.5 else Forma(tipo, lato, corta)


def _metrica(forma: Forma, lato: int, dz: np.ndarray, dx: np.ndarray) -> np.ndarray:
    """Distanza (intera) dal centro nella scala di `lato`, secondo la forma."""
    az, ax = np.abs(dz), np.abs(dx)
    if forma.tipo in ("quadrato", "rettangolo"):
        return (lato + np.maximum(az - forma.lz, ax - forma.lx)).astype(np.int64)
    azf, axf = az.astype(np.float64), ax.astype(np.float64)
    if forma.tipo == "tondo":
        return np.rint(np.hypot(azf, axf)).astype(np.int64)
    # ovale: distanza LUNGO IL RAGGIO dall'ellisse, |v| - R(theta). Cresce sempre
    # allontanandosi dal centro (le curve di livello sono ellissi concentriche); su
    # un contorno ripido la misura e' un po' piu' lunga della normale, per i
    # rapporti usati (>= 0,65) di poco. Spessore di cinta e fosso restano 3.
    e = np.sqrt((azf / forma.lz) ** 2 + (axf / forma.lx) ** 2)
    modulo = np.hypot(azf, axf)
    with np.errstate(divide="ignore", invalid="ignore"):
        raggio_ell = np.where(e > 1e-9, modulo / np.where(e > 1e-9, e, 1.0),
                              float(min(forma.lz, forma.lx)))
    return np.rint(lato + modulo - raggio_ell).astype(np.int64)


def piante_possibili(raggio: int) -> list[tuple[int, bool]]:
    """(mezzo lato dell'abitato, murata) che un sito di raggio dato puo'
    avere, dalla migliore. Un sito da citta' prova le misure da citta' e,
    se la mappa non ha posto, ripiega su un villaggio: meno case e niente
    mura, ma un abitato. Lo stesso vale, in piccolo, per un sito da villaggio.
    """
    villaggio = [(lato, False) for lato in LATI_VILLAGGIO]
    if raggio >= RAGGIO_CITTA:
        return [(lato, True) for lato in LATI_CITTA] + villaggio
    return villaggio


def _distanza(forma: tuple[int, int], z: int, x: int):
    """Distanza di Chebyshev dal centro (i quadrati sono le sue curve di livello)
    e le due coordinate relative."""
    zz, xx = np.ogrid[:forma[0], :forma[1]]
    dz = np.broadcast_to(zz - z, forma)
    dx = np.broadcast_to(xx - x, forma)
    return np.maximum(np.abs(dz), np.abs(dx)), dz, dx


def _raggio_piana(lato: int, murata: bool) -> int:
    """Fin dove arriva la piana: con le mura, cinta + berma + fosso + argine."""
    if murata:
        return lato + SPESSORE_MURA + 1 + LARGHEZZA_FOSSO + 1
    return lato + 3


def _valuta(cls, h, urbano, z, x, raggio_piana, livello_mare,
            fissa=None, fissa_mura=None, murata=False,
            mare_max: float = None, salto_max: float = None) -> tuple[int, float] | None:
    """(quota di spianamento, costo) di una piana centrata in (z, x), o None.

    Il terreno si piega alla citta', ma non senza limiti: dentro il quadrato
    non ci puo' essere troppo mare (non si interra un golfo), niente vulcano,
    ne' un dislivello da montagna, ne' un'altra citta'. Il costo e' quanto
    mare e quanto dislivello bisogna sistemare: a parita' di sito, meno e'
    meglio. Si lavora su un ritaglio, perche' se ne valutano centinaia.
    """
    H, W = cls.shape
    s = raggio_piana + MARGINE_RACCORDO + 2
    if z - s < 0 or x - s < 0 or z + s >= H or x + s >= W:
        return None
    r_v = raggio_piana + DISTANZA_DAL_VULCANO
    finestra = cls[max(0, z - r_v):z + r_v + 1, max(0, x - r_v):x + r_v + 1]
    if np.isin(finestra, (VULCANO, CRATERE)).any():
        return None
    for maschera, gap in ((fissa, DISTANZA_FRA_ABITATI),
                          (fissa_mura if murata else None, DISTANZA_FRA_CITTA_MURATE)):
        if maschera is None:
            continue
        r2 = raggio_piana + gap
        z0, z1, x0, x1 = max(0, z - r2), min(H, z + r2 + 1), max(0, x - r2), min(W, x + r2 + 1)
        if maschera[z0:z1, x0:x1].any():
            return None
    fetta = (slice(z - s, z + s + 1), slice(x - s, x + s + 1))
    c, q, u = cls[fetta], h[fetta], urbano[fetta]
    D = _distanza(c.shape, s, s)[0]
    zona = D <= raggio_piana
    if np.isin(c, (VULCANO, CRATERE))[D <= raggio_piana + MARGINE_RACCORDO].any():
        return None
    if u[D <= raggio_piana + MARGINE_RACCORDO].any():
        return None
    mare = float(np.isin(c, MARINO)[zona].mean())
    if mare > (MARINO_MASSIMO if mare_max is None else mare_max):
        return None
    terra = zona & ~np.isin(c, ACQUA)
    if terra.sum() < zona.sum() * 0.5:
        return None
    quote = q[terra]
    lo, hi = np.percentile(quote, (5, 95))
    if hi - lo > (SALTO_MASSIMO if salto_max is None else salto_max):
        return None
    base = max(int(np.median(quote)), livello_mare + PROFONDITA_FOSSO + 2)
    return base, mare * 200.0 + float(hi - lo)


def _cerca_sito(cls, h, urbano, z, x, raggio_piana, livello_mare,
                fissa=None, fissa_mura=None, murata=False, mare_max=None, salto_max=None):
    """Il posto migliore per la piana vicino al sito scelto: (z, x, quota).

    I siti sono scelti vicino all'acqua, quindi spesso a ridosso di una costa
    o di un lago. Invece di scartarli si prova a spostarli: la citta' cerca il
    suo posto, poi lo spiana.
    """
    meglio = None
    for oz in range(-SPOSTAMENTO_MASSIMO, SPOSTAMENTO_MASSIMO + 1, 4):
        for ox in range(-SPOSTAMENTO_MASSIMO, SPOSTAMENTO_MASSIMO + 1, 4):
            v = _valuta(cls, h, urbano, z + oz, x + ox, raggio_piana, livello_mare,
                        fissa, fissa_mura, murata, mare_max, salto_max)
            if v is None:
                continue
            costo = v[1] + 0.15 * float(np.hypot(oz, ox))
            if meglio is None or costo < meglio[0]:
                meglio = (costo, z + oz, x + ox, v[0])
    return None if meglio is None else meglio[1:]


def _spiana(h, cls, livello, cls_originale, D, lato, murata, base, livello_mare,
            fissa=None, suolo=PIANURA):
    """Spiana la piana a `base`, scava il fosso, raccorda con una scarpata.

    Opera sulle copie di lavoro `h`, `cls`, `livello`. L'acqua dentro la piana
    sparisce (diventa pianura): e' il terreno che si adatta alla citta'.

    Il raccordo non e' una sfumatura a larghezza fissa: sul bordo della piana
    il terreno viene tagliato (o riempito) con una scarpata a pendenza
    costante, tanto larga quanto serve. Una sfumatura di 10 celle su un
    dislivello di 15 blocchi lasciava uno strapiombo dritto sopra il fiume o
    il mare. Nell'acqua il fondale si alza lungo la stessa scarpata, ma mai
    oltre il pelo dell'acqua: e' una sponda che scende, non terra nuova.
    `fissa` sono le celle che un'altra citta' ha gia' spianato: non si toccano.
    `suolo` e' la classe della piana: pianura, o deserto (niente prato quadrato in mezzo alla sabbia).
    """
    r = _raggio_piana(lato, murata)
    dentro = D <= r
    h[dentro] = base
    cls[dentro] = suolo
    livello[dentro] = livello_mare

    fascia = (D > r) & (D <= r + FASCIA_RACCORDO)
    # un vulcano non si taglia: la scarpata lo lascerebbe con un fianco piatto e
    # la lava del cratere in piedi come un pilastro (visto in gioco)
    fascia &= ~np.isin(cls_originale, (VULCANO, CRATERE))
    if fissa is not None:
        fascia &= ~fissa
    zz, xx = np.nonzero(fascia)
    d = D[fascia] - r
    # una scarpata dritta come un righello non e' naturale: la pendenza e la
    # quota ondeggiano piano lungo il perimetro, con una fase diversa per ogni
    # citta' (deterministica: stesso mondo, stesse rive)
    rng = np.random.default_rng(int(base) * 131 + int(lato))
    f = rng.uniform(0.05, 0.12, 4)
    ph = rng.uniform(0, 2 * np.pi, 4)
    n1 = 0.5 * (np.sin(zz * f[0] + ph[0]) + np.sin(xx * f[1] + ph[1]))
    n2 = 0.5 * (np.sin((zz + xx) * f[2] + ph[2]) + np.sin((zz - xx) * f[3] + ph[3]))
    limite = d * PENDENZA_RACCORDO * (1.0 + 0.45 * n1) + 1.6 * np.abs(n2) * np.minimum(d, 6) / 6
    q = h[fascia].astype(np.float32)
    acqua = np.isin(cls_originale[fascia], ACQUA)
    nuova = np.clip(q, base - limite, base + limite)
    # nell'acqua si puo' solo riempire: il fondale sale lungo la scarpata e,
    # dove la scarpata supera il pelo dell'acqua, diventa riva di terra - il
    # terreno si adatta alla citta', non lascia una parete di roccia a picco
    # sull'acqua
    pelo = livello[fascia]
    terra_nuova = acqua & ((base - limite) > pelo - 1.0)
    nuova = np.where(acqua, np.maximum(q, base - limite), nuova)
    h[fascia] = np.round(nuova).astype(h.dtype)
    if terra_nuova.any():
        idx = (zz[terra_nuova], xx[terra_nuova])
        cls[idx] = suolo
        livello[idx] = livello_mare

    fosso = np.zeros_like(dentro)
    if murata:
        primo = lato + SPESSORE_MURA + 2
        # Un fossato scavato col righello e' un canale: largo sempre tre, sempre
        # alla stessa distanza dal muro. Qui la sponda interna (0 o 1 cella piu'
        # fuori) e la larghezza (2 o 3) ondeggiano piano lungo il perimetro; il
        # bordo esterno resta dentro la piana (D <= primo + LARGHEZZA_FOSSO).
        H, W = D.shape
        zz, xx = np.mgrid[:H, :W]
        rng_f = np.random.default_rng(int(base) * 977 + int(lato))
        f = rng_f.uniform(0.05, 0.13, 4)
        ph = rng_f.uniform(0, 2 * np.pi, 4)
        u1 = 0.5 + 0.25 * (np.sin(zz * f[0] + ph[0]) + np.sin(xx * f[1] + ph[1]))
        u2 = 0.5 + 0.25 * (np.sin(zz * f[2] + ph[2]) + np.sin(xx * f[3] + ph[3]))
        sponda = (u1 > 0.5).astype(np.int32)                  # 0 o 1
        larghezza = np.where(u2 > 0.62, LARGHEZZA_FOSSO - 1, LARGHEZZA_FOSSO)
        larghezza = np.minimum(larghezza, LARGHEZZA_FOSSO + 1 - sponda)
        fosso = (D >= primo + sponda) & (D < primo + sponda + larghezza)
        h[fosso] = base - PROFONDITA_FOSSO
        cls[fosso] = FIUME
        livello[fosso] = base - 2
    return fosso


def _strade(D, dz, dx, lato, murata, C=None) -> tuple[np.ndarray, np.ndarray]:
    """Le vie dell'abitato (rango per cella) e il prolungamento degli assi fuori
    dalla cinta, che passa il fosso e arriva alla campagna. `C` e' la distanza di
    Chebyshev dal centro (la piazza e' sempre un quadrato); senza, vale `D`."""
    if C is None:
        C = D
    rango = np.zeros(D.shape, np.uint8)
    dentro = D <= lato - 1
    asse = (np.abs(dz) <= 1) | (np.abs(dx) <= 1)
    rango[asse & dentro] = ASSE
    if murata:
        giro = ((D == lato - 3) | (D == lato - 4)) & (rango == 0)
        rango[giro] = SECONDARIA
    rango[C <= PIAZZA] = ASSE
    fuori = lato + (10 if murata else 2)
    esterno = asse & (D > lato - 1) & (D <= fuori)
    return rango, esterno


def _mura(D, dz, dx, lato, forma: Forma | None = None) -> np.ndarray:
    """La cinta: 1 muro, 2 porta, 3 torre. Quattro porte sugli assi; torri accanto
    alle porte e, secondo la forma, agli angoli e a meta' lato (quadrato e
    rettangolo) o ogni 22,5 gradi (ovale e tondo)."""
    forma = forma or forma_quadrata(lato)
    anello = (D >= lato + 1) & (D <= lato + SPESSORE_MURA)
    muro = np.zeros(D.shape, np.uint8)
    muro[anello] = 1
    az, ax = np.abs(dz), np.abs(dx)
    porta = anello & ((az <= SEMILARGHEZZA_PORTA) | (ax <= SEMILARGHEZZA_PORTA))
    lungo = np.minimum(az, ax)
    torre = (lungo > SEMILARGHEZZA_PORTA) & (lungo <= SEMILARGHEZZA_PORTA + 3)   # accanto alle porte
    if forma.tipo in ("quadrato", "rettangolo"):
        torre |= (az >= forma.lz - 1) & (ax >= forma.lx - 1)                  # angoli
        sul_z = (az - forma.lz) >= (ax - forma.lx)       # lato nord o sud
        lungo_lato = np.where(sul_z, ax, az)             # posizione lungo il lato
        meta = np.where(sul_z, forma.lx, forma.lz) // 2
        torre |= np.abs(lungo_lato - meta) <= 1                               # a meta' lato
        diagonali = None
    else:
        theta = np.arctan2(az / forma.lz, ax / forma.lx)         # 0 .. pi/2
        diagonali = np.zeros(D.shape, bool)
        for k in (1, 2, 3):
            diagonali |= np.abs(theta - k * np.pi / 8) * lato <= 1.5
    muro[anello & torre] = 3
    if diagonali is not None:
        # sulle cinte curve le torri fra una porta e l'altra sono piccole torri 4 x 4 (le ha disegnate
        # a mano l'utente): un quadrato pieno al posto dell'arco irregolare, che sporge dall'anello
        from scipy.ndimage import center_of_mass, label
        lab, n = label(anello & diagonali & ~torre)
        for i in range(1, n + 1):
            cz, cx = center_of_mass(lab == i)
            z0, x0 = int(round(cz)) - 1, int(round(cx)) - 1
            if z0 < 0 or x0 < 0 or z0 + 4 > muro.shape[0] or x0 + 4 > muro.shape[1]:
                continue
            muro[lab == i] = 1
            quadro = muro[z0:z0 + 4, x0:x0 + 4]
            quadro[quadro != 2] = 3
    muro[porta] = 2
    return muro


PIOLO_BASE = 4         # in `muro` i valori 4..7 sono una scala a pioli (verso: nord, est, sud, ovest)
SCALA_BASE = 16        # in `muro` i valori da qui in su sono gradini di una scalinata
LUNGHEZZA_SCALA = 7    # un gradino per ogni blocco di altezza della cinta
_NORMALI = ((-1, 0), (0, 1), (1, 0), (0, -1))        # nord, est, sud, ovest (dz, dx)


def _scale(centro: tuple[int, int], lato: int, forma: tuple[int, int],
           muro: np.ndarray, edifici: list,
           contorno: Forma | None = None) -> list[tuple[int, int, int]]:
    """Le scalinate che salgono dall'interno sul cammino di ronda: una per lato,
    a meta' fra la torre accanto alla porta e quella di mezzo, addossata alla
    faccia interna della cinta e in salita lungo di essa.

    Ritorna [(z, x, valore)] con `valore = SCALA_BASE + (salita * 4 + lato) * 8 +
    gradino`: la direzione in cui si sale, il lato della cinta cui e' addossata
    e il numero del gradino (0..6). Si salta una scalinata se un edificio o la
    cinta le stanno sopra.
    """
    cz, cx = centro
    fuori: list[tuple[int, int, int]] = []
    contorno = contorno or forma_quadrata(lato)
    if contorno.tipo in ("ovale", "tondo"):
        return fuori             # su una cinta curva le scalinate dritte non si addossano
    primo = SEMILARGHEZZA_PORTA + 4                      # oltre la torre accanto alla porta
    for lato_i, (nz, nx) in enumerate(_NORMALI):
        semi = contorno.lz if nz else contorno.lx        # distanza della cinta dal centro
        tang = contorno.lx if nz else contorno.lz        # semi-lunghezza di questo lato
        ultimo = tang // 2 - 2                           # prima della torre di mezzo
        if ultimo - primo + 1 < LUNGHEZZA_SCALA:
            continue
        inizio = primo + (ultimo - primo + 1 - LUNGHEZZA_SCALA) // 2
        salita = (lato_i + 1) % 4                       # si sale girando in senso orario
        tz, tx = _NORMALI[salita]
        celle = [(cz + nz * semi + tz * (inizio + k), cx + nx * semi + tx * (inizio + k), k)
                 for k in range(LUNGHEZZA_SCALA)]
        if any(not (0 <= z < forma[0] and 0 <= x < forma[1]) or muro[z, x] for z, x, _ in celle):
            continue
        sopra = False
        for e in edifici:
            x0, z0, x1, z1 = e.ingombro_tetto()
            if any(x0 - 1 <= x <= x1 + 1 and z0 - 1 <= z <= z1 + 1 for z, x, _ in celle):
                sopra = True
                break
        if sopra:
            continue
        for z, x, k in celle:
            fuori.append((z, x, SCALA_BASE + (salita * 4 + lato_i) * 8 + k))
    return fuori


ANGOLI_PIOLI = (3 * np.pi / 16, 5 * np.pi / 16)      # due per quadrante, fra una torre e l'altra


def _pioli(centro: tuple[int, int], lato: int, forma: tuple[int, int],
           muro: np.ndarray, edifici: list, contorno: Forma) -> list[tuple[int, int, int]]:
    """Sulle cinte curve le scalinate dritte non si addossano al muro: si sale con
    scale a pioli, otto in tutto (due per quadrante, fra una torre e l'altra).

    Ogni scala sta nella cella appena dentro la cinta (la berma, D == lato), ha
    sul retro una cella di muro e guarda verso l'interno. Ritorna
    [(z, x, PIOLO_BASE + verso)] con verso 0..3 = nord, est, sud, ovest (verso
    dove guarda la scala). Si salta un punto se sotto c'e' un edificio, un muro
    o altro."""
    cz, cx = centro
    H, W = forma
    fuori: list[tuple[int, int, int]] = []
    scelti: set = set()
    for sz in (1, -1):
        for sx in (1, -1):
            for theta in ANGOLI_PIOLI:
                # il punto ideale: sul raggio a quell'angolo, dove la distanza vale `lato`
                ideale = None
                for r in np.arange(lato - 8.0, lato + 3.0, 0.25):
                    # angolo nella scala della forma (come per le torri): sull'ovale
                    # il raggio a 3/16 di pi greco non e' quello della circonferenza
                    dz = int(round(sz * (r / lato) * contorno.lz * np.sin(theta)))
                    dx = int(round(sx * (r / lato) * contorno.lx * np.cos(theta)))
                    if int(_metrica(contorno, lato, np.array(dz), np.array(dx))) == lato:
                        ideale = (cz + dz, cx + dx)
                        break
                if ideale is None:
                    continue
                cella = None
                migliore = None
                for z in range(ideale[0] - 3, ideale[0] + 4):
                    for x in range(ideale[1] - 3, ideale[1] + 4):
                        if not (1 <= z < H - 1 and 1 <= x < W - 1) or muro[z, x] or (z, x) in scelti:
                            continue
                        if int(_metrica(contorno, lato, np.array(z - cz), np.array(x - cx))) != lato:
                            continue
                        # il muro dietro: un vicino che sia cinta (non torre)
                        dietro = [v for v, (vz, vx) in enumerate(((-1, 0), (0, 1), (1, 0), (0, -1)))
                                  if muro[z + vz, x + vx] == 1]
                        if not dietro:
                            continue
                        d2 = (z - ideale[0]) ** 2 + (x - ideale[1]) ** 2
                        if migliore is None or d2 < migliore:
                            # la scala guarda dalla parte opposta al muro
                            migliore = d2
                            cella = (z, x, PIOLO_BASE + (dietro[0] + 2) % 4)
                if cella is None:
                    continue
                z, x, _ = cella
                if any(ex0 - 1 <= x <= ex1 + 1 and ez0 - 1 <= z <= ez1 + 1
                       for ex0, ez0, ex1, ez1 in (e.ingombro_tetto() for e in edifici)):
                    continue
                scelti.add((z, x))
                fuori.append(cella)
    return fuori


def _porte_esterne(z: int, x: int, lato: int, murata: bool,
                   forma: tuple[int, int],
                   contorno: Forma | None = None) -> list[tuple[int, int]]:
    """I quattro punti, in campagna, da cui partono le strade fra gli abitati."""
    contorno = contorno or forma_quadrata(lato)
    extra = 10 if murata else 2
    dz_, dx_ = contorno.lz + extra, contorno.lx + extra
    punti = [(z - dz_, x), (z + dz_, x), (z, x - dx_), (z, x + dx_)]
    return [(pz, px) for pz, px in punti if 0 <= pz < forma[0] and 0 <= px < forma[1]]


# --------------------------------------------------------------------------
# Lotti
# --------------------------------------------------------------------------

# Un isolato e' il quadrato che gli assi e la circonvallazione lasciano libero
# in ciascun quadrante. Lo si divide in quattro lotti, separati da due celle
# (le gronde di due case vicine non si toccano), e ogni lotto guarda la strada
# a cui sta appoggiato. Lasciare che la misura dei lotti la decida l'isolato,
# come faceva la pianta organica, dava case di ogni taglia ma quasi mai della
# taglia dei modelli scaricati (misurato: con lotti da 16x16 e gronda entrano
# 20 modelli diversi su 40, con 13x13 solo 10), quindi qui e' la pianta a
# partire dalla misura del lotto, non il contrario.
MARCIAPIEDE = 4        # dal centro dell'asse al primo lotto
LATO_PIAZZA_GRANDE = 38  # da qui in su la piazza e' larga: fontana al centro, banchi attorno


def dati_piazza(lato: int, murata: bool = False) -> tuple[int, int, int]:
    """(raggio del lastricato, sgombro dei lotti d'angolo, distanza dei banchi).

    Nelle citta' e nei villaggi grandi la piazza e' un disco di nove celle di
    raggio: la fontana (nove per nove) sta al centro, la campana accanto e i
    banchi dei mercanti in cerchio attorno, in diagonale, fuori dagli assi
    che restano liberi. Nei borghi piccoli un pozzo e poco altro.
    """
    if lato >= LATO_PIAZZA_GRANDE:
        # piu' larga di due blocchi per lato (Alessio, Italia v5): i banchi stanno piu' lontani dalla fontana
        return 11, 12, 9
    if lato >= 30:
        # i banchi (6 x 5) a tre celle dal centro stavano sull'incrocio, uno addosso all'altro (2026-12-31). Piu' larga
        # di cosi' no: nella citta' tonda piccola restava posto solo per fornai e fucine
        return 5, 7, 6
    return 4, 7, 3

STACCO = 2             # fra due lotti
LOTTO_MINIMO = 11      # sotto questa misura l'isolato non si divide
LOTTO_MIN, LOTTO_MAX = 9, 15     # misure dei lotti di un isolato diviso: varie, non tutte uguali
LOTTO_MEDIO = 12
LOTTO_GRANDE = (17, 19)  # (minimo, massimo) dell'ultimo lotto di una fila, quando ci sta


def _dividi(estensione: int, primo_min: int, rng: np.random.Generator) -> list[tuple[int, int]]:
    """Divide una fascia lunga `estensione` (dal marciapiede) in lotti di misure diverse fra LOTTO_MIN e
    LOTTO_MAX, con STACCO fra l'uno e l'altro, che la riempiono tutta: [(inizio, larghezza)]. Il primo
    lotto e' largo almeno `primo_min` (quello d'angolo cede spazio alla piazza). Se non ce ne stanno due
    resta un lotto solo, largo quanto la fascia."""
    for n, grande in ((n, g) for n in range(max(1, round((estensione + STACCO) / (LOTTO_MEDIO + STACCO))), 0, -1)
                      for g in (True, False)):
        utile = estensione - (n - 1) * STACCO
        minimi = [primo_min] + [LOTTO_MIN] * (n - 1)
        if n == 1:
            return [(0, estensione)]
        # l'ultimo lotto della fila (quello che guarda la circonvallazione) e' grande se ci sta: e' li' che va
        # la casa a graticcio di Alessio, che chiede 16 x 17 (vedi `graticci.py`)
        tetti = [max(LOTTO_MAX, primo_min + 2)] + [LOTTO_MAX] * (n - 1)
        if grande:
            minimi[-1], tetti[-1] = LOTTO_GRANDE
        if sum(minimi) > utile:
            continue
        # il resto si distribuisce a caso, senza superare LOTTO_MAX (il primo puo' superarlo di quanto serve)
        larghe = list(minimi)
        resto = utile - sum(larghe)
        if resto > sum(t - m for t, m in zip(tetti, larghe)):
            continue                     # troppo spazio per n lotti: ne servirebbe uno in piu'
        while resto > 0:
            i = int(rng.integers(0, n))
            if larghe[i] < tetti[i]:
                larghe[i] += 1
                resto -= 1
        fuori, u = [], 0
        for w in larghe:
            fuori.append((u, w))
            u += w + STACCO
        return fuori
    return [(0, estensione)]


# --------------------------------------------------------------------------
# Le case possibili
# --------------------------------------------------------------------------
#
# Dal 2026-12-13 (Alessio, Italia v6: case che si fondevano, passaggi di un blocco) non si tagliano piu' i lotti per
# poi scegliere la casa: si sceglie la casa e le si trova posto su una griglia. Ognuna prenota TUTTO il suo ingombro
# (tetto, scuri, pozzo, bancarella, orto: `ingombri.margini`); dove non entra non si mette. Le case ruotano: a ogni
# posto si prova prima quella usata meno in quell'abitato.

@dataclass(frozen=True)
class Casa:
    nome: str                       # la voce della rotazione
    tipologia: str
    fronte: tuple[int, int]         # (minimo, massimo) del lotto lungo la strada
    fondo: tuple[int, int]
    varia: bool = False             # il disegno cambia col seme (casa parametrica): va misurata ogni volta
    massimo: int = 0                # quante al piu' in un abitato (0 = senza limite)
    peso: int = 1                   # quante volte esce per ogni giro della rotazione
    stile: str = ""                 # "" = quello del terreno


BOTTEGA_C = Casa("bottega", "bottega", (9, 9), (9, 9))
FUCINA_C = Casa("fucina", "fucina", (12, 12), (12, 12))
FORNAIO_C = Casa("fornaio", "fornaio", (11, 11), (10, 10))
LOCANDA_C = Casa("locanda", "locanda", (18, 18), (18, 18), massimo=1)
PALAZZO_C = Casa("patrizio", "patrizio", (15, 15), (13, 13), massimo=1)
GRATICCIO_C = Casa("graticcio_grande", "graticcio", (18, 18), (19, 19), massimo=2)
CASA_C = Casa("graticcio", "graticcio", (9, 11), (9, 11), True)
RURALE_C = Casa("rurale", "rurale", (9, 10), (9, 10), True)
RANCH_C = Casa("ranch", "ranch", (17, 17), (17, 17), massimo=1)
MULINO_C = Casa("mulino", "mulino", (20, 20), (17, 17), massimo=1)
RIAD_C = Casa("riad", "deserto", (14, 14), (12, 12))
DIMORA_C = Casa("dimora", "deserto", (9, 11), (9, 11), True)
BAITA_C = Casa("baita", "baita", (12, 12), (11, 11))
CAPANNA_C = Casa("baita_piccola", "baita", (9, 10), (9, 10), True)

# le case dei biomi caldi: si aggiungono a quelle di sempre e ne danno il carattere (tre per ogni giro)
CASE_BIOMA = {
    "savana": Casa("savana", "savana", (9, 11), (9, 11), True, peso=3, stile="savana"),
    "giungla": Casa("giungla", "giungla", (9, 11), (9, 11), True, peso=3, stile="giungla"),
    "palude": Casa("palude", "palude", (9, 9), (10, 10), peso=3, stile="palude"),
}
# quanta parte dell'abitato va alle case (giardini e pozzi loro compresi): finito il fronte delle strade si costruisce
# anche dentro gli isolati, con un vialetto fino alla porta; il resto sono orti, giardini e recinti
PIENO_CITTA, PIENO_VILLAGGIO = 0.50, 0.40
DISPOSIZIONI = 6                    # quante disposizioni si provano per ogni abitato, per tenere la piu' riuscita
NEGOZI = ("bottega", "fucina", "fornaio", "locanda")
CASE_CITTA = (BOTTEGA_C, FUCINA_C, FORNAIO_C, LOCANDA_C, PALAZZO_C, GRATICCIO_C, CASA_C)
CASE_VILLAGGIO = (BOTTEGA_C, FUCINA_C, FORNAIO_C, LOCANDA_C, MULINO_C, RANCH_C, RURALE_C, GRATICCIO_C, CASA_C)
CASE_DESERTO = (FUCINA_C, RIAD_C, DIMORA_C)
# in montagna la baita di Alessio da' il carattere (due per giro), ma la citta' ha comunque le sue botteghe
CASE_MONTAGNA = (FUCINA_C, FORNAIO_C, BOTTEGA_C, LOCANDA_C, replace(BAITA_C, peso=2), CAPANNA_C, CASA_C)
# la casa che un abitato di quella famiglia DEVE avere (lo controlla il collaudo)
CARATTERE = {"savana": "savana", "giungla": "giungla", "palude": "palude", "montagna": "baita", "deserto": "deserto"}


def case_possibili(classe: int, murata: bool, bioma: str = "") -> tuple[Casa, ...]:
    """`bioma` e' la famiglia (una chiave di `CARATTERE`, o ""); senza, decide la classe del terreno ORIGINALE: quella
    sotto la citta' finita e' sempre pianura, e fino al 2026-12-31 baite e case del deserto non uscivano mai."""
    if bioma == "deserto" or (not bioma and classe == DESERTO):
        return CASE_DESERTO
    if bioma == "montagna" or (not bioma and classe in (MONTAGNA, NEVE)):
        return CASE_MONTAGNA
    base = CASE_CITTA if murata else CASE_VILLAGGIO
    return base + (CASE_BIOMA[bioma],) if bioma in CASE_BIOMA else base


def _mestiere_di(casa: Casa, t: float, rng: np.random.Generator) -> str:
    if casa.tipologia == "fucina":
        return ("fabbro", "armaiolo", "corazzaio")[int(rng.integers(0, 3))]
    if casa.tipologia != "bottega":
        return ""
    elenco = BOTTEGHE_CENTRO if t < 0.3 else BOTTEGHE_MEDIO if t < 0.65 else BOTTEGHE_BORDO
    elenco = [m for m in elenco if m not in ("fabbro", "armaiolo", "corazzaio")]
    return elenco[int(rng.integers(0, len(elenco)))]


def lotti(cls: np.ndarray, h: np.ndarray, livello: np.ndarray,
          centro: tuple[int, int], lato: int, murata: bool, livello_mare: int,
          rng: np.random.Generator, forma: Forma | None = None,
          liberi: list | None = None, usi_mondo: dict | None = None, bioma: str = "",
          vie: np.ndarray | None = None, classe: int | None = None) -> list[E.Edificio]:
    """Le case di un abitato, posate una alla volta lungo le strade: i due assi e, nelle citta' murate, la
    circonvallazione. Fra un ingombro e l'altro restano almeno `STACCO` blocchi; strade, piazza e banchi non si
    toccano. Lo spazio che resta finisce in `liberi` (giardini, orti, recinti).

    `usi_mondo` ({(catalogo, casa): volte}) e' il conto di tutti gli abitati gia' fatti e viene aggiornato: a parita' di
    uso qui passa la casa meno vista nel mondo. Senza, ogni villaggio ricominciava dalla stessa casa nello stesso posto e
    uscivano tutti uguali.

    `vie` (la mappa dei ranghi di `_strade`) riceve i vialetti dalle porte alla strada. `classe` e' il terreno che
    c'era prima di spianare."""
    cz, cx = centro
    forma = forma or forma_quadrata(lato)
    H, W = cls.shape
    raggio = lato + 2
    ox, oz = cx - raggio, cz - raggio
    n = 2 * raggio + 1
    zz, xx = np.ogrid[:n, :n]
    dz, dx = np.broadcast_to(zz - raggio, (n, n)), np.broadcast_to(xx - raggio, (n, n))
    libero = _metrica(forma, lato, dz, dx) <= (lato - 6 if murata else lato)
    area = int(libero.sum())
    libero = libero & (np.abs(dz) >= MARCIAPIEDE) & (np.abs(dx) >= MARCIAPIEDE)          # gli assi col marciapiede
    libero &= np.hypot(dz, dx) > dati_piazza(lato, murata)[0] + 4                        # respiro attorno alla piazza
    for b in mercato(centro, lato, murata, h, np.random.default_rng(0)):                 # ...e attorno ai banchi
        libero[max(0, b.z - oz - 3):max(0, b.z1 - oz + 3), max(0, b.x - ox - 3):max(0, b.x1 - ox + 3)] = False
    # l'acqua (e il suo filo) e il bordo della mappa
    finestra = np.ones((n, n), bool)
    z0m, z1m, x0m, x1m = max(0, oz), min(H, oz + n), max(0, ox), min(W, ox + n)
    finestra[z0m - oz:z1m - oz, x0m - ox:x1m - ox] = np.isin(cls[z0m:z1m, x0m:x1m], ACQUA)
    libero &= ~binary_dilation(finestra, iterations=1)

    if classe is None:
        classe = _classe_prevalente(cls, cz, cx, 8)
    stile_suolo = bioma if bioma in ("montagna", "deserto") else (
        "prato" if classe == SPIAGGIA else E.PALETTE_PER_CLASSE.get(classe, "prato"))
    catalogo = case_possibili(classe, murata, bioma)
    usi = {c.nome: 0 for c in catalogo}
    usi_mondo = {} if usi_mondo is None else usi_mondo
    gruppo = tuple(c.nome for c in catalogo)
    sorte = {c.nome: float(rng.random()) for c in catalogo}
    prossima: dict[str, tuple[int, int, int]] = {}      # (fronte, fondo, seme) della prossima casa parametrica
    fuori: list[E.Edificio] = []

    def nuova(casa: Casa) -> None:
        prossima[casa.nome] = (int(rng.integers(casa.fronte[0], casa.fronte[1] + 1)),
                               int(rng.integers(casa.fondo[0], casa.fondo[1] + 1)),
                               int(rng.integers(0, 2 ** 31 - 1)))

    for casa in catalogo:
        nuova(casa)

    def vuole(casa: Casa, porta: int, piani: int):
        """(lotto x, lotto z, margini): quanto chiede questa casa girata verso `porta`."""
        fronte, fondo, seme = prossima[casa.nome]
        larg, prof = (fronte, fondo) if porta in (E.NORD, E.SUD) else (fondo, fronte)
        stile = casa.stile or ("nobile" if casa.tipologia == "patrizio" else stile_suolo)
        m = IG.margini(casa.tipologia, larg, prof, piani if casa.varia else 2, porta,
                       seme if casa.varia else 0, stile)
        return larg, prof, m, stile

    def posa(x0: int, z0: int, w: int, d: int) -> bool:
        """Il rettangolo (in coordinate della finestra) e' tutto libero?"""
        return x0 >= 0 and z0 >= 0 and x0 + w <= n and z0 + d <= n and bool(libero[z0:z0 + d, x0:x0 + w].all())

    def in_ordine(t: float) -> list[Casa]:
        """Le case da provare, dalla meno usata; a parita' di uso, verso la piazza prima i negozi e in periferia le
        abitazioni, poi la meno vista nel mondo. Davanti a tutte la casa tipica del posto, finche' non ce n'e' una: in un
        villaggio di quattro case poteva non toccarle mai (Chioggia, 2026-12-31)."""
        return sorted((c for c in catalogo if not c.massimo or usi[c.nome] < c.massimo), key=lambda c: (
            usi[c.nome] > 0 or c.tipologia != CARATTERE.get(bioma),
            usi[c.nome] // c.peso + (0.5 if (c.tipologia in NEGOZI) != (t < 0.4) else 0.0),
            usi_mondo.get((gruppo, c.nome), 0) / c.peso, sorte[c.nome]))

    def costruisci(casa: Casa, porta: int, piani: int, t: float, rx: int, rz: int) -> bool:
        """Posa la casa con l'angolo del suo ingombro in (rx, rz) della finestra; falso se il terreno non va."""
        larg, prof, (mo, mn, me, ms), stile = vuole(casa, porta, piani)
        w, d = larg + mo + me, prof + mn + ms
        x0, z0 = ox + rx + mo, oz + rz + mn
        base = _quota_lotto(cls, h, x0, z0, larg, prof, livello_mare)
        if base is None:
            return False
        libero[max(0, rz - STACCO):rz + d + STACCO, max(0, rx - STACCO):rx + w + STACCO] = False
        fuori.append(E.Edificio(
            x=x0, z=z0, larghezza=larg, profondita=prof, base=base, piani=piani, porta=porta,
            stile=stile, palafitta=False, fondale=base, gronda=1, mestiere=_mestiere_di(casa, t, rng),
            seme=prossima[casa.nome][2], tipologia=casa.tipologia,
            riserva=(ox + rx, oz + rz, ox + rx + w, oz + rz + d)))
        usi[casa.nome] += 1
        usi_mondo[(gruppo, casa.nome)] = usi_mondo.get((gruppo, casa.nome), 0) + 1
        nuova(casa)
        return True

    def dentro_gli_isolati() -> bool:
        """Una casa in piu' nello spazio rimasto, il piu' vicino possibile alla piazza e girata verso il centro. Le
        cinte curve lasciano spicchi in cui la fila lungo la strada non entra: qui si provano tutte le posizioni."""
        somma = np.zeros((n + 1, n + 1), np.int32)
        somma[1:, 1:] = np.cumsum(np.cumsum(libero, 0), 1)
        for casa in in_ordine(0.6):
            posti = []
            for porta in (E.NORD, E.EST, E.SUD, E.OVEST):
                larg, prof, (mo, mn, me, ms), _ = vuole(casa, porta, 1)
                w, d = larg + mo + me, prof + mn + ms
                if w >= n or d >= n:
                    continue
                pieno = (somma[d:, w:] - somma[:-d, w:] - somma[d:, :-w] + somma[:-d, :-w]) == w * d
                rz, rx = np.nonzero(pieno)
                v, u = rz + d / 2 - raggio, rx + w / 2 - raggio              # il centro della casa, dalla piazza
                verso = {E.NORD: v, E.SUD: -v, E.OVEST: u, E.EST: -u}[porta]
                ok = verso > 0.6 * np.maximum(np.abs(u), np.abs(v))          # la porta guarda la strada piu' vicina
                posti += [(float(np.hypot(b, a)), porta, int(z), int(x))
                          for a, b, z, x in zip(u[ok], v[ok], rz[ok], rx[ok])]
            for _, porta, rz, rx in sorted(posti)[:6]:
                if costruisci(casa, porta, 1, 0.6, rx, rz):
                    return True
        return False

    def prova(fronte_: tuple, s: int):
        """Posa al passo `s` di questa fila la prima casa (dalla meno usata) che ci sta; ritorna il suo lungo."""
        tipo, su, sv = fronte_
        lungo_x = tipo in ("asse_x", "giro_x")
        if tipo in ("asse_x", "giro_x"):
            porta = (E.NORD if sv > 0 else E.SUD) if tipo == "asse_x" else (E.SUD if sv > 0 else E.NORD)
        else:
            porta = (E.OVEST if su > 0 else E.EST) if tipo == "asse_z" else (E.EST if su > 0 else E.OVEST)
        t = float(np.hypot(s + 6, MARCIAPIEDE + 6 if tipo.startswith("asse") else lato - 10)) / (lato * 1.25)
        piani = 2 if t < 0.55 else 1
        # a parita' di uso, verso la piazza passano prima i negozi e in periferia le case
        for casa in in_ordine(t):
            larg, prof, (mo, mn, me, ms), stile = vuole(casa, porta, piani)
            w, d = larg + mo + me, prof + mn + ms
            lungo, fondo = (w, d) if lungo_x else (d, w)
            if tipo.startswith("asse"):
                profondita_ = [MARCIAPIEDE]                            # il fronte sta sul filo del marciapiede
            else:
                semi = forma.lz if tipo == "giro_x" else forma.lx      # il fronte il piu' vicino possibile al giro
                profondita_ = [semi - 6 - k - fondo + 1 for k in range(0, 9)]
            for v in profondita_:
                if v < MARCIAPIEDE:
                    continue
                a, b_ = (s, v) if lungo_x else (v, s)                   # distanza dal centro lungo x e lungo z
                rx = raggio + a if su > 0 else raggio - a - w + 1
                rz = raggio + b_ if sv > 0 else raggio - b_ - d + 1
                if not posa(rx, rz, w, d):
                    continue
                if costruisci(casa, porta, piani, t, rx, rz):
                    return lungo
        return 0

    tipi = ["asse_x", "asse_z"] + (["giro_x", "giro_z"] if murata else [])
    file_ = [[(tipo, su, sv), MARCIAPIEDE] for tipo in tipi for sv in (1, -1) for su in (1, -1)]
    # una casa per fila a turno: la rotazione si spande su tutto l'abitato invece di riempire un lato alla volta
    # e si comincia da una fila a sorte, con gli assi (il centro) prima della circonvallazione
    assi_, giri_ = file_[:8], file_[8:]
    rng.shuffle(assi_)
    rng.shuffle(giri_)
    file_ = assi_ + giri_
    attive = list(file_)
    while attive:
        for fila in list(attive):
            chi, s = fila
            while s <= lato:
                lungo = prova(chi, s)
                if lungo:
                    s += lungo + STACCO
                    break
                s += 1
            fila[1] = s
            if s > lato:
                attive.remove(fila)

    def occupato() -> int:
        return sum((r[2] - r[0]) * (r[3] - r[1]) for r in (e.riserva for e in fuori))

    while occupato() < (PIENO_CITTA if murata else PIENO_VILLAGGIO) * area and dentro_gli_isolati():
        pass
    if vie is not None:
        for z, x in _vialetti(fuori, vie, mercato(centro, lato, murata, h, np.random.default_rng(0)), cls,
                              (oz, ox, oz + n, ox + n)):
            vie[z, x] = VICOLO
            libero[max(0, z - oz - 1):z - oz + 2, max(0, x - ox - 1):x - ox + 2] = False

    if liberi is not None:
        for misura in (12, 9):
            for rz in range(0, n - misura):
                for rx in range(0, n - misura):
                    if not posa(rx, rz, misura, misura):
                        continue
                    base = _quota_lotto(cls, h, ox + rx, oz + rz, misura, misura, livello_mare)
                    if base is None:
                        continue
                    libero[max(0, rz - STACCO):rz + misura + STACCO, max(0, rx - STACCO):rx + misura + STACCO] = False
                    liberi.append(E.Edificio(
                        x=ox + rx, z=oz + rz, larghezza=misura, profondita=misura, base=base, piani=1,
                        porta=(E.NORD if oz + rz > cz else E.SUD), stile=stile_suolo,
                        fondale=base, gronda=1, seme=int(rng.integers(0, 2 ** 31 - 1)), tipologia="rurale"))
    return fuori


def _classe_prevalente(cls: np.ndarray, z: int, x: int, r: int) -> int:
    return int(np.bincount(cls[max(0, z - r):z + r + 1, max(0, x - r):x + r + 1].ravel()).argmax())


def _vialetti(edifici: list, vie: np.ndarray, banchi: list, cls: np.ndarray,
              finestra: tuple[int, int, int, int]) -> list[tuple[int, int]]:
    """Le celle dei vialetti: da davanti a ogni porta fino alla strada piu' vicina, senza calpestare le case."""
    H, W = vie.shape
    z0, x0, z1, x1 = max(0, finestra[0]), max(0, finestra[1]), min(H, finestra[2]), min(W, finestra[3])
    strada = vie[z0:z1, x0:x1] > 0
    chiuso = np.isin(cls[z0:z1, x0:x1], ACQUA)
    for a, b, c, d in [e.riserva for e in edifici] + [(b.x, b.z, b.x1, b.z1) for b in banchi]:
        chiuso[max(0, b - z0):max(0, d - z0), max(0, a - x0):max(0, c - x0)] = True
    # quanti passi manca alla strada, allargandosi dalla strada stessa
    passi = np.where(strada, 0, -1)
    bordo, k = strada, 0
    while bordo.any():
        k += 1
        bordo = binary_dilation(bordo) & ~chiuso & (passi < 0)
        passi[bordo] = k
    fuori: list[tuple[int, int]] = []
    for e in edifici:
        p, (a, b, c, d) = IG.passo_porta(e), e.riserva
        z, x = {E.NORD: (b - 1, p), E.SUD: (d, p), E.OVEST: (p, a - 1), E.EST: (p, c)}[e.porta]
        z, x = z - z0, x - x0
        passo = {E.NORD: (-1, 0), E.SUD: (1, 0), E.OVEST: (0, -1), E.EST: (0, 1)}[e.porta]
        if not (0 <= z < passi.shape[0] and 0 <= x < passi.shape[1]):
            continue
        while passi[z, x] > 0:
            fuori.append((z + z0, x + x0))
            # dritto finche' si puo', poi si svolta
            for dz, dx in (passo, (-1, 0), (0, 1), (1, 0), (0, -1)):
                a, b = z + dz, x + dx
                if 0 <= a < passi.shape[0] and 0 <= b < passi.shape[1] and passi[a, b] == passi[z, x] - 1:
                    z, x, passo = a, b, (dz, dx)
                    break
            else:
                break
    return fuori


def _quota_lotto(cls, h, x0, z0, larg, prof, livello_mare) -> int | None:
    """La quota del pavimento, o None se il terreno non si presta."""
    fetta_c = cls[z0:z0 + prof, x0:x0 + larg]
    fetta_h = h[z0:z0 + prof, x0:x0 + larg]
    if fetta_c.size != larg * prof:
        return None
    # Dislivello ROBUSTO, non massimo meno minimo: il terreno porta addosso il dettaglio frattale, e un solo pixel
    # fuori posto bocciava il lotto.
    lo, hi = np.percentile(fetta_h, (10, 90))
    if float(hi - lo) > 7:
        return None
    base = int(np.median(fetta_h))
    if base <= livello_mare:
        return None
    if int(np.bincount(fetta_c.ravel()).argmax()) in (MONTAGNA, NEVE) and hi - lo > 5:
        return None
    return base


# --------------------------------------------------------------------------
# Mercato
# --------------------------------------------------------------------------

MERCI = ("frutta", "carne", "pesce", "verdura")


def mercato(centro: tuple[int, int], lato: int, murata: bool, h: np.ndarray,
            rng: np.random.Generator) -> list[E.Banco]:
    """Banchi sulla piazza, agli angoli, rivolti verso il centro.

    Il banco sta SUL selciato (la piazza e' il posto del mercato) e agli
    angoli, fuori dagli assi, che devono restare liberi. Una citta' ne ha
    quattro, un villaggio e la citta' piu' piccola due (sulla diagonale), un borgo piccolo nessuno.
    """
    if lato < 30:
        return []
    cz, cx = centro
    angoli = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
    quanti = 4 if murata and lato >= LATO_PIAZZA_GRANDE else 2
    fuori: list[E.Banco] = []
    for k, (sv, su) in enumerate(angoli[:quanti]):
        d = dati_piazza(lato, murata)[2]
        verso = E.OVEST if su > 0 else E.EST
        dx, dz = E.Banco.misure(verso)
        bz, bx = cz + sv * d - dz // 2, cx + su * d - dx // 2    # centrato a (+-d, +-d)
        fuori.append(E.Banco(x=bx, z=bz, base=int(h[bz:bz + dz, bx:bx + dx].min()),
                             verso=verso, merce=MERCI[k % len(MERCI)],
                             seme=int(rng.integers(0, 2 ** 31 - 1))))
    return fuori


def scarpate(h: np.ndarray, urbano: np.ndarray, salto: int = 2) -> np.ndarray:
    """Le celle che formano la fronte di un gradone.

    Servono al motore per vestirle di pietra invece che di erba: un muro di
    sostegno si vede, un taglio di terra nuda sembra un difetto.
    """
    hh = h.astype(np.int32)
    piu_basso = np.minimum.reduce([
        np.roll(hh, 1, 0), np.roll(hh, -1, 0),
        np.roll(hh, 1, 1), np.roll(hh, -1, 1),
    ])
    return urbano & ((hh - piu_basso) >= salto)


def pianifica(
    cls: np.ndarray,
    altezze: np.ndarray,
    livello: np.ndarray,
    siti: list[tuple[int, int, int]],
    livello_mare: int = 62,
    seed: int = 0,
    forme: str = "quadrato",
    bioma_di=None,
) -> tuple[list[E.Edificio], np.ndarray, np.ndarray, np.ndarray,
           list[Citta], list[E.Banco], np.ndarray, np.ndarray, np.ndarray]:
    """Progetta gli insediamenti.

    Ritorna (edifici, altezze spianate, vie, mura, citta', banchi, urbano,
    classi, livello dell'acqua). Le ultime due sono le COPIE della mappa dopo
    che le citta' l'hanno cambiata: dove una pianta passa sopra un fiume il
    fiume non c'e' piu', e dove c'e' il fosso c'e' acqua che sulla mappa non
    c'era. Chi disegna il mondo deve leggere quelle, non le originali.

    Un sito che non si presta (troppo mare, vulcano, terreno da montagna,
    un'altra citta' accanto) o che non produce abbastanza lotti viene
    scartato per intero: un abitato di due case non e' un abitato.

    `bioma_di(z, x, lato)` da' la famiglia di case del posto (una chiave di `CARATTERE`, o "").
    """
    h = altezze.astype(np.int32).copy()
    cls = cls.copy()
    livello = livello.astype(np.float32).copy()
    H, W = cls.shape
    vie = np.zeros((H, W), np.uint8)
    muro = np.zeros((H, W), np.uint8)
    urbano = np.zeros((H, W), bool)
    fissa = np.zeros((H, W), bool)
    fissa_mura = np.zeros((H, W), bool)
    fuori: list[E.Edificio] = []
    citta: list[Citta] = []
    banchi: list[E.Banco] = []
    usi_mondo: dict = {}

    for n, sito in enumerate(siti):
        sz, sx, raggio = sito[:3]
        # un sito puo' avere in coda le sue tolleranze: (mare ammesso, dislivello ammesso) - le citta'
        # VERE (capitali sulla costa o in valle) ne hanno di piu' di un villaggio scelto a caso
        mare_max = sito[3] if len(sito) > 3 else None
        salto_max = sito[4] if len(sito) > 4 else None
        rng = np.random.default_rng(seed * 977 + n)
        for lato, murata in piante_possibili(raggio):
            posto = _cerca_sito(cls, h, urbano, sz, sx, _raggio_piana(lato, murata),
                                livello_mare, fissa, fissa_mura, murata, mare_max, salto_max)
            if posto is not None:
                break
        else:
            continue
        sz, sx, base = posto
        C, dz, dx = _distanza((H, W), sz, sx)
        # la forma si sceglie per prima e non cambia piu'; se non produce
        # abbastanza lotti si ripiega sul quadrato, che sul sito ci sta di sicuro
        # `forme` puo' essere un elenco ("tondo,ovale,rettangolo"): le citta' murate
        # lo percorrono in ordine, per vedere tutte le forme in una mappa sola
        scelta = forme
        if "," in forme:
            elenco = forme.split(",")
            scelta = elenco[sum(1 for c_ in citta if c_.murata) % len(elenco)] if murata else "quadrato"
        candidate = [scegli_forma(scelta, lato, murata, rng)]
        if candidate[0].tipo != "quadrato":
            candidate.append(forma_quadrata(lato))
        for contorno in candidate:
            D = _metrica(contorno, lato, dz, dx)
            # tutto si prova su copie: se il sito non da' abbastanza lotti non
            # deve lasciare traccia (una piana spianata e un fosso senza citta')
            h_t, cls_t, liv_t = h.copy(), cls.copy(), livello.copy()
            classe = _classe_prevalente(cls, sz, sx, lato)
            bioma = bioma_di(sz, sx, lato) if bioma_di is not None else ""
            bioma = bioma or {DESERTO: "deserto", MONTAGNA: "montagna", NEVE: "montagna"}.get(classe, "")
            _spiana(h_t, cls_t, liv_t, cls, D, lato, murata, base, livello_mare, fissa,
                    DESERTO if classe == DESERTO else PIANURA)
            strade_, esterno = _strade(D, dz, dx, lato, murata, C)
            voto_m, k_m, giro = -1.0, 0, {c.tipologia for c in case_possibili(classe, murata, bioma)}
            pieno_m = PIENO_CITTA if murata else PIENO_VILLAGGIO
            for k in range(DISPOSIZIONI):
                ed_k = lotti(cls_t, h_t, liv_t, (sz, sx), lato, murata, livello_mare,
                             np.random.default_rng([seed, n, lato, k]), contorno, None, dict(usi_mondo), bioma, None,
                             classe)
                # la piu' piena (ma oltre la misura voluta non conta) e, a pari, quella con piu' tipi diversi
                pieno = sum((r[2] - r[0]) * (r[3] - r[1]) for r in (e.riserva for e in ed_k)) / float(4 * lato * lato)
                tipi_k = {e.tipologia for e in ed_k}
                voto = min(pieno, pieno_m) + 0.02 * len(tipi_k)
                if voto > voto_m:
                    voto_m, k_m = voto, k
                if pieno >= pieno_m and tipi_k == giro:
                    break                                   # meglio di cosi' non si puo'
            # la scelta si rifa' uguale (stesso dado), stavolta coi vialetti e gli spazi per gli orti
            liberi: list[E.Edificio] = []
            usi_t, rango = dict(usi_mondo), strade_
            ed = lotti(cls_t, h_t, liv_t, (sz, sx), lato, murata, livello_mare,
                       np.random.default_rng([seed, n, lato, k_m]), contorno, liberi, usi_t, bioma, rango, classe)
            if len(ed) >= (MIN_LOTTI_CITTA if murata else MIN_LOTTI_VILLAGGIO):
                usi_mondo = usi_t
                break
        else:
            continue
        for e in ed:
            e.villaggio = n

        b = mercato((sz, sx), lato, murata, h_t, rng)

        h, cls, livello = h_t, cls_t, liv_t
        vie = np.maximum(vie, rango)
        vie[esterno] = ASSE
        urbano |= D <= lato
        fissa |= D <= _raggio_piana(lato, murata)
        if murata:
            fissa_mura |= D <= _raggio_piana(lato, murata)
        fuori.extend(ed)
        banchi.extend(b)
        if murata:
            m = _mura(D, dz, dx, lato, contorno)
            muro[m > 0] = m[m > 0]
            for z, x, v in _scale((sz, sx), lato, (H, W), muro, ed, contorno):
                muro[z, x] = v
            if contorno.tipo in ("ovale", "tondo"):
                for z, x, v in _pioli((sz, sx), lato, (H, W), muro, ed, contorno):
                    muro[z, x] = v
        citta.append(Citta(
            z=sz, x=sx, raggio=_raggio_piana(lato, murata), piazza=(sz, sx),
            porte=_porte_esterne(sz, sx, lato, murata, (H, W), contorno),
            murata=murata, edifici=len(ed), lato=lato,
            forma=contorno.tipo, lz=contorno.lz, lx=contorno.lx, liberi=liberi, sito=n, bioma=bioma))

    return fuori, h, vie, muro, citta, banchi, urbano, cls, livello


def statistiche(edifici: list[E.Edificio], vie: np.ndarray, muro: np.ndarray,
                citta: list[Citta], banchi: list | None = None) -> dict:
    return {
        "insediamenti": len(citta),
        "citta": sum(1 for c in citta if c.e_citta),
        "edifici": len(edifici),
        "assi": int((vie == ASSE).sum()),
        "secondarie": int((vie == SECONDARIA).sum()),
        "vicoli": int((vie == VICOLO).sum()),
        "mura": int((muro == 1).sum()),
        "porte": int((muro == 2).sum()),
        "torri": int((muro == 3).sum()),
        "botteghe": sum(1 for e in edifici if e.mestiere),
        "banchi": len(banchi or []),
    }


def conteggio_mestieri(edifici: list[E.Edificio]) -> dict[str, int]:
    fuori: dict[str, int] = {}
    for e in edifici:
        if e.mestiere:
            fuori[e.mestiere] = fuori.get(e.mestiere, 0) + 1
    return dict(sorted(fuori.items(), key=lambda t: -t[1]))
