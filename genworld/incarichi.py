"""Incarichi: un committente per citta', con una missione verso un luogo d'avventura.

In ogni citta' vive un abitante con un nome (il committente). Per uno smeraldo vende un libro che racconta l'incarico;
chi gli porta l'oggetto della missione riceve la ricompensa. Quattro tipi, scelti dal luogo:

  uccidi   - il capo del luogo lascia cadere un sigillo (nella mano libera, probabilita' 1);
  recupera - una reliquia sta nel forziere del tesoro;
  salva    - la lettera di un prigioniero sta in un forziere del campo o della cella del castello;
  indaga   - gli appunti di chi c'e' stato prima stanno nel forziere.

Vicino alla citta' di partenza gli incarichi sono facili, lontano sono duri, e la paga segue il pericolo (`cimeli.py`).
Un tipo di luogo gia' dato a tanti costa di piu' a chi sceglie dopo: cosi' si gira per tutti.

L'oggetto ha un nome, una descrizione e un'etichetta `custom_data`: e' questa che il villager riconosce nello scambio,
quindi un lingotto d'oro qualunque non vale. Tutto e' deterministico sul seme. Le coordinate dei luoghi sono quelle di
GIOCO (mappa - meta), come in `luoghi.py`.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import cimeli as CI
from . import luoghi as LU
from . import nomi as NM

# cosa si chiede in ogni tipo di luogo (il castello, se non e' gia' il finale di una storia, puo' anche essere `salva`)
COSA = {"rovina": "recupera", "isola": "recupera", "labirinto": "recupera", "grotta": "recupera", "relitto": "recupera",
        "rovine_sommerse": "recupera", "piramide": "recupera", "tempio_giungla": "recupera", "accampamento": "salva",
        "segnale": "indaga", "stonehenge": "indaga"}
PESO_PERICOLO = 120              # quanti blocchi di strada vale un grado di pericolo fuori posto
PESO_TIPO = 40                   # e quanti ogni incarico gia' dato nello stesso tipo di luogo
CONSEGNE_IN_ARRIVO = 2           # lettere che un committente aspetta al massimo

# id dell'oggetto, titolo del libro, come si chiama l'oggetto
OGGETTO = {
    "uccidi": ("gold_ingot", "Sigillo {di_meta}"),
    "recupera": ("amethyst_shard", "Reliquia {di_meta}"),
    "salva": ("paper", "Lettera del prigioniero {di_meta}"),
    "indaga": ("paper", "Appunti trovati {a_meta}"),
}


@dataclass
class Incarico:
    uid: str
    tipo: str                       # uccidi | recupera | salva | indaga
    citta: str
    committente: str
    x: int                          # dove sta il committente (gioco)
    z: int
    meta: str                       # nome del luogo
    meta_tipo: str
    mx: int                         # dove sta il luogo (gioco)
    mz: int
    oggetto: dict                   # {"id", "nome", "lore", "uid"}
    ricompensa: tuple               # (id, quanti)
    chiave: tuple = ()              # uccidi: (x, z) di mappa del capo; altri: (x, y, z) di gioco
    pagine: tuple = ()


def _spec(tipo: str, uid: str, meta: str, citta: str) -> dict:
    id_, titolo = OGGETTO[tipo]
    lore = {"uccidi": [f"Strappato al signore {NM.con('di', meta)}.", f"Portalo a chi lo attende a {citta}."],
            "recupera": [f"Custodita {NM.con('a', meta)}.", f"La aspettano a {citta}."],
            "salva": [f"Scritta in fretta, {NM.con('a', meta)}.", f"Va consegnata a {citta}."],
            "indaga": [f"Chi li ha scritti e' passato {NM.con('da', meta)}.", f"Li vogliono leggere a {citta}."]}[tipo]
    return {"id": id_, "nome": titolo.format(di_meta=NM.con("di", meta), a_meta=NM.con("a", meta))[:60], "lore": lore, "uid": uid}


def _pagine(tipo: str, nome: str, citta: str, l: LU.Luogo, qui: LU.Luogo, ogg: str) -> tuple:
    dove = f"{NM.con('', l.nome)}, {LU._passi(qui, l)} da {citta}."
    corpo = {
        "uccidi": (f"Il signore {NM.con('di', l.nome)} tiene in ostaggio la nostra pace.",
                   f"Portami '{ogg}': lo porta addosso. Ti paghero' bene."),
        "recupera": (f"{NM.maiuscola(NM.con('a', l.nome))} giace qualcosa che ci appartiene.",
                     f"Riportami '{ogg}' dal forziere del tesoro."),
        "salva": (f"Un nostro uomo e' prigioniero {NM.con('a', l.nome)}.",
                  f"Cercalo e portami '{ogg}': la sua lettera dira' dove e' stato venduto."),
        "indaga": (f"Chi passa {NM.con('da', l.nome)} racconta cose che non tornano.",
                   f"Guarda nel forziere e portami '{ogg}': voglio leggere con i miei occhi."),
    }[tipo]
    return (f"{nome}, {citta}.", f"Il luogo e' {dove}", *corpo, CI.avviso(l), "La ricompensa e' tua alla consegna.")


def pianifica(citta: list, luoghi: list, strutture: dict, meta: int, seed: int = 0,
              esclusi: set | frozenset = frozenset(), nomi: set | None = None) -> list[Incarico]:
    """`citta`: oggetti Citta (x, z di mappa); `luoghi`: la lista di `LU.raccogli`, col pericolo gia' misurato;
    `strutture`: {(tipo, x, z): (chiave_capo | None, forziere | None)} dove tipo/x/z sono quelli del Luogo (coordinate
    di gioco); `esclusi`: le chiavi dei luoghi gia' presi dalle storie. Un luogo serve a un incarico solo; se i luoghi
    finiscono, le citta' piu' lontane restano senza."""
    rng = np.random.default_rng(seed + 5454)
    nomi = set() if nomi is None else nomi
    liberi = [l for l in luoghi if l.tipo in LU.TIPI_AVVENTURA and (l.tipo, l.x, l.z) in strutture
              and (l.tipo, l.x, l.z) not in esclusi]
    cl = {(l.x, l.z): l for l in luoghi if l.tipo == "citta"}
    partenza = LU.citta_di_partenza(luoghi)
    giro = [(c, cl[(c.x - meta, c.z - meta)]) for c in citta if (c.x - meta, c.z - meta) in cl]
    giro.sort(key=lambda v: (LU.distanza(partenza, v[1]), v[1].x, v[1].z))       # chi e' vicino sceglie per primo
    lontano = max([LU.distanza(partenza, q) for _, q in giro] or [1]) or 1
    dati: dict = {}
    fuori: list[Incarico] = []
    for c, qui in giro:
        if not liberi:
            break
        atteso = 1 + (CI.MASSIMO - 1) * LU.distanza(partenza, qui) / lontano
        l = min(liberi, key=lambda m: (LU.distanza(qui, m) + PESO_PERICOLO * abs(max(1, m.pericolo) - atteso)
                                       + PESO_TIPO * dati.get(m.tipo, 0), m.x, m.z))
        liberi.remove(l)
        dati[l.tipo] = dati.get(l.tipo, 0) + 1
        capo, forziere = strutture[(l.tipo, l.x, l.z)]
        tipo = COSA.get(l.tipo, "uccidi")
        if l.tipo == "castello" and forziere is not None and rng.random() < 0.5:
            tipo = "salva"
        uid = f"inc{len(fuori) + 1}_{abs(c.x * 31 + c.z) % 9973}"
        spec = _spec(tipo, uid, l.nome, qui.nome)
        nome = NM.notabile(rng, nomi)
        chiave = capo if tipo == "uccidi" else forziere
        fuori.append(Incarico(
            uid=uid, tipo=tipo, citta=qui.nome, committente=nome, x=qui.x, z=qui.z, meta=l.nome, meta_tipo=l.tipo,
            mx=l.x, mz=l.z, oggetto=spec, ricompensa=CI.premio(max(1, l.pericolo), LU.distanza(qui, l)),
            chiave=tuple(chiave) if chiave else (), pagine=_pagine(tipo, nome, qui.nome, l, qui, spec["nome"])))
    return fuori


def trofei(incarichi: list[Incarico]) -> dict:
    """{(x, z) di MAPPA del capo: oggetto}: per `combattenti(..., trofei=)`."""
    return {i.chiave: i.oggetto for i in incarichi if i.tipo == "uccidi" and len(i.chiave) == 2}


def oggetti_forziere(incarichi: list[Incarico]) -> dict:
    """{(x, y, z) di GIOCO del forziere: [oggetto]}: per `bauli.trova(..., oggetti=)`."""
    fuori: dict = {}
    for i in incarichi:
        if i.tipo != "uccidi" and len(i.chiave) == 3:
            fuori.setdefault(i.chiave, []).append(i.oggetto)
    return fuori


def offerte(i: Incarico) -> tuple:
    """I due scambi del committente: il libro e la consegna."""
    libro = {"compra": ("emerald", 1),
             "vende": ("written_book", 1, {"written_book_content": {
                 "title": {"raw": f"Incarico: {i.meta}"[:32]}, "author": i.committente,
                 "pages": [{"raw": p} for p in i.pagine]}}),
             "usi": 1}
    consegna = {"compra": (i.oggetto["id"], 1, {"custom_data": {"incarico": i.uid}}),
                "vende": (i.ricompensa[0], i.ricompensa[1], None),
                "usi": 1}
    return (libro, consegna)


def consegne(incarichi: list[Incarico], luoghi: list, seed: int = 0) -> dict:
    """Le CONSEGNE: una lettera sigillata da portare dal committente di una citta' a
    quello di un'altra (la piu' vicina che ne aspetta meno di due). Il primo la da' per uno
    smeraldo (un pegno), il secondo la prende e paga: piu' la strada e' lunga, piu'
    paga. Ritorna {nome del committente: (scambi da aggiungere,)} e la lista delle
    consegne (dict con da, a, uid, ricompensa)."""
    per_nome: dict[str, list] = {}
    elenco: list[dict] = []
    in_arrivo: dict[str, int] = {}
    for n, a in enumerate(incarichi):
        altri = [b for b in incarichi
                 if b is not a and in_arrivo.get(b.committente, 0) < CONSEGNE_IN_ARRIVO]
        if not altri:
            continue
        la = LU.Luogo(a.citta, "citta", a.x, a.z)
        b = min(altri, key=lambda q: LU.distanza(la, LU.Luogo(q.citta, "citta", q.x, q.z)))
        in_arrivo[b.committente] = in_arrivo.get(b.committente, 0) + 1
        dist = LU.distanza(la, LU.Luogo(b.citta, "citta", b.x, b.z))
        uid = f"cons{n + 1}_{abs(a.x * 17 + a.z) % 9973}"
        ricompensa = min(40, 8 + dist // 25)
        passi = LU._passi(la, LU.Luogo(b.citta, "citta", b.x, b.z))
        lettera = {"id": "paper", "nome": f"Lettera sigillata per {b.committente}"[:48],
                   "lore": [f"Da consegnare a {b.committente}, {b.citta}: {passi}.",
                            f"Affidata da {a.committente}, {a.citta}."], "uid": uid}
        from .bauli import componenti_oggetto
        per_nome.setdefault(a.committente, []).append({
            "compra": ("emerald", 1), "vende": ("paper", 1, componenti_oggetto(lettera)), "usi": 1})
        per_nome.setdefault(b.committente, []).append({
            "compra": ("paper", 1, {"custom_data": {"incarico": uid}}),
            "vende": ("emerald", ricompensa, None), "usi": 1})
        elenco.append({"da": a.committente, "citta_da": a.citta, "a": b.committente,
                       "citta_a": b.citta, "uid": uid, "ricompensa": ricompensa, "distanza": dist})
    return {k: tuple(v) for k, v in per_nome.items()}, elenco


def aggiungi_consegne(committenti: list, per_nome: dict) -> list:
    """I committenti con gli scambi delle consegne aggiunti."""
    import dataclasses
    return [dataclasses.replace(c, offerte=tuple(c.offerte) + per_nome.get(c.nome, ()))
            for c in committenti]


def posto_in_piazza(strade, piazza: tuple, occupati: set) -> tuple | None:
    """Una cella di strada (x, z) a 4-9 blocchi dalla piazza (z, x), lontana almeno due da chi c'e' gia'; se li' e' pieno
    si guarda piu' largo, fino a 18. La aggiunge a `occupati`."""
    H, W = strade.shape
    pz, px = piazza
    r = 18
    z0, z1, x0, x1 = max(0, pz - r), min(H, pz + r + 1), max(0, px - r), min(W, px + r + 1)
    zz, xx = np.nonzero(strade[z0:z1, x0:x1] > 0)
    zz, xx = zz + z0, xx + x0
    d = (zz - pz) ** 2 + (xx - px) ** 2
    # prima l'anello comodo (dal suo mezzo), poi il resto dal piu' vicino all'anello
    for k in np.argsort(np.abs(np.sqrt(d) - 6.5), kind="stable"):
        x, z = int(xx[k]), int(zz[k])
        if all((x + dx, z + dz) not in occupati for dx in (-1, 0, 1) for dz in (-1, 0, 1)):
            occupati.add((x, z))
            return x, z
    return None


def abitanti(incarichi: list[Incarico], strade, altezze, citta: list, meta: int, seed: int = 0,
             occupati: set | None = None) -> list:
    """Un committente per incarico, in piazza. `strade`: array (tipo_strada) o None; `altezze`: h; `occupati`: le celle
    gia' prese (si aggiorna). Coordinate di mappa."""
    from .entita import Abitante
    fuori = []
    if strade is None:
        return fuori
    occupati = set() if occupati is None else occupati
    per_posto = {(c.x - meta, c.z - meta): c for c in citta}
    for n, i in enumerate(incarichi):
        c = per_posto.get((i.x, i.z))
        p = posto_in_piazza(strade, c.piazza, occupati) if c is not None else None
        if p is None:
            continue
        x, z = p
        fuori.append(Abitante(x=x + 0.5, y=float(altezze[z, x]), z=z + 0.5, mestiere="cartografo",
                              livello=5, seme=(seed * 7919 + n * 104729 + 17) & 0x7FFFFFFF, nome=i.committente,
                              offerte=offerte(i)))
    return fuori


def sezione_elenco(incarichi: list[Incarico], consegne_: list | None = None) -> str:
    """Il testo per `luoghi.md`: per chi vuole sapere cosa c'e' da fare."""
    if not incarichi:
        return ""
    righe = ["", "## Incarichi", ""]
    for i in incarichi:
        righe.append(f"- **{i.committente}** ({i.citta}, {i.x}, {i.z}): {i.tipo} a {i.meta} "
                     f"({i.mx}, {i.mz}) - oggetto «{i.oggetto['nome']}», "
                     f"ricompensa {i.ricompensa[1]} {i.ricompensa[0]}")
    if consegne_:
        righe += ["", "### Consegne", ""]
        for c in consegne_:
            righe.append(f"- **{c['da']}** ({c['citta_da']}) -> **{c['a']}** ({c['citta_a']}): "
                         f"una lettera sigillata, {c['distanza']} blocchi, ricompensa {c['ricompensa']} smeraldi")
    return "\n".join(righe) + "\n"
