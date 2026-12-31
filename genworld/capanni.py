"""Le palafitte del pescatore (`pescatori.py`, il disegno a mano di Alessio) sulle rive di laghi e fiumi larghi.

Fino al 2026-12-31 le metteva solo il vecchio villaggio a griglia, che il generatore non usa piu': non usciva mai."""

from __future__ import annotations

import numpy as np
from scipy.ndimage import binary_erosion, distance_transform_edt

from . import edifici as E
from . import ingombri as IG
from .insediamenti import _progetta_palafitta
from .mappa import FIUME

PASSO = 6                  # si prova una cella di riva ogni PASSO
DISTANZA = 220             # fra una palafitta e l'altra
CELLE_PER_CAPANNO = 90_000  # una ogni tanto: su una mappa di 1000 x 1000 al piu' una decina


def pianifica(cls: np.ndarray, h: np.ndarray, livello: np.ndarray, evita: np.ndarray, livello_mare: int = 62,
              seed: int = 0) -> list[E.Edificio]:
    """Le palafitte, a distanza fra loro e fuori da `evita` (abitati, mura, zone vulcaniche)."""
    rng = np.random.default_rng(seed * 409 + 17)
    acqua = cls == FIUME
    # il centro della casa sta in acqua, a 4-9 celle dalla riva: sui ruscelli non c'e' posto
    dentro = binary_erosion(acqua, iterations=3)
    if not dentro.any():
        return []
    riva = distance_transform_edt(acqua)
    zz, xx = np.nonzero(dentro & (riva >= 4) & (riva <= 9))
    tieni = (zz % PASSO == 0) & (xx % PASSO == 0)
    punti = list(zip(zz[tieni].tolist(), xx[tieni].tolist()))
    rng.shuffle(punti)
    massimo = max(1, cls.size // CELLE_PER_CAPANNO)
    fuori: list[E.Edificio] = []
    for z, x in punti:
        if len(fuori) >= massimo:
            break
        if any((z - e.z) ** 2 + (x - e.x) ** 2 < DISTANZA ** 2 for e in fuori):
            continue
        ed = _progetta_palafitta(cls, h, livello, z, x, livello_mare, rng, 1)
        if ed is None:
            continue
        mo, mn, me, ms = IG.margini(ed.tipologia, ed.larghezza, ed.profondita, ed.piani, ed.porta, 0, ed.stile)
        ed.riserva = (ed.x - mo, ed.z - mn, ed.x1 + me, ed.z1 + ms)
        a, b, c, d = ed.riserva
        if evita[max(0, b - 4):d + 4, max(0, a - 4):c + 4].any():
            continue
        # l'acqua sotto la casa deve essere tutta alla stessa quota: niente palafitte a cavallo di una cascata
        pelo = livello[b:d, a:c][acqua[b:d, a:c]]
        if pelo.size == 0 or float(pelo.max() - pelo.min()) > 0.5:
            continue
        ed.mestiere = "pescatore"
        fuori.append(ed)
    return fuori
