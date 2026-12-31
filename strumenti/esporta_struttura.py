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

    def botola(self, materiale: str, verso: int = 0, meta: str = "bottom", aperta: bool = True) -> int:
        v = DIREZIONE.get(verso, "north")
        return self._registra("trapdoor", material=materiale, facing=v, half=meta, open="true" if aperta else "false")

    def trave(self, materiale: str, asse: str) -> int:
        return self._registra("log", material=materiale, axis=asse, stripped="false")

    def b(self, nome: str, **prop: str) -> int:
        return self._registra(nome, **prop)


# Il diorama della casetta rurale si allarga per far posto agli alberi dietro la casa: tutta la scena e' spostata di
# (x, z) = (3, 4) rispetto al diorama di prima (il mondo di prova della casetta, fatto col vecchio riferimento, resta
# leggibile: il suo `genworld_mini.json` porta l'origine corrispondente).
_SCARTO_RURALE = (3, 4)

# L'ambiente attorno alla casetta rurale come l'ha disegnato Alessio in gioco (2026-11-27), in coordinate del
# diorama PRIMA dello spostamento di `_SCARTO_RURALE`: il sentiero, due querce dietro la casa, erba alta e fiori.
# (x, z) delle zolle di sentiero (a quota del terreno, y = 3)
_AMB_SENTIERO = (
    (-2, 6), (-2, 7), (-2, 8), (-1, 6), (-1, 7), (-1, 8), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10), (1, 5), (1,
    6), (1, 7), (1, 8), (1, 9), (1, 10), (1, 11), (1, 12), (2, 5), (2, 6), (2, 7), (2, 11), (2, 12), (2, 13),
    (2, 14), (3, 13), (3, 14), (4, 13), (4, 14), (5, 13), (5, 14), (5, 15), (6, 13), (6, 14), (6, 15),
)
# (x, y, z) dei tronchi di quercia
_AMB_TRONCHI = (
    (3, 4, -1), (3, 5, -1), (3, 6, -1), (3, 7, -1), (3, 8, -1), (3, 9, -1), (9, 4, -1), (9, 5, -1), (9, 6, -1),
    (9, 7, -1),
)
# (x, y, z) delle foglie di quercia
_AMB_FOGLIE = (
    (3, 4, 2), (1, 4, 1), (1, 4, 2), (1, 7, -3), (1, 7, -2), (1, 7, -1), (1, 7, 0), (1, 7, 1), (1, 8, -2), (1, 8, -1), (1,
    8, 0), (2, 4, 1), (2, 4, 2), (2, 7, -3), (2, 7, -2), (2, 7, -1), (2, 7, 0), (2, 7, 1), (2, 8, -3), (2, 8,
    -2), (2, 8, -1), (2, 8, 0), (2, 8, 1), (2, 9, -2), (2, 9, -1), (2, 10, -1), (3, 7, -3), (3, 7, -2), (3, 7,
    0), (3, 7, 1), (3, 8, -3), (3, 8, -2), (3, 8, 0), (3, 8, 1), (3, 9, -2), (3, 9, 0), (3, 10, -2), (3, 10,
    -1), (3, 10, 0), (4, 7, -3), (4, 7, -2), (4, 7, -1), (4, 7, 0), (4, 7, 1), (4, 8, -3), (4, 8, -2), (4, 8,
    -1), (4, 8, 0), (4, 8, 1), (4, 9, -2), (4, 9, -1), (4, 10, -1), (5, 7, -2), (5, 7, -1), (5, 7, 0), (5, 8,
    -2), (5, 8, -1), (5, 8, 0), (7, 5, -1), (7, 6, -1), (8, 5, -2), (8, 5, -1), (8, 5, 0), (8, 6, -2), (8, 6,
    -1), (8, 6, 0), (8, 7, -2), (8, 7, -1), (8, 7, 0), (8, 8, -1), (9, 5, -2), (9, 5, 0), (9, 6, -2), (9, 6, 0),
    (9, 7, -2), (9, 7, 0), (9, 8, -2), (9, 8, -1), (9, 8, 0), (10, 5, -2), (10, 5, -1), (10, 5, 0), (10, 6, -2),
    (10, 6, -1), (10, 6, 0), (10, 7, -2), (10, 7, -1), (10, 7, 0), (10, 8, -1), (11, 5, -1), (11, 6, -2), (11,
    6, -1), (11, 6, 0),
)
# (x, y, z) dei ciuffi d'erba
_AMB_ERBA = (
    (3, 4, 10), (-3, 4, -2), (-2, 4, -2), (-2, 4, -1), (-2, 4, 0), (-1, 4, -4), (-1, 4, -2), (-1, 4, 4), (-1, 4, 5), (0, 4,
    -2), (0, 4, -1), (1, 4, -2), (1, 4, 0), (1, 4, 3), (2, 4, 0), (2, 4, 3), (2, 4, 4), (2, 4, 8), (2, 4, 9),
    (2, 4, 10), (3, 4, -3), (3, 4, 11),
)
# (x, y, z) dei fiordalisi
_AMB_FIORI = (
    (3, 4, -2),
)
# (x, y, z) dell'erba alta (la meta' bassa; sopra c'e' la meta' alta)
_AMB_ERBA_ALTA = (
    (-1, 4, -1), (-1, 4, 0), (0, 4, 0), (0, 4, 3), (0, 4, 4), (1, 4, -1), (1, 4, 4),
)
# (x, z) del laghetto a ovest della casa, a quota del terreno (la prima lettura dal gioco scartava l'acqua)
_AMB_ACQUA = (
    (-1, 1), (0, 1), (-2, 2), (-1, 2), (0, 2), (-2, 3), (-1, 3),
)


def ambiente_rurale(out, tav, base: int) -> None:
    """Il terreno attorno alla casetta rurale: sentiero, due querce dietro la casa, erba alta e fiori."""
    sx, sz = _SCARTO_RURALE
    dx, dy, dz = out.shape

    def metti(x: int, y: int, z: int, blocco: int) -> None:
        xx, zz = x + sx, z + sz
        if 0 <= xx < dx and 0 <= y < dy and 0 <= zz < dz:
            out[xx, y, zz] = blocco

    sentiero = tav.b("grass_path")
    for x, z in _AMB_SENTIERO:
        metti(x, base - 1, z, sentiero)
    acqua = tav.b("water")
    for x, z in _AMB_ACQUA:
        metti(x, base - 1, z, acqua)
    tronco = tav.trave("oak", "y")
    for x, y, z in _AMB_TRONCHI:
        metti(x, y, z, tronco)
    foglia = tav.b("leaves", material="oak", persistent="true")
    for x, y, z in _AMB_FOGLIE:
        metti(x, y, z, foglia)
    for x, y, z in _AMB_ERBA:
        metti(x, y, z, tav.b("plant", plant_type="grass"))
    for x, y, z in _AMB_FIORI:
        metti(x, y, z, tav.b("plant", plant_type="cornflower"))
    for x, y, z in _AMB_ERBA_ALTA:
        metti(x, y, z, tav.b("double_plant", half="lower", plant_type="tall_grass"))
        metti(x, y + 1, z, tav.b("double_plant", half="upper", plant_type="tall_grass"))


# la vegetazione attorno alla casa a graticcio nel mondo di Alessio (erba, fiori, la quercia davanti al vialetto):
# solo per il diorama del catalogo, la casa nel mondo la prende dal bioma
_AMB_GRATICCIO_TIPI = (
    ('plant', {'plant_type': 'grass'}), ('plant', {'plant_type': 'dandelion'}), ('plant', {'plant_type':
    'oxeye_daisy'}), ('double_plant', {'half': 'lower', 'plant_type': 'tall_grass'}), ('plant', {'plant_type':
    'poppy'}), ('plant', {'plant_type': 'azure_bluet'}), ('log', {'axis': 'y', 'material': 'oak', 'stripped':
    'false'}), ('double_plant', {'half': 'upper', 'plant_type': 'tall_grass'}), ('leaves', {'check_decay': 'false',
    'distance': '3', 'material': 'oak', 'persistent': 'false'}), ('leaves', {'check_decay': 'false', 'distance':
    '2', 'material': 'oak', 'persistent': 'false'}), ('leaves', {'check_decay': 'false', 'distance': '4',
    'material': 'oak', 'persistent': 'false'}), ('leaves', {'check_decay': 'false', 'distance': '1', 'material':
    'oak', 'persistent': 'false'}), ('plant', {'plant_type': 'orange_tulip'}),
)
_AMB_GRATICCIO = (
    (4, 4, 3, 0), (5, 4, 3, 0), (2, 4, 4, 0), (3, 4, 4, 0), (4, 4, 4, 1), (-1, 4, 5, 0), (3, 4, 5, 2), (4, 4, 5, 0),
    (5, 4, 5, 0), (6, 4, 5, 0), (-2, 4, 6, 0), (-1, 4, 6, 3), (0, 4, 6, 0), (1, 4, 6, 0), (3, 4, 6, 3), (4, 4, 6,
    3), (5, 4, 6, 0), (-2, 4, 7, 0), (-1, 4, 7, 0), (0, 4, 7, 1), (1, 4, 7, 3), (3, 4, 7, 0), (4, 4, 7, 0), (5, 4,
    7, 1), (6, 4, 7, 0), (-3, 4, 8, 0), (-2, 4, 8, 1), (-1, 4, 8, 0), (0, 4, 8, 3), (1, 4, 8, 0), (5, 4, 8, 3), (6,
    4, 8, 0), (-4, 4, 9, 0), (-1, 4, 9, 0), (0, 4, 9, 0), (1, 4, 9, 3), (5, 4, 9, 0), (6, 4, 9, 1), (-2, 4, 10, 0),
    (-1, 4, 10, 0), (0, 4, 10, 4), (1, 4, 10, 0), (5, 4, 10, 0), (6, 4, 10, 0), (-3, 4, 11, 0), (-2, 4, 11, 0), (-1,
    4, 11, 0), (0, 4, 11, 3), (1, 4, 11, 0), (2, 4, 11, 0), (5, 4, 11, 0), (6, 4, 11, 0), (-3, 4, 12, 0), (-2, 4,
    12, 5), (-1, 4, 12, 0), (0, 4, 12, 0), (1, 4, 12, 1), (2, 4, 12, 0), (5, 4, 12, 3), (6, 4, 12, 3), (-3, 4, 13,
    0), (-2, 4, 13, 0), (1, 4, 13, 0), (4, 4, 13, 0), (5, 4, 13, 0), (6, 4, 13, 3), (5, 4, 14, 3), (6, 4, 14, 3),
    (5, 4, 15, 3), (6, 4, 15, 3), (1, 4, 16, 0), (2, 4, 16, 0), (5, 4, 16, 1), (6, 4, 16, 0), (17, 4, 16, 0), (2, 4,
    17, 1), (3, 4, 17, 0), (15, 4, 17, 0), (16, 4, 17, 1), (1, 4, 18, 0), (3, 4, 18, 3), (15, 4, 18, 0), (17, 4, 18,
    0), (18, 4, 18, 0), (2, 4, 19, 0), (3, 4, 19, 3), (4, 4, 19, 3), (13, 4, 19, 0), (14, 4, 19, 3), (15, 4, 19, 3),
    (16, 4, 19, 0), (18, 4, 19, 4), (3, 4, 20, 0), (13, 4, 20, 4), (14, 4, 20, 0), (15, 4, 20, 3), (16, 4, 20, 0),
    (18, 4, 20, 0), (0, 4, 21, 0), (4, 4, 21, 0), (14, 4, 21, 4), (15, 4, 21, 6), (16, 4, 21, 0), (17, 4, 21, 0),
    (19, 4, 21, 0), (14, 4, 22, 0), (15, 4, 22, 0), (16, 4, 22, 3), (17, 4, 22, 0), (18, 4, 22, 1), (20, 4, 22, 1),
    (13, 4, 23, 0), (15, 4, 23, 0), (16, 4, 23, 0), (17, 4, 23, 3), (18, 4, 23, 0), (20, 4, 23, 0), (14, 4, 24, 0),
    (15, 4, 24, 0), (18, 4, 24, 0), (19, 4, 24, 0), (15, 4, 25, 0), (17, 4, 25, 0), (-1, 5, 6, 7), (3, 5, 6, 7), (4,
    5, 6, 7), (1, 5, 7, 7), (0, 5, 8, 7), (5, 5, 8, 7), (1, 5, 9, 7), (0, 5, 11, 7), (5, 5, 12, 7), (6, 5, 12, 7),
    (6, 5, 13, 7), (5, 5, 14, 7), (6, 5, 14, 7), (5, 5, 15, 7), (6, 5, 15, 7), (3, 5, 18, 7), (3, 5, 19, 7), (4, 5,
    19, 7), (14, 5, 19, 7), (15, 5, 19, 7), (15, 5, 20, 7), (15, 5, 21, 6), (16, 5, 22, 7), (17, 5, 23, 7), (15, 6,
    21, 6), (14, 7, 19, 8), (15, 7, 19, 9), (16, 7, 19, 8), (17, 7, 19, 10), (13, 7, 20, 8), (14, 7, 20, 9), (15, 7,
    20, 11), (16, 7, 20, 9), (17, 7, 20, 8), (13, 7, 21, 9), (14, 7, 21, 11), (15, 7, 21, 6), (16, 7, 21, 11), (17,
    7, 21, 9), (13, 7, 22, 8), (14, 7, 22, 9), (15, 7, 22, 11), (16, 7, 22, 9), (17, 7, 22, 8), (14, 7, 23, 8), (15,
    7, 23, 9), (16, 7, 23, 8), (14, 8, 19, 8), (15, 8, 19, 9), (16, 8, 19, 8), (13, 8, 20, 8), (14, 8, 20, 9), (15,
    8, 20, 11), (16, 8, 20, 9), (17, 8, 20, 8), (13, 8, 21, 9), (14, 8, 21, 11), (15, 8, 21, 6), (16, 8, 21, 11),
    (17, 8, 21, 9), (13, 8, 22, 8), (14, 8, 22, 9), (15, 8, 22, 11), (16, 8, 22, 9), (17, 8, 22, 8), (13, 8, 23,
    10), (14, 8, 23, 8), (15, 8, 23, 9), (16, 8, 23, 8), (14, 9, 20, 9), (15, 9, 20, 11), (16, 9, 20, 9), (14, 9,
    21, 11), (15, 9, 21, 6), (16, 9, 21, 11), (14, 9, 22, 9), (15, 9, 22, 11), (15, 10, 20, 9), (14, 10, 21, 9),
    (15, 10, 21, 11), (16, 10, 21, 9), (15, 10, 22, 9), (9, 11, 4, 1), (10, 11, 4, 12), (13, 11, 4, 4), (14, 11, 4,
    1), (5, 11, 8, 4), (18, 11, 8, 12), (5, 11, 9, 1), (18, 11, 9, 2), (5, 11, 13, 4), (18, 11, 13, 2), (5, 11, 14,
    12), (18, 11, 14, 4), (9, 11, 18, 1), (10, 11, 18, 2), (13, 11, 18, 12), (14, 11, 18, 4),
)


# la neve e la terra attorno alla baita nel mondo di Alessio: solo per il diorama del catalogo (nel mondo la neve la
# mette il clima)
_AMB_BAITA_TIPI = (
    ('dirt', {}), ('snow', {'covered': 'false', 'layers': '1'}),
)
_AMB_BAITA = (
    (-5, 3, 12, 0), (-4, 3, 14, 0), (-3, 3, 14, 0), (-6, 3, 15, 0), (-5, 3, 15, 0), (-4, 3, 15, 0), (-3, 3, 15, 0),
    (-2, 3, 15, 0), (-1, 3, 15, 0), (-5, 3, 16, 0), (-4, 3, 16, 0), (-3, 3, 16, 0), (-2, 3, 16, 0), (-1, 3, 16, 0),
    (1, 3, 16, 0), (-6, 3, 17, 0), (-5, 3, 17, 0), (-4, 3, 17, 0), (-3, 3, 17, 0), (-2, 3, 17, 0), (-1, 3, 17, 0),
    (0, 3, 17, 0), (1, 3, 17, 0), (-6, 3, 18, 0), (-5, 3, 18, 0), (-4, 3, 18, 0), (-3, 3, 18, 0), (-2, 3, 18, 0),
    (-1, 3, 18, 0), (0, 3, 18, 0), (1, 3, 18, 0), (-6, 3, 19, 0), (-5, 3, 19, 0), (-4, 3, 19, 0), (-3, 3, 19, 0),
    (-1, 3, 19, 0), (0, 3, 19, 0), (1, 3, 19, 0), (-4, 3, 20, 0), (-2, 3, 20, 0), (-1, 3, 20, 0), (-2, 4, -2, 1),
    (-1, 4, -2, 1), (-3, 4, -1, 1), (-2, 4, -1, 1), (-1, 4, -1, 1), (-6, 4, 0, 1), (-4, 4, 0, 1), (-3, 4, 0, 1),
    (-2, 4, 0, 1), (-6, 4, 1, 1), (-5, 4, 1, 1), (-4, 4, 1, 1), (-3, 4, 1, 1), (-2, 4, 1, 1), (-6, 4, 2, 1), (-5, 4,
    2, 1), (-4, 4, 2, 1), (-3, 4, 2, 1), (-6, 4, 3, 1), (-5, 4, 3, 1), (-4, 4, 3, 1), (-3, 4, 3, 1), (30, 4, 3, 1),
    (-6, 4, 4, 1), (-5, 4, 4, 1), (-4, 4, 4, 1), (-3, 4, 4, 1), (-2, 4, 4, 1), (29, 4, 4, 1), (30, 4, 4, 1), (-6, 4,
    5, 1), (-3, 4, 5, 1), (-2, 4, 5, 1), (-1, 4, 5, 1), (28, 4, 5, 1), (29, 4, 5, 1), (30, 4, 5, 1), (-2, 4, 6, 1),
    (-1, 4, 6, 1), (0, 4, 6, 1), (28, 4, 6, 1), (29, 4, 6, 1), (-6, 4, 7, 1), (-1, 4, 7, 1), (0, 4, 7, 1), (1, 4, 7,
    1), (27, 4, 7, 1), (28, 4, 7, 1), (-6, 4, 8, 1), (-5, 4, 8, 1), (0, 4, 8, 1), (1, 4, 8, 1), (2, 4, 8, 1), (3, 4,
    8, 1), (4, 4, 8, 1), (27, 4, 8, 1), (28, 4, 8, 1), (-6, 4, 9, 1), (-5, 4, 9, 1), (-4, 4, 9, 1), (1, 4, 9, 1),
    (2, 4, 9, 1), (3, 4, 9, 1), (4, 4, 9, 1), (27, 4, 9, 1), (-5, 4, 10, 1), (-4, 4, 10, 1), (-3, 4, 10, 1), (2, 4,
    10, 1), (3, 4, 10, 1), (4, 4, 10, 1), (26, 4, 10, 1), (27, 4, 10, 1), (-4, 4, 11, 1), (-3, 4, 11, 1), (-2, 4,
    11, 1), (2, 4, 11, 1), (4, 4, 11, 1), (16, 4, 11, 1), (25, 4, 11, 1), (26, 4, 11, 1), (27, 4, 11, 1), (-3, 4,
    12, 1), (-2, 4, 12, 1), (-1, 4, 12, 1), (1, 4, 12, 1), (2, 4, 12, 1), (3, 4, 12, 1), (4, 4, 12, 1), (16, 4, 12,
    1), (24, 4, 12, 1), (25, 4, 12, 1), (26, 4, 12, 1), (-2, 4, 13, 1), (-1, 4, 13, 1), (0, 4, 13, 1), (1, 4, 13,
    1), (2, 4, 13, 1), (3, 4, 13, 1), (4, 4, 13, 1), (16, 4, 13, 1), (23, 4, 13, 1), (24, 4, 13, 1), (25, 4, 13, 1),
    (-1, 4, 14, 1), (0, 4, 14, 1), (1, 4, 14, 1), (2, 4, 14, 1), (3, 4, 14, 1), (4, 4, 14, 1), (16, 4, 14, 1), (22,
    4, 14, 1), (23, 4, 14, 1), (24, 4, 14, 1), (-1, 4, 15, 1), (1, 4, 15, 1), (2, 4, 15, 1), (3, 4, 15, 1), (4, 4,
    15, 1), (16, 4, 15, 1), (22, 4, 15, 1), (23, 4, 15, 1), (-6, 4, 16, 1), (-1, 4, 16, 1), (0, 4, 16, 1), (1, 4,
    16, 1), (2, 4, 16, 1), (3, 4, 16, 1), (4, 4, 16, 1), (5, 4, 16, 1), (6, 4, 16, 1), (7, 4, 16, 1), (11, 4, 16,
    1), (12, 4, 16, 1), (13, 4, 16, 1), (14, 4, 16, 1), (16, 4, 16, 1), (21, 4, 16, 1), (22, 4, 16, 1), (-6, 4, 17,
    1), (-5, 4, 17, 1), (-4, 4, 17, 1), (-3, 4, 17, 1), (-2, 4, 17, 1), (-1, 4, 17, 1), (0, 4, 17, 1), (2, 4, 17,
    1), (3, 4, 17, 1), (4, 4, 17, 1), (5, 4, 17, 1), (6, 4, 17, 1), (7, 4, 17, 1), (8, 4, 17, 1), (9, 4, 17, 1),
    (10, 4, 17, 1), (11, 4, 17, 1), (12, 4, 17, 1), (13, 4, 17, 1), (14, 4, 17, 1), (15, 4, 17, 1), (16, 4, 17, 1),
    (20, 4, 17, 1), (21, 4, 17, 1), (22, 4, 17, 1), (-1, 4, 18, 1), (1, 4, 18, 1), (2, 4, 18, 1), (3, 4, 18, 1), (5,
    4, 18, 1), (6, 4, 18, 1), (9, 4, 18, 1), (10, 4, 18, 1), (11, 4, 18, 1), (12, 4, 18, 1), (13, 4, 18, 1), (19, 4,
    18, 1), (20, 4, 18, 1), (21, 4, 18, 1), (-1, 4, 19, 1), (1, 4, 19, 1), (2, 4, 19, 1), (3, 4, 19, 1), (5, 4, 19,
    1), (6, 4, 19, 1), (7, 4, 19, 1), (8, 4, 19, 1), (9, 4, 19, 1), (10, 4, 19, 1), (11, 4, 19, 1), (12, 4, 19, 1),
    (13, 4, 19, 1), (14, 4, 19, 1), (18, 4, 19, 1), (19, 4, 19, 1), (20, 4, 19, 1), (-5, 4, 20, 1), (-1, 4, 20, 1),
    (0, 4, 20, 1), (1, 4, 20, 1), (2, 4, 20, 1), (11, 4, 20, 1), (12, 4, 20, 1), (13, 4, 20, 1), (14, 4, 20, 1),
    (17, 4, 20, 1), (18, 4, 20, 1), (19, 4, 20, 1), (-6, 4, 21, 1), (-5, 4, 21, 1), (-4, 4, 21, 1), (-3, 4, 21, 1),
    (-2, 4, 21, 1), (-1, 4, 21, 1), (0, 4, 21, 1), (11, 4, 21, 1), (13, 4, 21, 1), (14, 4, 21, 1), (15, 4, 21, 1),
    (16, 4, 21, 1), (17, 4, 21, 1), (18, 4, 21, 1), (-6, 4, 22, 1), (-2, 4, 22, 1), (-1, 4, 22, 1), (0, 4, 22, 1),
    (11, 4, 22, 1), (14, 4, 22, 1), (15, 4, 22, 1), (16, 4, 22, 1), (17, 4, 22, 1), (-3, 4, 23, 1), (-2, 4, 23, 1),
    (-1, 4, 23, 1), (10, 4, 23, 1), (11, 4, 23, 1), (14, 4, 23, 1), (15, 4, 23, 1), (16, 4, 23, 1), (-4, 4, 24, 1),
    (-3, 4, 24, 1), (-2, 4, 24, 1), (-1, 4, 24, 1), (10, 4, 24, 1), (11, 4, 24, 1), (-5, 4, 25, 1), (-4, 4, 25, 1),
    (-3, 4, 25, 1), (10, 4, 25, 1), (-5, 4, 26, 1), (-4, 4, 26, 1), (10, 4, 26, 1), (11, 4, 26, 1), (-6, 4, 27, 1),
    (-5, 4, 27, 1), (10, 4, 27, 1), (11, 4, 27, 1), (-6, 4, 28, 1), (-5, 4, 28, 1), (-6, 4, 29, 1), (-6, 4, 30, 1),
    (-5, 4, 30, 1), (-4, 4, 30, 1), (-5, 4, 31, 1), (-4, 4, 31, 1), (15, 5, 8, 1), (15, 5, 9, 1), (15, 5, 10, 1),
    (15, 5, 11, 1), (6, 5, 15, 1), (7, 5, 15, 1), (8, 5, 15, 1), (9, 5, 15, 1), (10, 5, 15, 1), (14, 6, 8, 1),
)

# l'erba alta, i fiori e l'albero del mulino nel mondo di Alessio: solo per il diorama del catalogo
_AMB_MULINO_TIPI = (
    ('plant', {'plant_type': 'grass'}), ('log', {'axis': 'y', 'material': 'oak', 'stripped': 'false'}),
    ('double_plant', {'half': 'lower', 'plant_type': 'tall_grass'}), ('plant', {'plant_type': 'dandelion'}),
    ('plant', {'plant_type': 'oxeye_daisy'}), ('plant', {'plant_type': 'azure_bluet'}), ('leaves', {'check_decay':
    'false', 'distance': '3', 'material': 'oak', 'persistent': 'false'}), ('leaves', {'check_decay': 'false',
    'distance': '2', 'material': 'oak', 'persistent': 'false'}), ('leaves', {'check_decay': 'false', 'distance':
    '1', 'material': 'oak', 'persistent': 'false'}), ('double_plant', {'half': 'upper', 'plant_type':
    'tall_grass'}), ('leaves', {'check_decay': 'false', 'distance': '4', 'material': 'oak', 'persistent': 'false'}),
)
_AMB_MULINO = (
    (-3, 4, 4, 0), (-1, 4, 4, 0), (2, 4, 4, 0), (17, 4, 4, 1), (1, 4, 5, 0), (-1, 4, 6, 0), (1, 4, 6, 0), (2, 4, 6,
    2), (3, 4, 6, 0), (-2, 4, 7, 0), (2, 4, 7, 0), (3, 4, 7, 0), (-2, 4, 8, 0), (-1, 4, 8, 0), (0, 4, 8, 0), (1, 4,
    8, 0), (2, 4, 8, 3), (16, 4, 8, 0), (-2, 4, 9, 0), (8, 4, 9, 4), (9, 4, 9, 0), (13, 4, 9, 0), (14, 4, 9, 5),
    (15, 4, 9, 0), (16, 4, 9, 0), (-2, 4, 10, 0), (8, 4, 10, 0), (13, 4, 10, 0), (14, 4, 10, 0), (15, 4, 10, 0), (0,
    4, 11, 0), (1, 4, 11, 3), (2, 4, 11, 2), (3, 4, 11, 0), (7, 4, 11, 0), (14, 4, 11, 0), (-2, 4, 12, 0), (1, 4,
    12, 0), (2, 4, 12, 2), (3, 4, 12, 2), (1, 4, 13, 0), (2, 4, 13, 0), (3, 4, 13, 0), (16, 4, 13, 0), (16, 5, 2,
    6), (17, 5, 2, 7), (18, 5, 2, 6), (16, 5, 3, 7), (17, 5, 3, 8), (18, 5, 3, 7), (19, 5, 3, 6), (16, 5, 4, 8),
    (17, 5, 4, 1), (18, 5, 4, 8), (19, 5, 4, 7), (16, 5, 5, 7), (17, 5, 5, 8), (18, 5, 5, 7), (19, 5, 5, 6), (2, 5,
    6, 9), (16, 5, 6, 6), (17, 5, 6, 7), (18, 5, 6, 6), (2, 5, 11, 9), (2, 5, 12, 9), (3, 5, 12, 9), (17, 6, 2, 7),
    (18, 6, 2, 6), (19, 6, 2, 10), (16, 6, 3, 7), (17, 6, 3, 8), (18, 6, 3, 7), (19, 6, 3, 6), (16, 6, 4, 8), (17,
    6, 4, 1), (18, 6, 4, 8), (19, 6, 4, 7), (16, 6, 5, 7), (17, 6, 5, 8), (18, 6, 5, 7), (19, 6, 5, 6), (17, 6, 6,
    7), (18, 6, 6, 6), (19, 6, 6, 10), (16, 7, 3, 7), (17, 7, 3, 8), (16, 7, 4, 8), (17, 7, 4, 1), (18, 7, 4, 8),
    (17, 7, 5, 8), (18, 7, 5, 7), (17, 8, 3, 7), (16, 8, 4, 7), (17, 8, 4, 8), (18, 8, 4, 7), (17, 8, 5, 7),
)

def esporta_edificio(tipologia: str, stile: str = "prato", larghezza: int = 9,
                     profondita: int = 9, piani: int = 1, seme: int = 42) -> dict:
    """Costruisce un edificio procedurale e il suo diorama per il viewer."""
    tav = TavolozzaVoxel()
    
    # Per la casetta rurale la porta è a OVEST, sotto il timpano triangolare
    porta_ed = E.OVEST if tipologia == "rurale" else E.NORD
    if tipologia in ("graticcio", "baita", "deserto", "patrizio", "fornaio"):     # le case di Alessio e il Riad guardano a sud
        porta_ed = E.SUD
    
    # Dimensioni diorama
    if tipologia == "rurale":
        casa_x = 4 + _SCARTO_RURALE[0]
        casa_z = 2 + _SCARTO_RURALE[1]
        dx = larghezza + 12 + _SCARTO_RURALE[0]
        dz = profondita + 12 + _SCARTO_RURALE[1]
    else:
        casa_x = 7                      # margine per la gronda (fino a 3 blocchi), lo sbalzo, i balconi, il pozzo, il recinto
        casa_z = 7
        if tipologia == "fucina":       # dove l'ha messa Alessio nel suo mondo (x 6..17, z 7..18)
            casa_x = 6
        if tipologia == "ranch":        # dove l'ha messa Alessio nel suo mondo (x 5..21, z 3..19)
            casa_x, casa_z = 5, 3
        dx = larghezza + 14
        dz = profondita + 14
        if tipologia == "patrizio":     # dove l'ha messo Alessio nel suo mondo (x 5..19, z 14..26), in 27 x 34
            casa_x, casa_z, dx, dz = 5, 14, 27, 34
        if tipologia == "fornaio":      # il concept 11 x 10, con quattro blocchi di margine
            casa_x, casa_z, dx, dz = 4, 4, 19, 18
        if tipologia == "mulino":       # il disegno di Alessio (nel suo mondo x -1..18, z 3..19), spostato di (5, 1) per stare tutto in 30 x 26
            casa_x, casa_z, dx, dz = 4, 4, 30, 26
        if tipologia == "baita":        # dove l'ha messa Alessio nel suo mondo (x 4..15, z 6..16), in 23 x 23
            casa_x, casa_z, dx, dz = 4, 6, 23, 23
        if tipologia == "locanda":      # dove l'ha messa Alessio nel suo mondo (x 3..20, z -1..16), in 26 x 26: la prima
            casa_x, casa_z, dx, dz = 3, -1, 26, 26      # fila del cortile (z = -1) cade fuori dal diorama
        if tipologia == "graticcio":    # dove l'ha messa Alessio nel suo mondo (x 2..19, z 3..21), in 23 x 24
            casa_x, casa_z, dx, dz = 2, 3, 23, 24
        if tipologia == "deserto":      # il Riad 14 x 12 del concept, con un margine di 4 blocchi di sabbia
            casa_x, casa_z, dx, dz = 4, 4, 22, 20
        if tipologia == "pescatore":    # la palafitta di Alessio: x 1..17, z 10..21, in un diorama di 23 x 27
            casa_x, casa_z, dx, dz = 1, 10, 23, 27
    base = 4
    
    ed = E.Edificio(
        x=casa_x, z=casa_z,
        larghezza=larghezza, profondita=profondita,
        base=base, piani=piani, seme=seme, stile=stile,
        tipologia=tipologia,
        porta=porta_ed
    )
    if tipologia == "pescatore":        # sul lago: il pelo dell'acqua e' a y = 3, la palafitta due blocchi sopra
        ed.base, ed.palafitta, ed.fondale = base + 1, True, base - 3

    dy = ed.base + piani * ed.altezza_piano + ed.falde + 6
    if tipologia == "fornaio":
        dy = max(dy, base + 15)            # il comignolo arriva a base + 11
    if tipologia == "patrizio":
        dy = max(dy, base + 19)            # il comignolo arriva a base + 16
    if tipologia == "rurale":
        dy = max(dy, base + 12)            # il comignolo arriva a base + 10
    if tipologia == "bottega":
        dy = max(dy, base + 19)            # il camino arriva a base + 17
    if tipologia == "pescatore":
        dy = max(dy, base + 12)            # il tetto arriva a base + 10
    if tipologia == "ranch":
        dy = max(dy, base + 12)            # il camino arriva a base + 9
    if tipologia == "fucina":
        dy = max(dy, base + 12)            # il camino arriva a base + 10
    if tipologia == "baita":
        dy = max(dy, base + 14)            # il comignolo arriva a base + 12
    if tipologia == "locanda":
        dy = max(dy, base + 18)            # il camino arriva a base + 16
    if tipologia == "mulino":
        dy = max(dy, base + 22)            # le pale arrivano a base + 20
    if tipologia == "graticcio":
        dy = max(dy, base + 20)            # il colmo arriva a base + 18
    if tipologia == "deserto":
        dy = max(dy, base + 18)            # il pinnacolo della torretta arriva a base + 15
    out = np.zeros((dx, dy, dz), dtype=np.int32)

    # 1. Diorama di terreno naturale a quota terra (y < base)
    stone_id = tav.b("stone")
    dirt_id = tav.b("dirt")
    grass_id = tav.b("grass_block")
    path_id = tav.b("dirt_path")
    water_id = tav.b("water")
    leaf_id = tav.b("oak_leaves")
    log_id = tav.trave("oak", "y")
    poppy_id = tav.b("poppy")
    dand_id = tav.b("dandelion")
    weed_id = tav.b("short_grass")

    for x in range(dx):
        for z in range(dz):
            out[x, base - 3, z] = stone_id
            out[x, base - 2, z] = dirt_id
            out[x, base - 1, z] = grass_id

    # il Riad sta nella sabbia del deserto
    if tipologia == "deserto":
        sabbia = tav.b("sand", variant="normal")
        for x in range(dx):
            for z in range(dz):
                out[x, base - 2, z] = sabbia
                out[x, base - 1, z] = sabbia

    # il capanno del pescatore sta sull'acqua: dal fronte della piattaforma in la' il diorama e' un laghetto
    if tipologia == "pescatore":
        sabbia = tav.b("sand")
        for x in range(0, dx):
            for z in range(11 if dz == 27 else casa_z + 4, dz):      # la palafitta di Alessio: riva a z = 10
                out[x, base - 3, z] = sabbia
                out[x, base - 2, z] = water_id
                out[x, base - 1, z] = water_id

    # la palafitta della palude sta in uno stagno: tutto attorno e' acqua con ninfee
    if tipologia == "palude":
        for x in range(0, dx):
            for z in range(0, dz):
                out[x, base - 3, z] = tav.b("mud")
                out[x, base - 2, z] = water_id
                out[x, base - 1, z] = water_id

    # il selciato di andesite attorno alla bottega (3 blocchi tutt'attorno), come l'ha disegnato Alessio
    if tipologia == "bottega":
        andesite = tav.b("andesite", polished="false")
        for x in range(casa_x - 3, casa_x + larghezza + 3):
            for z in range(casa_z - 3, casa_z + profondita + 3):
                if not (casa_x <= x < casa_x + larghezza and casa_z <= z < casa_z + profondita):
                    out[x, base - 1, z] = andesite

    # la ghiaia del vialetto che arriva alla fucina dalla strada (fuori dal lotto, due blocchi davanti alla facciata)
    if tipologia == "fucina":
        for x in (casa_x + 6, casa_x + 7):
            out[x, base - 1, casa_z - 1] = tav.b("gravel")

    # 2. Dettagli ambientali per il diorama rurale: quelli di Alessio (sentiero, alberelli, erba alta), rifatti a mano
    #    in gioco il 2026-11-27 e riportati da `ambiente_rurale`
    if tipologia == "rurale":
        ambiente_rurale(out, tav, base)

    # 3. Costruzione edificio procedurale
    # `costruisci` lavora su UN chunk di 16 x 16: un edificio piu' largo o profondo (il palazzo patrizio e' 13 x 20,
    # il ranch 14 x 12 a partire da x = 3) veniva tagliato a 16 blocchi. Si costruisce chunk per chunk, e ogni chunk
    # parte dal diorama gia' disegnato, cosi' la fondazione trova il terreno e non lo riempie di pietra.
    for cx in range(0, dx, 16):
        for cz in range(0, dz, 16):
            w, d = min(16, dx - cx), min(16, dz - cz)
            sub = np.zeros((16, dy, 16), dtype=out.dtype)
            sub[:w, :, :d] = out[cx:cx + w, :, cz:cz + d]
            E.costruisci(sub, y0=0, ox=cx, oz=cz, ed=ed, tav=tav)
            out[cx:cx + w, :, cz:cz + d] = sub[:w, :, :d]

    if tipologia == "baita":
        ids = [tav.b(n, **p) for n, p in _AMB_BAITA_TIPI]
        for x, y, z, k in _AMB_BAITA:
            if 0 <= x < dx and 0 <= z < dz and y < dy and (out[x, y, z] == 0 or y < base):
                out[x, y, z] = ids[k]
    if tipologia == "mulino":
        ids = [tav.b(n, **p) for n, p in _AMB_MULINO_TIPI]
        for x, y, z, k in _AMB_MULINO:
            x, z = x + 5, z + 1
            if 0 <= x < dx and 0 <= z < dz and y < dy and out[x, y, z] == 0:
                out[x, y, z] = ids[k]
        tronco = tav.trave("oak", "y")
        for y in range(base, base + 4):
            out[22, y, 5] = tronco                      # l'albero accanto al campo
    if tipologia == "graticcio":
        ids = [tav.b(n, **p) for n, p in _AMB_GRATICCIO_TIPI]
        for x, y, z, k in _AMB_GRATICCIO:
            if 0 <= x < dx and 0 <= z < dz and y < dy and out[x, y, z] == 0:
                out[x, y, z] = ids[k]

    return _griglia_a_json(out, tav, nome=f"{tipologia} ({stile})", dx=dx, dy=dy, dz=dz)


def esporta_avamposto(seme: int = 42) -> dict:
    """Costruisce un campo avamposto e lo serializza con il diorama di terra."""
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

    # Diorama di terreno
    base_y = 3
    stone_id = tav.b("stone")
    dirt_id = tav.b("dirt")
    grass_id = tav.b("grass_block")
    for x in range(dx):
        for z in range(dz):
            out[x, base_y - 3, z] = stone_id
            out[x, base_y - 2, z] = dirt_id
            out[x, base_y - 1, z] = grass_id

    av = AV.Avamposto(x=12, z=12, y=base_y, tipo="campo")
    # `_carica_campo` lavora su UN chunk 16 x 16: il campo (15 x 15, centrato in 12) ne tocca quattro, chunk per chunk
    for cx in range(0, dx, 16):
        for cz in range(0, dz, 16):
            w, d = min(16, dx - cx), min(16, dz - cz)
            sub = np.zeros((16, dy, 16), dtype=out.dtype)
            sub[:w, :, :d] = out[cx:cx + w, :, cz:cz + d]
            AV._carica_campo(sub, tav=tav_av, av=av, ox=cx, oz=cz, y0=0)
            out[cx:cx + w, :, cz:cz + d] = sub[:w, :, :d]

    return _griglia_a_json(out, tav, nome="Avamposto / Bivacco", dx=dx, dy=dy, dz=dz)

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
    bordo_toccato = False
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

            # Controllo blocchi costruttivi che toccano il bordo dell'array (esclusa quota suolo e sfondo/vegetazione)
            if y >= 4 and (x == 0 or x == dx - 1 or z == 0 or z == dz - 1 or y == dy - 1):
                nome_blocco = info["name"]
                if not (nome_blocco.endswith("_leaves") or nome_blocco in ("leaves", "leaves2", "plant", "water", "dirt", "grass_block", "seagrass")):
                    bordo_toccato = True

    if bordo_toccato:
        print(f"  [AVVISO BORDO] '{nome}' tocca il bordo dell'array ({dx}x{dy}x{dz}): possibile troncamento visivo!")

    return {
        "nome": nome,
        "dimensioni": [int(dx), int(dy), int(dz)],
        "totale_blocchi": len(voxels),
        "voxels": voxels
    }


def esporta_mulino_vento() -> dict:
    """Costruisce il mulino a vento da sito e lo serializza."""
    return esporta_sito("mulino", "Mulino a Vento con Pale", 20, 22, 20)


def esporta_sito(tipo: str, nome: str, dx: int, dy: int, dz: int, extra: dict | None = None, y0: int = 2, mare: int | None = None, sottosopra: bool = False) -> dict:
    """Costruisce un sito di `siti.py` (il suo `disegna_*`) su un diorama di prato e lo serializza. `sottosopra`: com'e'
    dall'altra parte, coi blocchi tradotti."""
    from genworld import siti as SI
    tav = TavolozzaVoxel()
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    
    # Basamento terreno
    stone_id = tav.b("stone")
    dirt_id = tav.b("dirt")
    grass_id = tav.b("grass_block")
    for x in range(dx):
        for z in range(dz):
            out[x, :max(y0 - 2, 0), z] = stone_id
            out[x, max(y0 - 2, 0), z] = dirt_id
            out[x, y0 - 1, z] = grass_id
    if mare is not None:                      # un sito sul fondale: sabbia sotto, acqua fino a `mare`
        sabbia, acqua = tav.b("sand"), tav.b("water", level="0")
        out[:, y0 - 1, :] = sabbia
        out[:, y0:mare + 1, :] = acqua

    s = SI.Sito(tipo=tipo, x=dx // 2, z=dz // 2, y=y0, nome=nome, extra=extra or {})
    dis = SI.TIPI[tipo]["disegno"](s)
    for prim in dis.prim:
        if prim[0] == "P":
            _, x, y, z, k_blocco, _v = prim
            if 0 <= x < dx and 0 <= y < dy and 0 <= z < dz:
                if k_blocco == "aria":
                    out[x, y, z] = 0
                else:
                    b_info = SI.BLOCCHI.get(k_blocco, ("stone", {}))
                    bid = tav._registra(b_info[0], **b_info[1])
                    out[x, y, z] = bid
        elif prim[0] == "E":
            _, ecx, ecy, ecz, rx, ry, rz, k_blocco, _v = prim
            if k_blocco == "aria":
                bid = 0
            else:
                b_info = SI.BLOCCHI.get(k_blocco, ("stone", {}))
                bid = tav._registra(b_info[0], **b_info[1])
            for x in range(int(ecx - rx), int(ecx + rx) + 1):
                for y in range(int(ecy - ry), int(ecy + ry) + 1):
                    for z in range(int(ecz - rz), int(ecz + rz) + 1):
                        if 0 <= x < dx and 0 <= y < dy and 0 <= z < dz and                                 ((x - ecx) / rx) ** 2 + ((y - ecy) / ry) ** 2 + ((z - ecz) / rz) ** 2 <= 1.0:
                            if not _v or out[x, y, z] == 0:
                                out[x, y, z] = bid
        elif prim[0] == "B":
            _, x0, y0, z0, x1, y1, z1, k_blocco, _v = prim
            if k_blocco == "aria":
                for x in range(min(x0, x1), max(x0, x1) + 1):
                    for y in range(min(y0, y1), max(y0, y1) + 1):
                        for z in range(min(z0, z1), max(z0, z1) + 1):
                            if 0 <= x < dx and 0 <= y < dy and 0 <= z < dz:
                                out[x, y, z] = 0
            else:
                b_info = SI.BLOCCHI.get(k_blocco, ("stone", {}))
                bid = tav._registra(b_info[0], **b_info[1])
                for x in range(min(x0, x1), max(x0, x1) + 1):
                    for y in range(min(y0, y1), max(y0, y1) + 1):
                        for z in range(min(z0, z1), max(z0, z1) + 1):
                            if 0 <= x < dx and 0 <= y < dy and 0 <= z < dz:
                                out[x, y, z] = bid
    if sottosopra:
        out, tav = _di_la(out, tav, s)
    return _griglia_a_json(out, tav, nome=nome, dx=dx, dy=dy, dz=dz)


def _di_la(out: np.ndarray, tav: TavolozzaVoxel, s) -> tuple:
    """Il diorama visto nel Sottosopra: ogni blocco tradotto e, per il Varco, il portale aperto."""
    from genworld import siti as SI
    from genworld import sottosopra as SP

    class Scrittore:
        id_aria = 0

        def __init__(self):
            self.tav = TavolozzaVoxel()

        def blocco(self, nome, **prop):
            return 0 if nome == "air" else self.tav._registra(nome, **prop)

    m = Scrittore()
    lut = np.zeros(max(tav.blocchi) + 1, np.int32)
    for i, b in tav.blocchi.items():
        nome, prop = SP.traduci(b["name"], b.get("props", {}))
        lut[i] = m.blocco(nome, **prop)
    out = lut[out]
    if s.tipo == "varco":
        for ox in range(0, out.shape[0], 16):
            for oz in range(0, out.shape[2], 16):
                SI.apri_varco(out[ox:ox + 16, :, oz:oz + 16], s, m, ox, oz, 0, 0)
    return out, m.tav


def _diorama_a_chunk(modulo, oggetto, nome: str, giu: int, su: int, quota: int = 90, **posa_extra) -> dict:
    """Posa un oggetto costruito per chunk (`modulo.posa`, `modulo.Tavolozza`) su un terreno piano di
    pietra e lo serializza, tagliato attorno alla sua impronta (`oggetto.bbox()`): `giu` e `su` sono i
    blocchi sotto e sopra la quota `quota`. Sotto la superficie restano solo due strati di terra: le
    cripte, che il codice scava e riveste, si vedono dal basso."""

    class Finto:
        def __init__(self):
            self.ids = {("air", ()): 0}
            self.id_aria = 0

        def blocco(self, nome, **pr):
            return self.ids.setdefault((nome, tuple(sorted(pr.items()))), len(self.ids))

    Y0, ALT = -64, 320
    s = Finto()
    tav = modulo.Tavolozza(s)
    x0, z0, x1, z1 = oggetto.bbox()
    pietra = s.blocco("stone")
    regione = {}
    for cz in range(z0 // 16, z1 // 16 + 1):
        for cx in range(x0 // 16, x1 // 16 + 1):
            out = np.zeros((16, ALT, 16), np.uint32)
            ys = np.arange(Y0, Y0 + ALT)[None, :, None]
            out[np.broadcast_to(ys < quota, out.shape)] = pietra
            h = np.full((16, 16), quota, np.int32)
            modulo.posa(out, tav, h, cx * 16, cz * 16, Y0, [oggetto], [0], meta=0, **posa_extra)
            regione[(cx, cz)] = out
    ya, yb = quota - giu, quota + su
    ax, az = x0 - 3, z0 - 3
    dx, dz = x1 - x0 + 7, z1 - z0 + 7
    dy = yb - ya
    voxel = TavolozzaVoxel()
    erba, terra = voxel.b("grass_block"), voxel.b("dirt")
    mappa = {0: 0}
    for (n, pr), i in s.ids.items():
        if i:
            mappa[i] = voxel._registra(n, **dict(pr))
    griglia = np.zeros((dx, dy, dz), np.int32)
    for (cx, cz), out in regione.items():
        for y in range(ya, yb):
            piano = out[:, y - Y0, :]
            for lx in range(16):
                for lz in range(16):
                    b = int(piano[lx, lz])
                    if not b:
                        continue
                    gx, gz = cx * 16 + lx - ax, cz * 16 + lz - az
                    if not (0 <= gx < dx and 0 <= gz < dz):
                        continue
                    if b == pietra and y < quota:
                        # il riempimento di pietra del terreno finto: solo la crosta
                        if y >= quota - 2:
                            griglia[gx, y - ya, gz] = erba if y == quota - 1 else terra
                        continue
                    griglia[gx, y - ya, gz] = mappa[b]
    return _griglia_a_json(griglia, voxel, nome=nome, dx=dx, dy=dy, dz=dz)


def esporta_castello() -> dict:
    """Il castello in rovina (`castello.py`) con la sua cripta."""
    from genworld import castello as CS
    c = CS.Castello(x=250, z=250, ys=90, dx=1, dz=0, nome="Castel Malvento",
                    capo="Re Spettro Aldovrando", specie="scheletro_nero", seme=4)
    return _diorama_a_chunk(CS, c, "Castello in rovina", CS.PROFONDITA + 3, 24)


def esporta_fortezza() -> dict:
    """La fortezza militare (`fortezze.py`, 29 x 29) con il maschio, le torri d'angolo e il cortile."""
    from genworld import fortezze as FZ
    f = FZ.Fortezza(x=250, z=250, ys=90, dx=1, dz=0, nome="Barone Rotger", seme=3)
    return _diorama_a_chunk(FZ, f, "Fortezza militare", 4, 40)


def esporta_dungeon() -> dict:
    """La rovina con cripta (`dungeon.py`): rovina 9 x 9 in superficie, pozzo e cinque camere."""
    from genworld import dungeon as DG
    d = DG.Dungeon(x=150, z=150, ys=90, dx=1, dz=0, mob="skeleton", seme=5)
    d.scatole = DG._scatole(90)
    return _diorama_a_chunk(DG, d, "Rovina con cripta", DG.PROFONDITA + 3, 12)


def esporta_arredi() -> dict:
    """I dieci arredi urbani del concept (docs/concept/arredi) su un diorama di piazza, in due righe."""
    from genworld import arredi as A
    from genworld import template as TM
    tav = TavolozzaVoxel()
    ver = TM.traduttore()
    rng = np.random.default_rng(1)
    pezzi = [A.lampione(), A.lampione_a_braccio("+x"), A.campana(), A.fontana_piccola(), A.braciere(),
             A.fontana(), A.pozzo(), A.panchina(), A.piazzetta(4, 4, 0, rng), A.giardino(5, 5, 0, rng)]
    dx, dy, dz = 46, 14, 28
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    out[:, 0, :] = tav.b("stone")
    out[:, 1, :] = tav.b("dirt")
    out[:, 2, :] = tav.b("grass_block")
    # le origini sono quelle del mondo di Alessio (2026-12-02): il braciere (5 x 5) e la panchina (5 x 1) sono cresciuti
    # di un blocco per parte, la piazzetta e' il suo selciato 4 x 4
    ox = [2, 10, 16, 24, 31, 2, 14, 25, 32, 40]
    oz = [4, 4, 4, 4, 3, 16, 16, 18, 19, 18]
    for d, x0, z0 in zip(pezzi, ox, oz):
        m = d.modello(ver)
        y0 = 3 - d.sotto                     # gli strati nel terreno scendono sotto l'erba
        ids = {}
        for i, (nome, prop) in enumerate(m.tavolozza):
            ids[i] = tav._registra(nome, **{k: str(v) for k, v in dict(prop).items()})
        for (x, y, z), v in np.ndenumerate(m.celle):
            if v >= 0 and 0 <= x0 + x < dx and 0 <= y0 + y < dy and 0 <= z0 + z < dz:
                out[x0 + x, y0 + y, z0 + z] = ids[int(v)]
    return _griglia_a_json(out, tav, nome="Arredi urbani (10 pezzi)", dx=dx, dy=dy, dz=dz)


def esporta_bordostrada() -> dict:
    """Pietra miliare, santella e carovana (docs/concept/bordostrada) lungo un tratto di strada di ciottoli."""
    from genworld import bordostrada as BS
    from genworld import template as TM
    tav = TavolozzaVoxel()
    ver = TM.traduttore()
    dx, dy, dz = 34, 10, 14
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    out[:, 0, :] = tav.b("stone")
    out[:, 1, :] = tav.b("dirt")
    out[:, 2, :] = tav.b("grass_block")
    out[:, 2, 5:9] = tav.b("cobblestone")                      # la strada
    # le origini sono quelle del mondo di Alessio (2026-12-02): la santella e' larga 5 (un blocco in piu' per parte),
    # la carovana comincia un blocco prima (la sponda di dietro) e non ha piu' il fuoco davanti
    pezzi = [(BS.miliare("+z"), 3, 3), (BS.santella("+z"), 9, 2), (BS.carovana("+x"), 21, 9)]
    for d, x0, z0 in pezzi:
        m = d.modello(ver)
        ids = {i: tav._registra(nome, **{k: str(v) for k, v in dict(prop).items()})
               for i, (nome, prop) in enumerate(m.tavolozza)}
        for (x, y, z), v in np.ndenumerate(m.celle):
            if v >= 0 and 0 <= x0 + x < dx and 0 <= 3 + y < dy and 0 <= z0 + z < dz:
                out[x0 + x, 3 + y, z0 + z] = ids[int(v)]
    return _griglia_a_json(out, tav, nome="Bordo strada (miliare, santella, carovana)", dx=dx, dy=dy, dz=dz)


def esporta_banco() -> dict:
    """Il banco del mercato (docs/concept/banchi) su un diorama di lastricato."""
    tav = TavolozzaVoxel()
    dx, dy, dz = 20, 12, 18
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    out[:, 0, :] = tav.b("stone")
    out[:, 1, :] = tav.b("dirt")
    out[:, 2, :] = tav.b("grass_block")
    b = E.Banco(x=9, z=4, base=3, verso=E.SUD, merce="frutta", seme=3)     # cliente a sud: il disegno senza giri
    sub = np.zeros((16, dy, 16), dtype=out.dtype)
    sub[:, :, :] = out[:16, :, :16]
    E.costruisci_banco(sub, 0, 0, 0, b, tav)
    out[:16, :, :16] = sub
    return _griglia_a_json(out, tav, nome="Banco del mercato", dx=dx, dy=dy, dz=dz)


def esporta_veliero() -> dict:
    """Il veliero (`velieri.py`) in mare: l'acqua fino alla linea di galleggiamento, la stiva d'aria."""
    from genworld import template as TM
    from genworld import velieri as VE
    m = VE.modello_veliero(TM.traduttore((1, 21, 4)))
    tav = TavolozzaVoxel()
    ox, oz = 3, 3
    dx, dy, dz = m.dx + 2 * ox, m.dy + 1, m.dz + 2 * oz
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    acqua = tav._registra("water", level="0")
    # si lascia lo scafo scendere sotto il fondo: il mare occupa gli strati 0..linea_acqua
    for x in range(dx):
        for z in range(dz):
            for y in range(m.linea_acqua + 1):
                out[x, y, z] = acqua
    ids = {}
    for x in range(m.dx):
        for y in range(m.dy):
            for z in range(m.dz):
                i = int(m.celle[x, y, z])
                if i < 0:
                    continue
                nome, prop = m.tavolozza[i]
                nome = nome.replace("universal_minecraft:", "")
                if nome == "air":
                    out[x + ox, y, z + oz] = 0
                    continue
                if i not in ids:
                    ids[i] = tav._registra(nome, **{k: str(v) for k, v in prop.items()})
                out[x + ox, y, z + oz] = ids[i]
    return _griglia_a_json(out, tav, nome="Veliero d'alto mare", dx=dx, dy=dy, dz=dz)


def esporta_reggia() -> dict:
    """Il castello monumentale (`reggia.py`) su un prato, con un margine di tre blocchi."""
    from genworld import reggia as RE
    from genworld import template as TM
    m = RE.modello_reggia(TM.traduttore((1, 21, 4)))
    tav = TavolozzaVoxel()
    mg = 3
    dx, dy, dz = m.dx + 2 * mg, m.dy + 1, m.dz + 2 * mg
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    terra, erba = tav.b("dirt"), tav.b("grass_block")
    out[:, 0, :] = terra
    out[:, 1, :] = erba
    ids = {}
    for x in range(m.dx):
        for y in range(m.dy):
            for z in range(m.dz):
                i = int(m.celle[x, y, z])
                if i < 0:
                    continue
                nome, prop = m.tavolozza[i]
                nome = nome.replace("universal_minecraft:", "")
                if nome == "air":
                    out[x + mg, y + 1, z + mg] = 0
                    continue
                if i not in ids:
                    ids[i] = tav._registra(nome, **{k: str(v) for k, v in prop.items()})
                out[x + mg, y + 1, z + mg] = ids[i]
    return _griglia_a_json(out, tav, nome="Castello monumentale", dx=dx, dy=dy, dz=dz)


def _disegni_a_json(disegni: list, nome: str, mg: int = 3, mare: tuple | None = None) -> dict:
    """Uno o piu' `arredi.Disegno` affiancati lungo x su un prato (o, con `mare=(x_terra, livello)`, su una
    riva: terra per x < x_terra, acqua oltre, fino a `livello`)."""
    from genworld import template as TM
    ver = TM.traduttore((1, 21, 4))
    modelli = [d.modello(ver) for d in disegni]
    dx = sum(m.dx for m in modelli) + mg * (len(modelli) + 1)
    dy = max(m.dy for m in modelli) + (1 if mare is None else 2)
    dz = max(m.dz for m in modelli) + 2 * mg
    out = np.zeros((dx, dy + 2, dz), dtype=np.int32)
    tav = TavolozzaVoxel()
    terra, erba, acqua = tav.b("dirt"), tav.b("grass_block"), tav.b("water", level="0")
    if mare is None:
        out[:, 0, :] = terra
        out[:, 1, :] = erba
        base = 2
    else:
        x_terra, livello = mare
        out[:, 0, :] = terra
        for x in range(dx):
            if x < x_terra:
                out[x, 1:livello, :] = terra
                out[x, livello, :] = erba
            else:
                out[x, 1:livello + 1, :] = acqua
        base = 1
    cursore = mg
    for m in modelli:
        ids = {}
        for x in range(m.dx):
            for y in range(m.dy):
                for z in range(m.dz):
                    i = int(m.celle[x, y, z])
                    if i < 0:
                        continue
                    n, prop = m.tavolozza[i]
                    n = n.replace("universal_minecraft:", "")
                    if n == "air":
                        continue
                    if i not in ids:
                        ids[i] = tav._registra(n, **{k: str(v) for k, v in prop.items()})
                    out[cursore + x, base + y, mg + z] = ids[i]
        cursore += m.dx + mg
    return _griglia_a_json(out, tav, nome=nome, dx=dx, dy=dy + 2, dz=dz)


def esporta_molo() -> dict:
    from genworld import porti as PO
    return _disegni_a_json([PO.molo(14)], "Molo di legno", mare=(5, PO.PALI - 1))


def esporta_porto() -> dict:
    from genworld import porti as PO
    return _disegni_a_json([PO.porto()], "Porto con pontili e gru", mare=(3, PO.PALI - 1))


def esporta_faro() -> dict:
    from genworld import porti as PO
    return _disegni_a_json([PO.faro()], "Faro a fasce")


def esporta_megaliti() -> dict:
    from genworld import ruderi as RU
    return _disegni_a_json([RU.cromlech(3), RU.tempio(3), RU.dolmen(3)], "Megaliti (cromlech, tempio, dolmen)")


def esporta_avamposto_chunk(tipo: str, nome: str) -> dict:
    """Cimitero o portale (`avamposti.posa`, per chunk) su un diorama di prato."""
    tav = TavolozzaVoxel()

    class FintoScrittore:
        def __init__(self, t):
            self._t = t
            self.id_aria = 0

        def blocco(self, n, **prop):
            return self._t._registra(n, **prop)

    tav_av = AV.Tavolozza(FintoScrittore(tav))
    dx, dy, dz = 24, 16, 24
    out = np.zeros((dx, dy, dz), dtype=np.int32)
    base_y = 3
    pietra, terra, erba = tav.b("stone"), tav.b("dirt"), tav.b("grass_block")
    out[:, base_y - 3, :] = pietra
    out[:, base_y - 2, :] = terra
    out[:, base_y - 1, :] = erba
    av = AV.Avamposto(x=12, z=12, y=base_y, tipo=tipo)
    for cx in range(0, dx, 16):
        for cz in range(0, dz, 16):
            w, d = min(16, dx - cx), min(16, dz - cz)
            sub = np.zeros((16, dy, 16), dtype=out.dtype)
            sub[:w, :, :d] = out[cx:cx + w, :, cz:cz + d]
            AV.posa(sub, tav_av, cx, cz, 0, [av], [0])
            out[cx:cx + w, :, cz:cz + d] = sub[:w, :, :d]
    return _griglia_a_json(out, tav, nome=nome, dx=dx, dy=dy, dz=dz)


def genera_tutto():
    """Genera un catalogo completo di strutture salvate in strumenti/strutture.json."""
    catalogo = {}
    tipologie = [
        ("rurale", "prato", 9, 9, 1),
        ("bottega", "prato", 9, 9, 2),
        ("graticcio", "bosco", 18, 19, 2),
        ("locanda", "bosco", 18, 18, 2),
        ("fucina", "montagna", 12, 12, 1),
        ("mulino", "prato", 20, 17, 2),
        ("ranch", "prato", 17, 17, 1),
        ("patrizio", "nobile", 15, 13, 2),
        ("baita", "montagna", 12, 11, 1),
        ("deserto", "deserto", 14, 12, 1),
        ("fornaio", "prato", 11, 10, 2),
        ("pescatore", "prato", 17, 12, 1),
        ("giungla", "giungla", 9, 9, 1),
        ("palude", "palude", 9, 10, 1),
        ("savana", "savana", 9, 11, 1),
    ]

    for tipo, stile, l, p, piani in tipologie:
        print(f"Esportazione: {tipo} ({stile})...")
        catalogo[tipo] = esporta_edificio(tipo, stile=stile, larghezza=l, profondita=p, piani=piani)

    print("Esportazione avamposto...")
    catalogo["avamposto"] = esporta_avamposto()

    print("Esportazione mulino monumentale a vento...")
    catalogo["mulino_vento"] = esporta_mulino_vento()

    print("Esportazione arredi e banco...")
    catalogo["arredi"] = esporta_arredi()
    catalogo["banchi"] = esporta_banco()
    catalogo["bordostrada"] = esporta_bordostrada()

    print("Esportazione casa sull'albero (prova di concept)...")
    catalogo["casa_albero"] = esporta_sito("casa_albero", "Casa sull'Albero", 24, 24, 24)

    print("Esportazione fattoria e maniero...")
    catalogo["fattoria"] = esporta_sito("fattoria", "Fattoria campestre", 24, 18, 24)
    catalogo["maniero"] = esporta_sito("maniero", "Maniero rurale fortificato", 22, 22, 22)

    print("Esportazione santuario...")
    catalogo["santuario"] = esporta_sito("santuario", "Santuario dei Pellegrini", 24, 20, 24)

    print("Esportazione torre...")
    catalogo["torre"] = esporta_torre()

    print("Esportazione luoghi d'esplorazione (Fase 4)...")
    catalogo["strega"] = esporta_sito("strega", "Capanna della Strega", 20, 16, 20)
    catalogo["sommersa"] = esporta_sito("sommersa", "Tempio Sommerso", 22, 18, 22)
    catalogo["segnale"] = esporta_sito("segnale", "Torre di Segnalazione", 18, 26, 18)
    catalogo["labirinto"] = esporta_sito("labirinto", "Labirinto di Siepi", 26, 14, 26)
    catalogo["arena"] = esporta_sito("arena", "Arena del Devastatore", 32, 16, 32)
    catalogo["pesca"] = esporta_sito("pesca", "Capanno dei Pescatori", 24, 14, 18)
    catalogo["radura"] = esporta_sito("radura", "Radura dei Funghi Giganti", 24, 20, 24)
    catalogo["museo"] = esporta_sito("museo", "Museo delle Meraviglie", 24, 16, 20)

    print("Esportazione castello in rovina (Fase 3)...")
    catalogo["castello"] = esporta_castello()
    print("Esportazione dungeon (Fase 3)...")
    catalogo["dungeon"] = esporta_dungeon()
    print("Esportazione veliero (Fase 6)...")
    catalogo["veliero"] = esporta_veliero()
    print("Esportazione castello monumentale (Fase 6)...")
    catalogo["castello_monumentale"] = esporta_reggia()

    print("Esportazione strutture della Fase 6 e dei siti da esplorare...")
    catalogo["molo"] = esporta_molo()
    catalogo["faro"] = esporta_faro()
    catalogo["megaliti"] = esporta_megaliti()
    catalogo["cimitero"] = esporta_avamposto_chunk("cimitero", "Cimitero con cripta")
    catalogo["portale"] = esporta_avamposto_chunk("portale", "Portale del Nether in rovina")
    catalogo["casa_fungo"] = esporta_sito("casa_fungo", "Casa fungo abitabile", 20, 18, 20)
    catalogo["piramide"] = esporta_sito("piramide", "Piramide del deserto", 30, 32, 30, None, 15)
    catalogo["tempio_giungla"] = esporta_sito("tempio_giungla", "Tempio della giungla", 28, 24, 32, None, 8)
    catalogo["relitto"] = esporta_sito("relitto", "Relitto marino affondato", 32, 22, 18, None, 4, 3)
    catalogo["rovine_sommerse"] = esporta_sito("rovine_sommerse", "Rovine archeologiche sommerse", 26, 18, 26, None, 4, 3)
    catalogo["stonehenge"] = esporta_sito("stonehenge", "Grande Stonehenge", 28, 18, 28, None, 8)
    catalogo["porto"] = esporta_porto()
    catalogo["fortezza"] = esporta_fortezza()
    catalogo["grotta"] = esporta_sito("grotta", "Grotta di cristalli", 40, 36, 40, {"fondo": 4})
    catalogo["varco"] = esporta_sito("varco", "Il Varco (di sopra, murato)", 32, 20, 32, None, 6)
    catalogo["varco_sottosopra"] = esporta_sito("varco", "Il Varco (nel Sottosopra)", 32, 20, 32, None, 6, sottosopra=True)
    catalogo["stazione"] = esporta_sito("stazione", "Stazione con locomotiva", 44, 14, 44)

    # le immagini di concept accanto al viewer (la finestrina "Concept"): il server serve solo `strumenti/`
    import shutil
    dest_img = os.path.join(RADICE, "strumenti", "concept_img")
    for chiave in catalogo:
        for vista in ("concept", "frontale", "retro", "laterale", "interno"):
            sorgente = os.path.join(RADICE, "docs", "concept", chiave, vista + ".jpg")
            if os.path.isfile(sorgente):
                os.makedirs(os.path.join(dest_img, chiave), exist_ok=True)
                shutil.copyfile(sorgente, os.path.join(dest_img, chiave, vista + ".jpg"))

    dest_json = os.path.join(RADICE, "strumenti", "strutture.json")
    with open(dest_json, "w", encoding="utf-8") as f:
        json.dump(catalogo, f)

    dest_js = os.path.join(RADICE, "strumenti", "strutture_data.js")
    with open(dest_js, "w", encoding="utf-8") as f:
        f.write("window.CATALOGO_STRUTTURE = " + json.dumps(catalogo) + ";\n")

    print(f"Catalogo salvato con successo in {dest_json} e {dest_js} ({len(catalogo)} strutture).")


if __name__ == "__main__":
    genera_tutto()
