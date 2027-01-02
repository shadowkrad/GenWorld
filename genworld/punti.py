"""L'elenco dei portali del Nether (`poi/*.mca`), senza il quale il gioco ne costruisce un secondo accanto.

Chi attraversa un portale esce da quello che il gioco trova, entro 16 blocchi, nell'elenco dei punti d'interesse della
dimensione d'arrivo. Il gioco normale, se l'elenco manca, rilegge i blocchi. I server derivati da Paper no: registrano i
portali di un chunk solo quando il chunk e' caricato per intero, cioe' dopo che qualcuno ci e' passato. Visto il
2027-01-02 da Alessio all'Arco del Sette di Spade dell'Italia v7.

Si scrivono solo i portali, e la sezione si segna non valida (`Valid` = 0): al primo caricamento il gioco la rifa' dai
blocchi, e ci mette anche letti, campane e banchi da lavoro che qui non ci sono."""
from __future__ import annotations

import os
import zlib

import numpy as np

RAGGIO = 12             # attorno al centro del sito del portale
SETTORE = 4096


def _cartella(mondo: str, dimensione: str, quale: str, data_version: int) -> str:
    from .mondo import DATA_VERSION_DIMENSIONI
    if data_version >= DATA_VERSION_DIMENSIONI:
        return os.path.join(mondo, "dimensions", "minecraft", dimensione, quale)
    return os.path.join(mondo, *({"overworld": (), "the_nether": ("DIM-1",), "the_end": ("DIM1",)}[dimensione]), quale)


def leggi_chunk(cartella: str, cx: int, cz: int):
    """Il chunk (cx, cz) di una cartella di file `.mca`, o None."""
    from amulet_nbt import load
    try:
        with open(os.path.join(cartella, f"r.{cx >> 5}.{cz >> 5}.mca"), "rb") as f:
            f.seek(((cx & 31) + (cz & 31) * 32) * 4)
            dove = int.from_bytes(f.read(3), "big")
            if not dove:
                return None
            f.seek(dove * SETTORE)
            lungo = int.from_bytes(f.read(4), "big")
            tipo = f.read(1)[0]
            dati = f.read(lungo - 1)
    except (FileNotFoundError, IndexError):
        return None
    return load(zlib.decompress(dati) if tipo == 2 else dati).compound


def portali_nel_chunk(chunk, cx: int, cz: int) -> list:
    """Le posizioni (x, y, z) dei blocchi `nether_portal`."""
    fuori = []
    for s in (chunk.get("sections") or ()) if chunk is not None else ():
        stati = s.get("block_states")
        if stati is None or "data" not in stati:        # una sezione di un solo blocco non e' mai un portale
            continue
        # la voce della tavolozza e' un nome, o un composto che lo contiene: cambia da una versione all'altra
        quali = [i for i, p in enumerate(stati["palette"]) if "minecraft:nether_portal" in str(p)]
        if not quali:
            continue
        bit = max(4, (len(stati["palette"]) - 1).bit_length())
        per = 64 // bit
        d = np.asarray(stati["data"].np_array).view(np.uint64)
        i = np.arange(4096)
        v = (d[i // per] >> (i % per * bit).astype(np.uint64)) & np.uint64((1 << bit) - 1)
        for k in np.flatnonzero(np.isin(v, quali)):
            k = int(k)
            fuori.append((cx * 16 + (k & 15), int(s["Y"]) * 16 + (k >> 8), cz * 16 + (k >> 4 & 15)))
    return fuori


def trova(mondo: str, luoghi: list, data_version: int, dimensione: str) -> list:
    """I blocchi di portale attorno ai luoghi di tipo `portale`, letti dal mondo scritto."""
    cartella = _cartella(mondo, dimensione, "region", data_version)
    chunk = {(x >> 4, z >> 4) for l in luoghi if l.tipo == "portale"
             for x in (l.x - RAGGIO, l.x, l.x + RAGGIO) for z in (l.z - RAGGIO, l.z, l.z + RAGGIO)}
    return [q for cx, cz in sorted(chunk) for q in portali_nel_chunk(leggi_chunk(cartella, cx, cz), cx, cz)]


def _nbt(posizioni: list, data_version: int) -> bytes:
    from amulet_nbt import ByteTag, CompoundTag, IntArrayTag, IntTag, ListTag, NamedTag, StringTag
    sezioni: dict = {}
    for q in posizioni:
        sezioni.setdefault(str(q[1] >> 4), []).append(CompoundTag({
            "pos": IntArrayTag(list(q)), "free_tickets": IntTag(0), "type": StringTag("minecraft:nether_portal")}))
    return NamedTag(CompoundTag({
        "DataVersion": IntTag(data_version),
        "Sections": CompoundTag({y: CompoundTag({"Valid": ByteTag(0), "Records": ListTag(v)}) for y, v in sezioni.items()}),
    }), "").save_to(compressed=False)


def scrivi(mondo: str, luoghi: list, data_version: int) -> dict:
    """Scrive l'elenco dei portali di ogni dimensione che c'e'. Ritorna {dimensione: quanti blocchi}."""
    from .sfumatura import _scrivi_regione
    conto = {}
    for dimensione in ("overworld", "the_nether"):
        per_regione: dict = {}
        trovati = trova(mondo, luoghi, data_version, dimensione)
        for q in trovati:
            cx, cz = q[0] >> 4, q[2] >> 4
            per_regione.setdefault((cx >> 5, cz >> 5), {}).setdefault((cx, cz), []).append(q)
        if trovati:
            cartella = _cartella(mondo, dimensione, "poi", data_version)
            os.makedirs(cartella, exist_ok=True)
            for (rx, rz), chunk in per_regione.items():
                _scrivi_regione(os.path.join(cartella, f"r.{rx}.{rz}.mca"),
                                {k: (_nbt(v, data_version), 0) for k, v in chunk.items()})
            conto[dimensione] = len(trovati)
    return conto
