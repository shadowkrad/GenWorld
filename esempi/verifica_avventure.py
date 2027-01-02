"""Le avventure ci sono davvero? Confronta il piano con cio' che sta scritto su disco (sola lettura).

    python esempi/verifica_avventure.py mondi/italia            # vuole anche mondi/italia_piano.pkl (--cache-piano)

Controlla che ogni libro, premio, reliquia e mappa stia nel suo forziere, che ogni capo porti il suo trofeo, che chi
racconta le storie sia in piazza, che nel Sottosopra gli oggetti unici non siano raddoppiati, che il Varco abbia la sua
cornice e che nell'End ci siano Vecna, la Porta dell'Alba e il datapack che ci porta."""

from __future__ import annotations

import collections
import os
import pickle
import struct
import sys
import zlib

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def leggi_chunk(mondo: str, dimensione: str, cartella: str, cx: int, cz: int):
    """Il chunk (cx, cz) come NBT, o None se non e' scritto."""
    from amulet_nbt import load
    p = os.path.join(mondo, "dimensions", "minecraft", dimensione, cartella, f"r.{cx >> 5}.{cz >> 5}.mca")
    if not os.path.exists(p):
        return None
    with open(p, "rb") as f:
        f.seek(4 * ((cx & 31) + (cz & 31) * 32))
        o = struct.unpack(">I", f.read(4))[0]
        if o == 0:
            return None
        f.seek((o >> 8) * 4096)
        n, _ = struct.unpack(">IB", f.read(5))
        return load(zlib.decompress(f.read(n - 1)), compressed=False).compound


def _nome_blocco(p) -> tuple[str, dict]:
    """(nome, proprieta') di una voce di tavolozza: dalla 26.3 e' una stringa, {"": nome} o {id, properties}."""
    if not hasattr(p, "keys"):
        return str(p).replace("minecraft:", ""), {}
    if "" in p:
        return _nome_blocco(p[""])
    nome, prop = ("id", "properties") if "id" in p else ("Name", "Properties")
    return str(p[nome]).replace("minecraft:", ""), {k: str(v) for k, v in p.get(prop, {}).items()}


def blocco(chunk, x: int, y: int, z: int) -> tuple[str, dict]:
    for s in chunk["sections"]:
        if int(s["Y"]) != y >> 4 or "block_states" not in s:
            continue
        bs = s["block_states"]
        pal = bs["palette"]
        if "data" not in bs:
            return _nome_blocco(pal[0])
        d = np.asarray(bs["data"].np_array).view(np.uint64)
        b = max(4, (len(pal) - 1).bit_length())
        i = (y & 15) * 256 + (z & 15) * 16 + (x & 15)
        return _nome_blocco(pal[(int(d[i // (64 // b)]) >> (i % (64 // b) * b)) & ((1 << b) - 1)])
    return "air", {}


class Mondo:
    def __init__(self, cartella: str) -> None:
        self.cartella = cartella
        self.visti: dict = {}

    def chunk(self, dim, x, z, cartella="region"):
        k = (dim, cartella, x >> 4, z >> 4)
        if k not in self.visti:
            self.visti[k] = leggi_chunk(self.cartella, dim, cartella, x >> 4, z >> 4)
        return self.visti[k]

    def forziere(self, dim, pos) -> list | None:
        """Le voci del forziere in `pos`, o None se li' non c'e' un forziere."""
        c = self.chunk(dim, pos[0], pos[2])
        for be in (c["block_entities"] if c is not None else ()):
            if (int(be["x"]), int(be["y"]), int(be["z"])) == tuple(pos) and "Items" in be:
                return list(be["Items"])
        return None

    def portale_in_elenco(self, dim, luogo) -> bool:
        """Vero se entro 16 blocchi l'elenco `poi` ha dei portali, e li' ci sono davvero (cosi' cerca chi attraversa)."""
        voci = []
        for cx in range((luogo.x - 16) >> 4, ((luogo.x + 16) >> 4) + 1):
            for cz in range((luogo.z - 16) >> 4, ((luogo.z + 16) >> 4) + 1):
                c = self.chunk(dim, cx * 16, cz * 16, "poi")
                for s in (c["Sections"].values() if c is not None else ()):
                    voci += [tuple(int(v) for v in r["pos"].np_array) for r in s["Records"]
                             if str(r["type"]) == "minecraft:nether_portal"]
        return bool(voci) and all(self.blocco(dim, *q)[0] == "nether_portal" for q in voci)

    def libro_sul_leggio(self, dim, pos) -> tuple:
        """Le pagine del libro sul leggio in `pos`; vuoto se manca il leggio, il libro o il segno che il libro c'e'."""
        nome, pr = self.blocco(dim, *pos)
        if nome != "lectern" or pr.get("has_book") != "true":
            return ()
        for be in self.chunk(dim, pos[0], pos[2])["block_entities"]:
            if (int(be["x"]), int(be["y"]), int(be["z"])) == tuple(pos) and "Book" in be:
                return tuple(str(p["raw"]) for p in be["Book"]["components"]["minecraft:written_book_content"]["pages"])
        return ()

    def blocco(self, dim, x, y, z):
        c = self.chunk(dim, x, z)
        return ("", {}) if c is None else blocco(c, x, y, z)

    def creature(self, dim, x, z) -> list:
        c = self.chunk(dim, x, z, "entities")
        return [] if c is None else list(c["Entities"])


def _uid(voce) -> str:
    dati = voce.get("components", {}).get("minecraft:custom_data") if hasattr(voce, "get") else None
    return str(dati["incarico"]) if dati is not None and "incarico" in dati else ""


def _nome(e) -> str:
    return str(e.get("CustomName", "")).strip('"')


def verifica(cartella: str, piano, meta: int) -> list[str]:
    """I problemi trovati, e le righe di riepilogo (che cominciano con 'ok')."""
    from genworld import end as FINE
    from genworld import varchi as VA
    from genworld.entita import Abitante
    from genworld.torri import Combattente
    m, righe = Mondo(cartella), []

    def esito(cosa: str, attesi: int, mancano: list) -> None:
        righe.append(f"ok  {cosa}: {attesi}" if not mancano else
                     f"NO  {cosa}: ne mancano {len(mancano)} su {attesi}, per esempio {mancano[:3]}")

    con_specchio = os.path.isdir(os.path.join(cartella, "datapacks", "sottosopra"))
    libri, oggetti, doppi, tutti = [], [], [], 0
    for pos, libro in piano.libri.items():
        voci = m.forziere("overworld", pos) or []
        if not any(str(v["id"]) == "minecraft:written_book"
                   and str(v["components"]["minecraft:written_book_content"]["pages"][0]["raw"]) == libro.pagine[0]
                   for v in voci):
            libri.append((pos, libro.titolo))
    esito("libri nei forzieri", len(piano.libri), libri)
    for pos, spec in piano.oggetti_incarico.items():
        sopra = {_uid(v) for v in m.forziere("overworld", pos) or []}
        sotto = {_uid(v) for v in m.forziere("the_nether", pos) or []} if con_specchio else set()
        for o in spec:
            tutti += 1
            if o["uid"] not in sopra:
                oggetti.append((pos, o["nome"]))
            if o["uid"] in sotto:
                doppi.append((pos, o["nome"]))
    esito("premi, reliquie, lettere e mappe nei forzieri", tutti, oggetti)
    esito("oggetti unici che nel Sottosopra non si ripetono", tutti, doppi)

    # le creature vagano di poco fra piano e disco (vedi `sicurezza.py`): si cercano per nome nei chunk attorno
    def cerca(dim, c):
        for dx in (0, -16, 16):
            for dz in (0, -16, 16):
                for e in m.creature(dim, int(c.x - meta) + dx, int(c.z - meta) + dz):
                    if _nome(e) == c.nome:
                        return e
        return None

    capi = [c for c in piano.abitanti if isinstance(c, Combattente) and c.capo and (c.trofeo or c.cimelio)]
    senza, ripetuti = [], []
    for c in capi:
        e = cerca("overworld", c)
        eq = e.get("equipment", {}) if e is not None else {}
        addosso = {str(v["components"]["minecraft:custom_name"]) for v in eq.values()
                   if "components" in v and "minecraft:custom_name" in v["components"]}
        attesi = {o["nome"] for o in (c.trofeo, c.cimelio) if o}
        if not all(any(a in x for x in addosso) for a in attesi):
            senza.append((c.nome, attesi, addosso))
        s = cerca("the_nether", c) if con_specchio else None
        if s is not None and any(_uid(v) for v in s.get("equipment", {}).values()):
            ripetuti.append(c.nome)
    esito("capi con trofeo e cimelio addosso", len(capi), senza)
    esito("capi che nel Sottosopra non portano un doppione", len(capi), ripetuti)
    s = piano.saga
    narratori = {s.custode, *(x.cantastorie for x in s.storie)} if s is not None else set()
    persone = [a for a in piano.abitanti if isinstance(a, Abitante) and a.nome in narratori]
    esito("cantastorie e Custode in piazza", len(persone), [a.nome for a in persone if cerca("overworld", a) is None])

    portali = [l for l in piano.luoghi if l.tipo == "portale"]
    dimensioni = ("overworld", "the_nether") if con_specchio else ("overworld",)
    esito("portali nell'elenco del gioco", len(portali) * len(dimensioni),
          [(l.nome, d) for l in portali for d in dimensioni if not m.portale_in_elenco(d, l)])

    varco = next((v for v in piano.siti if v.tipo == "varco"), None)
    if varco is not None:
        x, z = varco.x - meta, varco.z - meta
        cornici = [m.blocco("the_nether", x + dx, varco.y - 1, z + dz) for dx in range(-2, 3) for dz in range(-2, 3)]
        cornici = [p for n, p in cornici if n == "end_portal_frame"]
        occhi = sum(p.get("eye") == "true" for p in cornici)
        righe.append(("ok  " if (len(cornici), occhi) == (12, 11) else "NO  ")
                     + f"Varco nel Sottosopra a ({x}, {varco.y}, {z}): {len(cornici)} cornici, {occhi} occhi")
        sopra = {m.blocco("overworld", x + dx, varco.y - 1, z + dz)[0] for dx in (-1, 0, 1) for dz in (-1, 0, 1)}
        righe.append(("ok  " if sopra == {"obsidian", "crying_obsidian"} else "NO  ") + f"Varco murato di sopra: {sorted(sopra)}")
        leggio = getattr(piano.saga, "leggio", None)
        if leggio is not None:                          # i piani fatti prima del 2027 non ce l'hanno
            q = (x + VA.LEGGIO[0], varco.y, z + VA.LEGGIO[1])
            letti = [d for d in ("overworld", "the_nether") if m.libro_sul_leggio(d, q) == leggio.pagine]
            righe.append(("ok  " if len(letti) == 2 else "NO  ") + f"libro sul leggio del Varco a {q}: {letti}")
        dp = os.path.join(cartella, "datapacks", "sottosopra", "data", "genworld")
        ci_sono = all(os.path.exists(os.path.join(dp, *p)) for p in (
            ("function", "dimensione_x.mcfunction"), ("advancement", "dimensione_x.json")))
        righe.append(("ok  " if ci_sono else "NO  ") + "datapack che porta davanti a Vecna")
    if os.path.isdir(os.path.join(cartella, "dimensions", "minecraft", "the_end")):
        trovato = None
        for r in os.listdir(os.path.join(cartella, "dimensions", "minecraft", "the_end", "entities")):
            _, rx, rz, _ = r.split(".")
            for cx in range(32):
                for cz in range(32):
                    for e in m.creature("the_end", (int(rx) * 32 + cx) * 16, (int(rz) * 32 + cz) * 16):
                        if _nome(e) == "Vecna":
                            trovato = e
        if trovato is None:
            righe.append("NO  Vecna non c'e'")
        else:
            x, y, z = (float(v) for v in trovato["Pos"])
            ax, ay, az = int(np.floor(x)) + FINE.ALBA[0], int(y), int(np.floor(z)) + 4 + FINE.ALBA[1]
            porta = sum(m.blocco("the_end", ax + i, ay, az + k)[0] == "end_portal" for i in (-1, 0, 1) for k in (-1, 0, 1))
            c = m.chunk("the_end", ax, az)
            be = sum(str(b["id"]) == "minecraft:end_portal" for b in c["block_entities"])
            cuore = _uid(trovato["equipment"]["offhand"])
            righe.append(("ok  " if porta == 9 and cuore else "NO  ")
                         + f"Vecna a ({x:.0f}, {y:.0f}, {z:.0f}) con «{cuore}», Porta dell'Alba {porta} blocchi su 9 "
                           f"({be} visibili in quel chunk)")
    return righe


def main() -> None:
    cartella = sys.argv[1].rstrip("/\\")
    piano = pickle.load(open(cartella + "_piano.pkl", "rb"))
    if not hasattr(piano, "edifici"):
        piano = next(x for x in (piano.values() if isinstance(piano, dict) else piano) if hasattr(x, "edifici"))
    righe = verifica(cartella, piano, piano.h.shape[1] // 2)
    print("\n".join(righe))
    print(collections.Counter(r[:2] for r in righe))
    sys.exit(any(r.startswith("NO") for r in righe))


if __name__ == "__main__":
    main()
