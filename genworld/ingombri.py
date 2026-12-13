"""L'ingombro vero di una casa: fin dove arrivano i suoi blocchi oltre il lotto.

Scuri, sporti, tetto, pozzo, bancarella, orto: invece di una tabella scritta a mano (che invecchia al primo disegno
rifatto) la casa si costruisce a secco in un array vuoto e si guarda cosa ha posato. Il posizionamento prenota tutto
quel rettangolo, cosi' due case non si toccano mai (vedi `citta.lotti`)."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from . import edifici as E

_BASE, _ALTEZZA, _ORIGINE = 32, 96, 64


class _Finto:
    """Uno scrittore che da' un id qualunque (diverso dall'aria) a ogni blocco chiesto."""
    id_aria = 0

    def __init__(self):
        self.voci: dict = {}

    def blocco(self, nome, **prop):
        return self.voci.setdefault((nome, tuple(sorted(prop.items()))), len(self.voci) + 1)


@lru_cache(maxsize=1)
def _tavolozza() -> E.TavolozzaEdilizia:
    return E.TavolozzaEdilizia(_Finto())


@lru_cache(maxsize=4096)
def margini(tipologia: str, larghezza: int, profondita: int, piani: int, porta: int, seme: int,
            stile: str) -> tuple[int, int, int, int]:
    """(ovest, nord, est, sud): di quanti blocchi la casa esce dal suo lotto da ogni lato."""
    ed = E.Edificio(x=_ORIGINE, z=_ORIGINE, larghezza=larghezza, profondita=profondita, base=_BASE, piani=piani,
                    porta=porta, seme=seme, stile=stile, tipologia=tipologia)
    tav = _tavolozza()
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1, ed.z1
    for ox in range(ed.x - 16, ed.x1 + 16, 16):
        for oz in range(ed.z - 16, ed.z1 + 16, 16):
            out = np.zeros((16, _ALTEZZA, 16), np.uint32)
            E.costruisci(out, 0, ox, oz, ed, tav)
            # da un blocco sotto il pavimento in su: la fondazione sta nel lotto, l'orto e l'acqua contano
            piene = out[:, _BASE - 1:, :].any(axis=1)
            xs, zs = np.nonzero(piene)
            if xs.size:
                x0, x1 = min(x0, ox + int(xs.min())), max(x1, ox + int(xs.max()) + 1)
                z0, z1 = min(z0, oz + int(zs.min())), max(z1, oz + int(zs.max()) + 1)
    return ed.x - x0, ed.z - z0, x1 - ed.x1, z1 - ed.z1
