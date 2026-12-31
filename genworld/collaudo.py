"""Il collaudo del piano: gli errori si cercano PRIMA di scrivere il mondo, non camminandoci dentro.

Ogni casa del piano si costruisce a secco (come in `ingombri`) e si guarda se ha qualcosa che non va: pezzi fuori dallo
spazio prenotato, vicini troppo vicini, fiori sospesi, vasi vuoti. In piu' si contano i tipi di casa, per accorgersi
subito di quelli disegnati che non escono mai (e' successo con mulino, ranch e locanda fino al 2026-12-13).

`tavole()` disegna ogni abitato visto dall'alto, dodici per immagine: si guardano in pochi minuti, invece di aspettare
ore di scrittura. Dalla riga di comando: `genera_mappa.py ... --collaudo` si ferma qui."""

from __future__ import annotations

import collections
import itertools
import os

import numpy as np

from . import citta as CT
from . import edifici as E
from . import ingombri as IG
from .mappa import ACQUA, DESERTO, SPIAGGIA
from .vista_template import colore_blocco

TERRA = {"dirt", "grass_block", "coarse_dirt", "rooted_dirt", "podzol", "moss_block", "farmland", "mud", "mycelium",
         "sand", "red_sand", "clay", "gravel", "soul_sand", "soul_soil", "terracotta", "stained_terracotta"}
# piante che non poggiano su un blocco di terra: stanno appese, sull'acqua o addosso a un muro
SENZA_TERRA = {"lily_pad", "cave_vines", "vine", "hanging_roots", "spore_blossom", "glow_lichen", "cobweb"}
PIANTE = {"plant", "double_plant", "sapling", "wheat", "carrots", "potatoes", "beetroots"}


def difetti_casa(ed, blocchi: dict | None = None) -> list[str]:
    """Cosa non va in una casa presa da sola."""
    b = IG.costruzione(ed) if blocchi is None else blocchi
    fuori = []
    if ed.riserva is not None:
        x0, z0, x1, z1 = ed.riserva
        n = sum(1 for (x, y, z) in b if y >= ed.base - 1 and not (x0 <= x < x1 and z0 <= z < z1))
        if n:
            fuori.append(f"{n} blocchi fuori dallo spazio prenotato")
    sospesi = 0
    for (x, y, z), (nome, prop) in b.items():
        if nome in PIANTE and prop.get("plant_type") not in SENZA_TERRA:
            sotto = b.get((x, y - 1, z))
            # sotto una pianta al piano terra c'e' il prato, che la casa non posa
            if sotto is None and y <= ed.base:
                continue
            if sotto is None or (sotto[0] not in TERRA and sotto[0] not in PIANTE):
                sospesi += 1
    if sospesi:
        fuori.append(f"{sospesi} piante senza terra sotto")
    vasi = sum(1 for nome, prop in b.values() if nome == "flower_pot" and prop.get("plant", "none") == "none")
    if vasi:
        fuori.append(f"{vasi} vasi vuoti")
    return fuori


def _distanza(a, b) -> int:
    """Blocchi liberi fra due rettangoli (x0, z0, x1, z1)."""
    return max(b[0] - a[2], a[0] - b[2], b[1] - a[3], a[1] - b[3])


def _nome(c, k: int) -> str:
    return getattr(c, "nome", "") or f"{'citta' if c.murata else 'villaggio'} {k + 1}"


def riempimento(c, case: list) -> float:
    """Quanta parte dell'abitato e' occupata dalle case, giardini e pozzi compresi."""
    lato = c.lato - 6 if c.murata else c.lato
    q = np.arange(-lato, lato + 1)
    dz, dx = np.meshgrid(q, q, indexing="ij")
    area = int((CT._metrica(CT.Forma(c.forma, c.lz or c.lato, c.lx or c.lato), c.lato, dz, dx) <= lato).sum())
    return sum((r[2] - r[0]) * (r[3] - r[1]) for r in (e.ingombro_tetto() for e in case)) / max(1, area)


def difetti_avventure(piano) -> dict[str, list[str]]:
    """Cosa non va nelle avventure: nomi doppi, oggetti che nessuno porta, storie a cui manca un pezzo."""
    from .entita import Abitante
    from .torri import Combattente
    guai: dict[str, list[str]] = collections.defaultdict(list)
    persone = [a for a in piano.abitanti if isinstance(a, Abitante) and a.nome]
    capi = [a for a in piano.abitanti if isinstance(a, Combattente) and a.capo]
    for cosa, nomi in (("due luoghi con lo stesso nome", [l.nome for l in piano.luoghi if l.tipo != "museo"]),
                       ("due persone con lo stesso nome", [a.nome for a in persone if a.nome != "Curatore del museo"])):
        guai[cosa] += [n for n, v in collections.Counter(nomi).items() if v > 1]
    addosso = collections.Counter(c.trofeo["uid"] for c in capi if c.trofeo)
    nei_forzieri = {o["uid"] for v in piano.oggetti_incarico.values() for o in v}
    for i in piano.incarichi:
        if (addosso[i.uid] != 1) if i.tipo == "uccidi" else (i.uid not in nei_forzieri):
            guai[f"incarico '{i.tipo}' col suo oggetto introvabile"].append(i.meta)
    troppi = {i.committente for i in piano.incarichi}
    guai["committente con troppi scambi"] += [a.nome for a in persone if a.nome in troppi and len(a.offerte) > 5]
    s = piano.saga
    if s is None or not s.storie:
        return {k: v for k, v in guai.items() if v}
    presenti = {a.nome for a in persone}
    titoli_forzieri = {l.titolo + l.autore + l.pagine[0] for l in piano.libri.values()}
    for st in s.storie:
        mancano = sum(l.titolo + l.autore + l.pagine[0] not in titoli_forzieri for l in st.libri[1:])
        if mancano:
            guai["storia con libri che non stanno in nessun forziere"].append(f"{st.titolo} ({mancano})")
        if st.cantastorie not in presenti:
            guai["storia senza cantastorie in piazza"].append(st.titolo)
        if st.premio["uid"] not in nei_forzieri:
            guai["storia senza premio"].append(st.titolo)
        if not st.gemma and addosso[st.trofeo["uid"]] != 1:
            guai["nemico di una storia senza sigillo"].append(st.titolo)
    guai["due storie con lo stesso titolo"] += [t for t, v in collections.Counter(x.titolo for x in s.storie).items() if v > 1]
    if s.custode not in presenti:
        guai["il Custode della Corona non e' in piazza"].append(s.custode)
    if s.ultimo is not None and (addosso["gemma_corona"], addosso["corona_spenta"]) != (s.gemme, 1):
        guai["la Corona non si puo' rifare"].append(f"{addosso['gemma_corona']} gemme su {s.gemme}")
    return {k: v for k, v in guai.items() if v}


def controlla(piano) -> list[str]:
    """Le righe del collaudo, da stampare con le note del piano."""
    righe, visti = [], {}
    tipi = collections.Counter(e.tipologia for e in piano.edifici)
    righe.append("collaudo, case per tipo: " + ", ".join(f"{k} {v}" for k, v in tipi.most_common()))
    mai = [t for t in E.TIPOLOGIE if t not in tipi]
    if mai:
        righe.append("collaudo, tipi disegnati che qui non compaiono: " + ", ".join(mai))
    guai: dict[str, list[str]] = collections.defaultdict(list)
    for e in piano.edifici:
        chiave = (e.tipologia, e.larghezza, e.profondita, e.piani, e.porta, e.seme, e.stile, e.mestiere)
        if chiave not in visti:
            visti[chiave] = difetti_casa(e)
        for g in visti[chiave]:
            guai[f"{e.tipologia}: {g}"].append(f"({e.x}, {e.z})")
    per_centro = collections.defaultdict(list)
    for e in piano.edifici:
        per_centro[e.villaggio].append(e)
    vuoti, piante = [], {}
    for k, c in enumerate(piano.citta):
        case = per_centro[c.sito]
        for a, b in itertools.combinations(case, 2):
            d = _distanza(a.ingombro_tetto(), b.ingombro_tetto())
            if d < CT.STACCO:
                guai[f"{a.tipologia} e {b.tipologia}: solo {max(0, d)} blocchi in mezzo"].append(f"({a.x}, {a.z})")
        for b in piano.banchi:
            r = (b.x, b.z, b.x1, b.z1)
            for e in case:
                if _distanza(e.ingombro_tetto(), r) < CT.STACCO:
                    guai[f"{e.tipologia}: attaccata a un banco del mercato"].append(f"({e.x}, {e.z})")
        for a, b in itertools.combinations([b for b in piano.banchi if max(abs(b.x - c.x), abs(b.z - c.z)) < 20], 2):
            if _distanza((a.x, a.z, a.x1, a.z1), (b.x, b.z, b.x1, b.z1)) < 1:
                guai["banchi del mercato uno addosso all'altro"].append(f"({a.x}, {a.z})")
        if piano.tipo_strada is not None:
            for e in case:
                x0, z0, x1, z1 = e.ingombro_tetto()
                if (piano.tipo_strada[z0:z1, x0:x1] > 0).any():
                    guai[f"{e.tipologia}: una strada le passa sotto"].append(f"({e.x}, {e.z})")
        pianta = (c.murata, c.lato, tuple(sorted((e.tipologia, e.x - c.x, e.z - c.z) for e in case)))
        if case and pianta in piante:
            guai["due abitati uguali"].append(f"{_nome(c, k)} e {piante[pianta]}")
        piante.setdefault(pianta, _nome(c, k))
        atteso = CT.CARATTERE.get(getattr(c, "bioma", ""), "")
        if case and atteso and not any(e.tipologia == atteso for e in case):
            guai[f"abitato di {c.bioma} senza nemmeno una casa di tipo {atteso}"].append(_nome(c, k))
        r = riempimento(c, case)
        if r < 0.25:
            vuoti.append(f"{_nome(c, k)} {100 * r:.0f}%")
    if vuoti:
        righe.append("collaudo, abitati poco pieni: " + ", ".join(vuoti))
    for g, chi in difetti_avventure(piano).items():
        guai[g] += chi
    luoghi = collections.Counter(l.tipo for l in piano.luoghi if l.tipo != "citta")
    righe.append("collaudo, luoghi per tipo: " + ", ".join(f"{k} {v}" for k, v in luoghi.most_common()))
    for g, dove in sorted(guai.items(), key=lambda t: -len(t[1])):
        righe.append(f"collaudo, DIFETTO {g} - {len(dove)} volte, la prima: {dove[0]}")
    righe.append("collaudo: nessun difetto" if not guai else f"collaudo: {len(guai)} tipi di difetto")
    return righe


# --------------------------------------------------------------------------
# Le tavole viste dall'alto
# --------------------------------------------------------------------------

_PRATO, _ACQUA_C, _VIA, _MURO, _ARREDO = (118, 160, 82), (66, 112, 190), (176, 164, 142), (112, 112, 118), (150, 186, 96)
_SABBIA = (219, 207, 163)


def vista(piano, c, scala: int = 4):
    """Un abitato dall'alto: terreno, strade, cinta, case coi colori dei loro blocchi, banchi e giardini."""
    from PIL import Image
    r = c.lato + (9 if c.murata else 5)
    n = 2 * r + 1
    x0, z0 = c.x - r, c.z - r
    img = np.zeros((n, n, 3), np.float32)
    H, W = piano.h.shape
    zz, xx = np.clip(np.arange(z0, z0 + n), 0, H - 1), np.clip(np.arange(x0, x0 + n), 0, W - 1)
    qui = np.ix_(zz, xx)
    img[:] = _PRATO
    img[np.isin(piano.cls[qui], (DESERTO, SPIAGGIA))] = _SABBIA
    img[np.isin(piano.cls[qui], ACQUA)] = _ACQUA_C
    if piano.tipo_strada is not None:
        img[piano.tipo_strada[qui] > 0] = _VIA
    if piano.muro is not None:
        img[piano.muro[qui] > 0] = _MURO
    # il rilievo: piu' chiaro dove sale
    img *= np.clip(1.0 + (piano.h[qui] - np.median(piano.h[qui]))[..., None] * 0.02, 0.75, 1.25)

    def riquadro(ax, az, bx, bz, colore):
        img[max(0, az - z0):max(0, bz - z0), max(0, ax - x0):max(0, bx - x0)] = colore
    for a in piano.arredi:
        riquadro(a.x, a.z, a.x + a.larghezza, a.z + a.profondita, _ARREDO)
    for b in piano.banchi:
        riquadro(b.x, b.z, b.x1, b.z1, (225, 205, 205))
    for e in piano.edifici:
        if e.villaggio != c.sito:
            continue
        cima: dict = {}
        for (x, y, z), voce in IG.costruzione(e).items():
            if y >= e.base - 1 and y > cima.get((x, z), (-999,))[0]:
                cima[(x, z)] = (y, voce)
        for (x, z), (y, (nome, prop)) in cima.items():
            if 0 <= z - z0 < n and 0 <= x - x0 < n:
                col = np.array(_PRATO if nome == "grass_block" else colore_blocco(nome, prop) or (170, 140, 110),
                               np.float32)
                img[z - z0, x - x0] = col * min(1.25, 0.82 + 0.03 * (y - e.base))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((n * scala, n * scala), Image.NEAREST)


def tavole(piano, cartella: str, per_foglio: int = 12) -> list[str]:
    """Tutti gli abitati, `per_foglio` per immagine, col nome e il numero di case. Ritorna i file scritti."""
    from PIL import Image, ImageDraw, ImageFont
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    os.makedirs(cartella, exist_ok=True)
    fuori, lato = [], 488
    meta_x, meta_z = piano.h.shape[1] // 2, piano.h.shape[1] // 2
    for f in range(0, len(piano.citta), per_foglio):
        gruppo = list(enumerate(piano.citta))[f:f + per_foglio]
        colonne = min(4, len(gruppo))
        foglio = Image.new("RGB", (colonne * lato, -(-len(gruppo) // colonne) * (lato + 34)), (32, 32, 36))
        d = ImageDraw.Draw(foglio)
        for k, (i, c) in enumerate(gruppo):
            im = vista(piano, c, 4)
            im.thumbnail((lato - 8, lato - 8), Image.LANCZOS)
            x, y = (k % colonne) * lato + 4, (k // colonne) * (lato + 34) + 30
            foglio.paste(im, (x, y))
            quante = sum(1 for e in piano.edifici if e.villaggio == c.sito)
            d.text((x + 2, y - 27), f"{_nome(c, i)} - {quante} case  ({c.x - meta_x}, {c.z - meta_z})",
                   fill=(240, 240, 240), font=font)
        nome = os.path.join(cartella, f"abitati_{f // per_foglio + 1:02d}.png")
        foglio.save(nome)
        fuori.append(nome)
    return fuori
