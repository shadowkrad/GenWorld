"""Dove c'e' posto per una costruzione grande.

Castelli e fortezze tiravano a caso finche' non trovavano un pianoro: in Italia un quadrato di 47 blocchi quasi piatto
c'e' in 7.000 celle su un milione, e ne uscivano due castelli e quattro fortezze. Qui si guardano TUTTE le celle: prima
i pianori veri, poi, se mancano ancora posti, il terreno appena mosso, che si spiana con una scarpata (`spiana`, la
stessa degli accampamenti)."""

from __future__ import annotations

import numpy as np

FASCIA = 14                    # la scarpata attorno a cio' che si spiana
PROVE = 4000                   # quante celle si provano al massimo in un giro


def rilievo(h: np.ndarray, r: int) -> np.ndarray:
    """Per ogni cella, il dislivello nel quadrato di mezzo lato `r`."""
    from scipy.ndimage import maximum_filter, minimum_filter
    return maximum_filter(h, size=2 * r + 1) - minimum_filter(h, size=2 * r + 1)


def libere(occupato: np.ndarray, r: int) -> np.ndarray:
    """Le celle il cui quadrato di mezzo lato `r` non tocca niente di occupato e sta nella mappa."""
    from scipy.ndimage import maximum_filter
    ok = maximum_filter(occupato.astype(np.uint8), size=2 * r + 1, mode="constant", cval=1) == 0
    return ok


def piazza(rng, ok: np.ndarray, quanti: int, distanza: float, prova, gia: tuple = ()) -> list:
    """Fino a `quanti` cose in celle `ok`, a caso, distanti fra loro e da `gia` [(x, z)]. `prova(x, z)` costruisce la
    cosa, o ritorna None se li' non va."""
    zz, xx = np.nonzero(ok)
    o = rng.permutation(zz.size)
    zz, xx = zz[o].astype(np.int64), xx[o].astype(np.int64)
    for x, z in gia:
        tieni = (xx - x) ** 2 + (zz - z) ** 2 >= distanza ** 2
        xx, zz = xx[tieni], zz[tieni]
    fuori: list = []
    i = prove = 0
    while len(fuori) < quanti and i < zz.size and prove < PROVE:
        x, z = int(xx[i]), int(zz[i])
        i, prove = i + 1, prove + 1
        c = prova(x, z)
        if c is None:
            continue
        fuori.append(c)
        tieni = (xx[i:] - x) ** 2 + (zz[i:] - z) ** 2 >= distanza ** 2
        xx, zz, i = xx[i:][tieni], zz[i:][tieni], 0
    return fuori


def spiana(cose: list, h: np.ndarray, acqua: np.ndarray, r: int) -> int:
    """Spiana in `h` il quadrato di mezzo lato `r` sotto ogni cosa che lo chiede (`da_spianare`), alla sua quota."""
    from .monumenti import appiana
    n = 0
    for c in cose:
        if c.da_spianare:
            appiana(h, c.x - r, c.z - r, 2 * r + 1, 2 * r + 1, c.ys, seme=c.seme & 0xFFFF, fascia=FASCIA, escludi=acqua)
            n += 1
    return n
