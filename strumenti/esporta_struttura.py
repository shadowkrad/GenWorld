"""Esporta strutture in formato JSON per il 3D Voxel Viewer."""

import json
import os
import sys
from typing import Any

import numpy as np

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RADICE)

from genworld import avamposti as AV
from genworld import edifici as E
from genworld import torri as TR

DIREZIONE = {E.NORD: "north", E.SUD: "south", E.OVEST: "west", E.EST: "east"}


class TavolozzaVoxel:
    """Tavolozza che registra i blocchi universali per l'anteprima 3D."""

    def __init__(self):
        self.aria = 0
        self.blocchi: dict[int, dict[str, Any]] = {
            0: {"name": "air"}
        }
        self._prossimo_id = 1
        self._mappa: dict[str, int] = {}
        self.blocco: dict[tuple[str, str], int] = {}

        # Prepopola le palette per gli edifici
        for nome, p in E.PALETTE.items():
            self.blocco[(nome, "muro")] = self._registra(p.muro[0], **p.muro[1])
            self.blocco[(nome, "telaio")] = self._registra(p.telaio[0], **p.telaio[1])
            self.blocco[(nome, "pavimento")] = self._registra(p.pavimento[0], **p.pavimento[1])
            self.blocco[(nome, "basamento")] = self._registra(p.basamento[0], **p.basamento[1])
            self.blocco[(nome, "palo")] = self._registra("log", axis="y", material=p.legno, stripped="true")

        self.vetro = self._registra("glass_pane")
        self.vetro_pieno = self._registra("glass")
        self.torcia = self._registra("torch", facing="up")
        self.falo = self._registra("campfire", signal_fire="true")
        self.fieno = self._registra("hay_block", axis="y")
        self.letto = self._registra("bed", part="head", facing="north")
        self.letto_piedi = self._registra("bed", part="foot", facing="north")

    def _registra(self, nome: str, **prop: str) -> int:
        chiave = nome + ":" + ",".join(f"{k}={v}" for k, v in sorted(prop.items()))
        if chiave in self._mappa:
            return self._mappa[chiave]
        nid = self._prossimo_id
        self._prossimo_id += 1
        info = {"name": nome}
        if prop:
            info["props"] = prop
        self.blocchi[nid] = info
        self._mappa[chiave] = nid
        return nid

    def scala(self, materiale: str, verso: int, meta: str = "bottom") -> int:
        v = DIREZIONE.get(verso, "north")
        return self._registra("stairs", material=materiale, facing=v, half=meta, shape="straight")

    def porta(self, materiale: str, verso: int, meta: str) -> int:
        v = DIREZIONE.get(verso, "north")
        return self._registra("door", material=materiale, facing=v, half=meta)

    def staccionata(self, materiale: str) -> int:
        return self._registra("fence", material=materiale)

    def cancello(self, materiale: str, verso: int) -> int:
        v = DIREZIONE.get(verso, "north")
        return self._registra("fence_gate", material=materiale, facing=v)

    def trave(self, materiale: str, asse: str) -> int:
        return self._registra("log", material=materiale, axis=asse, stripped="false")

    def b(self, nome: str, **prop: str) -> int:
        return self._registra(nome, **prop)


def esporta_edificio(tipologia: str, stile: str = "prato", larghezza: int = 11,
                     profondita: int = 11, piani: int = 1, seme: int = 42) -> dict:
    """Costruisce un edificio procedurale e lo serializza per il viewer."""
    tav = TavolozzaVoxel()
    ed = E.Edificio(
        x=2, z=2,
        larghezza=larghezza, profondita=profondita,
        base=4, piani=piani, seme=seme, stile=stile,
        tipologia=tipologia
    )

    # Dimensioni griglia
    dx = larghezza + 6
    dz = profondita + 6
    dy = ed.base + piani * ed.altezza_piano + ed.falde + 6

    out = np.zeros((dx, dy, dz), dtype=np.int32)
    E.costruisci(out, y0=0, ox=0, oz=0, ed=ed, tav=tav)

    return _griglia_a_json(out, tav, nome=f"{tipologia} ({stile})", dx=dx, dy=dy, dz=dz)


def esporta_avamposto(seme: int = 42) -> dict:
    """Costruisce un campo avamposto e lo serializza."""
    tav = TavolozzaVoxel()

    class FintoScrittore:
        def __init__(self, t):
            self._t = t
            self.id_aria = 0
        def blocco(self, nome, **prop):
            return self._t._registra(nome, **prop)

    fs = FintoScrittore(tav)
    tav_av = AV.Tavolozza(fs)
    dx, dy, dz = 24, 14, 24
    out = np.zeros((dx, dy, dz), dtype=np.int32)

    av = AV.Avamposto(x=12, z=12, y=3, tipo="campo")
    AV._carica_campo(out, tav=tav_av, av=av, ox=0, oz=0, y0=0)

    return _griglia_a_json(out, tav, nome="Avamposto / Bivacco", dx=dx, dy=dy, dz=dz)


def esporta_torre() -> dict:
    """Costruisce la torre con campana, bersaglio e sala comando."""
    tav = TavolozzaVoxel()

    class FintoScrittore:
        def __init__(self, t):
            self._t = t
            self.id_aria = 0
        def blocco(self, nome, **prop):
            return self._t._registra(nome, **prop)

    fs = FintoScrittore(tav)
    tav_tr = TR.Tavolozza(fs)
    dx, dy, dz = 20, 36, 20
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    h_c = np.full((dx, dz), 2, dtype=np.int32)

    torre = TR.Torre(x=10, z=10, ys=2, dx=1, dz=0, nome="Torre di Guardia")
    TR.posa(out, tav=tav_tr, h_c=h_c, ox=0, oz=0, y0=0, torri=[torre], quali=[0], meta=0)

    return _griglia_a_json(out, tav, nome="Torre di Guardia con Capo", dx=dx, dy=dy, dz=dz)


def _griglia_a_json(out: np.ndarray, tav: TavolozzaVoxel, nome: str, dx: int, dy: int, dz: int) -> dict:
    voxels = []
    # Raccogli coordinate con blocchi non d'aria
    nz_x, nz_y, nz_z = np.nonzero(out)
    for x, y, z in zip(nz_x, nz_y, nz_z):
        bid = int(out[x, y, z])
        if bid > 0 and bid in tav.blocchi:
            info = tav.blocchi[bid]
            v = {
                "x": int(x), "y": int(y), "z": int(z),
                "name": info["name"]
            }
            if "props" in info:
                v["props"] = info["props"]
            voxels.append(v)

    return {
        "nome": nome,
        "dimensioni": [int(dx), int(dy), int(dz)],
        "totale_blocchi": len(voxels),
        "voxels": voxels
    }


def genera_tutto():
    """Genera un catalogo completo di strutture salvate in strumenti/strutture.json."""
    catalogo = {}
    tipologie = [
        ("rurale", "prato", 9, 9, 1),
        ("bottega", "prato", 9, 9, 2),
        ("graticcio", "bosco", 9, 10, 2),
        ("locanda", "bosco", 12, 12, 2),
        ("fucina", "montagna", 10, 10, 1),
        ("mulino", "prato", 9, 9, 2),
        ("ranch", "prato", 14, 12, 1),
        ("patrizio", "nobile", 13, 13, 3),
        ("baita", "montagna", 9, 9, 1),
        ("deserto", "deserto", 9, 9, 1),
        ("pescatore", "prato", 9, 9, 1),
        ("giungla", "giungla", 9, 9, 1),
        ("palude", "palude", 9, 9, 1),
        ("savana", "savana", 9, 9, 1),
    ]

    for tipo, stile, l, p, piani in tipologie:
        print(f"Esportazione: {tipo} ({stile})...")
        catalogo[tipo] = esporta_edificio(tipo, stile=stile, larghezza=l, profondita=p, piani=piani)

    print("Esportazione avamposto...")
    catalogo["avamposto"] = esporta_avamposto()

    print("Esportazione torre...")
    catalogo["torre"] = esporta_torre()

    dest_json = os.path.join(RADICE, "strumenti", "strutture.json")
    with open(dest_json, "w", encoding="utf-8") as f:
        json.dump(catalogo, f)

    dest_js = os.path.join(RADICE, "strumenti", "strutture_data.js")
    with open(dest_js, "w", encoding="utf-8") as f:
        f.write("window.CATALOGO_STRUTTURE = " + json.dumps(catalogo) + ";\n")

    print(f"Catalogo salvato con successo in {dest_json} e {dest_js} ({len(catalogo)} strutture).")


if __name__ == "__main__":
    genera_tutto()
