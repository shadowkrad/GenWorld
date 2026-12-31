"""Quanto e' pericoloso un luogo, e cosa lascia il suo capo.

Il pericolo va da 1 a 5: dipende dal tipo di luogo e da quanto e' lontano dalla citta' di partenza, cosi' chi comincia
trova vicino le imprese facili e lontano quelle dure. Lo usano gli incarichi (a chi darli e quanto pagarli), le storie
(che crescono di tappa in tappa), i libri (che avvertono) e i capi, che piu' il posto e' pericoloso piu' hanno vita.

Ogni capo porta un CIMELIO: un'arma o un oggetto col suo nome, che cade sempre. Fino alla v6 un capo lasciava ferro o
diamante qualunque, e l'arena col devastatore pagava meno di un forziere senza guardie su un'isola."""

from __future__ import annotations

import dataclasses

from . import luoghi as LU
from .nomi import di

# il pericolo di ogni tipo, prima di contare la distanza
BASE = {"isola": 1, "labirinto": 1, "segnale": 1, "stonehenge": 1, "grotta": 2, "strega": 2, "rovina": 2,
        "accampamento": 2, "relitto": 2, "rovine_sommerse": 2, "torre": 3, "piramide": 3, "tempio_giungla": 3,
        "arena": 4, "sommersa": 4, "fortezza": 4, "castello": 5}
MASSIMO = 5
VITA = {1: 40.0, 2: 50.0, 3: 60.0, 4: 100.0, 5: 140.0}
VITA_RE = 220.0                       # il re dell'ultima impresa (vedi `storie.py`)
RAGGIO_CAPO = 45                      # un capo sta entro tanto dal centro del suo luogo

CONSIGLIO = {
    "isola": "Serve una barca, e una pala per scavare sotto la croce.",
    "labirinto": "Segna la strada con le torce, o girerai in tondo.",
    "segnale": "Un balestriere tiene la cima: sali al riparo.",
    "stonehenge": "Cerca la camera nascosta sotto le pietre.",
    "grotta": "Porta torce e latte: i ragni sono velenosi.",
    "strega": "Tieni il latte a portata di mano: lancia veleni.",
    "rovina": "Scendi con le torce e guarda dove metti i piedi.",
    "accampamento": "Sono in tanti: meglio arrivare di notte e colpire con l'arco.",
    "relitto": "Serve respirare sott'acqua: porta una pozione.",
    "rovine_sommerse": "Serve respirare sott'acqua: porta una pozione.",
    "torre": "Il capo sta in cima, e ogni piano ha la sua guardia.",
    "piramide": "Attento alla piastra davanti al tesoro.",
    "tempio_giungla": "I muri tirano frecce: cerca le leve.",
    "arena": "Il Devastatore carica: tieni le colonne fra te e lui.",
    "sommersa": "Serve respirare a lungo sott'acqua, e un buon tridente.",
    "fortezza": "Ferro o meglio addosso, scudo al braccio, e cibo in abbondanza.",
    "castello": "Diamante, pozioni e molta calma: sotto il castello c'e' una cripta.",
}


def misura(luoghi: list) -> None:
    """Scrive `pericolo` su ogni luogo d'avventura."""
    citta = [l for l in luoghi if l.tipo == "citta"]
    mete = [l for l in luoghi if l.tipo in BASE]
    if not mete:
        return
    da = LU.citta_di_partenza(luoghi) if citta else LU.Luogo("", "", 0, 0)
    dist = [LU.distanza(da, l) for l in mete]
    lontano = max(max(dist), 1)
    for l, d in zip(mete, dist):
        p = BASE[l.tipo] + (1 if d > 0.6 * lontano else -1 if d < 0.2 * lontano else 0)
        l.pericolo = max(1, min(MASSIMO, p))


def avviso(l) -> str:
    """Una pagina di libro: quanto e' pericoloso e come prepararsi."""
    return f"Pericolo: {l.pericolo} su {MASSIMO}. {CONSIGLIO.get(l.tipo, 'Porta cibo, torce e una buona lama.')}"


def premio(pericolo: int, dist: int) -> tuple:
    """(oggetto, quanti) per chi porta a termine un incarico: conta il rischio, poi la strada."""
    p = max(1, min(MASSIMO, pericolo))
    if p <= 2:
        return ("emerald", {1: 8, 2: 14}[p] + min(6, dist // 100))
    return ("diamond", {3: 4, 4: 8, 5: 14}[p] + min(2, dist // 500))


# --------------------------------------------------------------------------
# I cimeli
# --------------------------------------------------------------------------

def _incanti(**liv) -> dict:
    return {"enchantments": {f"minecraft:{k}": v for k, v in liv.items() if v > 0}}


def cimelio(specie: str, nome: str, pericolo: int, re: bool = False) -> dict:
    """L'oggetto unico di un capo: {"id", "nome", "lore", "componenti"}. La forza cresce col pericolo."""
    p = max(1, min(MASSIMO, pericolo))
    mat = "netherite" if re else "diamond" if p >= 4 else "iron"
    lama = 1 + p if p < 5 else 5                                # 2, 3, 4, 5, 5
    lama = min(5, lama)
    if specie in ("scheletro", "predone"):
        id_, cosa, comp = "bow", "Arco", _incanti(power=lama, punch=p // 3, flame=1 if p >= 4 else 0, unbreaking=3)
    elif specie == "vindicatore":
        id_, cosa, comp = f"{mat}_axe", "Ascia", _incanti(sharpness=lama, efficiency=p, unbreaking=3)
    elif specie == "evocatore":
        id_, cosa, comp = "enchanted_book", "Grimorio", {"stored_enchantments": {
            "minecraft:mending": 1, "minecraft:protection": min(4, p)}}
    elif specie == "strega":
        id_, cosa, comp = "enchanted_book", "Ricettario", {"stored_enchantments": {
            "minecraft:feather_falling": min(4, 1 + p), "minecraft:respiration": min(3, p)}}
    elif specie == "devastatore":
        id_, cosa, comp = f"{mat}_leggings", "Gambali", _incanti(protection=min(4, p), unbreaking=3)
    elif specie in ("guardiano_anziano", "annegato"):
        id_, cosa, comp = "trident", "Tridente", _incanti(impaling=lama, loyalty=min(3, p), unbreaking=3)
    else:
        id_, cosa, comp = f"{mat}_sword", "Spada", _incanti(sharpness=lama, looting=p // 2, unbreaking=3)
    if re:
        comp["enchantments"]["minecraft:mending"] = 1
    return {"id": id_, "nome": f"{cosa} {di(nome)}"[:60],
            "lore": ["Ne esiste una sola.", f"Strappata a {nome}."[:60]], "componenti": comp}


def arma_capi(creature: list, luoghi: list, meta: int, re_: tuple | None = None) -> list:
    """Ai capi del mondo di sopra (coordinate di MAPPA) vita secondo il pericolo del loro luogo e il cimelio.
    `re_`: (x, z) di gioco del castello dell'ultima impresa: il suo signore e' piu' forte di tutti."""
    from .castello import CUSTODE_CAVEAU
    from .torri import Combattente
    mete = [l for l in luoghi if l.tipo in BASE]
    fuori = []
    for c in creature:
        if isinstance(c, Combattente) and c.capo and mete and c.nome != CUSTODE_CAVEAU:
            x, z = c.x - meta, c.z - meta
            l = min(mete, key=lambda m: (m.x - x) ** 2 + (m.z - z) ** 2)
            if (l.x - x) ** 2 + (l.z - z) ** 2 <= RAGGIO_CAPO ** 2:
                e_re = re_ is not None and (l.x, l.z) == tuple(re_)
                c = dataclasses.replace(c, livello=1 if l.pericolo >= 4 else 0,
                                        vita=VITA_RE if e_re else VITA[max(1, l.pericolo)],
                                        cimelio=cimelio(c.specie, c.nome, l.pericolo, re=e_re))
        fuori.append(c)
    return fuori
