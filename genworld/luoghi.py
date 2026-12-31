"""Luoghi con nome, cartelli ed elenco (#7, #8).

Ogni luogo generato (citta', miniera, rovina, torre, accampamento, cimitero,
portale...) ha un nome, che nel mondo non si ripete. I nomi finiscono in due posti:

* **cartelli** davanti alle rovine, alle torri e alle miniere;
* un **elenco** (`luoghi.md` e `luoghi.json`) accanto al mondo, con le coordinate
  e il pericolo (`cimeli.misura`): e' la mappa dell'avventura per chi gioca (e per
  chi prova il mondo).

Le storie che portano da un luogo all'altro stanno in `storie.py`.
Tutto in coordinate di GIOCO (la mappa meno mezzo lato).
"""
from __future__ import annotations

import json
import math
import os
from dataclasses import dataclass, field

import numpy as np

from . import nomi as NM

CITTA = ("Monteverde", "Valdargento", "Pontealto", "Portobruno", "Roccaserena",
         "Colledoro", "Fontenera", "Borgochiaro", "Villabianca", "Casalpino",
         "Rivabella", "Selvascura", "Campolupo", "Altamarea", "Pietrafonda",
         "Granvalle", "Sorgenera", "Mirabruna", "Cerchiodoro", "Altopasso")
MINIERE = ("Miniera del Corvo", "Miniera dell'Eco", "Miniera della Lanterna",
           "Miniera di Ferrovecchio", "Miniera del Nano Muto", "Miniera Profonda",
           "Miniera dei Tre Pozzi", "Miniera di Pietrabuia", "Miniera del Rame Verde",
           "Miniera dell'Ultima Vena", "Miniera del Lupo", "Miniera del Re Cieco",
           "Miniera del Fumo", "Miniera dell'Argento Nero", "Miniera del Carbone",
           "Miniera del Cristallo", "Miniera del Vento", "Miniera del Gufo",
           "Miniera della Pioggia", "Miniera del Sale", "Miniera del Sole Spento",
           "Miniera di Roccaforte", "Miniera dei Ciottoli", "Miniera dell'Orso",
           "Miniera della Volpe Rossa", "Miniera dei Sospiri", "Miniera del Falco",
           "Miniera della Luna Cava", "Miniera del Ghiaccio", "Miniera di Valpiombo",
           "Miniera del Cinghiale", "Miniera dello Stagno", "Miniera della Brace",
           "Miniera dell'Eremita", "Miniera dei Due Fratelli", "Miniera del Salice")
ROVINE = ("Cripta di Mortelia", "Cripta dei Sussurri", "Cripta di Orrenda",
          "Tomba del Re Smarrito", "Cripta della Veglia", "Rovine di Altomuro",
          "Cripta dell'Osso", "Sepolcro dei Cento", "Cripta di Valdoscura")
ACCAMPAMENTI = ("Campo dei Predoni", "Accampamento del Lupo", "Campo dei Senzanome",
                "Bivacco dell'Esule", "Campo del Corvo", "Accampamento delle Ceneri")
CIMITERI = ("Cimitero degli Impiccati", "Camposanto dei Dimenticati", "Cimitero di Valdoro",
            "Giardino dei Pianti", "Cimitero del Silenzio")
ISOLE = ("Isola del Corvo Bianco", "Isola dei Naufraghi", "Scoglio del Capitano",
         "Isola della Croce Rossa", "Isola di Sabbia Nera", "Isolotto del Pirata Muto",
         "Isola delle Due Palme", "Secca del Tesoro")
PORTALI = ("Portale Antico", "Il Varco Spezzato", "Portale delle Ceneri", "Arco del Confine")

TIPI_AVVENTURA = ("rovina", "torre", "fortezza", "castello", "isola", "strega", "sommersa", "arena", "labirinto",
                  "grotta", "accampamento", "segnale", "stonehenge", "relitto", "rovine_sommerse", "piramide",
                  "tempio_giungla")

# otto direzioni, a partire da est, in senso orario guardando la mappa dall'alto
# (+x est, +z sud)
DIREZIONI = ("est", "sud-est", "sud", "sud-ovest", "ovest", "nord-ovest", "nord", "nord-est")


@dataclass
class Luogo:
    nome: str
    tipo: str          # citta, miniera, rovina, torre, accampamento, cimitero, portale
    x: int             # coordinate di gioco
    z: int
    y: int = 0
    nota: str = ""
    pericolo: int = 0  # da 1 a 5 per i luoghi d'avventura (vedi `cimeli.misura`)


@dataclass
class Cartello:
    x: int             # coordinate di MAPPA
    z: int
    rotazione: int     # 0..15 come nel gioco
    righe: tuple


def direzione(dx: float, dz: float) -> str:
    """Il punto cardinale (italiano) di uno spostamento (dx, dz)."""
    ang = math.degrees(math.atan2(dz, dx)) % 360       # 0 = est, 90 = sud
    return DIREZIONI[int(((ang + 22.5) % 360) // 45)]


def distanza(a: Luogo, b: Luogo) -> int:
    return int(round(math.hypot(a.x - b.x, a.z - b.z)))


def citta_di_partenza(luoghi: list[Luogo]) -> Luogo | None:
    """La citta' piu' vicina al centro del mondo: li' comincia il gioco."""
    citta = [l for l in luoghi if l.tipo == "citta"]
    return min(citta, key=lambda c: (c.x ** 2 + c.z ** 2, c.x, c.z)) if citta else None


def raccogli(citta: list, miniere: list, dungeon: list, torri: list, avamposti: list,
             meta: int, seed: int = 0, fortezze: list | None = None,
             castelli: list | None = None, isole: list | None = None,
             nomi_citta: dict | None = None, nomi: set | None = None) -> list[Luogo]:
    """Dà un nome a ogni luogo e lo mette in coordinate di gioco. `nomi`: quelli gia' presi in questo mondo."""
    rng = np.random.default_rng(seed + 8888)
    usati = set() if nomi is None else nomi
    usati.update((nomi_citta or {}).values())
    fuori: list[Luogo] = []
    for c in citta:
        nome_c = (nomi_citta or {}).get((c.x, c.z))
        if nome_c is None:
            nome_c = NM.citta(rng, usati, CITTA)
        fuori.append(Luogo(nome_c, "citta", c.x - meta, c.z - meta,
                           nota=f"raggio {c.raggio}" + (", murata" if c.murata else "")
                           + (f", {c.forma}" if getattr(c, "forma", "quadrato") != "quadrato" else "")))
    for mn in miniere:
        fuori.append(Luogo(NM.luogo("miniera", rng, usati, MINIERE), "miniera", mn.x - meta, mn.z - meta,
                           mn.y_superficie))
    for d in dungeon:
        fuori.append(Luogo(NM.luogo("rovina", rng, usati, ROVINE), "rovina", d.x - meta, d.z - meta, d.ys,
                           nota=f"cripta con {d.mob}"))
    for t in torri:
        mago = getattr(t, "specie", "") == "evocatore"
        fuori.append(Luogo(f"Torre del Mago {t.nome}" if mago else f"Torre {NM.di(t.nome)}", "torre",
                           t.x - meta, t.z - meta, t.ys,
                           nota=(f"mago: {t.nome}, con guardie streghe" if mago else f"capo: {t.nome}")))
    for fz in fortezze or []:
        fuori.append(Luogo(f"Fortezza {NM.di(fz.nome)}", "fortezza", fz.x - meta, fz.z - meta, fz.ys,
                           nota=f"capo: {fz.nome}"))
    for cs in castelli or []:
        fuori.append(Luogo(cs.nome, "castello", cs.x - meta, cs.z - meta, cs.ys,
                           nota=f"in rovina, signore: {cs.capo}"))
    for isl in isole or []:
        fuori.append(Luogo(NM.luogo("isola", rng, usati, ISOLE), "isola", isl.x - meta, isl.z - meta, isl.cima,
                           nota="una croce rossa sulla sabbia: il forziere e' sotto"))
    for av in avamposti:
        tab = {"campo": ("accampamento", ACCAMPAMENTI), "cimitero": ("cimitero", CIMITERI),
               "portale": ("portale", PORTALI)}[av.tipo]
        fuori.append(Luogo(NM.luogo(tab[0], rng, usati, tab[1]), tab[0], av.x - meta, av.z - meta, av.y))
    return fuori


# --------------------------------------------------------------------------
# Elenco
# --------------------------------------------------------------------------

def scrivi_elenco(luoghi: list[Luogo], cartella: str, nome_mondo: str = "",
                  extra_md: str = "") -> tuple[str, str]:
    """Scrive `luoghi.md` e `luoghi.json` in `cartella`. Ritorna i due percorsi."""
    os.makedirs(cartella, exist_ok=True)
    ordine = ("citta", "torre", "fortezza", "castello", "isola", "rovina", "miniera", "accampamento", "cimitero", "portale",
              "strega", "sommersa", "segnale", "labirinto", "arena", "santuario", "grotta", "pesca",
              "radura", "mulino", "museo", "casa_albero", "casa_fungo", "piramide", "tempio_giungla", "relitto", "rovine_sommerse", "stonehenge", "fattoria", "maniero", "varco")
    titoli = {"strega": "Capanne di streghe", "sommersa": "Rovine sommerse",
              "segnale": "Torri di segnalazione", "labirinto": "Labirinti di siepi",
              "arena": "Arene", "santuario": "Santuari dei pellegrini", "grotta": "Grotte di cristalli",
              "pesca": "Capanni di pescatori", "radura": "Radure di funghi", "mulino": "Mulini a vento",
              "museo": "Musei", "casa_albero": "Case sull'albero", "casa_fungo": "Case fungo", "piramide": "Piramidi", "stonehenge": "Cerchi megalitici", "relitto": "Relitti", "rovine_sommerse": "Rovine archeologiche sommerse", "tempio_giungla": "Templi della giungla", "fattoria": "Fattorie", "maniero": "Manieri rurali", "citta": "Citta'", "torre": "Torri con un capo", "fortezza": "Fortezze",
              "castello": "Castelli in rovina", "isola": "Isole del tesoro", "rovina": "Rovine con cripta",
              "miniera": "Miniere", "accampamento": "Accampamenti", "cimitero": "Cimiteri",
              "portale": "Portali", "varco": "Il Varco"}
    righe = [f"# Luoghi{(' di ' + nome_mondo) if nome_mondo else ''}", "",
             "Coordinate di gioco (x, z). Per andarci: `/tp @s x ~ z` in creativa.", ""]
    for tipo in ordine:
        del_tipo = sorted((l for l in luoghi if l.tipo == tipo), key=lambda l: l.nome)
        if not del_tipo:
            continue
        righe += [f"## {titoli[tipo]}", ""]
        for l in del_tipo:
            extra = (f" - {l.nota}" if l.nota else "") + (f" - pericolo {l.pericolo} su 5" if l.pericolo else "")
            y = f", y={l.y}" if l.y else ""
            righe.append(f"- **{l.nome}**: x={l.x}, z={l.z}{y}{extra}")
        righe.append("")
    md = os.path.join(cartella, "luoghi.md")
    with open(md, "w", encoding="utf-8") as f:
        f.write("\n".join(righe) + extra_md)
    js = os.path.join(cartella, "luoghi.json")
    with open(js, "w", encoding="utf-8") as f:
        json.dump([l.__dict__ for l in luoghi], f, ensure_ascii=False, indent=1)
    return md, js


# --------------------------------------------------------------------------
# Libri (le storie stanno in `storie.py`)
# --------------------------------------------------------------------------

@dataclass
class Libro:
    titolo: str
    autore: str
    pagine: tuple


def _passi(a: Luogo, b: Luogo) -> str:
    d = distanza(a, b)
    approx = int(round(d / 10.0)) * 10
    return f"a circa {approx} passi a {direzione(b.x - a.x, b.z - a.z)}"


def libro_di_bottega(qui: Luogo, a: Luogo, mestiere: str = "mercante") -> Libro:
    """Cio' che un bottegaio racconta a chi paga: dove sta un luogo d'avventura."""
    return Libro(
        f"Voci di {qui.nome}"[:32] if qui.nome else "Voci di bottega", f"Un {mestiere}",
        (f"Chi passa di qui racconta di un posto chiamato {a.nome}, {_passi(qui, a)} da questa bottega.",
         _avviso(a)))


def _avviso(l: Luogo) -> str:
    from .cimeli import avviso
    return avviso(l) if l.pericolo else "Porta cibo, una buona lama e delle torce."


def offerte_bottega(abitanti: list, luoghi: list[Luogo], meta: int) -> list:
    """Ai cartografi e ai librai che stanno in citta' si aggiunge uno scambio:
    5 smeraldi per un libro che indica la rovina o la torre piu' vicina.
    Ritorna gli abitanti, con le offerte dove servono."""
    import dataclasses
    mete = [l for l in luoghi if l.tipo in TIPI_AVVENTURA]
    citta = [l for l in luoghi if l.tipo == "citta"]
    if not mete:
        return abitanti
    fuori = []
    for a in abitanti:
        if getattr(a, "mestiere", None) in ("cartografo", "libraio"):
            qui = Luogo("", "bottega", int(a.x - meta), int(a.z - meta))
            vicina = min(citta, key=lambda c: distanza(qui, c)) if citta else None
            if vicina is not None:
                qui.nome = vicina.nome
            target = min(mete, key=lambda l: distanza(qui, l))
            libro = libro_di_bottega(qui, target, "cartografo" if a.mestiere == "cartografo" else "libraio")
            offerta = {"compra": ("emerald", 5),
                       "vende": ("written_book", 1, {"written_book_content": {
                           "title": {"raw": libro.titolo}, "author": libro.autore,
                           "pages": [{"raw": p} for p in libro.pagine]}}),
                       "usi": 3}
            a = dataclasses.replace(a, offerte=tuple(a.offerte) + (offerta,))
        fuori.append(a)
    return fuori


# --------------------------------------------------------------------------
# Cartelli
# --------------------------------------------------------------------------

ROTAZIONE = {(0, 1): 0, (-1, 0): 4, (0, -1): 8, (1, 0): 12}     # verso dove guarda


def _righe(*testi: str) -> tuple:
    r = list(testi)[:4]
    return tuple(r + [""] * (4 - len(r)))


def cartelli(dungeon: list, torri: list, miniere: list, luoghi: list[Luogo],
             meta: int, fortezze: list | None = None,
             castelli: list | None = None) -> list[Cartello]:
    """Un cartello davanti a ogni rovina, torre e miniera, col nome del luogo."""
    per_posto = {(l.tipo, l.x, l.z): l for l in luoghi}
    fuori: list[Cartello] = []
    for d in dungeon:
        l = per_posto.get(("rovina", d.x - meta, d.z - meta))
        x, z = d.punto(-4 - 2, 2)            # fuori dalla rovina, sul lato dell'ingresso
        fuori.append(Cartello(x, z, ROTAZIONE[(-d.dx, -d.dz)],
                              _righe(l.nome if l else "Rovine", "", "Non scendere", "da solo")))
    for t in torri:
        l = per_posto.get(("torre", t.x - meta, t.z - meta))
        x, z = t.punto(4 + 2, 2)
        fuori.append(Cartello(x, z, ROTAZIONE[(t.dx, t.dz)],
                              _righe(l.nome if l else "Torre", "", "Qui comanda", t.nome)))
    for fz in fortezze or []:
        l = per_posto.get(("fortezza", fz.x - meta, fz.z - meta))
        x, z = fz.punto(14 + 3, 4)            # davanti al portale, a lato del viale
        fuori.append(Cartello(x, z, ROTAZIONE[(fz.dx, fz.dz)],
                              _righe(l.nome[:15] if l else "Fortezza", l.nome[15:30] if l else "",
                                     "Fermati", "e annunciati")))
    for cs in castelli or []:
        l = per_posto.get(("castello", cs.x - meta, cs.z - meta))
        x, z = cs.punto(19 + 3, 6)             # fuori dal portale sfondato
        fuori.append(Cartello(x, z, ROTAZIONE[(cs.dx, cs.dz)],
                              _righe(l.nome[:15] if l else "Castello", "", "Chi entra non", "torna uguale")))
    for mn in miniere:
        r = mn.rampa
        if r is None:
            continue
        l = per_posto.get(("miniera", mn.x - meta, mn.z - meta))
        x = mn.x + r.dx * -5 - r.dz * 3
        z = mn.z + r.dz * -5 + r.dx * 3
        fuori.append(Cartello(x, z, ROTAZIONE[(-r.dx, -r.dz)],
                              _righe(l.nome if l else "Miniera", "", "Pericolo di crollo")))
    return fuori


def entita_cartello(c: Cartello, y: int, meta: int):
    """Il `BlockEntity` (formato universale di amulet) di un cartello."""
    from amulet.api.block_entity import BlockEntity
    from amulet_nbt import ByteTag, CompoundTag, ListTag, NamedTag, StringTag
    testo = lambda r: ListTag([StringTag(t) for t in r])
    utags = CompoundTag({
        "front_text": CompoundTag({"color": StringTag("black"), "has_glowing_text": ByteTag(0),
                                   "java_nbt": testo(c.righe)}),
        "back_text": CompoundTag({"java_nbt": testo(("", "", "", ""))}),
        "is_waxed": ByteTag(1),
    })
    return BlockEntity("universal_minecraft", "sign", c.x - meta, y, c.z - meta,
                       NamedTag(CompoundTag({"utags": utags})))


# --------------------------------------------------------------------------
# Cartelli ai bivi (#10)
# --------------------------------------------------------------------------

RAGGIO_BIVIO = 5
DISTANZA_FRA_BIVI = 70


def _rami(strada: np.ndarray, x: int, z: int, r: int = RAGGIO_BIVIO) -> int:
    """Quante strade partono da (x, z): gli archi di strada su un anello di
    raggio r. Una strada dritta ne ha 2, un bivio 3, un incrocio 4."""
    H, W = strada.shape
    n = 32
    valori = []
    for k in range(n):
        a = 2 * math.pi * k / n
        px, pz = int(round(x + r * math.cos(a))), int(round(z + r * math.sin(a)))
        valori.append(bool(0 <= px < W and 0 <= pz < H and strada[pz, px]))
    return sum(1 for k in range(n) if valori[k] and not valori[k - 1])


def trova_bivi(strada: np.ndarray, passo: int = 4) -> list[tuple[int, int]]:
    """Centri dei bivi (3 o piu' rami), distanti fra loro almeno
    `DISTANZA_FRA_BIVI` celle. `strada` e' una maschera booleana (z, x)."""
    H, W = strada.shape
    candidati = []
    zz, xx = np.nonzero(strada[::passo, ::passo])
    for z, x in zip((zz * passo).tolist(), (xx * passo).tolist()):
        if RAGGIO_BIVIO < x < W - RAGGIO_BIVIO and RAGGIO_BIVIO < z < H - RAGGIO_BIVIO                 and _rami(strada, x, z) >= 3:
            candidati.append((x, z))
    scelti: list[tuple[int, int]] = []
    for x, z in candidati:
        if all((x - a) ** 2 + (z - b) ** 2 >= DISTANZA_FRA_BIVI ** 2 for a, b in scelti):
            scelti.append((x, z))
    return scelti


def cartelli_bivi(strada: np.ndarray, luoghi: list[Luogo], meta: int,
                  massimo: int = 40) -> list[Cartello]:
    """Un cartello accanto a ogni bivio con i due luoghi piu' vicini (che non
    siano a portata di mano): nome e direzione."""
    if not luoghi:
        return []
    H, W = strada.shape
    fuori: list[Cartello] = []
    for x, z in trova_bivi(strada)[:massimo]:
        gx, gz = x - meta, z - meta
        qui = Luogo("", "", gx, gz)
        vicini = sorted((l for l in luoghi if 25 < distanza(qui, l) < 600 and l.tipo != "isola"),
                        key=lambda l: distanza(qui, l))[:2]
        if not vicini:
            continue
        # la cella libera piu' vicina accanto alla strada
        posto = None
        for r in range(2, 7):
            for dx, dz in ((r, 0), (-r, 0), (0, r), (0, -r), (r, r), (-r, -r), (r, -r), (-r, r)):
                px, pz = x + dx, z + dz
                if 0 <= px < W and 0 <= pz < H and not strada[pz, px]:
                    posto = (px, pz, dx, dz)
                    break
            if posto:
                break
        if posto is None:
            continue
        px, pz, dx, dz = posto
        # guarda verso il bivio
        vx, vz = (-dx, -dz)
        ver = (int(np.sign(vx)), 0) if abs(vx) >= abs(vz) else (0, int(np.sign(vz)))
        righe = []
        for l in vicini:
            righe.append(l.nome[:15])
            righe.append(f"{direzione(l.x - gx, l.z - gz)} {distanza(qui, l)}")
        fuori.append(Cartello(px, pz, ROTAZIONE[ver], _righe(*righe)))
    return fuori
