"""Il motore: da un'immagine a un mondo Minecraft, in una funzione.

Questo modulo era il corpo di `esempi/genera_mappa.py`. E' stato estratto
perche' adesso ci sono due modi di guidarlo - la riga di comando e la finestra
- e una pipeline duplicata sarebbe una pipeline che diverge. La CLI e la GUI
chiamano le stesse due funzioni:

    analizza(op)             immagine -> classi, quote, acque (con cache)
    genera(op, avanza=...)   analisi -> file region, con avanzamento

L'ordine delle fasi non e' negoziabile, e il perche' e' scritto nei commenti
lungo il codice: vulcani prima dei fiumi, insediamenti e strade prima della
vegetazione, e tutto prima di scrivere un solo chunk.
"""

from __future__ import annotations

import copy
import os
import time
from dataclasses import dataclass, field, replace
from typing import Callable

import numpy as np

from . import agricoltura as AG
from . import acque as AC
from . import arredi as AR
from . import avamposti as AP
from . import batimetria as BAT
from . import biomi as B
from . import bauli as BA
from . import tenute as TE
from . import graticci as GR
from . import locande as LO
from . import citta as CT
from . import edifici as E
from . import dungeon as DG
from . import torri as TR
from . import bordostrada as BS
from . import ruderi as RUD
from . import sicurezza as SIC
from . import cascate as CAS
from . import commissioni as CM
from . import castello as CS
from . import entita as EN
from . import incarichi as IC
from . import isole as ISO
from . import ferrovie as FE
from . import varchi as VA
from . import siti as SI
from . import capanni as CP
from . import cimeli as CI
from . import pianori as PN
from . import sottosopra as SP
from . import storie as RA
from . import fortezze as FZ
from . import luoghi as LU
from . import mappe as MP
from . import fauna as FA
from . import fiumi as R
from . import insediamenti as I
from . import isolate as IS
from . import monumenti as MN
from . import neve as NV
from . import pietre as PI
from . import sfumatura as SF
from . import porti as PO
from . import laghi as LG
from . import mappa as M
from . import miniere as MI
from . import normalizza as N
from . import sottosuolo as SS
from . import strade as ST
from . import stratigrafia as SG
from . import template as TM
from . import vegetazione as V
from . import vulcani as U
from .classi_auto import classifica_adattiva
from .erosione import erodi
from .profilo import Profilo, maschera_decoro
from .rumore import dettaglio, quantizza

LIVELLO_MARE = 62
NETHER = "minecraft:the_nether"          # la dimensione dello specchio (vedi `sottosopra.py`)
# Fin dove si scrivono i blocchi: l'albero di una nave da 170 blocchi arriva
# oltre quota 220, e una cima tagliata si vede.
ALTEZZA_MONDO = 256

# che mestiere fa chi serve a un banco, dalla merce
MERCE_MESTIERE = {"frutta": "fruttivendolo", "carne": "macellaio",
                  "pesce": "pescatore", "verdura": "fruttivendolo"}

# Distanza minima, in celle, fra il vulcano (cono, cratere, lago di lava e
# colate) e le costruzioni sparse a caso sulla mappa: ingressi di miniera,
# accampamenti, cimiteri, portali. Senza, niente li tratteneva dal nascere
# sul fianco del cono, e in gioco un portale o un pozzo restavano appesi a
# una parete di basalto. Le case non serve: stanno gia' solo su terreno
# abitabile e poco ripido (`insediamenti.scegli_siti`).
DISTANZA_MIN_VULCANO = 12
DISTANZA_AVAMPOSTI_DA_ABITATI = 16     # margine fra un campo, cimitero o portale e le case o le mura

# Blocchi di superficie per classe di terreno.
SUPERFICIE = {
    M.OCEANO:   ("gravel", "stone"),
    M.MARE:     ("sand", "sandstone"),
    M.FIUME:    ("gravel", "stone"),
    M.VULCANO:  ("basalt", "blackstone"),
    M.CRATERE:  ("magma_block", "blackstone"),
    M.SPIAGGIA: ("sand", "sandstone"),
    M.DESERTO:  ("sand", "sandstone"),
    M.PIANURA:  ("grass_block", "dirt"),
    M.PRATERIA: ("grass_block", "dirt"),
    M.FORESTA:  ("grass_block", "dirt"),
    M.MONTAGNA: ("stone", "stone"),
    M.NEVE:     ("snow_block", "stone"),
}


# --------------------------------------------------------------------------
# Opzioni
# --------------------------------------------------------------------------

@dataclass
class Opzioni:
    """Tutto quello che decide come viene il mondo.

    Un solo oggetto, cosi' la chiave di cache e' la firma dell'analisi e non
    una lista di parametri da tenere allineata a mano in due punti.
    """

    immagine: str
    uscita: str                      # cartella del mondo da creare
    nome: str = "Mondo"
    lato: int = 832
    ritaglio: float = 0.025
    profilo: str | None = None
    adattivo: bool = False
    erosione: float = 0.0
    fiumi: float = 150.0
    vulcani: int = 3
    # Posizioni dei vulcani scelte a mano sull'anteprima: [(x, z)] in frazioni 0..1 della
    # mappa. Se ci sono, sono le uniche e `vulcani` non conta.
    vulcani_posizioni: tuple = ()
    # Modello di quote reali (`.npz` di `esempi/prepara_dem.py`): al posto dell'immagine.
    dem: str = ""
    # Citta' vere: ((nome, fx, fz, grande), ...) in frazioni 0..1 del mondo; si piazzano li'.
    citta_reali: tuple = ()
    # Con citta' vere: niente villaggi automatici, solo quelle (es. solo le capitali).
    solo_citta_reali: bool = False
    alberi: float = 1.0
    villaggi: float = 1.0
    strade: bool = True
    caverne: float = 1.0
    # Bacini chiusi senza sbocco: 0 lascia quelle conche terreno asciutto
    # invece di riempirle. Cambia il terreno (vedi `firma_analisi`), quindi
    # sta con fiumi e vulcani, non con caverne/miniere che non lo toccano.
    laghi: float = 1.0
    # Moltiplicatore di densita' dei condotti artificiali (pozzi, gallerie,
    # binari, filoni lungo il percorso). 0 li spegne del tutto. Non cambia
    # il terreno, quindi non entra in `firma_analisi` - stessa idea di
    # `caverne`.
    miniere: float = 1.0
    # Moltiplicatore di densita' delle rovine con cripta (vedi `dungeon.py`).
    # Non cambia il terreno, quindi fuori da `firma_analisi`.
    dungeon: float = 1.0
    # Idem per le torri isolate con un capo (vedi `torri.py`).
    torri: float = 1.0
    # Idem per le fortezze isolate (vedi `fortezze.py`).
    fortezze: float = 1.0
    # Idem per i castelli in rovina con la cripta (vedi `castello.py`).
    castelli_rovina: float = 1.0
    # Un committente per citta' con un incarico verso un luogo d'avventura
    # (vedi `incarichi.py`). Serve almeno una citta' e un luogo.
    incarichi: bool = True
    # Isole del tesoro in mare aperto, con la croce di sabbia rossa (vedi `isole.py`).
    isole: float = 1.0
    # Nether ed End disegnati da noi, scritti accanto all'overworld (vedi `dimensioni.py`).
    dimensioni: bool = False
    # Luoghi da scoprire (capanne di streghe, rovine sommerse, labirinti...): vedi `siti.py`.
    siti: float = 1.0
    # Ferrovie fra le citta' piu' grandi, con stazioni di legno e locomotive a vapore: 0 = nessuna.
    ferrovie: float = 1.0
    # Mondo RETTANGOLARE: `lato` blocchi in x per `altezza` in z (0 = quadrato). Solo con --dem.
    altezza: int = 0
    # Il Nether come specchio dell'overworld: stessa geografia, materiali del Nether, lava al posto
    # dell'acqua (vedi `sottosopra.py`). Con questo il Nether non e' piu' quello disegnato da `nether.py`.
    sottosopra: bool = False
    # Quanto sono in rovina le costruzioni del Sottosopra: 0 intatte, 1 molto rovinate.
    decadimento: float = 0.5
    # Cosa c'e' oltre la mappa disegnata: "naturale" = il terreno normale di
    # Minecraft, generato al volo (nessun bordo); "vuoto" = aria. Non cambia
    # l'analisi, quindi fuori da `firma_analisi`.
    fuori_mappa: str = "naturale"
    # La pianta delle citta' murate: "quadrato" (sempre), "miste" (a sorte fra
    # quadrato, rettangolo, ovale e tondo, fissata per ogni citta') o il nome di
    # una forma. I villaggi senza cinta restano quadrati. Non tocca l'analisi.
    forme_citta: str = "miste"
    # Moltiplicatore di densita' di accampamenti di nemici e cimiteri (vedi
    # `avamposti.py`). 0 spegne l'uno o l'altro. Non toccano il terreno
    # (solo cio' che ci sta sopra), quindi fuori da `firma_analisi` come
    # `caverne` e `miniere`.
    accampamenti: float = 1.0
    cimiteri: float = 1.0
    # Stessa idea per il portale (vedi `avamposti.py`): a differenza di
    # accampamenti/cimiteri pero' non ha un ripiego disegnato da codice, e
    # senza un template configurato (`templates_portale`) non ne compare
    # nessuno qualunque sia questo valore - vedi `avamposti.pianifica`.
    portali: float = 1.0
    # Moltiplicatore di densita' degli arredi urbani (lampioni, giardini,
    # recinti, bazar sui lotti senza casa: vedi `arredi.py`). 0 li spegne e
    # lascia i lotti vuoti. Non tocca il terreno, quindi fuori da
    # `firma_analisi`.
    arredi: float = 1.0
    # Moltiplicatore di densita' delle case isolate (i template troppo alti per
    # un villaggio, sparsi fuori dai paesi: vedi `isolate.py`). 0 le spegne.
    isolate: float = 1.0
    # Moltiplicatore di densita' della fauna, selvatica e da cortile. 0 la
    # spegne del tutto (restano solo gli abitanti dei villaggi).
    fauna: float = 1.0
    # Cartelle dei `.nbt` di blocco struttura da usare come case, separate da
    # ";" (una sola va benissimo). Non c'e' piu' un generatore parametrico di
    # riserva: vuota o senza cartelle valide vuol dire lotti senza casa, non
    # case disegnate dal codice. GUI e CLI la impostano sempre a una cartella
    # esistente, quindi in pratica non capita.
    templates: str = ""
    # Stessa idea, per il cimitero (vedi `avamposti.carica_cimiteri`). Vuota
    # o senza cartelle valide: il cimitero torna al ripiego disegnato da
    # codice (vedi `avamposti.py`), non un errore.
    templates_cimitero: str = ""
    # Stessa idea, per il portale (vedi `avamposti.carica_portali`). Vuota o
    # senza cartelle valide: nessun portale, non un errore - non c'e' un
    # ripiego disegnato da codice per questa struttura (vedi `avamposti.py`).
    templates_portale: str = ""
    # Il castello (uno per mappa) e le navi in mare (vedi `monumenti.py`):
    # cartelle di schemi `.schem` / `.litematic` / `.nbt`. Vuote = niente.
    templates_castello: str = ""
    templates_nave: str = ""
    # molo (banchina con casetta) e faro da schema o da mondo, per `porti.py`
    templates_molo: str = ""
    templates_faro: str = ""
    castelli: float = 1.0
    navi: float = 1.0
    porti: float = 1.0       # molo, barche e faro per gli abitati sulla costa
    seed: int = 11
    # Versione Java di riferimento per il mondo scritto: decide sia il
    # DataVersion in level.dat sia la traduzione dei blocchi dei template (li
    # traduce `PyMCTranslate`, vedi `template.carica`). Non tocca il terreno
    # ne' la pianificazione - stessa idea di `templates`, quindi fuori da
    # `firma_analisi`.
    versione: tuple[int, int, int] = (1, 21, 4)

    @property
    def cache(self) -> str:
        return self.uscita.rstrip("/\\") + "_cache.npz"

    def modo(self) -> str:
        """Chiave di cache: cambiando modo di classificare va rifatta l'analisi."""
        if self.dem:
            try:
                st = os.stat(self.dem)
                return f"dem:{os.path.basename(self.dem)}:{st.st_size}:{st.st_mtime_ns}"
            except OSError:
                return "dem:?"
        if self.profilo:
            # il CONTENUTO conta, non solo il nome: ritoccare i campioni di un profilo e
            # rianalizzare con la cache vecchia dava lo stesso risultato di prima
            try:
                import hashlib
                with open(self.profilo, "rb") as f:
                    impronta = hashlib.sha1(f.read()).hexdigest()[:12]
            except OSError:
                impronta = "?"
            return f"profilo:{os.path.basename(self.profilo)}:{impronta}"
        return "adattivo" if self.adattivo else "soglie"

    @property
    def alt(self) -> int:
        """L'altezza (in z) del mondo: `lato` se e' quadrato."""
        return self.altezza or self.lato

    @property
    def spawn(self) -> tuple:
        """Il punto d'inizio: al centro del mondo (per un rettangolare, non sull'origine)."""
        return (0, 150, -self.lato // 2 + self.alt // 2)

    @property
    def cache_piano(self) -> str:
        return self.uscita.rstrip("/\\") + "_piano.pkl"

    def firma_piano(self) -> str:
        """Impronta di tutto cio' che puo' cambiare il risultato di `pianifica`:
        ogni opzione tranne dove si scrive e come si chiama il mondo, il
        contenuto dei file template e il CODICE del programma (un piano
        calcolato da una versione diversa non vale: meglio rifarlo che
        scoprire a mondo scritto che manca un pezzo)."""
        import dataclasses
        import hashlib
        h = hashlib.sha256()
        for k, v in sorted(dataclasses.asdict(self).items()):
            if k in ("uscita", "nome", "cache_piano"):
                continue
            h.update(f"{k}={v!r};".encode())
        h.update(repr(self.firma_analisi()).encode())
        for k in sorted(vars(self)):
            if k.startswith("templates") and getattr(self, k):
                for cartella in str(getattr(self, k)).split(";"):
                    cartella = cartella.strip()
                    for radice, _, files in sorted(os.walk(cartella)):
                        for nome in sorted(files):
                            f = os.path.join(radice, nome)
                            st = os.stat(f)
                            h.update(f"{f}:{st.st_size}:{st.st_mtime_ns};".encode())
        qui = os.path.dirname(os.path.abspath(__file__))
        for nome in sorted(os.listdir(qui)):
            if nome.endswith(".py"):
                with open(os.path.join(qui, nome), "rb") as f:
                    h.update(nome.encode() + hashlib.sha256(f.read()).digest())
        return h.hexdigest()

    def firma_analisi(self) -> tuple:
        """Solo i parametri che cambiano il risultato di `analizza`.

        Alberi, villaggi e strade NON ci sono: si calcolano dopo, e cambiarli
        non deve invalidare l'analisi, che e' la parte lenta.
        """
        return (int(self.lato), int(self.altezza), self.modo(), float(self.erosione),
                float(self.fiumi), int(self.vulcani), tuple(self.vulcani_posizioni), float(self.laghi),
                float(self.ritaglio), os.path.abspath(self.immagine), B.firma())


@dataclass
class Analisi:
    cls: np.ndarray
    h: np.ndarray
    livello: np.ndarray
    lava: np.ndarray
    colata: np.ndarray
    biomi: np.ndarray | None = None
    note: list[str] = field(default_factory=list)
    # celle riservate a rovine e cripte: le altre fasi le tengono libere
    riservato: np.ndarray | None = None


Avanzamento = Callable[[float, str], None]


def _nulla(frazione: float, testo: str) -> None:
    pass


# --------------------------------------------------------------------------
# Analisi
# --------------------------------------------------------------------------

def _carica_e_classifica(op: Opzioni, note: list[str], avanza: Avanzamento):
    """Immagine -> (classi, rugosita', profilo). La mappa si porta a `op.lato`
    (centrata se non e' quadrata) e il decoro diventa oceano."""
    avanza(0.02, "lettura dell'immagine")

    prof = Profilo.carica(op.profilo) if op.profilo else None
    if prof is not None:
        # Il rettangolo di interesse sostituisce il ritaglio automatico: e'
        # la persona a dire dov'e' la mappa, e coglie cornici illustrate e
        # riquadri di legenda che nessuna euristica trova.
        note.append(f"profilo: {prof.nome} - {prof.n_campioni()} campioni"
                    + (f", rettangolo {prof.roi}" if prof.roi else ", nessun rettangolo"))
        rgb = prof.leggi_immagine(op.immagine, op.lato)
    else:
        rgb = M.carica(op.immagine, lato=op.lato, ritaglio=op.ritaglio)

    avanza(0.12, "maschera delle scritte")
    testo = M.maschera_testo(rgb)
    rgb = M.ripara(rgb, testo)
    fam, info = N.famiglia(rgb)
    note.append(f"famiglia riconosciuta: {fam}")
    if fam == "grigi":
        note.append("ATTENZIONE: mappa senza colore. La classificazione per "
                    "colore non puo' funzionare, serve una legenda dichiarata.")

    avanza(0.22, "classificazione")
    rug = M.rugosita(rgb, maschera=testo)
    if prof is not None:
        cls = prof.classifica(rgb, rug)
    elif op.adattivo:
        cls = classifica_adattiva(rgb, rug)[0]
    else:
        cls = M.classifica(rgb, rug)

    # La mappa puo' non essere quadrata: M.carica()/Profilo.leggi_immagine()
    # la ridimensionano mantenendo le proporzioni (il lato piu' lungo diventa
    # `op.lato`), MAI stirandola - una mappa rettangolare stirata a incastro
    # usciva visibilmente deformata, segnalato dall'utente. Il mondo resta
    # comunque quadrato (lato x lato): qui la mappa si centra dentro il
    # quadrato, e lo spazio che avanza sul lato piu' corto resta oceano
    # aperto. Fatto ORA, prima di `altimetria()`: la sua sfocatura (vedi
    # `morbidezza`) trasforma da sola il bordo in un pendio, non un dirupo -
    # rifarlo dopo (su `h` gia' calcolato) avrebbe lasciato uno scalino
    # netto proprio al bordo della mappa.
    nh, nw = cls.shape
    if (nh, nw) != (op.lato, op.lato):
        oy, ox = (op.lato - nh) // 2, (op.lato - nw) // 2
        cls_mappa, rug_mappa = cls, rug
        cls = np.full((op.lato, op.lato), M.OCEANO, np.uint8)
        cls[oy:oy + nh, ox:ox + nw] = cls_mappa
        rug = np.zeros((op.lato, op.lato), np.float32)
        rug[oy:oy + nh, ox:ox + nw] = rug_mappa
        riempimento = 100.0 - (nh * nw) / (op.lato ** 2) * 100.0
        note.append(f"mappa non quadrata ({nw}x{nh} su {op.lato}x{op.lato}): "
                    f"proporzioni mantenute, {riempimento:.1f}% del mondo e' "
                    "oceano aperto attorno alla mappa")

    # Il decoro non e' terreno: dove c'e', il mondo resta acqua profonda
    # invece di inventare un continente dentro una cornice.
    deco = maschera_decoro(cls)
    if deco.any():
        note.append(f"decoro escluso: {deco.mean() * 100:.1f}% dell'area")
        cls[deco] = M.OCEANO
    return cls, rug, prof


def _terreno(op: Opzioni, cls: np.ndarray, rug: np.ndarray, prof,
             note: list[str], avanza: Avanzamento) -> np.ndarray:
    """Classi e rugosita' -> quote (altimetria, erosione, dettaglio, fondale)."""
    avanza(0.34, "altimetria dedotta")
    h = M.altimetria(cls, rug, prof.quote_effettive() if prof else None)

    # L'erosione va PRIMA del dettaglio frattale: applicata dopo, lavora su un
    # campo gia' dominato dal rumore e non si vede. Misurato su Arda: applicata
    # in coda cambia la pendenza media da 1,51 a 1,52, cioe' niente.
    if op.erosione > 0:
        avanza(0.40, "erosione idraulica")
        terra = ~np.isin(cls, M.ACQUA)
        h = erodi(h, gocce_per_cella=op.erosione, passi=44, maschera=terra,
                  quota_minima=float(LIVELLO_MARE + 1), seed=op.seed)
    h = h + dettaglio(h, ampiezza_base=0.7, ampiezza_pendenza=3.5, seed=op.seed)
    h = quantizza(h, forza=1.0, seed=op.seed)
    # IL FONDALE si calcola, non si taglia. Il vecchio codice imponeva un
    # tetto (-3 al mare, -12 all'oceano) e prendeva il minimo: siccome sotto
    # non c'era niente che generasse rilievo, tutto si appiattiva contro quel
    # tetto. Risultato misurato su Arda: il 53% dell'acqua a esattamente y=54,
    # un piano unico, e un muro di 67 blocchi al confine fra le due classi.
    # Sostituire invece di tagliare risolve anche il vecchio problema degli
    # isolotti da un blocco, perche' la quota marina non viene piu' dal
    # rumore.
    avanza(0.44, "fondale")
    h = BAT.applica(h, cls, livello_mare=LIVELLO_MARE, seed=op.seed)
    # i fiumi restano dove sono: scorrono in quota, non sono mare
    fiume = cls == M.FIUME
    if fiume.any():
        h = np.where(fiume, np.minimum(h, LIVELLO_MARE - 1), h)
    h = np.clip(h, -60, 300).astype(np.int32)
    st = BAT.statistiche(h, cls, LIVELLO_MARE)
    if st["acqua"]:
        note.append(
            f"fondale: profondita' media {st['prof_media']:.0f} blocchi, "
            f"massima {st['prof_max']:.0f}, {st['quote_distinte']} quote "
            f"distinte, la piu' diffusa copre il "
            f"{st['quota_piu_diffusa'] * 100:.0f}% dell'acqua, "
            f"{st['scalini']} scalini oltre 8 blocchi")
    return h


def _vulcani(op: Opzioni, cls: np.ndarray, h: np.ndarray, note: list[str],
             avanza: Avanzamento):
    """Coni, crateri, laghi di lava e colate. Ritorna (cls, h, lava, colata, q_lava, spenti)."""
    # VULCANI. Vanno prima dei fiumi: sono l'unico elemento che si SOVRAPPONE
    # al terreno invece di dedurlo, e il deflusso deve poter scendere dai loro
    # fianchi. Calcolarli dopo darebbe coni senza torrenti.
    lava = np.zeros(h.shape, bool)
    colata = np.zeros(h.shape, np.float32)
    q_lava = np.zeros(h.shape, np.float32)
    spenti: list = []
    if op.vulcani > 0 or op.vulcani_posizioni:
        avanza(0.52, "vulcani")
        H_, W_ = cls.shape
        scelte = [(int(p[1] * H_), int(p[0] * W_), *[int(v) for v in p[2:]])
                  for p in op.vulcani_posizioni] or None
        coni = U.scegli_siti(cls, h, quanti=op.vulcani,
                             livello_mare=LIVELLO_MARE, seed=9, posizioni=scelte)
        if coni:
            cls, h, lava, q_lava = U.modella(cls, h, coni)
            attivi = [v for v in coni if not v.spento]
            if attivi:
                colata = U.colate(h, cls, attivi)
                st = U.statistiche(attivi, cls, lava, colata)
                note.append(f"vulcani attivi: {st['vulcani']}, cono {st['cono']} celle, "
                            f"cratere {st['cratere']}, lago di lava "
                            f"{st['lago_di_lava']}, colate {st['colate']} "
                            f"(di cui {st['colate_incandescenti']} incandescenti), "
                            f"cima a quota {st['quota_massima']}")
            if len(attivi) < len(coni):
                note.append(f"vulcani spenti: {len(coni) - len(attivi)} "
                            f"({sum(1 for v in coni if v.spento and v.lago)} con il lago nel cratere)")
            spenti = [v for v in coni if v.spento]
    return cls, h, lava, colata, q_lava, spenti


def _fiumi(op: Opzioni, cls: np.ndarray, h: np.ndarray, lava: np.ndarray,
           q_lava: np.ndarray, note: list[str], avanza: Avanzamento):
    """Reticolo idrografico dal terreno. Ritorna (cls, h, livello, marino)."""
    # Fiumi. NON estratti dal disegno: calcolati dal terreno. Tre tentativi di
    # estrazione sono falliti perche' a questa risoluzione un fiume disegnato
    # e' largo un pixel e il suo colore si confonde con le ombre del rilievo.
    livello = np.full(h.shape, float(LIVELLO_MARE), np.float32)
    if lava.any():
        livello = np.where(lava, q_lava, livello)
    # `marino` serve sia ai fiumi (soglia del deflusso verso il mare) sia ai
    # laghi (un bacino non e' un lago se sfocia gia' nel mare): calcolato
    # una volta sola, prima di entrambi i blocchi.
    marino = np.isin(cls, M.MARINO)
    if op.fiumi > 0:
        avanza(0.68, "reticolo idrografico")
        maschera_f, acc = R.da_terreno(h, marino, soglia=op.fiumi)
        # I vulcani si SOMMANO al terreno (vedi sopra) e i fiumi si calcolano
        # DOPO apposta, per avere torrenti sui fianchi - ma il cratere ha
        # gia' il suo lago di lava con un pelo libero tutto suo (vedi
        # `livello` sopra), e un fiume che ci scorre sopra o dentro ci mette
        # sopra un secondo pelo che confligge col primo: due acque
        # sovrapposte, un effetto innaturale segnalato dall'utente ("nei
        # vulcani li toglierei"). Stessa esclusione gia' usata per i laghi
        # qualche riga sotto (`esclusi`), qui applicata anche al fiume
        # perche' si calcola prima che quella maschera esista.
        if op.vulcani > 0 and maschera_f.any():
            maschera_f &= ~np.isin(cls, (M.VULCANO, M.CRATERE))
        if maschera_f.any():
            livello, hf = R.livella(maschera_f, h, marino,
                                    livello_mare=LIVELLO_MARE)
            # la lava sta nel cratere: il suo pelo e' il suo, non quello del mare
            livello = np.where(lava, q_lava, livello)
            h = np.round(hf).astype(np.int32)
            cls = cls.copy()
            cls[maschera_f] = M.FIUME
            st = R.statistiche(maschera_f, livello, LIVELLO_MARE)
            note.append(f"fiumi: {st['celle']} celle in {st['corsi']} corsi, "
                        f"quota massima {st['quota_max']:.0f} "
                        f"(bacino maggiore {int(acc[~marino].max())} celle)")
    return cls, h, livello, marino


def _laghi(op: Opzioni, cls: np.ndarray, h: np.ndarray, livello: np.ndarray,
           marino: np.ndarray, note: list[str], avanza: Avanzamento):
    """Bacini chiusi. Ritorna (cls, h, livello)."""
    # LAGHI. Dopo i fiumi apposta: un bacino che i fiumi hanno gia' riempito
    # (`cls == FIUME`) va escluso, altrimenti una conca attraversata da un
    # corso d'acqua verrebbe ritrovata come lago e il suo pelo, calcolato con
    # una logica diversa, entrerebbe in conflitto con quello del fiume.
    if op.laghi > 0:
        avanza(0.78, "laghi")
        esclusi = np.isin(cls, (M.FIUME, M.VULCANO, M.CRATERE))
        maschera_l, livello_l = LG.trova(h, marino, esclusi)
        if maschera_l.any():
            h = np.round(LG.scava(h.astype(np.float32), maschera_l,
                                  livello_l)).astype(np.int32)
            livello = np.where(maschera_l, livello_l, livello).astype(np.float32)
            cls = cls.copy()
            cls[maschera_l] = M.FIUME
            st = LG.statistiche(maschera_l, livello_l)
            note.append(f"laghi: {st['celle']} celle in {st['bacini']} bacini, "
                        f"quota media {st['quota_media']:.0f}")
    return cls, h, livello


def analizza(op: Opzioni, avanza: Avanzamento = _nulla,
             usa_cache: bool = True) -> Analisi:
    """Immagine -> (classi, quote, acque). Risultato messo in cache.

    Le fasi sono funzioni a parte, nell'ordine: lettura e classificazione,
    terreno, vulcani, fiumi, laghi, biomi. L'ordine conta (vedi i commenti)."""
    if usa_cache:
        cached = _leggi_cache(op)
        if cached is not None:
            avanza(1.0, "analisi ripresa dalla cache")
            return cached

    note: list[str] = []
    base_dem = None
    if op.dem:
        from . import dem as DEM
        avanza(0.05, "quote reali")
        base_dem = DEM.a_mondo(DEM.carica(op.dem), op.lato, op.alt)
        cls, h = base_dem["cls"], base_dem["h"]
        note.append(f"quote reali: {os.path.basename(op.dem)}, {base_dem['passo']:.0f} m per blocco, "
                    f"{int(base_dem['lago'].sum())} celle di lago")
    else:
        cls, rug, prof = _carica_e_classifica(op, note, avanza)
        h = _terreno(op, cls, rug, prof, note, avanza)
    cls, h, lava, colata, q_lava, spenti = _vulcani(op, cls, h, note, avanza)
    cls, h, livello, marino = _fiumi(op, cls, h, lava, q_lava, note, avanza)
    cls, h, livello = _laghi(op, cls, h, livello, marino, note, avanza)
    if base_dem is not None:
        cls, h, livello = DEM.applica_laghi(cls, h, livello, base_dem)
    if any(v.lago for v in spenti):
        cls, h, livello = U.laghi_dei_crateri(cls, h, livello, spenti)

    # I biomi per ultimi: dipendono dalle classi, e i fiumi le cambiano.
    # Calcolati prima, un corso d'acqua sarebbe rimasto pianura.
    avanza(0.88, "biomi")
    bio = B.assegna(cls, h, livello_mare=LIVELLO_MARE, seed=op.seed,
                    umido_max=1 if op.dem else 8)
    conteggio = B.statistiche(bio)
    principali = list(conteggio.items())[:6]
    note.append("biomi: " + ", ".join(f"{k} {v}" for k, v in principali)
                + (f" (+{len(conteggio) - 6} altri)" if len(conteggio) > 6 else ""))

    a = Analisi(cls=cls, h=h, livello=livello, lava=lava, colata=colata,
                biomi=bio, note=note)
    _scrivi_cache(op, a)
    avanza(1.0, "analisi completata")
    return a


def _leggi_cache(op: Opzioni) -> Analisi | None:
    if not os.path.exists(op.cache):
        return None
    # Una cache scritta da una versione precedente non ha le chiavi nuove.
    # Va ignorata, non fatta esplodere: il costo di ricalcolare l'analisi
    # e' qualche secondo, quello di un KeyError e' una generazione persa.
    try:
        d = np.load(op.cache, allow_pickle=False)
        firma = tuple(str(x) for x in d["firma"])
        if firma != tuple(str(x) for x in op.firma_analisi()):
            return None
        # `biomi` puo' mancare: un array vuoto e' il modo di scrivere None
        # in un npz senza pickle, che qui e' disattivato di proposito.
        bio = d["biomi"]
        return Analisi(cls=d["cls"], h=d["h"], livello=d["livello"],
                       lava=d["lava"], colata=d["colata"],
                       biomi=bio if bio.size else None,
                       note=[str(x) for x in d["note"]])
    except (KeyError, ValueError, OSError):
        return None


def pianifica_con_cache(op: Opzioni, a: Analisi, avanza: Avanzamento = _nulla,
                        usa: bool = True) -> tuple[Piano, bool]:
    """`pianifica`, ma se esiste un piano gia' calcolato con le STESSE opzioni,
    gli stessi template e lo stesso codice (vedi `Opzioni.firma_piano`) lo
    rilegge dal disco. Ritorna (piano, dalla_cache). Una cache illeggibile o di
    un'altra firma si ignora e si rifa il piano."""
    import pickle
    firma = op.firma_piano()
    if usa and os.path.exists(op.cache_piano):
        try:
            with open(op.cache_piano, "rb") as f:
                salvata, piano = pickle.load(f)
            if salvata == firma:
                avanza(1.0, "piano dalla cache")
                return piano, True
        except Exception:
            pass
    piano = pianifica(op, a, avanza)
    if usa:
        os.makedirs(os.path.dirname(os.path.abspath(op.cache_piano)) or ".", exist_ok=True)
        tmp = op.cache_piano + ".tmp"
        with open(tmp, "wb") as f:
            pickle.dump((firma, piano), f, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(tmp, op.cache_piano)
    return piano, False


def _scrivi_cache(op: Opzioni, a: Analisi) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(op.cache)) or ".", exist_ok=True)
    np.savez_compressed(
        op.cache, cls=a.cls, h=a.h, livello=a.livello, lava=a.lava,
        colata=a.colata,
        biomi=a.biomi if a.biomi is not None else np.zeros(0, np.uint8),
        note=np.array(a.note, dtype=object).astype("U400"),
        firma=np.array([str(x) for x in op.firma_analisi()], dtype="U400"))


# --------------------------------------------------------------------------
# Pianificazione (tutto quello che modifica il terreno)
# --------------------------------------------------------------------------

@dataclass
class Piano:
    h: np.ndarray                    # terreno DOPO spianamenti e sedi stradali
    edifici: list
    indice_edifici: dict
    tipo_strada: np.ndarray | None
    quota_strada: np.ndarray | None
    alberi: dict | None
    indice_alberi: dict
    muro: np.ndarray | None = None   # 1 = cinta, 2 = porta, 3 = torre
    # la mappa DOPO le citta': fiumi interrati, fossi scavati (vedi citta.py)
    cls: np.ndarray | None = None
    livello: np.ndarray | None = None
    scarpata: np.ndarray | None = None   # fronte dei gradoni urbani
    citta: list = field(default_factory=list)
    abitanti: list = field(default_factory=list)
    banchi: list = field(default_factory=list)
    indice_banchi: dict = field(default_factory=dict)
    campi: np.ndarray | None = None
    poderi: list = field(default_factory=list)
    protetto: np.ndarray | None = None   # superficie costruita: qui caverne
                                          # e miniere non scavano
    caverne: dict = field(default_factory=dict)
    indice_caverne: dict = field(default_factory=dict)
    miniere: list = field(default_factory=list)
    indice_miniere: dict = field(default_factory=dict)
    dungeon: list = field(default_factory=list)
    indice_dungeon: dict = field(default_factory=dict)
    torri: list = field(default_factory=list)
    indice_torri: dict = field(default_factory=dict)
    fortezze: list = field(default_factory=list)
    indice_fortezze: dict = field(default_factory=dict)
    castelli_rovina: list = field(default_factory=list)
    indice_castelli_rovina: dict = field(default_factory=dict)
    # luoghi con nome, cartelli e indizi (vedi `luoghi.py`)
    luoghi: list = field(default_factory=list)
    cartelli: list = field(default_factory=list)
    libri: dict = field(default_factory=dict)
    incarichi: list = field(default_factory=list)
    consegne: list = field(default_factory=list)
    oggetti_incarico: dict = field(default_factory=dict)
    mappe: list = field(default_factory=list)
    commissioni: list = field(default_factory=list)
    siti: list = field(default_factory=list)
    indice_siti: dict = field(default_factory=dict)
    isole: list = field(default_factory=list)
    indice_isole: dict = field(default_factory=dict)
    libro_citta: tuple | None = None
    saga: object = None                       # le storie del mondo (vedi `storie.py`)
    ferrovia: object = None
    avamposti: list = field(default_factory=list)
    indice_avamposti: dict = field(default_factory=dict)
    # {indice edificio: (indice modello, rotazione)}: quale casa da template va
    # su quale lotto. Si decide qui e non in `scrivi()`, perche' chi abita una
    # casa (e chi arreda un lotto rimasto vuoto) deve saperlo in pianificazione.
    scelte: dict = field(default_factory=dict)
    isolate: list = field(default_factory=list)
    indice_isolate: dict = field(default_factory=dict)
    # modelli costruiti dal pianificatore (molo, faro): in coda al catalogo, dopo
    # case, castelli e navi - `scrivi()` li appende nello stesso ordine
    modelli_extra: list = field(default_factory=list)
    arredi: list = field(default_factory=list)
    arredi_modelli: list = field(default_factory=list)
    indice_arredi: dict = field(default_factory=dict)
    proprietario: np.ndarray | None = None   # indice edificio per cella (-1
                                              # libera, -2 banco); vedi il
                                              # commento in `pianifica()`
    note: list[str] = field(default_factory=list)


def zona_vulcanica(a: Analisi, margine: int) -> np.ndarray:
    """Le celle del vulcano (cono, cratere, lago di lava, colate) allargate di
    `margine` celle: dove una costruzione sparsa non deve nascere. Il margine
    conta dal CENTRO della costruzione, quindi chi ha un ingombro grande deve
    sommarci il proprio raggio."""
    v = np.isin(a.cls, (M.VULCANO, M.CRATERE)) | a.lava.astype(bool) | (a.colata > 0)
    if margine <= 0 or not v.any():
        return v
    from scipy.ndimage import distance_transform_edt
    return distance_transform_edt(~v) <= margine


def _costruito(forma: tuple[int, int], edifici: list, muro, tipo_strada,
               banchi: list = (), campi=None, margine_banchi: int = 1,
               riservato=None) -> np.ndarray:
    """La maschera di cio' che e' gia' costruito: cinta, strade, tetti (col loro
    margine di una cella), e se date i banchi e i campi. Quattro fasi
    (miniere, avamposti, arredi, case isolate) la ricostruivano ognuna a modo
    suo: ora e' una sola."""
    occ = np.zeros(forma, bool)
    if riservato is not None:
        occ |= riservato
    if muro is not None and muro.any():
        occ |= muro > 0
    if tipo_strada is not None:
        occ |= tipo_strada > 0
    if campi is not None:
        occ |= campi > 0
    for e in edifici:
        x0, z0, x1, z1 = e.ingombro_tetto()
        occ[max(0, z0 - 1):z1 + 1, max(0, x0 - 1):x1 + 1] = True
    m = margine_banchi
    for b in banchi:
        occ[max(0, b.z - m):b.z1 + m, max(0, b.x - m):b.x1 + m] = True
    return occ


def _pianifica_miniere(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                       muro, tipo_strada, note: list[str], campi=None) -> list:
    """Ingressi di miniera sparsi, mai dentro un lotto, sotto una strada, dentro
    le mura o vicino al vulcano."""
    if op.miniere <= 0:
        return []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, campi=campi, riservato=a.riservato)
    # il portale, la piazzola e la trincea d'ingresso stanno fuori dal vulcano
    evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + MI.BINARIO_FUORI + 4)
    mare_m = np.isin(a.cls, M.MARINO)
    acqua_m = mare_m | (a.cls == M.FIUME)
    miniere = MI.pianifica(h, mare_m, acqua=acqua_m, evita=evita,
                           densita=op.miniere, seed=51)
    if miniere:
        st = MI.statistiche(miniere)
        note.append(f"miniere: {st['miniere']} pozzi, {st['gallerie']} "
                    f"gallerie, {st['lunghezza']} blocchi di percorso, "
                    f"fondo medio y={st['quota_media_fondo']:.0f}")
    return miniere


def _pianifica_dungeon(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                       muro, tipo_strada, miniere: list, campi, note: list[str]) -> list:
    """Rovine con cripta: lontane da case, strade, miniere e vulcano."""
    if op.dungeon <= 0:
        return []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, campi=campi, riservato=a.riservato)
    evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 8)
    if miniere:
        evita |= MI.maschera_ingresso(miniere, a.cls.shape, margine=12)
    acqua = np.isin(a.cls, M.ACQUA)
    dungeon = DG.pianifica(h, acqua, evita=evita, densita=op.dungeon, seed=op.seed)
    if dungeon:
        a.riservato = DG.maschera(dungeon, a.cls.shape, margine=3)
        st = DG.statistiche(dungeon)
        meta = op.lato // 2
        note.append(f"rovine con cripta: {st['rovine']} ({st['mob']}) a "
                    + ", ".join(f"({d.x - meta}, {d.z - meta})" for d in dungeon))
    return dungeon


def _pianifica_torri(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                     muro, tipo_strada, miniere: list, campi, note: list[str],
                     nomi: set | None = None) -> list:
    """Torri con un capo: su un pianoro, lontane da tutto il resto."""
    if op.torri <= 0:
        return []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, campi=campi,
                       riservato=a.riservato)
    evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 8)
    if miniere:
        evita |= MI.maschera_ingresso(miniere, a.cls.shape, margine=12)
    from scipy.ndimage import binary_dilation as _dil
    evita |= _dil(evita, iterations=10)
    acqua = np.isin(a.cls, M.ACQUA)
    torri = TR.pianifica(h, acqua, evita=evita, densita=op.torri, seed=op.seed, nomi=nomi)
    if torri:
        m = TR.maschera(torri, a.cls.shape, margine=3)
        a.riservato = m if a.riservato is None else (a.riservato | m)
        meta = op.lato // 2
        note.append(f"torri con capo: {len(torri)} a "
                    + ", ".join(f"({t.x - meta}, {t.z - meta})" for t in torri))
    return torri


def _pianifica_fortezze(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                        muro, tipo_strada, miniere: list, campi, note: list[str],
                        nomi: set | None = None) -> list:
    """Fortezze: su un pianoro, lontane da tutto il resto."""
    if op.fortezze <= 0:
        return []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, campi=campi,
                       riservato=a.riservato)
    evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 8)
    if miniere:
        evita |= MI.maschera_ingresso(miniere, a.cls.shape, margine=12)
    from scipy.ndimage import binary_dilation as _dil
    evita |= _dil(evita, iterations=10)
    acqua = np.isin(a.cls, M.ACQUA)
    fortezze = FZ.pianifica(h, acqua, evita=evita, densita=op.fortezze, seed=op.seed, nomi=nomi)
    PN.spiana(fortezze, h, acqua, FZ.F + 3)
    if fortezze:
        m = FZ.maschera(fortezze, a.cls.shape, margine=3)
        a.riservato = m if a.riservato is None else (a.riservato | m)
        meta = op.lato // 2
        note.append(f"fortezze: {len(fortezze)} a "
                    + ", ".join(f"({f.x - meta}, {f.z - meta})" for f in fortezze))
    return fortezze


def _pianifica_castelli_rovina(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                               muro, tipo_strada, miniere: list, campi, note: list[str],
                               nomi: set | None = None) -> list:
    """Castelli in rovina: su un pianoro, lontani da tutto il resto."""
    if op.castelli_rovina <= 0:
        return []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, campi=campi,
                       riservato=a.riservato)
    evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 8)
    if miniere:
        evita |= MI.maschera_ingresso(miniere, a.cls.shape, margine=12)
    from scipy.ndimage import binary_dilation as _dil
    evita |= _dil(evita, iterations=12)
    acqua = np.isin(a.cls, M.ACQUA)
    castelli = CS.pianifica(h, acqua, evita=evita, densita=op.castelli_rovina, seed=op.seed, nomi=nomi)
    PN.spiana(castelli, h, acqua, CS.K + 4)
    if castelli:
        m = CS.maschera(castelli, a.cls.shape, margine=3)
        a.riservato = m if a.riservato is None else (a.riservato | m)
        meta = op.lato // 2
        note.append(f"castelli in rovina: {len(castelli)} a "
                    + ", ".join(f"({c.x - meta}, {c.z - meta})" for c in castelli))
    return castelli


def _luoghi_d_avventura(dungeon, torri, fortezze, castelli, isole, avamposti, siti, meta: int) -> tuple:
    """Dove si gioca, per chiave (tipo, x, z) di gioco, come nei `Luogo`:
      strutture  (posto del capo (x, z) di mappa o None, forziere dell'incarico (x, y, z) di gioco)
      sedi       forziere del libro di una storia
      capi       nome del signore del luogo"""
    strutture: dict = {}
    sedi: dict = {}
    capi: dict = {}

    def metti(tipo, cosa, posto_capo, nome, forziere, libro=None):
        k = (tipo, cosa.x - meta, cosa.z - meta)
        (x, y, z), (lx, ly, lz) = forziere[:3], (libro or forziere)[:3]
        strutture[k] = (posto_capo, (x - meta, y, z - meta))
        sedi[k] = (lx - meta, ly, lz - meta)
        if posto_capo is not None and nome:
            capi[k] = nome

    for d in dungeon:
        metti("rovina", d, None, "", d.forzieri()[2])
    for t in torri:
        metti("torre", t, (t.x, t.z), t.nome, t.forzieri()[1])
    for fz in fortezze:
        m = fz.maschio()
        metti("fortezza", fz, (m.x, m.z), fz.nome, m.forzieri()[1])
    for cs in castelli:
        metti("castello", cs, (cs.x, cs.z), cs.capo, cs.forzieri()[5], cs.forzieri()[6])
    for isl in isole:
        metti("isola", isl, None, "", isl.forzieri()[0])
    for av in avamposti:
        if av.tipo == "campo":
            metti("accampamento", av, None, "", (av.x + AP.FORZIERE_CAMPO[0], av.y, av.z + AP.FORZIERE_CAMPO[1]))
    for s in siti:
        if s.tipo in LU.TIPI_AVVENTURA:
            metti(s.tipo, s, (s.x, s.z) if SI.ha_capo(s) else None, s.extra.get("capo", ""), SI.disegna(s).forzieri[0])
    return strutture, sedi, capi


def _pianifica_avamposti(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                         muro, tipo_strada, protetto: np.ndarray,
                         note: list[str]) -> tuple[list, list]:
    """Accampamenti, cimiteri e portali. A differenza delle miniere hanno un
    ingombro vero in superficie (un fuoco, un muro di cinta...), quindi entrano
    anche in `protetto`: altrimenti una galleria o un cunicolo potrebbero
    scavare sotto un cimitero appena disegnato, lasciandolo sospeso sul vuoto,
    lo stesso difetto gia' visto con le mura delle citta'.

    Ritorna (avamposti, modelli di cimitero): i secondi servono ai nemici.
    """
    if not (op.accampamenti > 0 or op.cimiteri > 0 or op.portali > 0):
        return [], []
    evita_av = _costruito(a.cls.shape, edifici, muro, tipo_strada, riservato=a.riservato)
    mare_av = np.isin(a.cls, M.MARINO) | (a.cls == M.FIUME)
    # Il cimitero e il portale da template (vedi avamposti.py): caricati qui
    # per le loro dimensioni, cosi' la spaziatura fra avamposti e la maschera
    # di protezione usano l'ingombro VERO invece del ripiego 11x11.
    cartelle_cim = [c.strip() for c in op.templates_cimitero.split(";") if c.strip()]
    modelli_cim = AP.carica_cimiteri(cartelle_cim, versione=op.versione) if cartelle_cim else []
    cartelle_portale = [c.strip() for c in op.templates_portale.split(";") if c.strip()]
    modelli_portale = (AP.carica_portali(cartelle_portale, versione=op.versione)
                       if cartelle_portale else [])
    # `AP.pianifica` guarda `evita` solo nel centro dell'avamposto: il raggio
    # del piu' grande fra i modelli va sommato alla distanza
    raggio_av = max(AP.RAGGIO_CAMPO,
                    *AP._mezza_estensione(modelli_cim or None, AP.RAGGIO_CIMITERO),
                    *AP._mezza_estensione(modelli_portale or None, AP.RAGGIO_PORTALE))
    evita_av |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + raggio_av)
    # Distanza dalle citta' e dalle case: `AP.pianifica` guarda `evita` solo nella
    # cella centrale, quindi un portale o un cimitero nasceva a ridosso delle mura
    # (anche sopra il fossato). Si tiene fuori tutto cio' che sta entro l'ingombro
    # piu' grande + un margine da edifici e mura.
    from scipy.ndimage import distance_transform_edt as _edt
    strutture = _costruito(a.cls.shape, edifici, muro, None, riservato=a.riservato)
    if strutture.any():
        evita_av |= _edt(~strutture) <= raggio_av + DISTANZA_AVAMPOSTI_DA_ABITATI
    avamposti = AP.pianifica(h, mare_av, evita=evita_av,
                             campi=op.accampamenti, cimiteri=op.cimiteri,
                             portali=op.portali, seed=61,
                             modelli_cimitero=modelli_cim or None,
                             modelli_portale=modelli_portale or None)
    if avamposti:
        # i campi si piantano su un pianoro e il terreno sotto si spiana del
        # tutto: a gradoni, l'accampamento restava a pezzi a quote diverse
        AP.spiana_avamposti(avamposti, h, seme=op.seed)
        protetto |= AP.maschera(avamposti, a.cls.shape)
        st = AP.statistiche(avamposti)
        note.append(f"avamposti: {st['campi']} accampamenti, "
                    f"{st['cimiteri']} cimiteri, {st['portali']} portali")
    return avamposti, modelli_cim


def _pianifica_arredi(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                      scelte: dict, citta: list, vie, tipo_strada, muro, campi,
                      banchi: list, protetto: np.ndarray, abitanti: list,
                      note: list[str]):
    """Giardini, recinti, bazar e piazzette nei lotti senza casa; campana,
    fontana o pozzo e lampioni in ogni insediamento. Modifica `banchi` e
    `protetto` sul posto; ritorna (risultato, abitanti aggiornati)."""
    arredi_r = AR.Risultato()
    if not (op.arredi > 0 and citta and edifici):
        return arredi_r, abitanti
    arredi_r = AR.pianifica(
        edifici, scelte, citta, h, a.cls, vie, tipo_strada, muro, campi,
        banchi, seed=71, densita=op.arredi, versione=op.versione,
        evita=zona_vulcanica(a, DISTANZA_MIN_VULCANO) | (
            a.riservato if a.riservato is not None else False),
        legno=((lambda x, z: B.legno_di(a.biomi[z, x]))
               if a.biomi is not None else None),
        # i lotti senza casa sono quelli interni delle citta': gli altri hanno tutti una casa (template o nostra)
        liberi=[l for c in citta for l in getattr(c, "liberi", [])])
    # pietre miliari, santelle e carovane lungo le strade di campagna
    if tipo_strada is not None:
        bordo = BS.pianifica(arredi_r, tipo_strada, citta, h, a.cls, protetto,
                             TM.traduttore(op.versione), seed=op.seed, densita=op.arredi)
        if any(bordo.values()):
            note.append("lungo le strade: " + ", ".join(f"{k} {v}" for k, v in bordo.items() if v))
    # megaliti e ruderi antichi sulle colline, lontano da paesi e strade
    ruderi = RUD.pianifica(arredi_r, a.cls, h, tipo_strada, citta, protetto,
                           TM.traduttore(op.versione), seed=op.seed, densita=op.arredi)
    if any(ruderi.values()):
        note.append("ruderi antichi: " + ", ".join(f"{k} {v}" for k, v in ruderi.items() if v))
    if arredi_r.arredi:
        protetto |= AR.maschera(arredi_r.arredi, a.cls.shape)
    for b in arredi_r.banchi:
        banchi.append(b)
        # il banco sta dentro un lotto senza casa: il lotto resta di quel
        # edificio (nessuna casa da tenere lontana dal vicino)
        protetto[b.z:b.z1, b.x:b.x1] = True
    abitanti = abitanti + arredi_r.animali
    if arredi_r.arredi or arredi_r.banchi:
        note.append("arredi: " + ", ".join(
            f"{k} {v}" for k, v in AR.statistiche(arredi_r).items() if v))
    return arredi_r, abitanti


def _pianifica_isolate(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                       banchi: list, muro, tipo_strada, campi, urbano,
                       avamposti: list, miniere: list, arredi_r, modelli_case: list,
                       protetto: np.ndarray, note: list[str]) -> list:
    """I modelli troppo alti per un lotto, sparsi fuori dai paesi: manieri, case
    sull'albero, fattorie (vedi `isolate.py`)."""
    if not (op.isolate > 0 and modelli_case):
        return []
    from scipy.ndimage import binary_dilation as _dil
    evita_is = _costruito(a.cls.shape, edifici, muro, tipo_strada, banchi, campi, riservato=a.riservato)
    if urbano.any():
        evita_is |= _dil(urbano, iterations=8)
    evita_is |= _dil(np.isin(a.cls, M.MARINO) | (a.cls == M.FIUME), iterations=4)
    if avamposti:
        evita_is |= AP.maschera(avamposti, a.cls.shape, margine=3)
    if miniere:
        evita_is |= MI.maschera_ingresso(miniere, a.cls.shape, margine=8)
    if arredi_r.arredi:
        evita_is |= AR.maschera(arredi_r.arredi, a.cls.shape, margine=2)
    evita_is |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 10)
    isolate = IS.pianifica(modelli_case, h, a.cls, evita_is, LIVELLO_MARE,
                           seed=83, densita=op.isolate)
    if isolate:
        # il terreno si adatta alla casa: una scarpata irregolare tutto attorno,
        # non una zolla rettangolare a picco sul terreno piu' basso
        acqua_is = np.isin(a.cls, M.ACQUA)
        for c in isolate:
            MN.appiana(h, c.x, c.z, c.larghezza, c.profondita, c.base,
                       seme=c.x * 31 + c.z, fascia=20, escludi=acqua_is)
        protetto |= IS.maschera(isolate, a.cls.shape)
        note.append(f"case isolate: {len(isolate)} "
                    f"({', '.join(modelli_case[c.modello].nome for c in isolate)})")
    return isolate


def _con_monumenti(op: Opzioni) -> bool:
    """Ci sono castelli o navi da posare: da template, o il veliero procedurale (`velieri.py`)."""
    return bool(op.templates_castello or op.templates_nave or op.navi > 0 or op.castelli > 0)


def _modelli_monumenti(op: Opzioni) -> tuple[list, list]:
    castelli, navi = MN.carica(op.templates_castello if op.castelli > 0 else "",
                               op.templates_nave if op.navi > 0 else "", op.versione)
    if op.navi > 0 and not op.templates_nave:
        # niente navi di terzi: il veliero del concept (docs/concept/navi)
        from . import velieri as VE
        navi = [VE.modello_veliero(TM.traduttore(op.versione))]
    if op.castelli > 0 and not op.templates_castello:
        # niente castello di terzi: la reggia del concept (docs/concept/castello_monumentale)
        from . import reggia as RG
        castelli = [RG.modello_reggia(TM.traduttore(op.versione))]
    return castelli, navi


def _modelli_porti(op: Opzioni) -> tuple[list, list]:
    """(moli, fari) da schema; vuoti se non c'e' nessuna cartella."""
    if op.porti <= 0 or not (op.templates_molo or op.templates_faro):
        return [], []
    return MN.carica_porti(op.templates_molo, op.templates_faro, op.versione)


def _pianifica_monumenti(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                         banchi: list, muro, tipo_strada, campi, urbano,
                         avamposti: list, miniere: list, arredi_r,
                         isolate: list, n_case: int, castelli: list, navi: list,
                         protetto: np.ndarray, note: list[str]) -> list:
    """Il castello (uno per mappa) e le navi in mare. Si pianificano dopo tutto
    il resto, come le case isolate, e prendono lo stesso posto nel catalogo:
    gli indici dei modelli seguono le case (poi i castelli, poi le navi)."""
    if not (castelli or navi):
        return []
    from scipy.ndimage import binary_dilation as _dil
    fuori: list = []
    if castelli:
        evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, banchi, campi, riservato=a.riservato)
        if urbano.any():
            evita |= _dil(urbano, iterations=10)
        evita |= _dil(np.isin(a.cls, M.MARINO) | (a.cls == M.FIUME), iterations=4)
        if avamposti:
            evita |= AP.maschera(avamposti, a.cls.shape, margine=6)
        if miniere:
            evita |= MI.maschera_ingresso(miniere, a.cls.shape, margine=10)
        if arredi_r.arredi:
            evita |= AR.maschera(arredi_r.arredi, a.cls.shape, margine=1)
        if isolate:
            evita |= IS.maschera(isolate, a.cls.shape, margine=8)
        evita |= zona_vulcanica(a, DISTANZA_MIN_VULCANO + 20)
        c = MN.pianifica_castello(castelli, n_case, h, a.cls, evita, IS._TERRENI,
                                  LIVELLO_MARE, seed=op.seed + 91)
        if c is not None:
            fuori.append(c)
            protetto |= IS.maschera([c], a.cls.shape)
            note.append(f"castello: {castelli[c.modello - n_case].nome} in "
                        f"({c.x}, {c.z}), quota {c.base}")
        else:
            note.append("castello: nessun posto abbastanza piano "
                        f"(scartati: {MN.pianifica_castello.scarti})")
    if navi:
        ns = MN.pianifica_navi(navi, n_case + len(castelli), h, a.cls, M.MARINO,
                               LIVELLO_MARE, densita=op.navi, seed=op.seed + 93)
        fuori.extend(ns)
        if ns:
            note.append(f"navi: {len(ns)} in mare "
                        f"({', '.join(navi[c.modello - n_case - len(castelli)].nome for c in ns)})")
        else:
            note.append("navi: nessuno specchio di mare abbastanza profondo")
    return fuori


def _pianifica_porti(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list,
                     banchi: list, muro, tipo_strada, campi, avamposti: list,
                     arredi_r, isolate: list, citta: list, n_case: int,
                     castelli: list, navi: list, protetto: np.ndarray,
                     note: list[str]) -> tuple[list, list]:
    """Molo, barche ormeggiate e faro per gli abitati sulla costa (vedi
    `porti.py`). Ritorna (pezzi da posare, modelli nuovi): i modelli nuovi vanno
    in coda al catalogo, dopo case, castelli e navi."""
    if op.porti <= 0 or not citta:
        return [], []
    evita = _costruito(a.cls.shape, edifici, muro, tipo_strada, banchi, campi, riservato=a.riservato)
    if avamposti:
        evita |= AP.maschera(avamposti, a.cls.shape, margine=3)
    if arredi_r.arredi:
        evita |= AR.maschera(arredi_r.arredi, a.cls.shape, margine=1)
    if isolate:
        evita |= IS.maschera(isolate, a.cls.shape, margine=3)
    ver = TM.traduttore(op.versione)
    moli, fari = _modelli_porti(op)
    primo_molo = n_case + len(castelli) + len(navi)
    pezzi, extra = PO.pianifica(
        citta, a.cls, h, M.MARINO, LIVELLO_MARE, evita, navi,
        primo_barche=n_case + len(castelli),
        primo_extra=primo_molo + len(moli) + len(fari),
        ver=ver, seed=op.seed + 97,
        moli=moli, primo_molo=primo_molo, fari=fari, primo_faro=primo_molo + len(moli),
        legno=((lambda x, z: B.legno_di(a.biomi[z, x])) if a.biomi is not None else None))
    if pezzi:
        protetto |= IS.maschera(pezzi, a.cls.shape)
        da_schema = len(moli) + len(fari)
        e_molo = lambda p: (primo_molo <= p.modello < primo_molo + len(moli)          # noqa: E731
                            or (not moli and p.modello >= primo_molo + da_schema
                                and p.larghezza != PO.LATO_FARO
                                and (3 in (p.larghezza, p.profondita)
                                     or {p.larghezza, p.profondita} == {PO.LUNGHEZZA_PORTO, PO.LARGHEZZA_PORTO})))
        e_faro = lambda p: (primo_molo + len(moli) <= p.modello < primo_molo + da_schema  # noqa: E731
                            or (not fari and p.larghezza == PO.LATO_FARO
                                and p.profondita == PO.LATO_FARO))
        n_moli = sum(1 for p in pezzi if e_molo(p))
        n_fari = sum(1 for p in pezzi if e_faro(p))
        note.append(f"porti: {n_moli} moli, {len(pezzi) - n_moli - n_fari} barche ormeggiate, "
                    f"{n_fari} fari")
    else:
        note.append("porti: nessun abitato abbastanza vicino a un mare con fondale basso")
    return pezzi, extra


def _semina(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list, muro,
            tipo_strada, scarpata, campi, poderi: list, frutta, avamposti: list,
            arredi_r, isolate: list, note: list[str],
            miniere: list = ()) -> tuple[dict | None, dict]:
    """Alberi, canne e fiori, tolti da dove non devono stare: dentro un podere,
    le mura, la carreggiata, una casa, un giardino, un accampamento, vicino a
    uno scalino urbano o a un fiume. Ritorna (alberi, indice per chunk)."""
    alberi = (V.semina(a.cls, h, livello_mare=LIVELLO_MARE,
                       scala_densita=op.alberi, seed=21, biomi=a.biomi)
              if op.alberi > 0 else None)
    if alberi is not None and op.alberi > 0:
        # la canna da zucchero e' nello stesso elenco: la pianta chi semina
        # gli alberi, la disegna lo stesso `disegna()` - non serve sapere qui
        # che e' un caso a parte, la sua regola (bordo dell'acqua) e' gia'
        # stata applicata in semina_canna()
        canna = V.semina_canna(a.cls, h, livello_mare=LIVELLO_MARE, seed=21)
        if canna["x"].size:
            alberi = V.unisci(alberi, canna)
    if alberi is not None and campi is not None and campi.any():
        # niente bosco spontaneo dentro un podere
        dentro = binary_dilation_campi(campi)
        tieni = ~dentro[alberi["z"], alberi["x"]]
        alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and muro is not None and muro.any():
        # niente bosco dentro le mura
        from scipy.ndimage import binary_fill_holes as _riempi
        urbano = _riempi(muro > 0)
        tieni = ~urbano[alberi["z"], alberi["x"]]
        alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and tipo_strada is not None:
        # niente alberi in mezzo alla carreggiata
        from scipy.ndimage import binary_dilation as _dil
        occupato = _dil(tipo_strada > 0, iterations=1)
        tieni = ~occupato[alberi["z"], alberi["x"]]
        alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and scarpata is not None and scarpata.any():
        # niente chioma a ridosso di uno scalino urbano. Il fronte del
        # gradone e' roccia FORZATA (vedi `scarpata_c` in `blocchi_chunk`,
        # disegnato prima degli alberi): dove la chioma la sfiora, quelle
        # celle non sono aria e `V.disegna()` (che pianta le foglie solo
        # dove trova aria) le salta - il tronco pero' si disegna sempre e
        # vince comunque, quindi sporge da una chioma bucata su un lato.
        # Il raggio della chioma e' 2, quindi 2 celle di distanza dal
        # gradone bastano perche' nessuna foglia ci sbatta contro.
        from scipy.ndimage import binary_dilation as _dil_sc
        vicino_scarpata = _dil_sc(scarpata, iterations=2)
        tieni = ~vicino_scarpata[alberi["z"], alberi["x"]]
        alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None:
        # Stesso difetto sul bordo di un fiume o di un lago: la sponda
        # (vedi `sponda_m` in `scrivi()`, larga 3 celle dall'acqua) e'
        # anche lei terra/roccia forzata. Un albero seminato appena fuori
        # da quella fascia ha comunque la chioma abbastanza vicina da
        # perdere dei blocchi sul lato dell'acqua - 3 di sponda + 2 di
        # raggio di chioma, 5 celle dal filo dell'acqua.
        fiume_veg = a.cls == M.FIUME
        if fiume_veg.any():
            from scipy.ndimage import binary_dilation as _dil_fv
            vicino_sponda = _dil_fv(fiume_veg, iterations=5) & ~fiume_veg
            tieni = ~vicino_sponda[alberi["z"], alberi["x"]]
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and edifici:
        # via gli alberi dentro le case: un abete in salotto non ci va
        tieni = np.ones(alberi["x"].size, bool)
        for ed in edifici:
            x0, z0, x1, z1 = E.ingombro(ed, margine=1)
            tieni &= ~((alberi["x"] >= x0) & (alberi["x"] < x1)
                       & (alberi["z"] >= z0) & (alberi["z"] < z1))
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and avamposti:
        # via gli alberi dentro un accampamento o un cimitero: un albero
        # cresciuto in mezzo alla cripta e' lo stesso difetto di un abete in
        # salotto, poche righe sopra.
        dentro_av = AP.maschera(avamposti, a.cls.shape)
        tieni = ~dentro_av[alberi["z"], alberi["x"]]
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and a.riservato is not None:
        # niente albero sopra le rovine
        tieni = ~a.riservato[alberi["z"], alberi["x"]]
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and miniere:
        # niente albero sul portale, sul binario davanti o dentro la trincea
        dentro_mi = MI.maschera_ingresso(miniere, a.cls.shape)
        tieni = ~dentro_mi[alberi["z"], alberi["x"]]
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and isolate:
        # niente albero dentro una casa isolata (ne' addosso alle sue pareti)
        dentro_is = IS.maschera(isolate, a.cls.shape, margine=2)
        tieni = ~dentro_is[alberi["z"], alberi["x"]]
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and arredi_r.arredi:
        # niente albero dentro un giardino, un pozzo, sotto un lampione
        dentro_ar = AR.maschera(arredi_r.arredi, a.cls.shape, margine=1)
        tieni = ~dentro_ar[alberi["z"], alberi["x"]]
        if not tieni.all():
            alberi = {k: v[tieni] for k, v in alberi.items()}
    if alberi is not None and poderi:
        # gli alberi da frutto entrano nello stesso elenco: li disegna il
        # generatore di alberi, che non sa e non deve sapere che sono un
        # frutteto
        alberi = {k: np.concatenate([alberi[k], frutta[k]]) for k in alberi}
    elif poderi and frutta["x"].size:
        alberi = frutta
    if alberi is not None:
        note.append("vegetazione: " + (", ".join(f"{k} {v}" for k, v in
                                                 V.conteggio(alberi).items())
                                       or "nessuna"))
    indice = V.indice_per_chunk(alberi, op.lato) if alberi else {}
    return alberi, indice


def _fauna(op: Opzioni, a: Analisi, h: np.ndarray, edifici: list, muro,
           tipo_strada, poderi: list, avamposti: list, arredi_r, isolate: list,
           note: list[str]) -> list:
    """Animali selvatici (tolti da mura, strade, case, arredi, avamposti) e da
    cortile nei poderi."""
    if op.fauna > 0:
        selvatici = FA.semina_selvatica(a.cls, h, livello_mare=LIVELLO_MARE,
                                        scala_densita=op.fauna, seed=41,
                                        biomi=a.biomi)
        if selvatici:
            # stessa idea del "preso" dei campi: un'unica maschera di
            # esclusione, non un animale-per-un-animale contro ogni muro,
            # ogni strada e ogni edificio.
            esclusa = np.zeros(a.cls.shape, bool)
            if muro is not None and muro.any():
                from scipy.ndimage import binary_fill_holes as _riempi_f
                esclusa |= _riempi_f(muro > 0)
            if tipo_strada is not None:
                from scipy.ndimage import binary_dilation as _dil_f
                esclusa |= _dil_f(tipo_strada > 0, iterations=1)
            for ed in edifici:
                x0, z0, x1, z1 = E.ingombro(ed, margine=1)
                esclusa[max(0, z0):z1, max(0, x0):x1] = True
            if arredi_r.arredi:
                esclusa |= AR.maschera(arredi_r.arredi, a.cls.shape, margine=1)
            if isolate:
                esclusa |= IS.maschera(isolate, a.cls.shape, margine=1)
            if avamposti:
                # niente cervo o coniglio in mezzo a un accampamento di
                # nemici: sopravviverebbe poco, ed e' comunque un posto
                # dove un animale mite non capiterebbe da solo
                esclusa |= AP.maschera(avamposti, a.cls.shape)
            selvatici = [an for an in selvatici
                        if not esclusa[int(an.z), int(an.x)]]
        marini = (FA.semina_marina(a.cls, h, a.biomi, livello_mare=LIVELLO_MARE,
                                   scala_densita=op.fauna, seed=41)
                  if a.biomi is not None else [])
        ranch_cavalli = FA.per_ranch(edifici, seed=41) if edifici else []
        animali = selvatici + marini + (FA.per_poderi(poderi, seed=41) if poderi else []) + ranch_cavalli
    else:
        animali = []
    if animali:
        note.append("fauna: " + ", ".join(f"{k} {v}" for k, v in
                                          FA.conteggio(animali).items()))
    return animali


def _famiglia_di_bioma(biomi):
    """La funzione (z, x, lato) -> chiave di `citta.CARATTERE` o "" per `citta.pianifica`: la famiglia che copre
    almeno un terzo del suolo dell'abitato."""
    if biomi is None:
        return None
    famiglie = [E.PALETTE_PER_BIOMA.get(n, "") for n in B.BIOMI]

    def di(z: int, x: int, lato: int) -> str:
        fetta = biomi[max(0, z - lato):z + lato + 1, max(0, x - lato):x + lato + 1].ravel()
        conta: dict[str, int] = {}
        for i, n in enumerate(np.bincount(fetta, minlength=len(famiglie)).tolist()):
            if n and i < len(famiglie) and famiglie[i] in CT.CARATTERE:
                conta[famiglie[i]] = conta.get(famiglie[i], 0) + n
        meglio = max(conta, key=conta.get, default="")
        return meglio if meglio and conta[meglio] * 3 >= fetta.size else ""
    return di


def pianifica(op: Opzioni, a: Analisi, avanza: Avanzamento = _nulla) -> Piano:
    """Insediamenti, strade e vegetazione, in quest'ordine obbligato.

    Tre fasi modificano il terreno - gli insediamenti spianano i lotti, le
    strade spianano la sede, la vegetazione si semina su quel che resta - e
    spianare mentre si scrivono i chunk e' impossibile: il chunk accanto e'
    gia' chiuso. Quindi tutto qui, prima di scrivere una sola colonna.
    """
    note: list[str] = []
    h = a.h
    avanza(0.05, "pianta urbana")
    siti = (I.scegli_siti(a.cls, h, livello_mare=LIVELLO_MARE,
                          celle_per_villaggio=int(45_000 / max(op.villaggi, 1e-3)),
                          massimo=8 if op.citta_reali else 14,
                          seed=31) if op.villaggi > 0 else [])
    # CITTA' VERE (vedi `esempi/genera_mappa.py --luoghi-reali`): si piazzano per prime, nel
    # punto indicato; i villaggi automatici restano solo lontano da loro
    reali = []
    if op.villaggi > 0 and op.citta_reali and op.solo_citta_reali:
        siti = []                                  # niente villaggi automatici: solo quelli veri
    if op.villaggi > 0 and op.citta_reali:
        H_, W_ = a.cls.shape
        reali = [(int(fz * H_), int(fx * W_), 52 if grande else 30, nome)
                 for nome, fx, fz, grande in op.citta_reali]
        # le citta' vere possono stare su una costa o in una valle: tolleranze piu' larghe
        siti = ([(z_, x_, r_, 0.40, 45.0) for z_, x_, r_, _ in reali]
                + [s_ for s_ in siti
                   if all((s_[0] - z_) ** 2 + (s_[1] - x_) ** 2 > 140 ** 2 for z_, x_, _, _ in reali)])
    edifici, h, vie, muro, citta, banchi, urbano, cls_c, livello_c = CT.pianifica(
        a.cls, h, a.livello, siti, livello_mare=LIVELLO_MARE, seed=31,
        forme=op.forme_citta, bioma_di=_famiglia_di_bioma(a.biomi))
    if citta:
        capanni = CP.pianifica(cls_c, h, livello_c, urbano | (muro > 0) | zona_vulcanica(a, DISTANZA_MIN_VULCANO),
                               livello_mare=LIVELLO_MARE, seed=op.seed)
        edifici = edifici + capanni
        if capanni:
            note.append(f"palafitte del pescatore: {len(capanni)}")
    siti = [tuple(s_[:3]) for s_ in siti]             # le tolleranze servivano solo alla scelta del sito
    nomi_citta: dict = {}
    # a ogni citta' il nome del sito da cui e' nata (le citta' vere sono i primi
    # siti). Con molti capoluoghi vicini il "nome vero piu' vicino" scambiava i
    # nomi: una citta' spostata per far posto prendeva quello della vicina.
    # Un sito vero che non trova posto resta senza citta' (e il nome non c'e').
    for c_ in citta:
        if 0 <= c_.sito < len(reali):
            c_.nome = nomi_citta[(c_.x, c_.z)] = reali[c_.sito][3]
    if reali:
        note.append(f"citta' vere piazzate: {len(nomi_citta)} su {len(reali)}")
    # Le citta' cambiano la mappa (il terreno si adatta a loro: fiumi interrati,
    # fossi scavati): da qui in poi, e in `scrivi()`, vale la mappa cambiata.
    a = replace(a, cls=cls_c, livello=livello_c)
    indice_ed = I.indice_per_chunk(edifici) if edifici else {}
    # Proprietario: quale edificio (indice in `edifici`) possiede ciascuna
    # cella del suo SEDIME - il lotto vero, mai sovrapposto a quello di un
    # altro edificio (`citta.lotti()` lo garantisce, con un test dedicato).
    # NON l'ingombro del modello scelto poi: `template.assegna` sceglie solo
    # modelli che ci stanno per intero, ma il tetto sporge di una gronda oltre
    # il sedime. Serve da rete di sicurezza: se due ingombri si toccano, la
    # casa disegnata per seconda "mangerebbe" un pezzo di quella disegnata per
    # prima (il difetto segnalato come "casa a mezzo"), e `vietato_c` lo evita.
    proprietario = np.full(a.cls.shape, -1, np.int32)
    for i, e in enumerate(edifici):
        proprietario[e.z:e.z + e.profondita, e.x:e.x + e.larghezza] = i
    for b in banchi:
        proprietario[b.z:b.z1, b.x:b.x1] = -2    # -2: banco, mai di un edificio
    # Un abitante per casa, bottega o no. Prima solo le case con un mestiere
    # avevano un abitante (`if e.mestiere`), e `_mestiere()` in citta.py ne
    # assegna uno solo al 20-55% delle case per disegno ("una citta' fatta
    # di sole botteghe e' un centro commerciale, non una citta'") - quindi
    # una citta' grande, fatta per lo piu' di semplici abitazioni, restava
    # con pochissimi abitanti in giro: il difetto segnalato come "pochi
    # villager nelle citta' murate". Un villaggio piccolo ha comunque poche
    # case, quindi pochi abitanti anche cosi' - e' la citta' grande, con
    # tante case, che ne beneficia. `mestiere=""` non e' un errore: risolve
    # a professione "none" (villager senza mestiere) in `Abitante.professione`,
    # che e' esattamente cosa serve per chi vive in una casa qualunque.
    #
    # Le case da template si assegnano QUI, una volta per lotto e senza
    # ripetere lo stesso modello dentro un villaggio (`TM.assegna`). Un lotto
    # in cui non entra nessun modello libero resta senza casa, e senza
    # abitante: un villager in un lotto vuoto e' un villager in mezzo al prato.
    cartelle_t = [c.strip() for c in op.templates.split(";") if c.strip()]
    modelli_case = (TM.carica_cartelle(cartelle_t, versione=op.versione)
                    if cartelle_t and edifici else [])
    # le case con uno specchio d'acqua solo accanto a un'acqua vera (quella
    # della mappa originale, non il fosso: e' lei che spiana e allaga)
    vicino_acqua = {
        i for i, e in enumerate(edifici)
        if np.isin(a.cls[max(0, e.z - 4):e.z + e.profondita + 4,
                         max(0, e.x - 4):e.x + e.larghezza + 4], M.ACQUA).any()}
    scelte = (TM.assegna(modelli_case, edifici,
                         np.random.default_rng(op.seed * 7717 + 3),
                         vicino_acqua=vicino_acqua)
              if modelli_case else {})
    if modelli_case:
        note.append(f"case: {len(scelte)} su {len(edifici)} lotti hanno una "
                    f"casa ({len({k for k, _ in scelte.values()})} modelli "
                    f"diversi su {len(modelli_case)})")
    def _dove_sta(i: int, e) -> tuple[float, float, float]:
        """Dentro la casa da template, in una cella libera e al coperto (non nel
        muro, non sotto il pavimento); senza posto, in mezzo all'impronta."""
        if i in scelte:
            mi, quarti = scelte[i]
            posti = TM.celle_di_casa(modelli_case[mi], quarti, e)
            if posti:
                x, y, z = posti[0]
                return (x + 0.5, y + 0.0, z + 0.5)
        return E.punto_lavoro(e)

    abitanti = [EN.Abitante(x=px, y=py + 0.0, z=pz, mestiere=e.mestiere,
                            seme=e.seme)
                for i, e in enumerate(edifici)
                if not modelli_case or i in scelte
                for px, py, pz in (_dove_sta(i, e),)]
    # (i venditori dei banchi si creano dopo, a terreno definitivo)
    if edifici:
        st = CT.statistiche(edifici, vie, muro, citta, banchi)
        note.append(
            f"insediamenti: {st['edifici']} edifici in {st['insediamenti']} "
            f"centri ({st['citta']} con le mura); vie {st['assi']} di asse, "
            f"{st['secondarie']} secondarie, {st['vicoli']} di vicolo; "
            f"{st['mura']} celle di cinta, {st['porte']} di porta, "
            f"{st['banchi']} banchi di mercato")
        mest = CT.conteggio_mestieri(edifici)
        if mest:
            note.append("botteghe: " + ", ".join(f"{k} {v}" for k, v in mest.items()))

    # I CAMPI vanno qui: dopo le case e le mura (devono sapere cosa evitare)
    # e prima delle strade, che cosi' possono costeggiarli invece di
    # attraversarli, e prima della semina, che non deve piantare un bosco in
    # mezzo al grano.
    campi = None
    poderi: list = []
    frutta = None
    if op.villaggi > 0 and citta:
        avanza(0.25, "campi e frutteti")
        preso = np.zeros(a.cls.shape, bool)
        preso |= vie > 0
        preso |= muro > 0
        for e in edifici:
            x0, z0, x1, z1 = e.ingombro_tetto()
            preso[max(0, z0 - 1):z1 + 1, max(0, x0 - 1):x1 + 1] = True
        for b in banchi:
            preso[max(0, b.z - 2):b.z1 + 2, max(0, b.x - 2):b.x1 + 2] = True
        poderi, h, campi, frutta = AG.pianifica(
            a.cls, h, preso, citta, livello_mare=LIVELLO_MARE,
            scala=op.villaggi, seed=31)
        if poderi:
            st = AG.statistiche(poderi, campi, frutta)
            note.append(
                f"campagna: {st['poderi']} poderi e {st['frutteti']} frutteti, "
                f"{st['arato']} celle arate, {st['canali']} di canale, "
                f"{st['alberi_da_frutto']} alberi da frutto, "
                f"{st['bacche']} cespugli di bacche")

    tipo_strada = quota_strada = None
    if op.strade and edifici:
        avanza(0.35, "rete stradale e ponti")
        ancore = [c.porte for c in citta]
        # i centri VERI, non i siti: un sito scartato faceva slittare l'elenco delle porte, e le strade
        # puntavano alla porta di un'altra citta' (visto nelle tavole del collaudo, 2026-12-31)
        centri = [(c.z, c.x, c.raggio) for c in citta]
        abitato = urbano | (muro > 0)
        for e in edifici:                            # le palafitte stanno fuori dagli abitati
            x0, z0, x1, z1 = e.ingombro_tetto()
            abitato[max(0, z0 - 2):z1 + 2, max(0, x0 - 2):x1 + 2] = True
        tipo_strada, quota_strada, h = ST.pianifica(
            a.cls, h, a.livello, centri, edifici, livello_mare=LIVELLO_MARE,
            vie=vie, ancore=ancore, campi=campi, seed=31, abitato=abitato)
        st = ST.statistiche(tipo_strada)
        note.append(f"strade: {st['strada']} celle di sede, "
                    f"{st['lastricato']} lastricate, {st['ponte']} di "
                    f"ponte ({st['parapetto']} di parapetto)")

    # ULTIMA REGOLA SUL TERRENO. Citta', campi e strade hanno tutti il
    # permesso di muovere le quote; nessuno di loro sa dove passa l'acqua. Le
    # sponde si ricontrollano qui, quando nessuno le tocchera' piu'.
    fiume = a.cls == M.FIUME
    if fiume.any():
        prima = h.copy()
        h = R.puntella(h, fiume, a.livello, livello_mare=LIVELLO_MARE)
        quante = int((h != prima).sum())
        if quante:
            note.append(f"sponde ripuntellate: {quante} celle "
                        f"(fiumi rimasti sospesi dopo citta' e strade)")

    # I fronti dei gradoni si leggono ADESSO, quando nessuno muovera' piu' il
    # terreno: sono una proprieta' delle quote finali, non una decisione.
    scarpata = None
    if urbano.any():
        scarpata = CT.scarpate(h, urbano)
        if scarpata.any():
            note.append(f"terrazze: {int(scarpata.sum())} celle di fronte "
                        f"(muri di sostegno)")

    # PROTEZIONE DEL SOTTOSUOLO. Caverne e miniere si scavano dentro
    # `blocchi` (vedi `scrivi()`) DOPO che mura, strade e campi sono gia'
    # stati disegnati - il commento "il sottosuolo prima di tutto il resto"
    # descrive l'ordine voluto (le caverne devono scavare nella roccia, non
    # dentro una casa gia' posata), ma nel codice l'ordine e' l'opposto:
    # `blocchi_chunk()` disegna le strutture per prima, `SS.posa()` e
    # `MI.posa()` scavano dopo. Un cunicolo o una galleria che passa proprio
    # sotto una cinta muraria toglie la roccia su cui il muro e' stato
    # disegnato: il muro sopra resta l'immagine gia' scritta, sotto resta il
    # vuoto - "la murata che si interrompe e rimane sospesa" segnalato in
    # uno screenshot. Le caverne (vermi a passeggio su tutta la mappa, senza
    # nessuna nozione di dove sta un insediamento) sono il caso piu' facile
    # da colpire; le gallerie delle miniere evitano gia' di NASCERE dentro
    # un insediamento (`evita`, sotto) ma possono comunque attraversarne uno
    # durante il percorso. Questa maschera dice a entrambe "qui non si
    # scava", a prescindere da quota o raggio.
    protetto = np.zeros(a.cls.shape, bool)
    if muro is not None:
        protetto |= muro > 0
    if tipo_strada is not None:
        protetto |= tipo_strada > 0
    if campi is not None:
        protetto |= campi > 0
    for e in edifici:
        x0, z0, x1, z1 = e.ingombro_tetto()
        protetto[max(0, z0 - 1):z1 + 1, max(0, x0 - 1):x1 + 1] = True

    avanza(0.62, "caverne")
    caverne = (SS.scava_caverne(h, livello_mare=LIVELLO_MARE, seed=19)
               if op.caverne > 0 else {"x": np.zeros(0, np.int32)})
    if caverne["x"].size:
        st = SS.statistiche(caverne)
        note.append(f"sottosuolo: {st['sfere']} celle di cunicolo fra "
                    f"y={st['quota_min']} e y={st['quota_max']}, "
                    f"raggio medio {st['raggio_medio']:.1f}")

    # MINIERE. Sparse a caso su tutta la mappa, non vicino ai paesi: l'unico
    # legame con gli insediamenti e' negativo (vedi `_pianifica_miniere`).
    avanza(0.68, "miniere")
    miniere = _pianifica_miniere(op, a, h, edifici, muro, tipo_strada, note, campi=campi)

    # ACCAMPAMENTI E CIMITERI. Stessa idea, ma con un ingombro vero in
    # superficie: entrano anche in `protetto` (vedi `_pianifica_avamposti`).
    avanza(0.70, "rovine con cripta")
    dungeon = _pianifica_dungeon(op, a, h, edifici, muro, tipo_strada, miniere, campi, note)
    if dungeon:
        protetto |= DG.maschera(dungeon, a.cls.shape, margine=1)

    avanza(0.702, "castelli in rovina")
    nomi: set = set()                    # di luoghi e persone: in tutto il mondo non se ne ripete uno
    castelli_rovina = _pianifica_castelli_rovina(op, a, h, edifici, muro, tipo_strada, miniere,
                                                 campi, note, nomi)
    if castelli_rovina:
        protetto |= CS.maschera(castelli_rovina, a.cls.shape, margine=1)

    avanza(0.703, "fortezze")
    fortezze = _pianifica_fortezze(op, a, h, edifici, muro, tipo_strada, miniere, campi, note, nomi)
    if fortezze:
        protetto |= FZ.maschera(fortezze, a.cls.shape, margine=1)

    avanza(0.705, "torri")
    torri = _pianifica_torri(op, a, h, edifici, muro, tipo_strada, miniere, campi, note, nomi)
    if torri:
        protetto |= TR.maschera(torri, a.cls.shape, margine=1)

    avanza(0.71, "accampamenti, cimiteri e portali")
    avamposti, modelli_cim = _pianifica_avamposti(op, a, h, edifici, muro,
                                                  tipo_strada, protetto, note)

    # ARREDI. Dopo strade, campi e avamposti: servono le quote finali e
    # sapere cosa e' gia' occupato (vedi `_pianifica_arredi`).
    avanza(0.73, "arredi")
    arredi_r, abitanti = _pianifica_arredi(
        op, a, h, edifici, scelte, citta, vie, tipo_strada, muro, campi, banchi,
        protetto, abitanti, note)

    # I BANCHI, a terreno definitivo. Citta', campi e strade muovono le quote
    # DOPO che il mercato e' stato disegnato: la base calcolata allora poteva
    # restare in aria (il difetto dei "banchini sospesi"). Si rifa' qui dal
    # punto piu' basso di ciascuno, e solo ora nascono i loro venditori.
    for b in banchi:
        b.base = int(h[b.z:b.z1, b.x:b.x1].min())
    abitanti = abitanti + [
        EN.Abitante(x=b.posto_venditore()[0], y=float(b.base), z=b.posto_venditore()[1],
                    mestiere=MERCE_MESTIERE.get(b.merce, "fruttivendolo"), seme=b.seme)
        for b in banchi] + [b.cornice() for b in banchi] + [c for ed in edifici for c in TE.cornici(ed)] + [m for ed in edifici for m in GR.manichini(ed)] + [m for ed in edifici for m in LO.manichini(ed)]

    # CASE ISOLATE. Vanno dopo tutto il resto perche' il loro criterio e'
    # negativo: dove NON c'e' niente (vedi `_pianifica_isolate`).
    isolate = _pianifica_isolate(op, a, h, edifici, banchi, muro, tipo_strada,
                                 campi, urbano, avamposti, miniere, arredi_r,
                                 modelli_case, protetto, note)
    castelli, navi = _modelli_monumenti(op) if _con_monumenti(op) else ([], [])
    monumenti = _pianifica_monumenti(op, a, h, edifici, banchi, muro, tipo_strada,
                                     campi, urbano, avamposti, miniere, arredi_r,
                                     isolate, len(modelli_case), castelli, navi,
                                     protetto, note)
    isolate = isolate + monumenti
    pezzi_porto, modelli_extra = _pianifica_porti(
        op, a, h, edifici, banchi, muro, tipo_strada, campi, avamposti, arredi_r,
        isolate, citta, len(modelli_case), castelli, navi, protetto, note)
    isolate = isolate + pezzi_porto

    avanza(0.75, "vegetazione")
    alberi, indice = _semina(op, a, h, edifici, muro, tipo_strada, scarpata, campi,
                             poderi, frutta, avamposti, arredi_r, isolate, note,
                             miniere)

    avanza(0.9, "fauna")
    animali = _fauna(op, a, h, edifici, muro, tipo_strada, poderi, avamposti,
                     arredi_r, isolate, note)
    if op.fauna > 0 and citta:
        animali = animali + FA.gatti(citta, tipo_strada, h, seed=41)
    abitanti = abitanti + animali

    carrelli = MI.carrelli(miniere, seed=53) if miniere else []
    if carrelli:
        note.append(f"carrelli: {len(carrelli)}")
        abitanti = abitanti + carrelli

    ragni = MI.ragni(miniere, seed=53) if miniere else []
    if ragni:
        note.append(f"ragni nelle miniere: {len(ragni)}")
        abitanti = abitanti + ragni

    # ISOLE DEL TESORO. Per ultime: alzano il fondale in mare aperto, e tutto il
    # resto (alberi, fauna, abitati) e' gia' stato deciso sul mare com'era.
    isole: list = []
    cls_piano = a.cls
    if op.isole > 0:
        isole = ISO.pianifica(a.cls, h, LIVELLO_MARE, protetto, densita=op.isole, seed=op.seed)
        if isole:
            h = h.copy()
            cls_piano = a.cls.copy()
            ISO.applica(h, cls_piano, isole, LIVELLO_MARE)
            protetto = protetto | ISO.maschera(isole, a.cls.shape, margine=2)
            note.append(f"isole del tesoro: {len(isole)} a "
                        + ", ".join(f"({i.x - op.lato // 2}, {i.z - op.lato // 2})" for i in isole))

    # SITI da scoprire: streghe, rovine sommerse, labirinti, arene, santuari...
    siti_l: list = []
    ferrovia = None
    if op.ferrovie > 0 and tipo_strada is not None and len(citta) >= 2:
        ferrovia = FE.pianifica(tipo_strada, quota_strada, h, cls_piano, protetto, citta, op.lato // 2,
                                nomi_citta, densita=op.ferrovie, seed=op.seed)
        if ferrovia.lunghezza:
            note.append(f"ferrovia: {ferrovia.lunghezza} binari, {len(ferrovia.stazioni)} stazioni")
            # il corridoio dei binari (3 blocchi per lato) e' riservato: niente alberi, luoghi o arredi
            zz, xx = np.array(sorted(ferrovia.celle)).T
            corridoio = np.zeros(a.cls.shape, bool)
            corridoio[zz, xx] = True
            from scipy.ndimage import binary_dilation as _bd
            corridoio = _bd(corridoio, iterations=2)
            protetto = protetto | corridoio
            for s_ in ferrovia.stazioni:
                protetto = protetto | SI.maschera([s_], a.cls.shape, margine=2)
            if alberi:
                tieni = ~corridoio[alberi["z"], alberi["x"]]
                if not tieni.all():
                    alberi = {k: v[tieni] for k, v in alberi.items()}
                    indice = V.indice_per_chunk(alberi, op.lato) if alberi else {}
        else:
            ferrovia = None
    if op.siti > 0 or ferrovia is not None:
        siti_l = (SI.pianifica(cls_piano, h, LIVELLO_MARE, protetto, citta, densita=op.siti, seed=op.seed, nomi=nomi)
                  if op.siti > 0 else [])
        if ferrovia is not None:
            siti_l = siti_l + ferrovia.stazioni
        if siti_l:
            protetto = protetto | SI.maschera(siti_l, a.cls.shape, margine=2)
            if alberi:
                # niente bosco dentro i luoghi da scoprire (le chiome sporgono: margine di 4)
                libera = ~SI.maschera(siti_l, a.cls.shape, margine=4)
                tieni = libera[alberi["z"], alberi["x"]]
                if not tieni.all():
                    alberi = {k: v[tieni] for k, v in alberi.items()}
                    indice = V.indice_per_chunk(alberi, op.lato) if alberi else {}
            abitanti = abitanti + [CM.curatore(s_, seed=op.seed) for s_ in siti_l if s_.tipo == "museo"]
            conteggio: dict = {}
            for s_ in siti_l:
                conteggio[s_.tipo] = conteggio.get(s_.tipo, 0) + 1
            note.append("luoghi da scoprire: " + ", ".join(f"{k} {v}" for k, v in conteggio.items()))

    # LUOGHI. Nomi, pericolo e storie, a pianificazione finita
    meta_l = op.lato // 2
    luoghi = LU.raccogli(citta, miniere, dungeon, torri, avamposti, meta_l, seed=op.seed,
                         fortezze=fortezze, castelli=castelli_rovina, isole=isole,
                         nomi_citta=nomi_citta, nomi=nomi)
    if ferrovia is not None:
        nomi_c = {(l_.x + meta_l, l_.z + meta_l): l_.nome for l_ in luoghi if l_.tipo == "citta"}
        FE.battezza(ferrovia.stazioni, nomi_c)
    luoghi = luoghi + SI.luoghi(siti_l, meta_l)
    CI.misura(luoghi)
    strutture, sedi, nomi_capi = _luoghi_d_avventura(dungeon, torri, fortezze, castelli_rovina, isole, avamposti,
                                                     siti_l, meta_l)

    # STORIE. Prendono i finali migliori; il resto va agli incarichi.
    saga = RA.Saga()
    if op.incarichi and citta:
        saga = RA.pianifica(luoghi, strutture, nomi_capi, seed=op.seed, usati=nomi)
    if op.sottosopra and op.siti > 0 and saga.partenza is not None:
        da = saga.ancora()
        varco = SI.pianifica_varco(h, protetto | np.isin(cls_piano, M.ACQUA), (da.x + meta_l, da.z + meta_l), op.seed)
        if varco is not None:
            siti_l = siti_l + [varco]
            protetto = protetto | SI.maschera([varco], a.cls.shape, margine=2)
            if alberi:
                tieni = ~SI.maschera([varco], a.cls.shape, margine=4)[alberi["z"], alberi["x"]]
                if not tieni.all():
                    alberi = {k: v[tieni] for k, v in alberi.items()}
                    indice = V.indice_per_chunk(alberi, op.lato) if alberi else {}
            luoghi = luoghi + SI.luoghi([varco], meta_l)
            RA.apri_varco(saga, luoghi[-1], [l_ for l_ in luoghi if l_.tipo == "portale"])
    if saga.storie:
        note.append(f"storie: {len(saga.storie)}, tappe {sum(len(s_.tappe) for s_ in saga.storie)}, "
                    f"gemme della Corona {saga.gemme}, il re: {saga.re or 'nessuno'}, varco: "
                    + (f"({saga.varco.x}, {saga.varco.z})" if saga.varco is not None else "nessuno"))

    # INCARICHI. Prima dei combattenti: il capo deve sapere che porta un trofeo.
    incarichi: list = []
    if op.incarichi and citta:
        incarichi = IC.pianifica(citta, luoghi, strutture, meta_l, seed=op.seed, esclusi=saga.luoghi_usati(), nomi=nomi)
        if incarichi:
            note.append(f"incarichi: {len(incarichi)} (" + ", ".join(
                f"{i.committente} -> {i.meta}" for i in incarichi) + ")")
    trofei = {**IC.trofei(incarichi), **RA.trofei(saga, strutture)}
    if siti_l:
        abitanti = abitanti + SI.creature(siti_l, trofei) + SI.carrelli(siti_l, meta_l)

    if torri:
        capi = TR.combattenti(torri, [(c.x, c.z) for c in citta], seed=op.seed, trofei=trofei)
        note.append(f"capi e guardie delle torri: {len(capi)}")
        abitanti = abitanti + capi

    if castelli_rovina:
        mostri = CS.combattenti(castelli_rovina, [(c.x, c.z) for c in citta], seed=op.seed,
                                trofei=trofei)
        note.append(f"capo e mostri dei castelli in rovina: {len(mostri)}")
        abitanti = abitanti + mostri

    if fortezze:
        soldati = FZ.combattenti(fortezze, [(c.x, c.z) for c in citta], seed=op.seed,
                                 trofei=trofei)
        note.append(f"capi e soldati delle fortezze: {len(soldati)}")
        abitanti = abitanti + soldati

    nemici = (AP.nemici(avamposti, seed=63, modelli_cimitero=modelli_cim, biomi=a.biomi)
              if avamposti else [])
    if nemici:
        note.append(f"nemici: {len(nemici)} fra accampamenti e cimiteri")
        abitanti = abitanti + nemici

    cartelli = LU.cartelli(dungeon, torri, miniere, luoghi, meta_l, fortezze, castelli_rovina)
    if tipo_strada is not None:
        cartelli = cartelli + LU.cartelli_bivi(tipo_strada > 0, luoghi, meta_l)
    libri: dict = RA.libri_nei_forzieri(saga, sedi)
    libri.update(SI.libri_pellegrini(siti_l, meta_l))
    mappe_tesoro = MP.pianifica(saga.coppie(), sedi)
    oggetti_forzieri = IC.oggetti_forziere(incarichi)
    for dove, premi in RA.premi_nei_forzieri(saga, sedi).items():
        oggetti_forzieri.setdefault(dove, []).extend(premi)
    for m in mappe_tesoro:
        oggetti_forzieri.setdefault(m["chiave"], []).append(m["oggetto"])
    if mappe_tesoro:
        note.append(f"mappe del tesoro: {len(mappe_tesoro)}")
    # in qualche casa della citta' di partenza c'e' gia' il libro da cui comincia tutto
    libro_citta = None
    libro0 = saga.prologo or (saga.storie[0].libri[0] if saga.storie else None)
    if libro0 is not None:
        c0 = saga.partenza
        raggio0 = next((c.raggio for c in citta if c.x - meta_l == c0.x and c.z - meta_l == c0.z), 30)
        libro_citta = (c0.x, c0.z, raggio0, libro0)
    abitanti = LU.offerte_bottega(abitanti, luoghi, meta_l)
    commissioni: list = []
    if op.incarichi and citta:
        occupati: set = set()
        narratori = RA.abitanti(saga, tipo_strada, h, citta, meta_l, occupati, seed=op.seed)
        committenti = IC.abitanti(incarichi, tipo_strada, h, citta, meta_l, seed=op.seed, occupati=occupati)
        per_nome, consegne_l = IC.consegne(incarichi, luoghi, seed=op.seed)
        committenti = IC.aggiungi_consegne(committenti, per_nome)
        if consegne_l:
            note.append(f"consegne fra citta': {len(consegne_l)}")
        commissioni = CM.pianifica(citta, luoghi, tipo_strada, h, meta_l, occupati, seed=op.seed, nomi=nomi)
        pattuglie = CM.guardie(citta, tipo_strada, h, seed=op.seed)
        if pattuglie:
            note.append(f"golem di pattuglia: {len(pattuglie)}")
        abitanti = abitanti + narratori + committenti + commissioni + pattuglie
        if commissioni:
            note.append(f"commissioni dei popolani: {len(commissioni)} abitanti, "
                        f"{sum(len(a.offerte) for a in commissioni)} richieste")
    abitanti = CI.arma_capi(abitanti, luoghi, meta_l, (saga.ultimo.x, saga.ultimo.z) if saga.ultimo is not None else None)
    if luoghi:
        note.append(f"luoghi con nome: {len(luoghi)}, cartelli: {len(cartelli)}, "
                    f"libri nei forzieri: {len(libri) + (1 if libro_citta else 0)}")

    avanza(1.0, "pianificazione completata")
    return Piano(h=h, edifici=edifici, indice_edifici=indice_ed,
                 cls=cls_piano, livello=a.livello,
                 isole=isole, indice_isole=ISO.indice_per_chunk(isole) if isole else {},
                 siti=siti_l, indice_siti=SI.indice_per_chunk(siti_l) if siti_l else {},
                 ferrovia=ferrovia,
                 tipo_strada=tipo_strada, quota_strada=quota_strada,
                 alberi=alberi, indice_alberi=indice, muro=muro,
                 scarpata=scarpata,
                 citta=citta, abitanti=abitanti, banchi=banchi,
                 campi=campi, poderi=poderi, protetto=protetto, caverne=caverne,
                 indice_caverne=SS.indice_per_chunk(caverne) if caverne["x"].size else {},
                 miniere=miniere,
                 indice_miniere=MI.indice_per_chunk(miniere) if miniere else {},
                 luoghi=luoghi, cartelli=cartelli, libri=libri, libro_citta=libro_citta, saga=saga,
                 incarichi=incarichi, consegne=consegne_l if (op.incarichi and citta) else [], oggetti_incarico=oggetti_forzieri, mappe=mappe_tesoro,
                 commissioni=commissioni,
                 castelli_rovina=castelli_rovina,
                 indice_castelli_rovina=(CS.indice_per_chunk(castelli_rovina)
                                         if castelli_rovina else {}),
                 fortezze=fortezze,
                 indice_fortezze=FZ.indice_per_chunk(fortezze) if fortezze else {},
                 torri=torri,
                 indice_torri=TR.indice_per_chunk(torri) if torri else {},
                 dungeon=dungeon,
                 indice_dungeon=DG.indice_per_chunk(dungeon) if dungeon else {},
                 avamposti=avamposti,
                 indice_avamposti=AP.indice_per_chunk(avamposti) if avamposti else {},
                 scelte=scelte,
                 isolate=isolate,
                 indice_isolate=IS.indice_per_chunk(isolate) if isolate else {},
                 modelli_extra=modelli_extra,
                 arredi=arredi_r.arredi, arredi_modelli=arredi_r.modelli,
                 indice_arredi=(AR.indice_per_chunk(arredi_r.arredi)
                                if arredi_r.arredi else {}),
                 indice_banchi=E.indice_banchi(banchi) if banchi else {},
                 proprietario=proprietario,
                 note=note)


# --------------------------------------------------------------------------
# Scrittura
# --------------------------------------------------------------------------

def _dal_chunk(indice: dict, sx: int, sz: int) -> list:
    """Quello che l'indice (per celle di 16 sulla MAPPA) dice del chunk che
    parte da (sx, sz) in coordinate di mappa.

    Il centro del mondo sta in `lato // 2`, che non e' un multiplo di 16 (500
    su una mappa da 1000): un chunk del mondo copre quindi DUE celle
    dell'indice per asse, non una. Cercare solo `(sx // 16, sz // 16)` perdeva
    ogni edificio che stava nella seconda cella: la casa risultava tagliata a
    meta' lungo il confine del chunk.
    """
    fuori: list = []
    for cz in sorted({sz // 16, (sz + 15) // 16}):
        for cx in sorted({sx // 16, (sx + 15) // 16}):
            for k in indice.get((cx, cz), ()):
                if k not in fuori:
                    fuori.append(k)
    return fuori


def fetta(a: np.ndarray, sx: int, sz: int) -> np.ndarray:
    """Ritaglia un chunk da una mappa e la gira nell'ordine dei blocchi.

    QUI STAVA UN BUG, ed e' sopravvissuto a lungo. Le mappe - classi, quote,
    rugosita' - sono array di immagine, indicizzati [riga, colonna] cioe'
    [z, x]. Gli array di blocchi di un chunk sono (16, altezza, 16) con il
    primo asse su x, cioe' [x, y, z]. Ritagliare con `a[sx:sx+16, sz:sz+16]`
    sembra giusto e invece scambia i due assi: il mondo viene generato
    TRASPOSTO rispetto alla mappa.

    Non si vedeva. Un continente ribaltato lungo la diagonale sembra comunque
    un continente, e il confronto a occhio con la mappa non lo tradisce. Il
    test dello spike che confrontava 65.536 colonne una per una lo mancava
    perche' usava la stessa convenzione sbagliata su entrambi i lati.
    E' saltato fuori solo quando la vegetazione, che legge correttamente
    [z, x], ha piantato alberi in mezzo al mare: due sistemi di coordinate in
    disaccordo si vedono, uno sbagliato da solo no.
    """
    return a[sz:sz + 16, sx:sx + 16].T


def fetta_orlo(a: np.ndarray, sx: int, sz: int, margine: int = 1) -> np.ndarray:
    """Come `fetta()`, ma con un orlo di `margine` celle intorno al chunk.

    Serve a chi deve sapere com'e' fatto anche il vicino oltre il bordo del
    chunk - non per disegnarlo, solo per guardarlo. Il caso che l'ha reso
    necessario e' la connessione degli steccati: uno steccato scritto sempre
    con i quattro lati "false" si vede in gioco come una fila di paletti
    staccati, perche' il gioco non ricalcola da solo la connessione di un
    blocco gia' generato (lo fa solo per un blocco appena piazzato o quando
    un vicino cambia). Va calcolata qui, e per farlo serve il vicino - che
    puo' stare nel chunk accanto. Fuori mappa si considera "niente", non un
    errore: un orlo che sporge dal bordo del mondo e' normale.
    """
    H, W = a.shape
    lato = 16 + 2 * margine
    fuori = np.zeros((lato, lato), a.dtype)
    z0, z1 = sz - margine, sz + 16 + margine
    x0, x1 = sx - margine, sx + 16 + margine
    zz0, zz1 = max(0, z0), min(H, z1)
    xx0, xx1 = max(0, x0), min(W, x1)
    if zz0 < zz1 and xx0 < xx1:
        fuori[zz0 - z0:zz1 - z0, xx0 - x0:xx1 - x0] = a[zz0:zz1, xx0:xx1]
    return fuori.T


def _scarpate_e_sponde(out, scrittore, h_c, cls_c, scarpata_c, sponda_c, ox, oz, y0):
    """Gradoni urbani vestiti di pietra e sponde dei fiumi."""
    # --- fronti dei gradoni -----------------------------------------------
    # Dove la citta' e' terrazzata, il salto fra un ripiano e l'altro si veste
    # di pietra: un muro di sostegno si legge come una cosa costruita, un
    # taglio di terra nuda sembra un difetto del terreno.
    if scarpata_c is not None and np.any(scarpata_c):
        sc = np.asarray(scarpata_c).astype(bool)
        sasso = scrittore.blocco("cobblestone")
        muschio = scrittore.blocco("mossy_cobblestone")
        for lx, lz in zip(*np.nonzero(sc)):
            cima_y = int(h_c[lx, lz]) - 1
            for k in range(4):
                ly = cima_y - k - y0
                if 0 <= ly < out.shape[1]:
                    out[lx, ly, lz] = (muschio if (lx + lz + k) % 5 == 0
                                       else sasso)

    # --- sponde dei fiumi e dei fossati ------------------------------------
    # La fascia che il fiume scava per restare in un solco (vedi
    # `fiumi.livella`, `scavo_rive`) e' esclusa a monte dalla parete nuda
    # apposta - vedi il commento su `sponda_m` in `scrivi()`. Qui NON si
    # copre piu' di terra battuta: una sponda di `dirt` e `coarse_dirt` sembrava
    # terra brulla in mezzo a un prato (o a un deserto). Il blocco di superficie
    # e' quello che la classe del terreno prevede - erba, sabbia, neve - cioe'
    # la vegetazione che circonda il fossato. Resta solo, ogni tanto, un
    # sasso muschioso che spunta: un bordo tutto uguale si legge finto.
    if sponda_c is not None and np.any(sponda_c):
        sp = np.asarray(sponda_c).astype(bool)
        muschio_sp = scrittore.blocco("mossy_cobblestone")
        for lx, lz in zip(*np.nonzero(sp)):
            cima_y = int(h_c[lx, lz]) - 1 - y0
            if not (0 <= cima_y < out.shape[1]):
                continue
            # hash sulle coordinate DI MONDO, non locali al chunk: con quelle
            # locali il motivo si ripete identico a ogni confine di chunk.
            hv = ((ox + lx) * 73856093) ^ ((oz + lz) * 19349663)
            if hv % 100 < 3:
                out[lx, cima_y, lz] = muschio_sp
            else:
                # la superficie del TERRITORIO, anche dove una parete ripida
                # l'avrebbe fatta di roccia nuda
                nome = SUPERFICIE.get(int(cls_c[lx, lz]), ("grass_block", "dirt"))[0]
                out[lx, cima_y, lz] = scrittore.blocco(nome)


def _neve(out, scrittore, roccia, neve_c, cima, h_c, y0):
    """Linea delle nevi: manto a chiazze e blocco pieno."""
    # --- neve -------------------------------------------------------------
    # Non una quota netta ma una fascia: prima il manto sottile a chiazze,
    # poi il blocco pieno. Una linea delle nevi disegnata col righello si
    # riconosce da chilometri.
    if roccia is not None and neve_c is not None:
        nv = np.asarray(neve_c).astype(np.uint8)
        piena = (nv == 2)[:, None, :]
        out[cima & piena] = roccia.neve
        manto = np.nonzero(nv == 1)
        for lx, lz in zip(*manto):
            ly = int(h_c[lx, lz]) - y0
            if 0 <= ly < out.shape[1] and out[lx, ly, lz] == scrittore.id_aria:
                out[lx, ly, lz] = roccia.manto


def _acqua(out, scrittore, h_c, cls_c, liv_c, solido, ys, lava_c, biomi_c, caduta_c,
           parete_acqua_c, ox, oz, y0):
    """Acqua e lava fino al loro pelo, decori dell'acqua e cascate."""
    # Il livello dell'acqua NON e' globale: un fiume scorre in quota, e
    # riempirlo fino al livello del mare lo trasformerebbe in un canyon
    # asciutto o in un braccio di mare.
    liv = (np.full((16, 16), LIVELLO_MARE, np.int32) if liv_c is None
           else np.asarray(liv_c).astype(np.int32))[:, None, :]
    # Mai sotto il mare: alle foci il livello di un fiume scendeva a 58 accanto
    # al mare a 62, e l'acqua del mare restava con l'aria sopra il fiume
    # (la verifica automatica ne ha trovate 9231 celle). Un fiume che sfocia
    # nel mare ha il pelo del mare, non uno piu' basso.
    liv = np.maximum(liv, LIVELLO_MARE)
    liquido = (~solido) & (ys <= liv)
    out[liquido] = scrittore.blocco("water")
    if lava_c is not None and np.any(lava_c):
        # la lava riempie il cratere fino al SUO pelo, non a quello del mare
        m = np.asarray(lava_c)[:, None, :]
        out[liquido & m] = scrittore.blocco("lava", falling="false",
                                            flowing="false", level="0")
    if biomi_c is not None:
        AC.decora(out, scrittore, h_c, liv_c if liv_c is not None
                  else np.full((16, 16), LIVELLO_MARE), cls_c, biomi_c, ox, oz, y0)
    if caduta_c is not None:
        CAS.posa(out, scrittore, h_c, liv[:, 0, :], caduta_c, parete_acqua_c, ox, oz, y0,
                 mare=LIVELLO_MARE)


def _cono(out, scrittore, cls_c, manto_c, piede_c, cima, sotto):
    """Manto a colate del cono e striature del piede del vulcano."""
    # --- manto del cono ---------------------------------------------------
    # Prima il cono era basalto e basta, dalla base all'orlo. Un vulcano vero
    # e' fatto di colate sovrapposte di eta' diverse, e si vede.
    if manto_c is not None:
        mc = np.asarray(manto_c)
        vulcanico = np.isin(cls_c, (M.VULCANO, M.CRATERE))
        for k, (sup, sub) in enumerate((("basalt", "blackstone"),
                                        ("smooth_basalt", "blackstone"),
                                        ("blackstone", "blackstone"),
                                        ("tuff", "blackstone"))):
            mm = (vulcanico & (mc == k))[:, None, :]
            out[cima & mm] = scrittore.blocco(sup, axis="y") if "basalt" in sup \
                else scrittore.blocco(sup)
            out[sotto & mm] = scrittore.blocco(sub)

    # --- piede del vulcano: striature scure che sfumano nel terreno -----------
    if piede_c is not None and np.any(piede_c):
        pc = np.asarray(piede_c)
        for k, blocco in enumerate(_blocchi_piede(scrittore), start=1):
            out[cima & (pc == k)[:, None, :]] = blocco


def _colate(out, scrittore, hh, colata_c, y0, cls_c=None):
    """Le colate di lava sul pendio dei vulcani."""
    if colata_c is not None and np.any(colata_c):
        cima_i = (hh - 1 - y0)
        magma = scrittore.blocco("magma_block")
        basalto = scrittore.blocco("basalt", axis="y")
        lava_viva = scrittore.blocco("lava", falling="false", flowing="false",
                                     level="0")
        ossidiana = scrittore.blocco("obsidian")
        cc = np.asarray(colata_c, dtype=np.float32)
        for lx in range(16):
            for lz in range(16):
                t = float(cc[lx, lz])
                if t <= 0:
                    continue
                yy = int(cima_i[lx, 0, lz])
                if not (0 <= yy < out.shape[1]):
                    continue
                tocca_acqua = cls_c is not None and np.isin(cls_c[lx, lz], M.ACQUA)
                if tocca_acqua:
                    out[lx, yy, lz] = ossidiana
                elif t <= U.SOGLIA_LIQUIDA:
                    # lava viva: sta in un canale, non spalmata sul pendio.
                    # Il blocco sotto resta magma cosi' la colata non cola in
                    # una caverna e non sparisce dentro la montagna.
                    out[lx, yy, lz] = lava_viva
                    if yy > 0:
                        out[lx, yy - 1, lz] = magma
                elif t <= U.SOGLIA_CROSTA:
                    out[lx, yy, lz] = magma
                else:
                    out[lx, yy, lz] = basalto


def blocchi_chunk(scrittore, h_c, cls_c, liv_c=None, tipo_c=None,
                  quota_c=None, lava_c=None, colata_c=None, muro_c=None,
                  campi_c=None, ox=0, oz=0, y0=-64, y1=ALTEZZA_MONDO,
                  roccia=None, scarto_c=None, nuda_c=None, neve_c=None,
                  manto_c=None, scarpata_c=None, sponda_c=None,
                  campi_orlo_c=None, tipo_orlo_c=None, muro_orlo_c=None,
                  piazze=None, piede_c=None, biomi_c=None, caduta_c=None,
                  parete_acqua_c=None, asse_ponte_c=None):
    """Colonne di un chunk: (16, H, 16) di id di palette, vettoriale."""
    hh = h_c.astype(np.int32)[:, None, :]
    ys = np.arange(y0, y1, dtype=np.int32)[None, :, None]

    out = np.full((16, y1 - y0, 16), scrittore.id_aria, dtype=np.uint32)
    solido = ys < hh
    out[solido] = scrittore.blocco("stone")
    out[:, 0, :] = scrittore.blocco("bedrock")

    # --- strati di roccia -------------------------------------------------
    # PRIMA della superficie: gli strati stanno dentro la montagna, l'erba
    # sopra. L'ordine inverso darebbe banchi di tufo in mezzo a un prato.
    if roccia is not None:
        scarto = (np.zeros((16, 16), np.int32) if scarto_c is None
                  else np.asarray(scarto_c).astype(np.int32))[:, None, :]
        SG.applica(out, roccia, ys, solido, scarto)

    cima = ys == hh - 1
    sotto = solido & (ys >= hh - 4) & ~cima
    # Dove il pendio e' una parete non cresce niente: la superficie resta lo
    # strato di roccia che c'e' sotto. E' cosi' che si ottengono le pareti,
    # senza generarle: basta non coprirle di erba.
    nuda = (np.zeros((16, 16), bool) if nuda_c is None
            else np.asarray(nuda_c).astype(bool))[:, None, :]
    for k, (sup, sub) in SUPERFICIE.items():
        m = (cls_c == k)[:, None, :] & ~nuda
        out[cima & m] = scrittore.blocco(sup)
        out[sotto & m] = scrittore.blocco(sub)

    if biomi_c is not None:
        PI.mesa(out, scrittore, h_c, cls_c, biomi_c, nuda_c, y0)
        PI.palude(out, scrittore, h_c, cls_c, biomi_c, ox, oz, y0)

    _scarpate_e_sponde(out, scrittore, h_c, cls_c, scarpata_c, sponda_c, ox, oz, y0)

    _neve(out, scrittore, roccia, neve_c, cima, h_c, y0)

    _acqua(out, scrittore, h_c, cls_c, liv_c, solido, ys, lava_c, biomi_c, caduta_c,
           parete_acqua_c, ox, oz, y0)
    _cono(out, scrittore, cls_c, manto_c, piede_c, cima, sotto)

    PI.vulcano(out, scrittore, h_c, cls_c, lava_c, ox, oz, y0)

    _colate(out, scrittore, hh, colata_c, y0, cls_c=cls_c)

    if tipo_c is not None:
        tipo_orlo = (np.asarray(tipo_orlo_c) if tipo_orlo_c is not None
                    else np.pad(np.asarray(tipo_c), 1))
        _posa_strada(out, scrittore, np.asarray(tipo_c), tipo_orlo,
                     np.asarray(quota_c).astype(np.int32),
                     np.asarray(h_c).astype(np.int32), ox, oz, y0,
                     asse=asse_ponte_c)
    if piazze:
        _posa_piazze(out, scrittore, piazze, np.asarray(h_c).astype(np.int32),
                     ox, oz, y0)
    if campi_c is not None and np.any(campi_c):
        campi_orlo = (np.asarray(campi_orlo_c) if campi_orlo_c is not None
                     else np.pad(np.asarray(campi_c), 1))
        _posa_campi(out, scrittore, np.asarray(campi_c), campi_orlo,
                    np.asarray(h_c).astype(np.int32), y0)
    # anche un chunk senza muro, ma accanto a una torre: la gronda e le mensole sporgono oltre la cinta
    if muro_c is not None and (np.any(muro_c)
                               or (muro_orlo_c is not None and np.any(muro_orlo_c))):
        orlo_m = (np.asarray(muro_orlo_c) if muro_orlo_c is not None
                  else np.pad(np.asarray(muro_c), ORLO_VARCO, mode="edge"))
        _posa_mura(out, scrittore, np.asarray(muro_c),
                   np.asarray(h_c).astype(np.int32), ox, oz, y0, orlo_m, piazze, quota_c, tipo_c)
    return out


def _pendenza(h: np.ndarray) -> np.ndarray:
    """Blocchi di quota per cella di pianta. E' la misura che distingue un
    prato da una parete, e serve a tre cose diverse: dove non ditherare, dove
    non far crescere l'erba, dove non far attaccare la neve."""
    gz, gx = np.gradient(h.astype(np.float32))
    return np.hypot(gz, gx)


def binary_dilation_campi(campi):
    from scipy.ndimage import binary_dilation as _d
    return _d(campi > 0, iterations=1)


def _posa_campi(out, s, campi, campi_orlo, h_c, y0):
    """Terra arata, colture, canali, recinti.

    La superficie del terreno sta a h-1, quindi l'arato sostituisce QUELLO e
    la coltura cresce a h. Sbagliare di uno qui significa grano che spunta
    dentro la terra o terra arata sospesa.

    Il recinto (`fence`) e' un blocco "connesso": la sua forma in gioco
    dipende dalle quattro proprieta' north/south/east/west, che dicono se si
    collega al vicino su quel lato. Scriverle sempre "false" (come faceva
    questa funzione prima) e' un errore dello stesso tipo di quello descritto
    in `mondo.ScrittoreMondo.blocco` per i blocchi senza proprieta': si salva
    senza errori, ma in gioco il gioco NON ricalcola da solo la connessione
    di un blocco che sta gia' nel chunk generato (lo fa solo quando quel
    blocco viene piazzato o un vicino cambia in survival) - il risultato e'
    una fila di paletti isolati invece di uno steccato. Qui la connessione si
    calcola guardando `campi_orlo`, che ha un cella di margine oltre il
    chunk apposta per sapere se il vicino di un palo sul bordo e' un altro
    palo di recinto (o un vuoto) anche quando sta nel chunk accanto.
    """
    H = out.shape[1]
    aria = s.id_aria
    arato = s.blocco("farmland", moisture="7")
    acqua = s.blocco("water", level="0")
    sentiero = s.blocco("grass_path")
    semi = [s.blocco(n, age="7") for n in AG.COLTURE]
    terra_vigna = s.blocco("coarse_dirt")
    vite = s.blocco("leaves", material="flowering_azalea", distance="1", persistent="true",
                    check_decay="false")

    def connesso(lx: int, lz: int) -> bool:
        return int(campi_orlo[lx, lz]) == AG.RECINTO

    for lx in range(16):
        for lz in range(16):
            c = int(campi[lx, lz])
            if c == AG.NIENTE:
                continue
            y = int(h_c[lx, lz]) - 1 - y0
            if not (0 <= y < H - 2):
                continue
            if c >= AG.ARATO:
                out[lx, y, lz] = arato
                out[lx, y + 1, lz] = semi[(c - AG.ARATO) % len(semi)]
            elif c == AG.CANALE:
                out[lx, y, lz] = acqua
                out[lx, y + 1, lz] = aria
            elif c == AG.SENTIERO:
                out[lx, y, lz] = sentiero
                out[lx, y + 1, lz] = aria
            elif c == AG.RECINTO:
                # +1 di margine: campi_orlo[lx+1, lz+1] e' la cella (lx, lz).
                palo = s.blocco(
                    "fence", material="oak",
                    north="true" if connesso(lx + 1, lz) else "false",
                    south="true" if connesso(lx + 1, lz + 2) else "false",
                    east="true" if connesso(lx + 2, lz + 1) else "false",
                    west="true" if connesso(lx, lz + 1) else "false")
                out[lx, y + 1, lz] = palo
            elif c == AG.PRATO:
                out[lx, y + 1, lz] = aria
            elif c == AG.VIGNA:
                # un filare: terra battuta, un palo di staccionata (unito ai vicini del
                # filare) e sopra la chioma di azalea fiorita, che da' i grappoli
                out[lx, y, lz] = terra_vigna
                est = int(campi_orlo[lx + 2, lz + 1]) == AG.VIGNA
                ovest = int(campi_orlo[lx, lz + 1]) == AG.VIGNA
                out[lx, y + 1, lz] = s.blocco(
                    "fence", material="oak", north="false", south="false",
                    east="true" if est else "false", west="true" if ovest else "false")
                if y + 2 < H:
                    out[lx, y + 2, lz] = vite


ALTEZZA_MURA = 7
ALTEZZA_TORRE = 13
# Quanto in profondita' possono scendere le fondamenta prima di arrendersi.
# In pratica il ciclo sotto non trova mai aria all'interno di `blocchi_chunk`:
# `out[lx, base-1, lz]` e' gia' pietra piena per costruzione (e' lo stesso
# `h_c` che riempie `solido` all'inizio della funzione), quindi la vera causa
# di un muro "appeso" non era la profondita' delle fondamenta ma un cunicolo
# o una galleria scavati DOPO, nello stesso punto (vedi `protetto` in
# `pianifica()` e `protetto_c` in `sottosuolo.posa()`/`miniere.posa()`, che
# e' il fix vero). Il ciclo resta com'e', a costo zero, come margine di
# sicurezza per il caso in cui in futuro qualcos'altro scriva aria sotto una
# cinta prima che le fondamenta vengano posate.
PROFONDITA_FONDAMENTA = 24


def _e_cinta_curva(orlo=None, piazze=None, ox: int = 0, oz: int = 0, muro=None) -> bool:
    """Verifica se la cinta muraria e' curva (tonda o ovale) e deve montare
    il parapetto a muretto con scale rovesciate invece dei merli a dente alterno."""
    if piazze:
        gx, gz = ox + 8, oz + 8
        sel = min(piazze, key=lambda p_: (p_[0] - gz) ** 2 + (p_[1] - gx) ** 2)
        if len(sel) > 3 and sel[3] in ("ovale", "tondo"):
            return True
        if len(sel) > 3 and sel[3] in ("quadrato", "rettangolo"):
            return False
    if orlo is not None:
        if np.any((orlo >= PIOLO_BASE) & (orlo < SCALA_BASE)):
            return True
        w_m = np.asarray(orlo == 1)
    elif muro is not None:
        if np.any((muro >= PIOLO_BASE) & (muro < SCALA_BASE)):
            return True
        w_m = np.asarray(muro == 1)
    else:
        return False
    if np.any(w_m):
        bp_t = np.zeros_like(w_m)
        bp_t[1:, :] |= w_m[1:, :] & ~w_m[:-1, :]
        bp_t[:-1, :] |= w_m[:-1, :] & ~w_m[1:, :]
        bp_t[:, 1:] |= w_m[:, 1:] & ~w_m[:, :-1]
        bp_t[:, :-1] |= w_m[:, :-1] & ~w_m[:, 1:]
        bp_t &= w_m
        bz_t, bx_t = np.nonzero(bp_t)
        n_diag = sum(1 for iz_t, ix_t in zip(bz_t, bx_t)
                     if (int(bp_t[max(0, iz_t - 1), ix_t]) +
                         int(bp_t[min(bp_t.shape[0] - 1, iz_t + 1), ix_t]) +
                         int(bp_t[iz_t, max(0, ix_t - 1)]) +
                         int(bp_t[iz_t, min(bp_t.shape[1] - 1, ix_t + 1)])) < 2)
        if n_diag >= 6:
            return True
    return False



def _posa_mura(out, s, muro, h_c, ox, oz, y0, orlo=None, piazze=None, quota_c=None, tipo_c=None):
    """Cinta muraria, torri e varchi.

    Il muro non ha una quota propria: segue il terreno, come un muro vero.
    Merlatura a denti alterni, e sopra la porta un architrave, cosi' il varco
    si legge come una porta e non come un pezzo di muro che manca.

    Due correzioni nate da uno screenshot in cui le mura sembravano macerie
    sparse: e' cresciuta da cinque a sette blocchi - sotto i cinque, con le
    case a due piani accanto, una cinta non si distingue da un muretto - e
    soprattutto adesso ha le FONDAMENTA. Prima partiva dalla quota del
    terreno e saliva; dove il terreno accanto scendeva, sotto il muro
    restava il vuoto e si vedevano blocchi appesi.

    Altre due correzioni, dallo stesso giro di screenshot dopo che la cinta
    e' diventata spessa tre celle: la screpolatura usava le coordinate
    LOCALI al chunk (`lx + lz`), quindi il motivo ricomincia da capo a ogni
    confine - la stessa trappola gia' vista per viali e sponde, qui rimasta.
    E la merlatura, con lo stesso difetto, marcava un dente si' e uno no su
    OGNI cella piena, spessore compreso: su un muro spesso tre celle viene
    fuori una scacchiera di denti sparsi su tutta la sommita', non una fila
    di merli lungo il bordo. Qui i merli restano solo sul FILO - le celle
    piene con almeno un vicino non pieno - e la screpolatura si legge sulle
    coordinate di mondo.
    """
    H = out.shape[1]
    pietra = s.blocco("stone_bricks", variant="normal")
    mattone = s.blocco("stone_bricks", variant="mossy")
    incrinata = s.blocco("stone_bricks", variant="cracked")
    aria = s.id_aria

    # Il filo esterno/interno del muro: qualunque cella piena con almeno un
    # vicino non pieno. Si guarda sulla mappa con l'ORLO attorno al chunk
    # (`orlo`, vedi `ORLO_VARCO`): trattando come piena ogni cella fuori dal
    # ritaglio, una cinta che correva lungo il confine del chunk non aveva
    # piu' nessun bordo, e quindi nessun merlo, per tutto il tratto - "in alcuni
    # lati mancano i merli". Senza orlo si ricade sul vecchio comportamento.
    c = ORLO_VARCO
    if orlo is not None:
        pp = np.isin(orlo, (1, 3))
        bp = np.zeros_like(pp)
        bp[1:, :] |= pp[1:, :] & ~pp[:-1, :]
        bp[:-1, :] |= pp[:-1, :] & ~pp[1:, :]
        bp[:, 1:] |= pp[:, 1:] & ~pp[:, :-1]
        bp[:, :-1] |= pp[:, :-1] & ~pp[:, 1:]
        bp &= pp
        bordo = bp[c:-c, c:-c]
        pieno = pp[c:-c, c:-c]
        cinta = np.isin(orlo, (1, 2, 3))               # il varco fa parte del cammino
    else:
        pieno = np.isin(muro, (1, 3))
        bordo = np.zeros_like(pieno)
        bordo[1:, :] |= pieno[1:, :] & ~pieno[:-1, :]
        bordo[:-1, :] |= pieno[:-1, :] & ~pieno[1:, :]
        bordo[:, 1:] |= pieno[:, 1:] & ~pieno[:, :-1]
        bordo[:, :-1] |= pieno[:, :-1] & ~pieno[:, 1:]
        bordo &= pieno
        cinta = None
    pp_pad = np.pad(pieno, 1) if orlo is None else None
    bp_pad = np.pad(bordo, 1) if orlo is None else None
    cinta_curva = _e_cinta_curva(orlo, piazze, ox, oz, muro)
    # le torri: tetto a punta di scale di quercia scura. `prof` e' la distanza (a scacchiera)
    # di ogni cella di torre dal suo bordo: 1 sul bordo, di piu' verso il centro.
    prof_t = None
    if orlo is not None and np.any(np.asarray(orlo) == 3):
        from scipy.ndimage import distance_transform_cdt
        prof_t = distance_transform_cdt(np.asarray(orlo) == 3, metric="chessboard")
    falda_scura = {v: s.blocco("stairs", material="dark_oak", facing=v, half="bottom",
                               shape="straight", waterlogged="false")
                   for v in ("north", "east", "south", "west")}
    assi_scure = s.blocco("planks", material="dark_oak")
    steccato_scuro = s.blocco("fence", material="dark_oak", north="false", south="false",
                              east="false", west="false")
    scale_per_verso = {v: s.blocco("stairs", material="stone_brick", facing=v,
                                   half="bottom", shape="straight", waterlogged="false")
                       for v in ("north", "east", "south", "west")}
    # le torri di guardia regolari (un quadrato 3 x 3 di celle) hanno il disegno fatto a mano in
    # gioco (`_torre_canon`); le altre, agli angoli, restano torri piene col tetto a punta
    torri_guardia, in_guardia = (_torri_di_guardia(orlo, piazze, ox, oz) if orlo is not None
                                 else ([], None))

    def sulla_scala_alta(lx: int, lz: int) -> bool:
        """Accanto c'e' l'ultimo gradino di una scalinata: li' la merlatura
        si interrompe, dove si sale sul cammino di ronda."""
        if orlo is None:
            return False
        for dx_, dz_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v = int(orlo[lx + c + dx_, lz + c + dz_])
            if v >= SCALA_BASE and (v - SCALA_BASE) % 8 >= 5:
                return True
            if PIOLO_BASE <= v < SCALA_BASE:
                return True            # in cima a una scala a pioli niente merlo
        return False

    for lx in range(16):
        for lz in range(16):
            m = int(muro[lx, lz])
            if m == 0:
                continue
            base = int(h_c[lx, lz]) - y0
            if m in (1, 3):
                # fondamenta: si scende finche' non si trova del pieno
                for giu in range(1, PROFONDITA_FONDAMENTA + 1):
                    k = base - giu
                    if k < 0 or out[lx, k, lz] != aria:
                        break
                    out[lx, k, lz] = pietra
                guardia = (m == 3 and in_guardia is not None
                           and bool(in_guardia[lx + c, lz + c]))
                alta = ALTEZZA_TORRE if (m == 3 and not guardia) else ALTEZZA_MURA
                cima = base + alta
                hv = ((ox + lx) * 73856093) ^ ((oz + lz) * 19349663)
                r = hv % 100
                blocco = mattone if r < 14 else (incrinata if r < 23 else pietra)
                for k in range(base, min(cima, H)):
                    out[lx, k, lz] = blocco
                # merli o parapetto: sulle cinte dritte merli a dente alterno;
                # sulle cinte curve parapetto continuo a muretto con scale rovesciate
                # di raccordo sui gradoni diagonali
                if (m == 1 and bordo[lx, lz] and 0 <= cima < H
                        and not sulla_scala_alta(lx, lz)):
                    if not cinta_curva:
                        if (ox + lx + oz + lz) % 2 == 0:
                            out[lx, cima, lz] = pietra
                    else:
                        x_ref, z_ref = (lx + c, lz + c) if orlo is not None else (lx + 1, lz + 1)
                        b_mat = bp if orlo is not None else bp_pad
                        nb_n = bool(b_mat[x_ref, z_ref - 1])
                        nb_s = bool(b_mat[x_ref, z_ref + 1])
                        nb_w = bool(b_mat[x_ref - 1, z_ref])
                        nb_e = bool(b_mat[x_ref + 1, z_ref])
                        # Parapetto continuo a muretto su tutta la cinta curva
                        out[lx, cima, lz] = s.blocco(
                            "wall", material="stone_brick", up="true",
                            north="low" if nb_n else "none",
                            south="low" if nb_s else "none",
                            west="low" if nb_w else "none",
                            east="low" if nb_e else "none",
                        )
                if m == 3 and not guardia and prof_t is not None:
                    _tetto_torre(out, prof_t, lx + c, lz + c, base + ALTEZZA_TORRE, H, falda_scura,
                                 assi_scure, steccato_scuro, hv)
                # Il cammino di ronda passa DENTRO le torri: la riga di mezzo
                # (le cui due celle vicine, su entrambi gli assi, sono cinta o
                # varco) si sgombera per due blocchi sopra la sommita' del muro,
                # cosi' si gira tutta la cinta senza scendere.
                if m == 3 and not guardia and cinta is not None:
                    x_, z_ = lx + c, lz + c
                    if (cinta[x_ - 1, z_] and cinta[x_ + 1, z_]
                            and cinta[x_, z_ - 1] and cinta[x_, z_ + 1]):
                        for k in range(base + ALTEZZA_MURA, base + ALTEZZA_MURA + 2):
                            if 0 <= k < H:
                                out[lx, k, lz] = aria
            elif PIOLO_BASE <= m < SCALA_BASE:
                # una scala a pioli addossata alla cinta curva: dalla quota del
                # terreno fino all'ultimo blocco del muro, guarda verso l'interno
                verso = ("north", "east", "south", "west")[m - PIOLO_BASE]
                for k in range(base, min(base + ALTEZZA_MURA, H)):
                    if k >= 0:
                        out[lx, k, lz] = s.blocco("ladder", facing=verso)
            elif m >= SCALA_BASE:
                # un gradino della scalinata che sale dall'interno sul cammino
                # di ronda: sotto, pietra piena fino a terra; sopra, la scala
                v = m - SCALA_BASE
                passo, verso = v % 8, (v // 8) // 4
                for k in range(max(0, base), base + passo):
                    if 0 <= k < H and out[lx, k, lz] == aria:
                        out[lx, k, lz] = pietra
                if 0 <= base + passo < H:
                    out[lx, base + passo, lz] = scale_per_verso[
                        ("north", "east", "south", "west")[verso]]
            else:
                # varco: un portale vero (vedi `_posa_varco`)
                if orlo is not None and _posa_varco(out, s, orlo, lx, lz, base,
                                                    pietra, piazze, ox, oz):
                    continue
                for k in range(base, min(base + 5, H)):
                    out[lx, k, lz] = aria
                for k in range(base + 5, min(base + ALTEZZA_MURA + 1, H)):
                    if 0 <= k < H:
                        out[lx, k, lz] = pietra
    if torri_guardia:
        _posa_torri_guardia(out, s, orlo, torri_guardia, h_c, y0, pietra)
    if orlo is not None:
        _posa_ponti_porta(out, s, orlo, piazze, ox, oz, h_c, quota_c, tipo_c, y0)


def _tetto_torre(out, prof, x: int, z: int, y: int, H: int, falda: dict, assi: int,
                 steccato: int, hv: int) -> None:
    """Un tetto a punta sopra la torre: scale di quercia scura che salgono verso il colmo, assi
    sotto le scale piu' interne e, sul colmo, qualche punta di steccato. `y` e' il primo blocco
    sopra la torre, `prof` la distanza dal bordo (1 sul bordo)."""
    d = int(prof[x, z])
    if d < 1:
        return
    vicini = {("east", (1, 0)): int(prof[x + 1, z]), ("west", (-1, 0)): int(prof[x - 1, z]),
              ("south", (0, 1)): int(prof[x, z + 1]), ("north", (0, -1)): int(prof[x, z - 1])}
    # verso dove il tetto sale: il vicino piu' profondo
    (verso, _), dv = max(vicini.items(), key=lambda kv: kv[1])
    lx, lz = x - ORLO_VARCO, z - ORLO_VARCO
    yy = y + d - 1
    if dv > d:
        if 0 <= yy < H:
            out[lx, yy, lz] = falda[verso]
    else:                                    # il colmo: assi piene, e a tratti una punta
        if 0 <= yy < H:
            out[lx, yy, lz] = assi
        if hv % 5 == 0:
            for k in (yy + 1, yy + 2):
                if 0 <= k < H:
                    out[lx, k, lz] = steccato
    for k in range(y, yy):                   # il sottotetto si chiude
        if 0 <= k < H:
            out[lx, k, lz] = assi


# Di quante celle si deve vedere oltre il chunk per capire come e' orientato un
# varco (largo cinque, profondo tre: puo' stare a cavallo di due chunk) e per disegnare
# quello che sporge dalla cinta: il ponte davanti al portale arriva a sette celle dal centro.
ORLO_VARCO = 12
PIOLO_BASE = 4         # in `muro` i valori 4..7 sono scale a pioli (vedi `citta._pioli`)
SCALA_BASE = 16        # in `muro` i valori da qui in su sono gradini (vedi `citta._scale`)
LARGHEZZA_VARCO = 5


def _orientamento_varco(M, lx: int, lz: int):
    """(asse della larghezza, posto in larghezza 0..4, posto in profondita'
    0..2) di una cella di varco, o None.

    Il varco e' un rettangolo di celle `2`, largo `LARGHEZZA_VARCO` e profondo
    quanto la cinta, infilato nel muro. La larghezza e' l'asse lungo cui, oltre
    il varco, c'e' di nuovo muro; sull'altro asse, oltre, c'e' campagna o citta'.
    """
    c = ORLO_VARCO
    x, z = lx + c, lz + c

    def corsa(asse):
        d = (1, 0) if asse == 0 else (0, 1)
        a = 0
        while a < LARGHEZZA_VARCO and M[x - d[0] * (a + 1), z - d[1] * (a + 1)] == 2:
            a += 1
        b = 0
        while b < LARGHEZZA_VARCO and M[x + d[0] * (b + 1), z + d[1] * (b + 1)] == 2:
            b += 1
        fine1 = M[x - d[0] * (a + 1), z - d[1] * (a + 1)]
        fine2 = M[x + d[0] * (b + 1), z + d[1] * (b + 1)]
        return a, b, fine1, fine2

    a0, b0, f1, f2 = corsa(0)
    a1, b1, g1, g2 = corsa(1)
    n = LARGHEZZA_VARCO - 1
    if a0 + b0 == n and f1 in (1, 3) and f2 in (1, 3) and a1 + b1 == 2:
        return 0, a0, a1
    if a1 + b1 == n and g1 in (1, 3) and g2 in (1, 3) and a0 + b0 == 2:
        return 1, a1, a0
    return None


_VERSI = ("north", "east", "south", "west")


def _gira_verso(v: str, q: int) -> str:
    """`v` ruotato di `q` quarti di giro in senso orario, visto dall'alto."""
    return _VERSI[(_VERSI.index(v) + q) % 4]


def _gira_pos(a: int, b: int, q: int) -> tuple[int, int]:
    """Dal riferimento del disegno (a attraversa il muro verso est, b lo segue verso sud) a
    (x, z) di mondo, con `q` quarti di giro orari."""
    q %= 4
    if q == 0:
        return a, b
    if q == 1:
        return -b, a
    if q == 2:
        return -a, -b
    return b, -a


def _gira_pos_inversa(x: int, z: int, q: int) -> tuple[int, int]:
    """L'inverso di `_gira_pos`: da (x, z) di mondo a (a, b) del disegno."""
    q %= 4
    if q == 0:
        return x, z
    if q == 1:
        return z, -x
    if q == 2:
        return -x, -z
    return -z, x


def _spec(nome: str, **prop) -> tuple:
    return (nome, tuple(sorted(prop.items())))


def _scala(verso: str, half: str = "bottom", shape: str = "straight",
           materiale: str = "stone_brick") -> tuple:
    return _spec("stairs", material=materiale, facing=verso, half=half, shape=shape,
                 waterlogged="false")


def _lastra(materiale: str, tipo: str) -> tuple:
    return _spec("slab", material=materiale, type=tipo, waterlogged="false")


def _id_spec(s, spec, q: int, pietra: int, cache: dict) -> int:
    """L'id di palette di una specifica di blocco del disegno, con i versi girati di `q` quarti.
    `None` e' aria, la stringa "pietra" la pietra della cinta."""
    if spec is None:
        return s.id_aria
    if spec == "pietra":
        return pietra
    chiave = (spec, q)
    if chiave not in cache:
        nome, prop = spec
        prop = {k: (_gira_verso(v, q) if k == "facing" and v in _VERSI else v) for k, v in prop}
        cache[chiave] = s.blocco(nome, **prop)
    return cache[chiave]


def _segno_interno(piazze, gx: int, gz: int, asse: int) -> int:
    """+1 o -1: da che parte, lungo l'asse `asse` (0 = x, 1 = z), sta la piazza piu' vicina al punto
    (gx, gz) di mappa. Senza piazze, +1."""
    if not piazze:
        return 1
    sel = min(piazze, key=lambda p: (p[0] - gz) ** 2 + (p[1] - gx) ** 2)
    pz, px = sel[0], sel[1]
    return 1 if ((pz - gz) if asse == 1 else (px - gx)) >= 0 else -1


def _giro_varco(asse: int, cx: int, cz: int, piazze, ox: int, oz: int) -> int:
    """Quarti di giro orari che portano il disegno del portale (muro lungo z, interno verso est) sul
    varco di centro locale (cx, cz) con la larghezza lungo `asse`: l'interno sta dalla parte della
    piazza."""
    segno = _segno_interno(piazze, ox + cx, oz + cz, 0 if asse == 1 else 1)
    return (0 if segno > 0 else 2) if asse == 1 else (1 if segno > 0 else 3)


def _torri_di_guardia(orlo, piazze=None, ox: int = 0, oz: int = 0) -> tuple[list, np.ndarray]:
    """Le torri regolari della cinta: i quadrati di 3 x 3 celle `3`. Ritorna ([(ix, iz, q)], maschera):
    il centro di ogni torre in coordinate di `orlo` e quanti quarti di giro separano il disegno
    (`_torre_canon`, col muro lungo z) da questa torre, e la maschera delle loro celle."""
    from scipy.ndimage import find_objects, label
    orlo = np.asarray(orlo)
    maschera = np.zeros(orlo.shape, bool)
    lab, n = label(orlo == 3)
    if n == 0:
        return [], maschera
    cinta = np.isin(orlo, (1, 2))
    torri = []
    for i, sl in enumerate(find_objects(lab), start=1):
        sx, sz = sl
        if (sx.stop - sx.start == 4 and sz.stop - sz.start == 4 and int((lab[sl] == i).sum()) == 16
                and 3 <= sx.start and sx.stop + 3 <= orlo.shape[0]
                and 3 <= sz.start and sz.stop + 3 <= orlo.shape[1]):
            torri.append((sx.start, sz.start, 0, _aperture_piccola(cinta, sx.start, sz.start), 1))
            maschera[sl] = True
            continue
        if sx.stop - sx.start != 3 or sz.stop - sz.start != 3 or int((lab[sl] == i).sum()) != 9:
            continue
        ix, iz = sx.start + 1, sz.start + 1
        if not (2 <= ix < orlo.shape[0] - 2 and 2 <= iz < orlo.shape[1] - 2):
            continue
        lungo_z = int(cinta[ix - 1:ix + 2, iz - 2].sum() + cinta[ix - 1:ix + 2, iz + 2].sum())
        lungo_x = int(cinta[ix - 2, iz - 1:iz + 2].sum() + cinta[ix + 2, iz - 1:iz + 2].sum())
        q = 1 if lungo_x > lungo_z else 0
        if _segno_interno(piazze, ox + ix - ORLO_VARCO, oz + iz - ORLO_VARCO, q) < 0:
            q += 2                              # nel disegno l'interno sta verso a = +1
        torri.append((ix, iz, q, (), 0))
        maschera[sl] = True
    return torri, maschera


def _aperture_piccola(cinta, x0: int, z0: int) -> tuple:
    """Dove la torre piccola 4 x 4 (angolo (x0, z0) in coordinate di `orlo`) si apre per il cammino di
    ronda: su ogni faccia la cella (i, j) del quadrato che ha la cinta subito fuori, la piu' centrale."""
    aperte = []
    facce = [[(i, 0) for i in range(4)] + [], [(i, 3) for i in range(4)],
             [(0, j) for j in range(4)], [(3, j) for j in range(4)]]
    fuori = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    for celle, (fx, fz) in zip(facce, fuori):
        con_muro = [(i, j) for i, j in celle if cinta[x0 + i + fx, z0 + j + fz]]
        if con_muro:
            scelta = con_muro[(len(con_muro) - 1) // 2]
            if scelta == (3, 1):              # la' e' appoggiata la scala a pioli
                scelta = (3, 2)
            aperte.append(scelta)
    return tuple(aperte)


def _torre_piccola_canon(i: int, j: int, dy: int, aperte: tuple):
    """Un blocco della torre piccola 4 x 4, disegnata a mano in gioco, nel quadrato (i, j) da 0 a 3
    (con la gronda anche a -1 e 4). Sopra il cammino di ronda (dy 6): quattro facce di mattoni con
    una scala a pioli dentro e un soppalco di lastre, solo quattro paletti di abete in cima, poi un
    soffitto di assi con la gronda di scale e un tetto a piramide. Specifica o None (aria) o "pietra"."""
    dentro = 1 <= i <= 2 and 1 <= j <= 2
    if dy == 14:
        if i in (-1, 4) and 0 <= j <= 3:
            return _scala("east" if i == -1 else "west", materiale="dark_oak")
        if j in (-1, 4) and 0 <= i <= 3:
            return _scala("south" if j == -1 else "north", materiale="dark_oak")
    if not (0 <= i <= 3 and 0 <= j <= 3):
        return None
    if dy in (7, 8, 9, 10, 11):
        if not dentro:
            return None if (dy in (7, 8) and (i, j) in aperte) else "pietra"
        if i == 2 and j == 1 and dy <= 10:
            return _spec("ladder", facing="west", waterlogged="false")
        if dy == 10 and (i, j) != (2, 1):
            return _lastra("stone_brick", "top")
        return None
    if dy in (12, 13):
        return (_spec("log", material="spruce", axis="y", stripped="false")
                if i in (0, 3) and j in (0, 3) else None)
    if dy == 14:
        return _spec("planks", material="dark_oak")
    if dy == 15:
        if dentro:
            return _spec("planks", material="dark_oak")
        if j == 0:
            return _scala("east" if i == 0 else "south", shape="outer_right" if i in (0, 3) else "straight",
                          materiale="dark_oak")
        if j == 3:
            return _scala("east" if i == 0 else ("west" if i == 3 else "north"),
                          shape="outer_left" if i == 0 else ("outer_right" if i == 3 else "straight"),
                          materiale="dark_oak")
        return _scala("east" if i == 0 else "west", materiale="dark_oak")
    if dy == 16 and dentro:
        verso = {(1, 1): "south", (2, 1): "west", (1, 2): "east", (2, 2): "north"}[(i, j)]
        return _scala(verso, shape="outer_left", materiale="dark_oak")
    return None


def _torre_canon(a: int, b: int, dy: int):
    """Un blocco della torre di guardia, nel riferimento del disegno: il muro corre lungo b (verso
    sud), si attraversa lungo a (verso est), (0, 0) e' il centro del quadrato di 3 x 3 celle `3`.
    `dy` e' l'altezza sul terreno. Torre disegnata a mano in gioco: sopra il cammino di ronda
    (dy 6) un anello di 5 x 5 su mensole di scale rovesciate, con feritoie e passaggi per il
    cammino di ronda, un parapetto di lastre con paletti di tronco scuro agli angoli, la gronda
    di lastre di abete e un tetto a piramide di scale di quercia scura con la lanterna dentro.
    Ritorna None (aria), "pietra" o una specifica di blocco."""
    aa, bb = abs(a), abs(b)
    if dy == 14 and ((aa == 2 and bb == 3) or (aa == 3 and bb == 2)):
        # le staffe che reggono la gronda, fuori dal quadrato
        if bb == 3:
            return _scala("south" if b < 0 else "north", "top", materiale="dark_oak")
        return _scala("east" if a < 0 else "west", "top", materiale="dark_oak")
    if aa > 2 or bb > 2:
        return None
    centro = aa == 0 and bb == 0
    if aa <= 1 and bb <= 1:                                   # dentro: vuoto fino al tetto
        if a == 1 and b == 1 and 7 <= dy <= 10:                    # la scala a pioli, addossata a est
            return _spec("ladder", facing="west", waterlogged="false")
        if dy == 9 and a == 0 and b == 1:
            return _spec("torch", facing="north")
        if dy == 11 and not (a == 1 and b == 1):                   # il soppalco, col foro per la scala
            return _lastra("stone_brick", "bottom")
        if dy == 12:                                               # la ronda: una cassa e due barili sul soppalco
            if (a, b) == (-1, -1):
                return _spec("chest", facing="east", type="single", waterlogged="false")
            if (a, b) in ((-1, 0), (-1, 1)):
                return _spec("barrel", facing="up", open="false")
        if dy == 15:
            if aa == 1 and bb == 1:
                return _spec("planks", material="dark_oak")
            if centro:
                return _spec("lantern", hanging="true", waterlogged="false")
        elif dy == 16:
            if centro or (aa == 1 and bb == 1):
                return _spec("planks", material="dark_oak")
            if bb == 1:
                return _scala("south" if b < 0 else "north", materiale="dark_oak")
            return _scala("east" if a < 0 else "west", materiale="dark_oak")
        elif dy == 17 and centro:
            return _spec("planks", material="dark_oak")
        elif dy in (18, 19) and centro:
            return _spec("fence", material="spruce", north="false", south="false", east="false",
                         west="false")
        return None
    if aa == 2 and bb <= 1:                                   # le facce attraversate dal muro
        if dy == 6:                                           # la mensola di scale rovesciate
            if b == 0:
                return _scala("east" if a < 0 else "west", "top")
            return _scala("south" if b < 0 else "north", "top",
                          "outer_left" if (a < 0) == (b < 0) else "outer_right")
        if dy in (7, 9, 10, 11) or (dy == 8 and b != 0):      # a dy 8 la feritoia
            return "pietra"
        if dy == 12:
            return _lastra("stone_brick", "double" if b == 0 else "bottom")
        if dy == 14:
            return _lastra("spruce", "top")
        if dy == 15:
            return _scala("east" if a < 0 else "west", materiale="dark_oak")
        return None
    if bb == 2 and aa <= 1:                                   # le facce lungo il muro
        if dy in (7, 8):
            return "pietra" if aa == 1 else None              # il passaggio del cammino di ronda
        if dy in (9, 10, 11):
            return "pietra"
        if dy == 12:
            return _lastra("stone_brick", "double" if aa == 0 else "bottom")
        if dy == 14:
            return _lastra("spruce", "top")
        if dy == 15:
            return _scala("south" if b < 0 else "north", materiale="dark_oak")
        return None
    # gli angoli: smussati in basso, poi un paletto di tronco scuro
    if dy == 10:
        return _scala("east" if a < 0 else "west", "top")
    if dy == 11:
        return "pietra"
    if dy in (12, 13, 14):
        return _spec("log", material="dark_oak", axis="y", stripped="false")
    if dy == 15:
        verso, forma = {(-2, -2): ("south", "outer_left"), (2, -2): ("south", "outer_right"),
                        (-2, 2): ("east", "outer_left"), (2, 2): ("north", "outer_left")}[(a, b)]
        return _scala(verso, shape=forma, materiale="dark_oak")
    return None


def _posa_torri_guardia(out, s, orlo, torri, h_c, y0: int, pietra: int) -> None:
    """Il disegno delle torri di guardia (`_torre_canon`) sopra il cammino di ronda, nel chunk."""
    H = out.shape[1]
    c = ORLO_VARCO
    cache: dict = {}
    for ix, iz, q, aperte, tipo in torri:
        if tipo == 1:
            _posa_torre_piccola(out, s, ix, iz, aperte, h_c, y0, pietra, cache)
            continue
        for a in range(-3, 4):
            for b in range(-3, 4):
                dx, dz = _gira_pos(a, b, q)
                lx, lz = ix - c + dx, iz - c + dz
                if not (0 <= lx < 16 and 0 <= lz < 16):
                    continue
                base = int(h_c[lx, lz]) - y0
                aa, bb = abs(a), abs(b)
                if aa <= 2 and bb <= 2:
                    primo = 6 if (aa == 2 and bb <= 1) else 7
                    if aa == 1 and bb == 1:
                        # ai piedi della torre, dove il varco si allarga in alcova, un basamento liscio
                        nx, nz = _gira_pos(a, 2 if b > 0 else -2, q)
                        if int(orlo[ix + nx, iz + nz]) == 2 and 0 <= base < H:
                            out[lx, base, lz] = _id_spec(s, _spec("smooth_stone"), q, pietra, cache)
                    fine = 20
                    esterna = False
                else:
                    primo, fine, esterna = 14, 15, True
                for dy in range(primo, fine):
                    spec = _torre_canon(a, b, dy)
                    k = base + dy
                    if 0 <= k < H and not (esterna and spec is None):
                        out[lx, k, lz] = _id_spec(s, spec, q, pietra, cache)


def _posa_torre_piccola(out, s, x0: int, z0: int, aperte: tuple, h_c, y0: int, pietra: int,
                        cache: dict) -> None:
    """La torre piccola 4 x 4 (`_torre_piccola_canon`) con l'angolo (x0, z0) di `orlo`, nel chunk."""
    H = out.shape[1]
    c = ORLO_VARCO
    for i in range(-1, 5):
        for j in range(-1, 5):
            lx, lz = x0 - c + i, z0 - c + j
            if not (0 <= lx < 16 and 0 <= lz < 16):
                continue
            base = int(h_c[lx, lz]) - y0
            esterna = not (0 <= i <= 3 and 0 <= j <= 3)
            for dy in range(7, 17):
                spec = _torre_piccola_canon(i, j, dy, aperte)
                k = base + dy
                if 0 <= k < H and not (esterna and spec is None):
                    out[lx, k, lz] = _id_spec(s, spec, 0, pietra, cache)


def _varco_canon(a: int, b: int, dy: int):
    """Un blocco del portale, nel riferimento del disegno: il muro corre lungo b, si passa lungo a
    (l'esterno e' a = -1, l'interno a = +1) e b = 0 e' il centro. Disegnato a mano in gioco: i
    pilastri sono scavati ai lati e resta solo il setto di mezzo, l'arco e' a scale rovesciate,
    fuori pendono una lanterna e una mola, dentro un pannello di botole con la porta."""
    bb = abs(b)
    if bb == 2:
        if a == 0:
            if dy == 0:
                return _spec("smooth_stone")
            return "pietra" if dy <= 6 else None
        if dy <= 3:
            return None
        if dy == 4:
            return _scala("north" if b < 0 else "south", "top")
        return "pietra"
    if a == 0:
        if dy <= 2:
            return None
        if dy == 3:
            return None if b == 0 else _scala("north" if b < 0 else "south", "top")
        return "pietra" if dy <= 6 else None
    if a < 0:
        if dy <= 2:
            return None
        if dy == 3:
            return _spec("lantern", hanging="true", waterlogged="false") if b == 0 else None
        if dy == 4:
            return _spec("grindstone", face="ceiling", facing="north") if b == 0 else None
        if dy <= 6:
            return "pietra"
        return _lastra("stone_brick", "bottom") if bb == 1 else "pietra"       # parapetto
    if dy <= 3:
        if b == 0 and dy <= 1:
            return _spec("door", material="spruce", facing="east", half="lower" if dy == 0 else "upper",
                         hinge="left", open="false", powered="false")
        return _spec("trapdoor", material="spruce", facing="east", half="bottom", open="true",
                     powered="false", waterlogged="false")
    if dy == 4:
        return None
    if dy <= 6:
        return "pietra"
    return _lastra("stone_brick", "bottom") if bb == 1 else "pietra"           # parapetto


def _posa_varco(out, s, M, lx, lz, base, pietra, piazze=None, ox: int = 0, oz: int = 0) -> bool:
    """Il portale (`_varco_canon`), girato perche' l'interno stia verso la piazza della citta'.

    Il varco e' largo cinque e profondo tre. Ritorna False se la cella non e' riconoscibile (si
    ricade sul vecchio varco)."""
    o = _orientamento_varco(M, lx, lz)
    if o is None:
        return False
    asse, w, t = o
    # il centro del varco (w = 2, t = 1) e da che parte sta l'interno lungo il passaggio
    if asse == 1:
        cx, cz = lx - (t - 1), lz - (w - 2)
    else:
        cx, cz = lx - (w - 2), lz - (t - 1)
    q = _giro_varco(asse, cx, cz, piazze, ox, oz)
    a, b = _gira_pos_inversa(lx - cx, lz - cz, q)
    H = out.shape[1]
    cache: dict = {}
    for dy in range(0, ALTEZZA_MURA + 1):
        k = base + dy
        if 0 <= k < H:
            out[lx, k, lz] = _id_spec(s, _varco_canon(a, b, dy), q, pietra, cache)
    return True


def _ponte_canon(a: int, b: int, dy: int):
    """Un blocco del ponte davanti al portale, nel riferimento del disegno (muro lungo b, interno verso
    +a, l'esterno e' a < 0): lungo 5 (a da -7 a -3, sul fossato largo 3 e un gradino per riva) e largo 3
    (b da -1 a 1), disegnato a mano in gioco. `dy` e' l'altezza sul terreno. Alle rive scale di
    quercia scura, in mezzo due strati di lastre (di sopra e di sotto), ai lati parapetti di lastre
    di pietra che ai capi finiscono in una scala."""
    if not (-7 <= a <= -3) or abs(b) > 2:
        return None
    capo = a in (-7, -3)
    verso = "east" if a == -7 else "west"
    if abs(b) <= 1:
        if capo:
            return _scala(verso, materiale="dark_oak") if dy == 0 else None
        return _lastra("dark_oak", "top" if dy == 0 else "bottom") if dy in (0, 1) else None
    if capo:
        return _scala(verso) if dy == 0 else None
    return _lastra("stone_brick", "double") if dy == 1 else None


def _posa_ponti_porta(out, s, orlo, piazze, ox: int, oz: int, h_c, quota_c, tipo_c, y0: int) -> None:
    """Il ponte (`_ponte_canon`) davanti a ogni portale, anche nei chunk che non hanno celle di varco.
    Alla quota della strada, se c'e'; altrimenti a quella del terreno piu' alto sotto il ponte."""
    c = ORLO_VARCO
    H = out.shape[1]
    cache: dict = {}
    n0, n1 = orlo.shape
    strada = (np.asarray(tipo_c) > 0) if tipo_c is not None else None
    for ix, iz in np.argwhere(np.asarray(orlo) == 2):
        ix, iz = int(ix), int(iz)
        if not (3 <= ix < n0 - 3 and 3 <= iz < n1 - 3):
            continue
        try:
            o = _orientamento_varco(orlo, ix - c, iz - c)
        except IndexError:                  # una cella di varco troppo vicina al bordo della finestra
            continue
        if o is None or o[1] != 2 or o[2] != 1:
            continue
        cx, cz = ix - c, iz - c
        q = _giro_varco(o[0], cx, cz, piazze, ox, oz)
        celle = []
        for a in range(-7, -2):
            for b in range(-2, 3):
                dx, dz = _gira_pos(a, b, q)
                if 0 <= cx + dx < 16 and 0 <= cz + dz < 16:
                    celle.append((a, b, cx + dx, cz + dz))
        if not celle:
            continue
        quote = ([int(quota_c[lx, lz]) for _a, _b, lx, lz in celle if strada[lx, lz]]
                 if strada is not None and quota_c is not None else [])
        comune = int(np.median(quote)) if quote else max(int(h_c[lx, lz]) for _a, _b, lx, lz in celle)
        acqua = s.blocco("water")
        for a, b, lx, lz in celle:
            ref = int(quota_c[lx, lz]) if quote and strada[lx, lz] else comune
            y = ref - y0 - 1                          # l'impalcato del ponte vecchio, se c'era
            fondo = max(0, int(h_c[lx, lz]) - 1 - y0)
            if -6 <= a <= -4 and y - fondo >= 2 and 0 < y < H:
                # sul fossato: via impalcato e pilastri, l'acqua torna dov'era
                for k in range(fondo + 1, y):
                    out[lx, k, lz] = acqua
                out[lx, y, lz] = s.id_aria
            for k in range(y + 1, min(y + 4, H)):     # e i parapetti, i lampioni, la luce sopra
                out[lx, k, lz] = s.id_aria
            for dy in (0, 1):
                spec = _ponte_canon(a, b, dy)
                k = ref - y0 + dy
                if spec is not None and 0 <= k < H:
                    out[lx, k, lz] = _id_spec(s, spec, q, 0, cache)


def _blocchi_piede(s) -> list[int]:
    """Dal piu' scuro (vicino al cono) al piu' chiaro (lontano), vedi `U.piede`."""
    return [s.blocco("blackstone"), s.blocco("basalt", axis="y"), s.blocco("tuff"),
            s.blocco("gravel"), s.blocco("coarse_dirt"), s.blocco("podzol", snowy="false")]


def _posa_piazze(out, s, piazze, h_c, ox, oz, y0):
    """Il lastricato tondo delle piazze: un disco di pietra a anelli.

    `piazze` e' [(z, x, raggio)] in coordinate di mappa. Il selciato sta al
    posto del blocco di superficie (la piazza e' piana: l'ha spianata la
    citta'); la fontana, il pozzo, i banchi e la campana stanno sopra e si
    posano dopo. Anelli: cornice di ciottoli sul bordo, una fascia di
    andesite a meta' raggio, mattoni (con qualche muschio) il resto.
    """
    H = out.shape[1]
    mattone = s.blocco("stone_bricks", variant="normal")
    muschio = s.blocco("stone_bricks", variant="mossy")
    crepa = s.blocco("stone_bricks", variant="cracked")
    ciottolo = s.blocco("cobblestone")
    andesite = s.blocco("andesite")
    for p in piazze:
        pz, px, R = p[0], p[1], p[2]
        if not (ox - R <= px < ox + 16 + R and oz - R <= pz < oz + 16 + R):
            continue
        for lx in range(16):
            for lz in range(16):
                d = float(np.hypot(oz + lz - pz, ox + lx - px))
                if d > R + 0.4:
                    continue
                y = int(h_c[lx, lz]) - 1 - y0
                if not (1 <= y < H):
                    continue
                hv = ((ox + lx) * 73856093) ^ ((oz + lz) * 19349663)
                if d > R - 0.8:
                    b = ciottolo
                elif abs(d - R / 2.0) < 0.6:
                    b = andesite
                else:
                    r = hv % 100
                    b = muschio if r < 12 else (crepa if r < 20 else mattone)
                out[lx, y, lz] = b


# Un ponte con almeno questi blocchi di vuoto sotto l'impalcato scavalca un
# fiume grande o una forra: e' di pietra. Sotto, resta il ponte di legno scuro.
LUCE_PONTE_PIETRA = 8


LUCE_ARCO = 7            # passo dei piloni di un ponte di pietra: sei celle fra uno e l'altro
RAGGIO_ARCO = (LUCE_ARCO - 2) / 2.0


def _arco_ponte(out, y: int, fondo: int, u: int, lx: int, lz: int, blocco: int) -> bool:
    """La colonna (lx, lz) di un ponte di pietra ad archi. `u` e' la coordinata di
    MONDO lungo il ponte, `y` l'impalcato, `fondo` il terreno o il fondale sotto.

    Ogni sette celle un pilone pieno, e fra due piloni un arco a tutto sesto: il
    soffitto sale dall'imposta (RAGGIO_ARCO blocchi sotto l'impalcato) fino alla
    chiave, un blocco sotto l'impalcato; sopra l'arco la muratura e' piena. Sotto
    l'arco resta il vuoto (o l'acqua). Ritorna vero se ha disegnato la colonna;
    falso se il vuoto e' troppo basso per un arco (resta il pilone di prima)."""
    import math
    if y - 1 - RAGGIO_ARCO - fondo < 1.0:
        return False
    a = u % LUCE_ARCO
    if a == 0:
        out[lx, fondo:y, lz] = blocco                 # il pilone, dal terreno all'impalcato
        return True
    t = a - LUCE_ARCO / 2.0
    soffitto = y - 1 - RAGGIO_ARCO + math.sqrt(max(0.0, RAGGIO_ARCO ** 2 - t * t))
    primo_pieno = int(math.ceil(soffitto))
    out[lx, primo_pieno:y, lz] = blocco               # i pennacchi sopra l'arco
    return True


def _posa_strada(out, s, tipo, tipo_orlo, quota, h_c, ox, oz, y0, asse=None):
    """Sede stradale, impalcati, pilastri e parapetti.

    Il ponte non e' un oggetto piazzato: e' il tratto di strada che si trova
    sull'acqua o in aria e deve comunque stare alla quota della sede. Da qui
    discende tutto - l'impalcato e' la sede, i pilastri scendono fino a dove
    c'e' terreno, il parapetto sta sui bordi.
    """
    # I viali dentro l'abitato (ST.LASTRICATO, rango >= secondaria) erano un
    # lastricato di pietra piatta - in gioco si legge come il pavimento di
    # una fabbrica, non come una piazza vera. Ora sono terra calpestata
    # esattamente come le strade extraurbane (ST.STRADA), con in piu' una
    # spolverata di ghiaia dove il passaggio e' piu' battuto: e' quello che
    # distingue un corso dal vicolo, non una lastra di pietra continua.
    sentiero = s.blocco("grass_path")
    ghiaia = s.blocco("gravel")
    # i ponti sono di rovere scuro: contro il verde e la pietra delle mura il
    # legno chiaro faceva un tavolato che sembrava finto
    assi = s.blocco("planks", material="dark_oak")
    pilastro = s.blocco("log", axis="y", material="dark_oak", stripped="true")
    # i ponti alti sui fiumi grandi sono di pietra: mattoni, pilastri massicci e
    # un parapetto di muretti (vedi LUCE_PONTE_PIETRA)
    mattone = s.blocco("stone_bricks", variant="normal")
    mattone_muschio = s.blocco("stone_bricks", variant="mossy")
    muretto = s.blocco("wall", material="stone_brick", up="true", north="none",
                       south="none", east="none", west="none")
    aria = s.id_aria
    H = out.shape[1]

    def orlo_parapetto(lx: int, lz: int) -> bool:
        return int(tipo_orlo[lx, lz]) == ST.PARAPETTO

    for lx in range(16):
        for lz in range(16):
            t = int(tipo[lx, lz])
            if t == 0:
                continue
            y = int(quota[lx, lz]) - 1 - y0
            if not (0 <= y < H):
                continue
            if t in (ST.STRADA, ST.LASTRICATO):
                if t == ST.LASTRICATO:
                    # hash sulle coordinate DI MONDO: con quelle locali al
                    # chunk il motivo si ripeterebbe a ogni confine.
                    hv = ((ox + lx) * 73856093) ^ ((oz + lz) * 19349663)
                    out[lx, y, lz] = ghiaia if hv % 100 < 15 else sentiero
                else:
                    out[lx, y, lz] = sentiero
                out[lx, y + 1:min(y + 4, H), lz] = aria
                continue

            fondo_pil = max(0, int(h_c[lx, lz]) - 1 - y0)
            pietra = (y - fondo_pil) >= LUCE_PONTE_PIETRA
            ad_arco = False
            if pietra:
                hv = ((ox + lx) * 73856093) ^ ((oz + lz) * 19349663)
                out[lx, y, lz] = mattone_muschio if hv % 100 < 10 else mattone
                if asse is not None and int(asse[lx, lz]) > 0:
                    ad_arco = _arco_ponte(out, y, fondo_pil, ox + lx if int(asse[lx, lz]) == 1 else oz + lz,
                                          lx, lz, mattone_muschio if hv % 100 < 10 else mattone)
            else:
                out[lx, y, lz] = assi                # impalcato
            out[lx, y + 1:min(y + 5, H), lz] = aria  # luce sopra
            if t == ST.PARAPETTO and y + 1 < H and pietra:
                out[lx, y + 1, lz] = muretto
            elif t == ST.PARAPETTO and y + 1 < H:
                # Connesso come il recinto dei campi (vedi il commento in
                # _posa_campi): il vicino puo' stare nel chunk accanto, da
                # qui `tipo_orlo` con la sua cella di margine.
                staccionata = s.blocco(
                    "fence", material="dark_oak",
                    north="true" if orlo_parapetto(lx + 1, lz) else "false",
                    south="true" if orlo_parapetto(lx + 1, lz + 2) else "false",
                    east="true" if orlo_parapetto(lx + 2, lz + 1) else "false",
                    west="true" if orlo_parapetto(lx, lz + 1) else "false")
                out[lx, y + 1, lz] = staccionata

            # pilastri a intervalli regolari, fino al terreno o al fondale.
            # Solo se il vuoto sotto e' abbastanza alto da leggersi come un
            # vero pilastro: sotto i due blocchi resta un moncone isolato in
            # mezzo al prato - il caso tipico e' un ponte quasi a raso, sopra
            # un laghetto poco profondo o un avvallamento lieve del terreno.
            gx, gz = ox + lx, oz + lz
            if not ad_arco and gx % 5 == 0 and gz % 5 == 0:
                fondo = max(0, int(h_c[lx, lz]) - 1 - y0)
                if fondo < y - 1:
                    out[lx, fondo:y, lz] = mattone if pietra else pilastro


def _posa_costruzioni(blocchi: np.ndarray, piano: Piano, sx: int, sz: int,
                      modelli: list, cat, cat_ar, tav_ed, scelte: dict) -> None:
    """Le costruzioni di un chunk, nell'ordine che conta: case (con le loro
    fondazioni) e banchi, poi le case isolate, poi gli arredi. Ognuno occupa
    solo cio' che e' rimasto libero dopo quello prima."""
    if tav_ed is not None:
        # gli edifici dopo gli alberi: una casa vince su un ramo
        propr_c = (fetta(piano.proprietario, sx, sz)
                  if piano.proprietario is not None else None)
        for k in _dal_chunk(piano.indice_edifici, sx, sz):
            ed = piano.edifici[k]
            if k in scelte:
                mi, quarti = scelte[k]
                ix, iz = modelli[mi].ingombro(quarti)
                px = ed.x + (ed.larghezza - ix) // 2
                pz = ed.z + (ed.profondita - iz) // 2
                # `vietato_c` marca le colonne che appartengono al
                # LOTTO di un ALTRO edificio (o a un banco): la
                # gronda di questa casa non disegna sopra quella
                # vicina, che apparirebbe "a meta'". Non e'
                # `protetto_c`: qui non si protegge il sottosuolo, si
                # protegge un edificio dall'altro.
                vietato_c = (None if propr_c is None else
                            (propr_c != -1) & (propr_c != k))
                # molti template hanno uno strato di terra sotto il
                # pavimento: interrato di uno, la loro erba prende il
                # posto di quella del lotto invece di fare da zoccolo
                base_c = ed.base - modelli[mi].affondo
                TM.fondazione(blocchi, -64, sx, sz, cat, mi, quarti,
                              px, pz, base_c,
                              tav_ed.blocco[(ed.stile, "basamento")],
                              tav_ed.aria, vietato=vietato_c)
                TM.costruisci(blocchi, -64, sx, sz, cat, mi, quarti,
                              px, pz, base_c, vietato=vietato_c)
                if ed.mestiere:
                    posti = TM.celle_di_casa(modelli[mi], quarti, ed)
                    # il banco nella seconda cella libera: la prima e' dell'abitante
                    E.posto_di_lavoro(blocchi, -64, sx, sz, ed, tav_ed,
                                      cella=posti[1] if len(posti) > 1 else None)
            else:
                # Abitazione nostra procedurale (senza template di terzi)
                E.costruisci(blocchi, -64, sx, sz, ed, tav_ed)
        for k in _dal_chunk(piano.indice_banchi, sx, sz):
            E.costruisci_banco(blocchi, -64, sx, sz, piano.banchi[k],
                               tav_ed)
    if cat is not None and tav_ed is not None:
        # le case isolate: stessa posa di quelle dei villaggi
        for k in _dal_chunk(piano.indice_isolate, sx, sz):
            ci = piano.isolate[k]
            base_c = ci.base - modelli[ci.modello].affondo
            TM.fondazione(blocchi, -64, sx, sz, cat, ci.modello, ci.quarti,
                          ci.x, ci.z, base_c,
                          tav_ed.blocco[(ci.stile, "basamento")],
                          tav_ed.aria)
            TM.costruisci(blocchi, -64, sx, sz, cat, ci.modello, ci.quarti,
                          ci.x, ci.z, base_c)
    if cat_ar is not None:
        # gli arredi dopo le case e i banchi: un lampione o un giardino
        # occupano solo cio' che e' rimasto libero
        for k in _dal_chunk(piano.indice_arredi, sx, sz):
            ar = piano.arredi[k]
            TM.costruisci(blocchi, -64, sx, sz, cat_ar, ar.modello, 0,
                          ar.x, ar.z, ar.base)


def _modelli_e_confini(op: Opzioni, piano: Piano) -> tuple[list, dict]:
    """Case, castelli, navi, moli, fari e modelli del piano, nell'ordine di
    `pianifica()`: gli indici di `piano.scelte` e `piano.isolate` si riferiscono
    a questa lista. Con i confini: {genere: (primo indice, ultimo + 1)}."""
    cartelle_t = [c.strip() for c in op.templates.split(";") if c.strip()]
    modelli = (TM.carica_cartelle(cartelle_t, versione=op.versione)
               if cartelle_t else [])
    confini = {"case": (0, len(modelli))}
    if piano.isolate:
        if _con_monumenti(op):
            castelli_m, navi_m = _modelli_monumenti(op)
            confini["castelli"] = (len(modelli), len(modelli) + len(castelli_m))
            modelli = modelli + castelli_m
            confini["navi"] = (len(modelli), len(modelli) + len(navi_m))
            modelli = modelli + navi_m
        moli_m, fari_m = _modelli_porti(op)
        confini["moli"] = (len(modelli), len(modelli) + len(moli_m))
        modelli = modelli + moli_m
        confini["fari"] = (len(modelli), len(modelli) + len(fari_m))
        modelli = modelli + fari_m + list(piano.modelli_extra)
    return modelli, confini


def zone_mestieri(edifici: list, meta: int) -> list:
    """Le botteghe: [(x0, z0, x1, z1, mestiere)] in coordinate di GIOCO. Il bottino
    di un forziere in una bottega segue il mestiere (vedi `bauli.BOTTINO_ZONA`)."""
    return [(e.x - meta, e.z - meta, e.x1 - meta, e.z1 - meta, e.mestiere)
            for e in edifici if e.mestiere]


def zone_bottino(piano: Piano, confini: dict, meta: int, modelli: list | None = None) -> list:
    """Dove stanno le strutture da template che hanno un bottino loro (castello,
    nave, faro): [(x0, z0, x1, z1, tipo)] in coordinate di GIOCO, per `bauli.trova`.
    I forzieri dentro una di queste zone hanno il loro bottino, non la dispensa."""
    zone = []
    for ci in piano.isolate:
        for tipo, genere in (("castello", "castelli"), ("nave", "navi"), ("faro", "fari")):
            a, b = confini.get(genere, (0, 0))
            if a <= ci.modello < b:
                zone.append((ci.x - meta, ci.z - meta, ci.x - meta + ci.larghezza,
                             ci.z - meta + ci.profondita, tipo))
        # Fase 7: il porto grande (modello extra, nome "porto...") ha il suo bottino
        if modelli is not None and 0 <= ci.modello < len(modelli) and modelli[ci.modello].nome.startswith("porto"):
            zone.append((ci.x - meta, ci.z - meta, ci.x - meta + ci.larghezza,
                         ci.z - meta + ci.profondita, "porto"))
    return zone


def carica_modelli(op: Opzioni, piano: Piano) -> dict:
    """Tutti i template che `scrivi` usa: {"modelli", "cimiteri", "portali"}.
    Per `parallelo.py`, che li legge una volta sola e li passa ai lavoratori."""
    cartelle_cim = [c.strip() for c in op.templates_cimitero.split(";") if c.strip()]
    cartelle_portale = [c.strip() for c in op.templates_portale.split(";") if c.strip()]
    modelli, confini = _modelli_e_confini(op, piano)
    return {
        "confini": confini,
        "modelli": modelli,
        "cimiteri": (AP.carica_cimiteri(cartelle_cim, versione=op.versione)
                     if cartelle_cim and piano.avamposti else []),
        "portali": (AP.carica_portali(cartelle_portale, versione=op.versione)
                    if cartelle_portale and piano.avamposti else []),
    }


def mappe_globali(op: Opzioni, a: Analisi, piano: Piano) -> dict:
    """Le mappe dell'INTERO mondo che `scrivi()` consulta chunk per chunk: pendenza, clima, parete
    nuda, neve, sponde, cascate, manto e piede dei vulcani. Costano una passata su tutto il mondo:
    con piu' lavoratori vanno calcolate UNA volta (qui, nel processo principale) e passate come
    array mappati (vedi `parallelo.py`); un lavoratore che le rifacesse da solo, su un mondo di
    cento milioni di celle, ci metterebbe ore e gigabyte di memoria a testa."""
    if piano.cls is not None:
        a = replace(a, cls=piano.cls, livello=piano.livello)
    pend = _pendenza(piano.h)
    clima = B.freddo(a.cls, piano.h, livello_mare=LIVELLO_MARE, seed=op.seed)
    nuda_m, neve_m = SG.superficie_montana(piano.h, pend, seed=op.seed,
                                           freddo=clima)
    # La parete nuda vale sulla terra ferma: sott'acqua non si vede, sul
    # basalto di un vulcano sarebbe un banco di granito in mezzo a una
    # colata, e sulla sabbia una scogliera di pietra in mezzo alle dune.
    nuda_m &= ~np.isin(a.cls, M.MARINO + (M.FIUME, M.VULCANO, M.CRATERE,
                                          M.DESERTO, M.SPIAGGIA))
    neve_m = np.where(np.isin(a.cls, M.MARINO + (M.FIUME, M.CRATERE)),
                      0, neve_m).astype(np.uint8)

    # La sponda: la fascia di terra che il fiume scava per restare in un
    # solco (vedi `fiumi.livella`, `scavo_rive`) e' spesso ripida quanto
    # bastava a farla leggere come "parete" da `superficie_montana` -
    # risultato, un bordo di pietra nuda intorno all'acqua, uno screenshot
    # da controllare. Il fiume e' terra scavata, non una cava: qui non
    # deve mai comparire la roccia di default, solo terra (vedi
    # `_posa_sponde`).
    fiume_m = a.cls == M.FIUME
    sponda_m = np.zeros(a.cls.shape, bool)
    if fiume_m.any():
        from scipy.ndimage import binary_dilation as _dil_sp
        sponda_m = _dil_sp(fiume_m, iterations=3) & ~fiume_m
        nuda_m &= ~sponda_m
    scarto_m = SG.piega(max(piano.h.shape),
                        seed=op.seed)[:piano.h.shape[0], :piano.h.shape[1]]
    manto_m = U.manto(a.cls, seed=op.seed)
    piede_m = U.piede(a.cls, seed=op.seed)
    caduta_m, parete_acqua_m = CAS.trova(a.livello, a.cls, LIVELLO_MARE, a.lava)
    asse_ponte_m = (ST.asse_ponti(piano.tipo_strada) if piano.tipo_strada is not None
                    else None)
    return {"scarto": scarto_m, "nuda": nuda_m, "neve": neve_m, "manto": manto_m, "piede": piede_m,
            "sponda": sponda_m, "caduta": caduta_m, "parete_acqua": parete_acqua_m,
            "asse_ponte": asse_ponte_m}


def scrivi(op: Opzioni, a: Analisi, piano: Piano,
           avanza: Avanzamento = _nulla,
           da: int = 0, quanti: int = 0,
           ferma: Callable[[], bool] | None = None,
           indici: list[int] | None = None, lavoratore: bool = False,
           precaricati: dict | None = None) -> dict:
    """Scrive i chunk. `da`/`quanti` servono alla CLI a lavorare a lotti.

    `indici` (posizioni nella lista dei chunk) e `lavoratore` servono a
    `parallelo.py`: un processo scrive solo quei chunk in un mondo di lavoro e
    NON fa i passaggi finali (abitanti, bordo, elenco), che toccano al
    processo principale quando tutti hanno finito.

    `precaricati` ({"modelli", "cimiteri", "portali"}, vedi `carica_modelli`)
    evita di rileggere i template: i lavoratori li ricevono dal processo
    principale. Riletti da piu' processi insieme, quelli che si leggono da un
    mondo (i fari) a volte uscivano vuoti e gli indici dei modelli non
    coincidevano piu' con il piano.

    `ferma` e' interrogato a ogni chunk: la finestra deve poter annullare una
    generazione lunga senza chiudere il programma.
    """
    # amulet si importa QUI e non in cima: l'analisi, la pianificazione e i
    # loro test non ne hanno bisogno, e chi vuole solo guardare una mappa non
    # deve installare mezza libreria di Minecraft.
    from .livello_dat import ImpostazioniMondo, verifica
    from .mondo import ScrittoreMondo

    if piano.cls is not None:
        a = replace(a, cls=piano.cls, livello=piano.livello)
    imp = ImpostazioniMondo(nome=op.nome, modalita=1, spawn=op.spawn,
                            versione=op.versione, seed=op.seed,
                            fuori_mappa=op.fuori_mappa,
                            sottosopra=getattr(op, 'sottosopra', False))
    os.makedirs(os.path.dirname(os.path.abspath(op.uscita)) or ".", exist_ok=True)
    primo = da == 0
    t0 = time.time()
    scritti = 0
    interrotto = False

    with ScrittoreMondo(op.uscita, imp, lato_blocchi=op.lato, altezza_blocchi=op.alt, crea=primo) as m:
        tav_ss = SS.Tavolozza(m)
        tav_mi = MI.Tavolozza(m) if piano.miniere else None
        tav_dg = DG.Tavolozza(m) if piano.dungeon else None
        tav_tr = TR.Tavolozza(m) if piano.torri else None
        tav_fz = FZ.Tavolozza(m) if piano.fortezze else None
        tav_cs = CS.Tavolozza(m) if piano.castelli_rovina else None
        tav_is = ISO.Tavolozza(m) if piano.isole else None
        tav_si = SI.Tavolozza(m) if piano.siti else None
        modello_staz = (SI.modello_stazione()
                        if any(x.tipo == "stazione" for x in piano.siti) else None)
        cat_staz = TM.Catalogo([modello_staz], m) if modello_staz is not None else None
        tav_fe = FE.blocchi_rotaia(m) if piano.ferrovia is not None else None
        sp_specchio = SP.Specchio(m, op.decadimento, op.seed) if op.sottosopra else None
        varchi = [s_ for s_ in piano.siti if s_.tipo == "varco"]
        sp_bio = (sp_specchio.biomi(None, B.BIOMI) if sp_specchio is not None and a.biomi is not None
                  else None)
        tav_av = AP.Tavolozza(m) if piano.avamposti else None
        cat_ar = TM.Catalogo(piano.arredi_modelli, m) if piano.arredi else None
        # Il cimitero e il portale da template (vedi avamposti.py e il
        # commento gemello in motore.pianifica): stesso meccanismo delle case
        # da template qualche riga sotto, un catalogo a parte per ciascuno
        # perche' sono un'altra cartella e un'altra scelta (una struttura
        # sola, non una per lotto).
        cartelle_cim = [c.strip() for c in op.templates_cimitero.split(";") if c.strip()]
        modelli_cim = (precaricati["cimiteri"] if precaricati is not None else
                       AP.carica_cimiteri(cartelle_cim, versione=op.versione)
                       if cartelle_cim and piano.avamposti else [])
        cat_cim = TM.Catalogo(modelli_cim, m) if modelli_cim else None
        aria_cim = m.id_aria if cat_cim is not None else 0
        basamento_cim = m.blocco("cobblestone") if cat_cim is not None else 0
        cartelle_portale = [c.strip() for c in op.templates_portale.split(";") if c.strip()]
        modelli_portale = (precaricati["portali"] if precaricati is not None else
                           AP.carica_portali(cartelle_portale, versione=op.versione)
                           if cartelle_portale and piano.avamposti else [])
        cat_portale = TM.Catalogo(modelli_portale, m) if modelli_portale else None
        aria_portale = m.id_aria if cat_portale is not None else 0
        basamento_portale = m.blocco("cobblestone") if cat_portale is not None else 0
        roccia = SG.TavolozzaRoccia(m, seed=op.seed)
        # Gli strati fanno parte della roccia, quindi il sottosuolo puo'
        # scavarli e sostituirli come farebbe con la pietra liscia.
        tav_ss.aggiungi_rocce(roccia.ids)
        mg = (precaricati or {}).get("mappe") or mappe_globali(op, a, piano)
        scarto_m, nuda_m, neve_m = mg["scarto"], mg["nuda"], mg["neve"]
        manto_m, piede_m, sponda_m = mg["manto"], mg["piede"], mg["sponda"]
        tav = V.Tavolozza(m) if piano.alberi is not None else None
        tav_ed = E.TavolozzaEdilizia(m) if (piano.edifici or piano.isolate) else None
        tav_ba = (BA.Tavolozza(m)
                  if (piano.edifici or piano.avamposti or piano.miniere) else None)

        # --- case da template ------------------------------------------
        # Il modello di ogni lotto lo ha deciso `pianifica()` (`piano.scelte`),
        # senza ripetizioni nel villaggio: qui si carica solo il catalogo, con
        # lo stesso ordine, perche' gli indici coincidano.
        if precaricati is not None:
            modelli, confini = precaricati["modelli"], precaricati["confini"]
        else:
            modelli, confini = _modelli_e_confini(op, piano)
        zone_g = ((zone_bottino(piano, confini, op.lato // 2, modelli) if piano.isolate else [])
                  + zone_mestieri(piano.edifici, op.lato // 2)
                  + [(i.x - op.lato // 2 - 3, i.z - op.lato // 2 - 3,
                      i.x - op.lato // 2 + 4, i.z - op.lato // 2 + 4, "isola")
                     for i in piano.isole])
        cat = TM.Catalogo(modelli, m) if modelli else None
        scelte: dict[int, tuple[int, int]] = piano.scelte if cat is not None else {}
        if cat is not None:
            st = TM.statistiche(modelli)
            avanza(0.0, f"{st['modelli']} template, {len(scelte)} case su "
                        f"{len(piano.edifici)}")

        # gli id del palette dei biomi si risolvono una volta sola, ma DOPO
        # l'apertura del livello: il palette appartiene al mondo, non a noi
        id_bioma = (np.array([m.bioma(n) for n in B.BIOMI], np.uint32)
                    if a.biomi is not None else None)
        tutti = list(m.chunk_coords())
        fino = len(tutti) if quanti <= 0 else min(da + quanti, len(tutti))
        lista = tutti[da:fino] if indici is None else [tutti[k] for k in indici]
        if da >= len(tutti):
            return {"chunk": 0, "totale": len(tutti), "restano": 0,
                    "secondi": 0.0, "interrotto": False}
        meta = op.lato // 2
        # i campi, in coordinate di GIOCO: i loro forzieri hanno il bottino di un
        # accampamento (vedi `bauli.trova`)
        campi_g = [(av.x - meta, av.z - meta, AP.RAGGIO_CAMPO + 1)
                   for av in piano.avamposti if av.tipo == "campo"]
        centri_g = [(c.x - meta, c.z - meta) for c in piano.citta]
        cripte_g = [(av.x - meta, av.z - meta, AP.RAGGIO_CIMITERO + 4)
                    for av in piano.avamposti if av.tipo == "cimitero"]
        caduta_m, parete_acqua_m, asse_ponte_m = mg["caduta"], mg["parete_acqua"], mg["asse_ponte"]
        n = max(1, len(lista))
        for i, (cx, cz) in enumerate(lista):
            if ferma is not None and ferma():
                interrotto = True
                break
            ox, oz = m.origine_chunk(cx, cz)
            sx, sz = ox + meta, oz + meta
            blocchi = blocchi_chunk(
                m, fetta(piano.h, sx, sz), fetta(a.cls, sx, sz),
                fetta(a.livello, sx, sz),
                fetta(piano.tipo_strada, sx, sz) if piano.tipo_strada is not None else None,
                fetta(piano.quota_strada, sx, sz) if piano.quota_strada is not None else None,
                fetta(a.lava, sx, sz), fetta(a.colata, sx, sz),
                muro_c=fetta(piano.muro, sx, sz) if piano.muro is not None else None,
                campi_c=fetta(piano.campi, sx, sz) if piano.campi is not None else None,
                ox=sx, oz=sz,
                roccia=roccia, scarto_c=fetta(scarto_m, sx, sz),
                nuda_c=fetta(nuda_m, sx, sz), neve_c=fetta(neve_m, sx, sz),
                manto_c=fetta(manto_m, sx, sz),
                piede_c=fetta(piede_m, sx, sz),
                biomi_c=(fetta(a.biomi, sx, sz) if a.biomi is not None else None),
                scarpata_c=(fetta(piano.scarpata, sx, sz)
                            if piano.scarpata is not None else None),
                sponda_c=fetta(sponda_m, sx, sz),
                caduta_c=fetta(caduta_m, sx, sz),
                parete_acqua_c=fetta(parete_acqua_m, sx, sz),
                asse_ponte_c=(fetta(asse_ponte_m, sx, sz) if asse_ponte_m is not None else None),
                campi_orlo_c=(fetta_orlo(piano.campi, sx, sz)
                             if piano.campi is not None else None),
                tipo_orlo_c=(fetta_orlo(piano.tipo_strada, sx, sz)
                            if piano.tipo_strada is not None else None),
                muro_orlo_c=(fetta_orlo(piano.muro, sx, sz, ORLO_VARCO)
                             if piano.muro is not None else None),
                piazze=[(c.piazza[0], c.piazza[1], c.raggio_piazza, c.forma)
                        for c in piano.citta])
            # Il sottosuolo si scava DOPO che `blocchi` ha gia' le strutture
            # in superficie (mura, strade, campi, case): le caverne devono
            # scavare nella roccia, non dentro una casa o sotto una strada
            # gia' posata - `protetto_c` e' quello che lo garantisce (vedi
            # il commento su `protetto` in `pianifica()`): senza, un
            # cunicolo puo' passare proprio sotto una cinta muraria e
            # lasciarla appesa sul vuoto.
            protetto_c = (fetta(piano.protetto, sx, sz)
                         if piano.protetto is not None else None)
            SS.posa(blocchi, tav_ss, fetta(piano.h, sx, sz), sx, sz, -64,
                    piano.caverne,
                    _dal_chunk(piano.indice_caverne, sx, sz),
                    seed=19, protetto_c=protetto_c)
            # Le miniere DOPO le caverne, per lo stesso motivo: scavano
            # anche loro, e i filoni lungo il percorso devono sostituire
            # pietra vera, non l'aria di un cunicolo che ha gia' scavato
            # nello stesso punto. Stessa protezione delle caverne: le
            # gallerie evitano di NASCERE in un insediamento (`evita` in
            # `miniere.pianifica`) ma possono comunque attraversarne uno.
            minerali_g: set = set()
            if tav_mi is not None:
                tav_mi.bauli.clear()
                MI.posa(blocchi, tav_mi, fetta(piano.h, sx, sz), sx, sz, -64,
                        piano.miniere,
                        _dal_chunk(piano.indice_miniere, sx, sz),
                        tav_ss.scavabile, seed=53, protetto_c=protetto_c)
                # i forzieri delle gallerie, in coordinate di GIOCO per `bauli.trova`
                minerali_g = {(x - meta, y, z - meta) for x, y, z in tav_mi.bauli}
            # Rovine con cripta, dopo caverne e miniere: scavano anche loro
            dungeon_g: dict = {}
            if tav_dg is not None:
                tav_dg.bauli.clear()
                DG.posa(blocchi, tav_dg, fetta(piano.h, sx, sz), ox, oz, -64,
                        piano.dungeon, _dal_chunk(piano.indice_dungeon, sx, sz), meta=meta)
                dungeon_g = {(x - meta, y, z - meta): tipo for x, y, z, tipo in tav_dg.bauli}
            if tav_tr is not None:
                tav_tr.bauli.clear()
                TR.posa(blocchi, tav_tr, fetta(piano.h, sx, sz), ox, oz, -64,
                        piano.torri, _dal_chunk(piano.indice_torri, sx, sz), meta=meta)
                dungeon_g.update({(x - meta, y, z - meta): tipo
                                  for x, y, z, tipo in tav_tr.bauli})
            if tav_fz is not None:
                tav_fz.bauli.clear()
                tav_fz.torre.bauli.clear()
                FZ.posa(blocchi, tav_fz, fetta(piano.h, sx, sz), ox, oz, -64,
                        piano.fortezze, _dal_chunk(piano.indice_fortezze, sx, sz), meta=meta)
                dungeon_g.update({(x - meta, y, z - meta): tipo
                                  for x, y, z, tipo in tav_fz.bauli + tav_fz.torre.bauli})
            if tav_is is not None:
                ISO.posa(blocchi, tav_is, fetta(piano.h, sx, sz), ox, oz, -64, piano.isole,
                        _dal_chunk(piano.indice_isole, sx, sz), meta=meta)
            if tav_si is not None:
                tav_si.bauli.clear()
                SI.posa(blocchi, tav_si, ox, oz, -64, piano.siti,
                        _dal_chunk(piano.indice_siti, sx, sz), meta=meta)
                if cat_staz is not None:
                    for i_s in _dal_chunk(piano.indice_siti, sx, sz):
                        if piano.siti[i_s].tipo == "stazione":
                            SI.posa_modello_stazione(blocchi, cat_staz, sx, sz, -64,
                                                     piano.siti[i_s], fetta(piano.h, sx, sz), m)
                dungeon_g.update({(x - meta, y, z - meta): tipo
                                  for x, y, z, tipo in tav_si.bauli})
            if tav_cs is not None:
                tav_cs.bauli.clear()
                CS.posa(blocchi, tav_cs, fetta(piano.h, sx, sz), ox, oz, -64,
                        piano.castelli_rovina, _dal_chunk(piano.indice_castelli_rovina, sx, sz),
                        meta=meta)
                dungeon_g.update({(x - meta, y, z - meta): tipo
                                  for x, y, z, tipo in tav_cs.bauli})
            # Accampamenti e cimiteri: SENZA `protetto_c` - a differenza
            # dello scavo delle caverne e delle miniere, qui non c'e' niente
            # da proteggere da questo disegno, ed e' proprio il loro stesso
            # ingombro (dentro `protetto`, vedi `pianifica()`) che ha appena
            # tenuto lontani i cunicoli sopra - la stessa ragione per cui
            # neanche `TM.costruisci()` (le case) lo controlla piu' sotto.
            if tav_av is not None:
                AP.posa(blocchi, tav_av, sx, sz, -64, piano.avamposti,
                       _dal_chunk(piano.indice_avamposti, sx, sz),
                       cat_cimitero=cat_cim, aria_cimitero=aria_cim,
                       basamento_cimitero=basamento_cim,
                       cat_portale=cat_portale, aria_portale=aria_portale,
                       basamento_portale=basamento_portale,
                       h_c=fetta(piano.h, sx, sz))
            if tav is not None:
                # Si disegnano anche gli alberi dei chunk vicini: uno piantato
                # a un blocco dal bordo sporge qui, e filtrando per centro
                # invece che per ingombro si otterrebbero alberi tagliati a
                # meta' lungo ogni linea di chunk.
                quali = V.alberi_vicini(piano.indice_alberi, sx // 16, sz // 16)
                if quali:
                    V.disegna(blocchi, -64, sx, sz, piano.alberi, quali, tav)
            _posa_costruzioni(blocchi, piano, sx, sz, modelli, cat, cat_ar,
                              tav_ed, scelte)
            bio_c = (id_bioma[fetta(a.biomi, sx, sz)]
                     if id_bioma is not None else None)
            if a.biomi is not None:
                NV.neve_sui_tetti(blocchi, m, fetta(a.biomi, sx, sz), ox, oz)
            # Bottino dei forzieri: si cerca il blocco DOPO che le case sono
            # gia' state piazzate (vedi `bauli.trova()` sul perche' non si
            # segue l'elenco degli edifici), quindi va qui, a valle di tutto
            # cio' che puo' scrivere un forziere.
            #
            # ATTENZIONE alle coordinate, lo stesso avviso di `EN.scrivi_regioni`
            # qualche riga sotto: `sx, sz` sono coordinate di MAPPA (0..lato,
            # quello che usano `fetta()` e la generazione), non di GIOCO. Un
            # `BlockEntity` pero' si inserisce con la posizione assoluta nel
            # mondo, quindi qui ci vuole `ox, oz` (l'angolo del chunk gia' in
            # coordinate di gioco, calcolato sopra) - con `sx, sz` il forziere
            # finiva spostato di `meta` blocchi da quello vero, su una cella
            # qualunque senza nessun blocco `chest`: in gioco restava sempre
            # vuoto, e il controllo con un mondo di un solo chunk non lo vedeva
            # perche' a lato=16 l'offset `meta` e' zero.
            bauli_c = (BA.trova(blocchi, tav_ba, ox, oz, -64, seed=71,
                                campi=campi_g, minerali=minerali_g,
                                cripte=cripte_g, centri=centri_g, dungeon=dungeon_g,
                                libri=piano.libri, libro_citta=piano.libro_citta,
                                oggetti=piano.oggetti_incarico, zone=zone_g)
                      if tav_ba is not None else None)
            if piano.cartelli:
                for c in piano.cartelli:
                    gx, gz = c.x - meta, c.z - meta
                    if not (ox <= gx < ox + 16 and oz <= gz < oz + 16):
                        continue
                    y = int(piano.h[c.z, c.x])
                    blocchi[gx - ox, y + 64, gz - oz] = m.blocco(
                        "sign", material="oak", rotation=str(c.rotazione))
                    bauli_c = (bauli_c or []) + [LU.entita_cartello(c, y, meta)]
            if piano.castelli_rovina:
                be_cs = CS.entita_blocco(piano.castelli_rovina, ox, oz, meta)
                if be_cs:
                    bauli_c = (bauli_c or []) + be_cs
            if piano.dungeon:
                spawner = DG.entita_blocco(piano.dungeon, ox, oz, meta)
                if spawner:
                    bauli_c = (bauli_c or []) + spawner
            if varchi:
                bauli_c = (bauli_c or []) + VA.entita_leggio(varchi, getattr(piano.saga, "leggio", None), ox, oz, meta)
            if tav_fe is not None:                 # per ultimi: niente puo' piu' sovrascrivere la linea
                FE.posa(blocchi, tav_fe, m.id_aria, ox, oz, -64, piano.ferrovia, ox >> 4, oz >> 4)
            m.scrivi_chunk(cx, cz, blocchi, biomi=bio_c, bauli=bauli_c)
            if sp_specchio is not None:
                # IL SOTTOSOPRA: gli stessi blocchi, con i materiali del Nether, nello stesso punto
                blocchi_n = sp_specchio.specchia(blocchi, SP.variante_chunk(cx, cz), cx, cz,
                                                  VA.impronta(varchi, ox, oz, meta) if varchi else None)
                for s_ in varchi:
                    SI.apri_varco(blocchi_n, s_, m, ox, oz, -64, meta)
                bio_n = sp_bio[fetta(a.biomi, sx, sz)] if a.biomi is not None else None
                be_n = [SP.specchia_be(copy.deepcopy(b_)) for b_ in (bauli_c or [])]
                m.scrivi_chunk(cx, cz, blocchi_n, biomi=bio_n, bauli=be_n, dimensione=NETHER)
            scritti += 1
            if i % 25 == 0 or i == n - 1:
                avanza((i + 1) / n, f"chunk {da + i + 1} di {len(tutti)}")

    if lavoratore:
        return {"chunk": scritti, "totale": len(tutti), "restano": 0,
                "secondi": time.time() - t0, "interrotto": interrotto, "lavoratore": True}
    restano = len(tutti) - (da + scritti)
    fuori = {"chunk": scritti, "totale": len(tutti), "restano": restano,
             "secondi": time.time() - t0, "interrotto": interrotto}

    if restano == 0 and not interrotto:
        passaggi_finali(op, piano, fuori)
    return fuori


def passaggi_finali(op: Opzioni, piano: Piano, fuori: dict) -> dict:
    """Cio' che si fa una volta sola, a mondo scritto: abitanti, bordo
    naturale, elenco dei luoghi, verifica del level.dat. Aggiorna e ritorna
    `fuori`. Lo usa anche `parallelo.scrivi_parallelo`."""
    from .livello_dat import verifica
    # Gli abitanti si scrivono ALLA FINE e da soli: `ScrittoreMondo` cancella
    # la cartella `entities/` a ogni chiusura, perche' amulet la scrive rotta.
    # Quella che mettiamo noi deve arrivare dopo l'ultima chiusura.
    if getattr(op, "dimensioni", False):
        from . import dimensioni as DM
        st_dim = DM.scrivi(op)
        fuori["dimensioni_md"] = st_dim.pop("md")
        fuori["dimensioni"] = st_dim

    if piano.abitanti:
        from dataclasses import replace as _replace

        from .livello_dat import ImpostazioniMondo as _Imp
        # ATTENZIONE alle coordinate. Tutta la pianificazione lavora in
        # coordinate di MAPPA (0..lato); il mondo e' centrato sull'origine,
        # quindi la coordinata di gioco e' la mappa meno mezzo lato. I blocchi
        # lo sanno perche' `scrivi` passa `ox=sx`; le entita' no, e la prima
        # versione le ha messe in regioni che nel mondo non esistono -
        # r.0.0/r.1.1 invece di r.-1.-1/r.0.0. Nessun errore, nessun avviso:
        # abitanti scritti in un angolo di mondo vuoto.
        meta = op.lato // 2
        in_gioco = [_replace(a, x=a.x - meta, z=a.z - meta)
                    for a in piano.abitanti]
        # Rete di sicurezza: ogni creatura si controlla sui blocchi VERI e si sposta
        # se e' nata in un muro o sotto terra (vedi `sicurezza.py`).
        in_gioco, sicure = SIC.rendi_sicure(op.uscita, in_gioco)
        fuori["creature_spostate"] = sicure
        if op.sottosopra:                           # le creature dello specchio (vedi `sottosopra.py`)
            from .livello_dat import ImpostazioniMondo as _Imp2
            EN.scrivi_regioni(op.uscita, SP.specchia_creature(in_gioco),
                              _Imp2(versione=op.versione).data_version, dimensione="the_nether")
        # `_Imp()` da solo darebbe sempre il DataVersion di 1.21.4 di
        # default, non quello scelto in `op.versione` - level.dat e le
        # entita' finirebbero con due DataVersion diversi.
        st = EN.scrivi_regioni(op.uscita, in_gioco,
                               _Imp(versione=op.versione).data_version)
        fuori["abitanti"] = st["abitanti"]

    if op.fuori_mappa == "naturale":
        # il terreno che il gioco genera oltre il bordo si raccorda al nostro
        fuori["sfumatura"] = SF.segna_bordo(op.uscita)

    if piano.luoghi:
        # l'elenco dei portali: senza, certi server ne costruiscono un secondo accanto (vedi `punti.py`)
        from . import punti as PU
        from .livello_dat import ImpostazioniMondo as _Imp3
        fuori["portali"] = PU.scrivi(op.uscita, piano.luoghi, _Imp3(versione=op.versione).data_version)

    if piano.mappe:
        from .livello_dat import ImpostazioniMondo
        fuori["mappe"] = MP.scrivi_tutte(
            op.uscita, piano.mappe, piano.cls, piano.h, piano.livello, op.lato // 2,
            ImpostazioniMondo(versione=op.versione).data_version,
            piano.edifici, piano.tipo_strada)

    if piano.luoghi:
        md, _ = LU.scrivi_elenco(piano.luoghi, op.uscita, op.nome if hasattr(op, "nome") else "",
                                 extra_md=(RA.sezione_elenco(piano.saga) if piano.saga is not None else "")
                                 + IC.sezione_elenco(piano.incarichi, piano.consegne) + CM.sezione_elenco(piano.commissioni)
                                 + fuori.get("dimensioni_md", ""))
        fuori["luoghi"] = md

    fuori["level_dat"] = "valido" if not verifica(
        os.path.join(op.uscita, "level.dat")) else "PROBLEMI"
    return fuori


# --------------------------------------------------------------------------
# Tutto insieme
# --------------------------------------------------------------------------

def genera(op: Opzioni, avanza: Avanzamento = _nulla,
           ferma: Callable[[], bool] | None = None) -> dict:
    """Analisi + pianificazione + scrittura, con un solo avanzamento 0..1.

    I pesi delle tre fasi sono misurati su Arda 832x832: l'analisi e la
    pianificazione insieme valgono circa un terzo del tempo, la scrittura il
    resto. Meglio una barra che mente poco che tre barre in fila.
    """
    def parziale(da: float, a_: float):
        return lambda f, t: avanza(da + (a_ - da) * max(0.0, min(1.0, f)), t)

    a = analizza(op, parziale(0.0, 0.20))
    piano = pianifica(op, a, parziale(0.20, 0.33))
    st = scrivi(op, a, piano, parziale(0.33, 1.0), ferma=ferma)
    st["note"] = a.note + piano.note
    st["quote"] = (int(piano.h.min()), int(piano.h.max()))
    st["terra_emersa"] = float((piano.h > LIVELLO_MARE).mean())
    return st


def con_uscita(op: Opzioni, cartella: str, nome: str) -> Opzioni:
    """Copia delle opzioni che punta a un altro mondo."""
    return replace(op, uscita=cartella, nome=nome)
