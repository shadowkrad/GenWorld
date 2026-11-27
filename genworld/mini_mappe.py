"""Una mini mappa per ogni struttura, per lavorarci dentro il gioco.

Il viewer (`strumenti/viewer.html`) fa vedere le strutture ma non le fa modificare come si deve: qui ogni struttura
del catalogo (`strumenti/strutture.json`, lo stesso che alimenta il viewer) diventa un piccolo mondo piatto, in
creativa, con la struttura al centro; chi gioca la sistema come vuole, e poi si rilegge il mondo
(`rileggi_mini_mappa`) per vedere cosa e' cambiato rispetto al catalogo (`genworld_mini.json` accanto al mondo
tiene l'origine e le misure).

Il terreno: bedrock a -64, pietra, terra, erba con la superficie a y = 63 (il primo strato libero e' y = 64).
Le strutture sul fondale del mare (`MARE`) stanno su una piana di sabbia a y = 40 con l'acqua fino a y = 62.
Le cavita' sotterranee (cripte, cantine) restano vuote: si distinguono dal vuoto "di cornice" del diorama del
catalogo con un riempimento dal bordo (`_cavita`).

I forzieri sono vuoti e non ci sono creature: il catalogo non li porta.
"""
from __future__ import annotations

import json
import os
import re
from collections import deque

import numpy as np

from .livello_dat import GAMERULE_DEFAULT, ImpostazioniMondo
from .mondo import Y_MIN, ScrittoreMondo

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOGO = os.path.join(RADICE, "strumenti", "strutture.json")
VIEWER = os.path.join(RADICE, "strumenti", "viewer.html")

LATO = 160                     # blocchi per lato: 10 x 10 chunk
SUPERFICIE = 63                # l'ultimo blocco solido, in terra
FONDALE = 40                   # l'ultimo blocco solido, sul mare
LIVELLO_MARE = 62
ALTEZZA = 384                  # da Y_MIN a 320
# strutture che stanno sul fondo del mare
MARINE = frozenset({"relitto", "rovine_sommerse", "sommersa"})
# riferimento di gioco di questo PC (client "Oltre il Portale")
VERSIONE = (26, 3, 0)


def nomi_dei_menu() -> dict[str, str]:
    """{chiave: etichetta} dal menu del viewer."""
    with open(VIEWER, encoding="utf8") as f:
        s = f.read()
    return dict(re.findall(r'<option value="([^"]+)">([^<]+)</option>', s))


def carica_catalogo() -> dict:
    with open(CATALOGO, encoding="utf8") as f:
        return json.load(f)


def nome_cartella(etichetta: str) -> str:
    """L'etichetta del menu, buona come nome di cartella di Windows."""
    pulito = re.sub(r'[<>:"/\\|?*]', " ", etichetta)
    pulito = re.sub(r"\s+", " ", pulito).strip().rstrip(".")
    return pulito


def griglia(voxels: list) -> tuple[dict, tuple]:
    """{(x, y, z): (nome, proprieta')} e le misure (dx, dy, dz) del catalogo."""
    celle = {(v["x"], v["y"], v["z"]): (v["name"], tuple(sorted((v.get("props") or {}).items())))
             for v in voxels}
    dx = max(k[0] for k in celle) + 1
    dy = max(k[1] for k in celle) + 1
    dz = max(k[2] for k in celle) + 1
    return celle, (dx, dy, dz)


def strato_del_suolo(celle: dict, marino: bool) -> int:
    """L'indice y dello strato di terreno su cui poggia la struttura: quello con piu' erba (o sabbia)."""
    cont: dict[int, int] = {}
    cerco = ("sand",) if marino else ("grass_block",)
    for (x, y, z), (nome, _) in celle.items():
        if nome in cerco:
            cont[y] = cont.get(y, 0) + 1
    if not cont:
        return min(k[1] for k in celle)
    return max(cont, key=lambda y: cont[y])


def _cavita(celle: dict, dim: tuple, suolo: int) -> set:
    """Le celle d'aria da lasciare vuote dentro il terreno (y <= suolo): quelle che NON si raggiungono
    dal bordo del diorama passando solo per l'aria sotto il suolo."""
    dx, dy, dz = dim
    alto = min(suolo, dy - 1)
    ariaq = lambda p: p not in celle                                  # noqa: E731
    visti: set = set()
    coda: deque = deque()
    for x in range(dx):
        for y in range(alto + 1):
            for z in range(dz):
                bordo = x in (0, dx - 1) or z in (0, dz - 1) or y == 0
                if bordo and ariaq((x, y, z)):
                    visti.add((x, y, z))
                    coda.append((x, y, z))
    while coda:
        x, y, z = coda.popleft()
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            q = (x + a, y + b, z + c)
            if not (0 <= q[0] < dx and 0 <= q[1] <= alto and 0 <= q[2] < dz):
                continue
            if q in visti or not ariaq(q):
                continue
            visti.add(q)
            coda.append(q)
    return {(x, y, z) for x in range(dx) for y in range(alto + 1) for z in range(dz)
            if ariaq((x, y, z)) and (x, y, z) not in visti}


def piano(chiave: str, voxels: list) -> dict:
    """Come si posa il catalogo nel mondo: origine, quote, celle, cavita'."""
    celle, dim = griglia(voxels)
    marino = chiave in MARINE
    suolo = strato_del_suolo(celle, marino)
    quota = FONDALE if marino else SUPERFICIE
    return {"chiave": chiave, "celle": celle, "dim": dim, "suolo": suolo,
            "dy_mondo": quota - suolo, "x0": -(dim[0] // 2), "z0": -(dim[2] // 2),
            "marino": marino, "quota": quota, "cavita": _cavita(celle, dim, suolo),
            "versione": VERSIONE}


_TRADUTTORI: dict = {}


def _universale(versione: tuple, nome: str, prop: tuple) -> tuple[str, dict]:
    """(nome, proprieta') nella forma universale che il mondo sa scrivere. Il catalogo e' quasi tutto
    universale; qualche blocco (fiori, foglie, sentiero) e' li' col nome di gioco: si converte."""
    from amulet.api.block import Block
    from amulet_nbt import StringTag

    from . import template as TM
    ver = _TRADUTTORI.setdefault(versione, TM.traduttore(versione))
    try:
        b, _, _ = ver.block.from_universal(Block("universal_minecraft", nome, {k: StringTag(v) for k, v in prop}))
        if b.namespace == "minecraft" and "unknown" not in b.base_name:
            if nome != b.base_name or ver.block.to_universal(b)[0].base_name == nome:
                return nome, dict(prop)
    except Exception:                                                   # noqa: BLE001
        pass
    base, p, ok = TM.traduci_blocco(ver, "minecraft:" + nome, dict(prop))
    return (base, p) if ok else (nome, dict(prop))


def _ids(m: ScrittoreMondo) -> dict:
    return {
        "aria": m.id_aria,
        "bedrock": m.blocco("bedrock"), "pietra": m.blocco("stone"),
        "terra": m.blocco("dirt"), "erba": m.blocco("grass_block", snowy="false"),
        "sabbia": m.blocco("sand"), "acqua": m.blocco("water", level="0"),
    }


def _chunk(ids: dict, p: dict, cx: int, cz: int, m: ScrittoreMondo, cache: dict) -> np.ndarray:
    """Un chunk (16, ALTEZZA, 16): il terreno e, dove cade, la struttura."""
    out = np.full((16, ALTEZZA, 16), ids["aria"], np.uint32)
    q = p["quota"]
    y = np.arange(Y_MIN, Y_MIN + ALTEZZA)
    col = np.full(ALTEZZA, ids["aria"], np.uint32)
    col[y == Y_MIN] = ids["bedrock"]
    col[(y > Y_MIN) & (y <= q - 4)] = ids["pietra"]
    if p["marino"]:
        col[(y > q - 4) & (y <= q)] = ids["sabbia"]
        col[(y > q) & (y <= LIVELLO_MARE)] = ids["acqua"]
    else:
        col[(y > q - 4) & (y < q)] = ids["terra"]
        col[y == q] = ids["erba"]
    out[:] = col[None, :, None]
    ox, oz = cx * 16, cz * 16
    dym, x0, z0 = p["dy_mondo"], p["x0"], p["z0"]
    for (gx, gy, gz), (nome, prop) in p["celle"].items():
        wx, wy, wz = gx + x0, gy + dym, gz + z0
        lx, lz = wx - ox, wz - oz
        if 0 <= lx < 16 and 0 <= lz < 16 and Y_MIN < wy < Y_MIN + ALTEZZA:
            chiave = (nome, prop)
            if chiave not in cache:
                n2, p2 = _universale(p["versione"], nome, prop)
                cache[chiave] = m.blocco(n2, **p2)
            out[lx, wy - Y_MIN, lz] = cache[chiave]
    for (gx, gy, gz) in p["cavita"]:
        wx, wy, wz = gx + x0, gy + dym, gz + z0
        lx, lz = wx - ox, wz - oz
        if 0 <= lx < 16 and 0 <= lz < 16 and Y_MIN < wy < Y_MIN + ALTEZZA:
            out[lx, wy - Y_MIN, lz] = ids["aria"]
    return out


def crea_mini_mappa(chiave: str, voxels: list, etichetta: str, cartella: str,
                    versione: tuple = VERSIONE) -> dict:
    """Scrive il mondo di una struttura in `cartella` (sovrascrive). Ritorna il piano usato."""
    p = piano(chiave, voxels)
    p["versione"] = versione
    imp = ImpostazioniMondo(
        nome=etichetta, versione=versione, seed=1, fuori_mappa="vuoto", modalita=1, difficolta=0,
        spawn=(0, p["quota"] + 6, max(p["dim"][2] // 2 + 12, 20)),
        gamerule={**GAMERULE_DEFAULT, "doMobSpawning": "false", "doDaylightCycle": "false",
                  "doWeatherCycle": "false", "mobGriefing": "false", "doFireTick": "false"})
    with ScrittoreMondo(cartella, imp, lato_blocchi=LATO) as m:
        ids = _ids(m)
        biomi = np.full((16, 16), m.bioma("ocean" if p["marino"] else "plains"), np.uint32)
        cache: dict = {}
        for cx, cz in m.chunk_coords():
            m.scrivi_chunk(cx, cz, _chunk(ids, p, cx, cz, m, cache), y0=Y_MIN, biomi=biomi)
    meta = {"chiave": chiave, "nome": etichetta, "x0": p["x0"], "z0": p["z0"],
            "dy_mondo": p["dy_mondo"], "suolo_catalogo": p["suolo"], "dim_catalogo": list(p["dim"]),
            "quota_suolo": p["quota"], "marino": p["marino"], "versione": list(versione),
            "blocchi_catalogo": len(p["celle"])}
    with open(os.path.join(cartella, "genworld_mini.json"), "w", encoding="utf8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    with open(os.path.join(cartella, "LEGGIMI.txt"), "w", encoding="utf8") as f:
        f.write(f"{etichetta}\n\nMini mappa di GenWorld per la struttura '{chiave}'. Piatta, creativa, senza mostri.\n"
                f"La struttura sta al centro (x da {p['x0']}, z da {p['z0']}); il suolo e' a y = {p['quota']}.\n"
                "I forzieri sono vuoti. Costruisci e modifica come vuoi, poi dimmi quale mondo aggiornare.\n")
    return meta


def rileggi_mini_mappa(cartella: str, margine: int = 8) -> dict:
    """Rilegge una mini mappa (anche dopo che ci si e' giocato) e la confronta col catalogo.

    Ritorna {"uguali", "diversi", "aggiunti": [(x, y, z, nome)], "tolti": [(x, y, z, nome)], "cambiati": [...]}
    in coordinate del DIORAMA del catalogo (x, y, z come in `strutture.json`), cosi' si puo' riportare nel codice.
    Il terreno (erba, terra, pietra, sabbia, acqua, aria) fuori dalla struttura non conta come aggiunta."""
    import amulet

    with open(os.path.join(cartella, "genworld_mini.json"), encoding="utf8") as f:
        meta = json.load(f)
    cat = carica_catalogo()[meta["chiave"]]
    celle, dim = griglia(cat["voxels"])
    x0, z0, dym = meta["x0"], meta["z0"], meta["dy_mondo"]
    terreno = {"air", "grass_block", "dirt", "stone", "sand", "water", "bedrock", "cave_air", "void_air"}
    lv = amulet.load_level(cartella)
    try:
        def blocco(gx, gy, gz):
            wx, wy, wz = gx + x0, gy + dym, gz + z0
            ch = lv.get_chunk(wx // 16, wz // 16, "minecraft:overworld")
            b = ch.block_palette[int(ch.blocks[wx % 16, wy, wz % 16])]
            return b.base_name, tuple(sorted((k, str(v.py_str if hasattr(v, "py_str") else v))
                                             for k, v in b.properties.items()))
        aggiunti, tolti, cambiati, uguali = [], [], [], 0
        for gx in range(-margine, dim[0] + margine):
            for gz in range(-margine, dim[2] + margine):
                for gy in range(0, dim[1] + margine):
                    try:
                        nome, prop = blocco(gx, gy, gz)
                    except Exception:                                   # noqa: BLE001
                        continue
                    base = celle.get((gx, gy, gz))
                    if base is None:
                        if nome not in terreno:
                            aggiunti.append((gx, gy, gz, nome, dict(prop)))
                    elif base[0] == nome:
                        uguali += 1
                        if base[1] != prop and nome not in terreno:
                            cambiati.append((gx, gy, gz, nome, dict(prop), dict(base[1])))
                    elif nome in terreno and base[0] in terreno:
                        uguali += 1
                    else:
                        cambiati.append((gx, gy, gz, nome, dict(prop), dict(base[1])))
        for (gx, gy, gz), (nome, prop) in celle.items():
            try:
                n2, _ = blocco(gx, gy, gz)
            except Exception:                                           # noqa: BLE001
                continue
            if n2 in ("air", "cave_air") and nome not in terreno:
                tolti.append((gx, gy, gz, nome))
    finally:
        lv.close()
    return {"chiave": meta["chiave"], "uguali": uguali, "aggiunti": aggiunti, "tolti": tolti,
            "cambiati": cambiati}


# --------------------------------------------------------------------------------------------------------
# Le strutture che nascono dal terreno (vulcano, mura, miniera): non sono nel catalogo del viewer, si
# disegnano con la pipeline vera del mondo (`motore.blocchi_chunk`) su una piccola mappa sintetica.
# --------------------------------------------------------------------------------------------------------

def _mondo_da_terreno(cartella: str, etichetta: str, spawn: tuple, costruisci, versione: tuple = VERSIONE) -> None:
    imp = ImpostazioniMondo(
        nome=etichetta, versione=versione, seed=1, fuori_mappa="vuoto", modalita=1, difficolta=0, spawn=spawn,
        gamerule={**GAMERULE_DEFAULT, "doMobSpawning": "false", "doDaylightCycle": "false",
                  "doWeatherCycle": "false", "mobGriefing": "false", "doFireTick": "false"})
    with ScrittoreMondo(cartella, imp, lato_blocchi=LATO) as m:
        biomi = np.full((16, 16), m.bioma("plains"), np.uint32)
        ctx: dict = {}
        for cx, cz in m.chunk_coords():
            ox, oz = m.origine_chunk(cx, cz)
            sx, sz = ox + LATO // 2, oz + LATO // 2
            m.scrivi_chunk(cx, cz, costruisci(m, sx, sz, ctx), y0=Y_MIN, biomi=biomi)


def _scrivi_meta(cartella: str, chiave: str, etichetta: str, nota: str) -> dict:
    meta = {"chiave": chiave, "nome": etichetta, "terreno": True, "versione": list(VERSIONE), "nota": nota,
            "origine": "il centro della mappa (0, 0) e' il centro della struttura; suolo a y = 63"}
    with open(os.path.join(cartella, "genworld_mini.json"), "w", encoding="utf8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    with open(os.path.join(cartella, "LEGGIMI.txt"), "w", encoding="utf8") as f:
        f.write(f"{etichetta}\n\nMini mappa di GenWorld ('{chiave}'): {nota}\nPiatta, creativa, senza mostri.\n")
    return meta


def mappa_vulcano(cartella: str, etichetta: str = "Vulcano") -> dict:
    from . import mappa as M
    from . import vulcani as U
    from .motore import LIVELLO_MARE as LM
    from .motore import blocchi_chunk, fetta
    H = W = LATO
    cls = np.full((H, W), M.PIANURA, np.uint8)
    h = np.full((H, W), SUPERFICIE + 1, np.int32)
    v = U.Vulcano(z=H // 2, x=W // 2, raggio=55, altezza=48, raggio_cratere=9, profondita_cratere=10,
                  quota_base=float(SUPERFICIE + 1), seme=1)
    c, h2, lava, q_lava = U.modella(cls, h, [v])
    colata = U.colate(h2, c, [v])
    manto, piede = U.manto(c, seed=1), U.piede(c, seed=1)
    liv = np.where(lava, np.round(q_lava), LM).astype(np.int32)

    def costruisci(m, sx, sz, ctx):
        return blocchi_chunk(m, fetta(h2, sx, sz), fetta(c, sx, sz), fetta(liv, sx, sz), None, None,
                             fetta(lava, sx, sz), fetta(colata, sx, sz), manto_c=fetta(manto, sx, sz),
                             piede_c=fetta(piede, sx, sz), ox=sx, oz=sz)

    _mondo_da_terreno(cartella, etichetta, (0, int(h2.max()) + 8, 70), costruisci)
    return _scrivi_meta(cartella, "vulcano", etichetta,
                        "cono vulcanico con cratere, lava, colate e pietra lucida (pipeline vera, terreno sintetico)")


def mappa_mura(cartella: str, etichetta: str = "Mura cittadine") -> dict:
    from . import citta as CT
    from . import mappa as M
    from .motore import ORLO_VARCO, blocchi_chunk, fetta, fetta_orlo
    H = W = LATO
    cls = np.full((H, W), M.PIANURA, np.uint8)
    h = np.full((H, W), SUPERFICIE + 1, np.int32)
    liv = np.zeros((H, W), np.float32)
    _, h2, _, muro, citta, _, _, cls2, _ = CT.pianifica(cls, h, liv, [(H // 2, W // 2, 70)], seed=1)
    if not citta or not citta[0].murata:
        raise RuntimeError("nessuna citta' murata sulla mappa sintetica")
    c = citta[0]
    piazze = [(c.piazza[0], c.piazza[1], c.raggio_piazza, c.forma)]

    def costruisci(m, sx, sz, ctx):
        return blocchi_chunk(m, fetta(h2, sx, sz), fetta(cls2, sx, sz), muro_c=fetta(muro, sx, sz), ox=sx, oz=sz,
                             muro_orlo_c=fetta_orlo(muro, sx, sz, ORLO_VARCO), piazze=piazze)

    _mondo_da_terreno(cartella, etichetta, (0, SUPERFICIE + 12, c.lato + 12), costruisci)
    return _scrivi_meta(cartella, "mura", etichetta,
                        "cinta muraria con torri, porte, scale e piazza (senza le case): pipeline vera")


def mappa_miniera(cartella: str, etichetta: str = "Miniera") -> dict:
    from . import mappa as M
    from . import miniere as MI
    from . import sottosuolo as SS
    from .motore import _dal_chunk, blocchi_chunk, fetta
    H = W = LATO
    zz, xx = np.mgrid[0:H, 0:W]
    collina = SUPERFICIE + 1 + 34.0 * np.exp(-(((zz - H / 2) ** 2 + (xx - W / 2) ** 2) / (2 * 38.0 ** 2)))
    h = np.round(collina).astype(np.int32)
    cls = np.full((H, W), M.MONTAGNA, np.uint8)
    nulla = np.zeros((H, W), bool)
    miniere = []
    for seme in range(51, 80):
        miniere = MI.pianifica(h, nulla, acqua=nulla, evita=None, densita=1.0, seed=seme, celle_per=20_000)
        if miniere:
            break
    if not miniere:
        raise RuntimeError("nessuna miniera sulla collina sintetica")
    indice = MI.indice_per_chunk(miniere)

    def costruisci(m, sx, sz, ctx):
        if "tav" not in ctx:
            ctx["tav"], ctx["ss"] = MI.Tavolozza(m), SS.Tavolozza(m)
        out = blocchi_chunk(m, fetta(h, sx, sz), fetta(cls, sx, sz), ox=sx, oz=sz)
        MI.posa(out, ctx["tav"], fetta(h, sx, sz), sx, sz, -64, miniere, _dal_chunk(indice, sx, sz),
                ctx["ss"].scavabile, seed=53)
        return out

    mn = miniere[0]
    _mondo_da_terreno(cartella, etichetta, (mn.x - LATO // 2, int(h.max()) + 10, mn.z - LATO // 2 + 12), costruisci)
    return _scrivi_meta(cartella, "miniere", etichetta,
                        f"portale, rampa e gallerie di una miniera su una collina sintetica ({len(miniere)} pozzi); "
                        "forzieri vuoti")
