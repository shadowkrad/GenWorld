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
        self.inverso: list = [("air", {})]

    def blocco(self, nome, **prop):
        chiave = (nome, tuple(sorted(prop.items())))
        if chiave not in self.voci:
            self.voci[chiave] = len(self.voci) + 1
            self.inverso.append((nome, dict(prop)))
        return self.voci[chiave]


@lru_cache(maxsize=1)
def _tavolozza() -> E.TavolozzaEdilizia:
    return E.TavolozzaEdilizia(_Finto())


def costruzione(ed: E.Edificio) -> dict:
    """{(x, y, z): (nome, proprieta')} di tutto quello che la casa posa, in coordinate della mappa, costruita a secco."""
    tav = _tavolozza()
    inverso = tav._s.inverso
    x0, z0, x1, z1 = ed.ingombro_tetto()
    giu = min(ed.fondale, ed.base) - 12                    # i pali di una palafitta arrivano al fondale
    fuori: dict = {}
    for ox in range(x0 - 4, x1 + 4, 16):
        for oz in range(z0 - 4, z1 + 4, 16):
            out = np.zeros((16, ed.base - giu + _ALTEZZA - _BASE, 16), np.uint32)
            E.costruisci(out, giu, ox, oz, ed, tav)
            for lx, ly, lz in zip(*(v.tolist() for v in np.nonzero(out))):
                voce = inverso[int(out[lx, ly, lz])]
                if voce[0] != "air":
                    fuori[(ox + lx, giu + ly, oz + lz)] = voce
    return fuori


def passo_porta(ed: E.Edificio) -> int:
    """La colonna della porta lungo la facciata (x se la porta guarda nord o sud, z altrimenti), in coordinate della
    mappa: ogni disegno ce l'ha in un punto suo. Senza porta, il mezzo della facciata."""
    lungo_x = ed.porta in (E.NORD, E.SUD)
    celle = [(x, z) for (x, y, z), (nome, prop) in costruzione(ed).items()
             if nome == "door" and ed.base - 1 <= y <= ed.base + 1]
    if not celle:
        return ed.x + ed.larghezza // 2 if lungo_x else ed.z + ed.profondita // 2
    # solo la porta piu' vicina alla facciata: dentro ce ne possono essere altre
    davanti = {E.NORD: lambda c: c[1], E.SUD: lambda c: -c[1], E.OVEST: lambda c: c[0], E.EST: lambda c: -c[0]}[ed.porta]
    prima = min(davanti(c) for c in celle)
    fila = sorted(c[0] if lungo_x else c[1] for c in celle if davanti(c) == prima)
    return fila[len(fila) // 2]


@lru_cache(maxsize=4096)
def margini(tipologia: str, larghezza: int, profondita: int, piani: int, porta: int, seme: int,
            stile: str) -> tuple[int, int, int, int]:
    """(ovest, nord, est, sud): di quanti blocchi la casa esce dal suo lotto da ogni lato."""
    ed = E.Edificio(x=_ORIGINE, z=_ORIGINE, larghezza=larghezza, profondita=profondita, base=_BASE, piani=piani,
                    porta=porta, seme=seme, stile=stile, tipologia=tipologia)
    m = _misura(ed, 10)
    # se qualcosa arriva all'orlo di quanto si e' guardato, la casa puo' continuare piu' in la'
    return m if max(m) < 10 else _misura(ed, 26)


def _misura(ed: E.Edificio, attorno: int) -> tuple[int, int, int, int]:
    tav = _tavolozza()
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1, ed.z1
    for ox in range(ed.x - attorno, ed.x1 + attorno, 16):
        for oz in range(ed.z - attorno, ed.z1 + attorno, 16):
            out = np.zeros((16, _ALTEZZA, 16), np.uint32)
            E.costruisci(out, 0, ox, oz, ed, tav)
            # da un blocco sotto il pavimento in su: la fondazione sta nel lotto, l'orto e l'acqua contano
            piene = out[:, _BASE - 1:, :].any(axis=1)
            xs, zs = np.nonzero(piene)
            if xs.size:
                x0, x1 = min(x0, ox + int(xs.min())), max(x1, ox + int(xs.max()) + 1)
                z0, z1 = min(z0, oz + int(zs.min())), max(z1, oz + int(zs.max()) + 1)
    return ed.x - x0, ed.z - z0, x1 - ed.x1, z1 - ed.z1
