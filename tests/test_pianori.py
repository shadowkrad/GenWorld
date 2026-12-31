"""Dove c'e' posto per castelli e fortezze, e il terreno spianato sotto."""
import numpy as np

from genworld import castello as CS
from genworld import fortezze as FZ
from genworld import pianori as PN


def _colline(n=900, alto=2.5):
    z, x = np.mgrid[0:n, 0:n]
    return (80 + alto * (np.sin(x / 7) + np.sin(z / 8))).round().astype(np.int32), np.zeros((n, n), bool)


def test_rilievo_e_celle_libere():
    h = np.zeros((30, 30), int)
    h[10, 10] = 7
    r = PN.rilievo(h, 3)
    assert r[10, 13] == 7 and r[10, 14] == 0
    occ = np.zeros((30, 30), bool)
    occ[15, 15] = True
    ok = PN.libere(occ, 2)
    assert not ok[15, 17] and ok[15, 18] and not ok[1, 15] and ok[2, 2]


def test_piazza_rispetta_distanze_e_cose_gia_messe():
    ok = np.ones((200, 200), bool)
    p = PN.piazza(np.random.default_rng(1), ok, 50, 40, lambda x, z: (x, z), gia=[(100, 100)])
    assert len(p) > 8
    tutti = p + [(100, 100)]
    assert min((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for i, a in enumerate(tutti) for b in tutti[:i]) >= 1600


def test_in_collina_si_spiana_e_il_cortile_viene_piatto():
    for mod, r in ((CS, CS.K + 4), (FZ, FZ.F + 3)):
        h, acqua = _colline()
        cose = mod.pianifica(h, acqua, seed=1, celle_per=200_000)
        mossi = [c for c in cose if c.da_spianare]
        assert mossi, mod.__name__
        assert PN.spiana(cose, h, acqua, r) == len(mossi)
        for c in mossi:
            assert np.ptp(h[c.z - r:c.z + r + 1, c.x - r:c.x + r + 1]) == 0 and h[c.z, c.x] == c.ys
            # la scarpata non fa gradini da muro: fuori si sale o si scende poco per volta
            bordo = h[c.z - r - 1, c.x - r:c.x + r + 1]
            assert np.abs(bordo - c.ys).max() <= 3


def test_vicino_all_acqua_non_si_spiana():
    h, acqua = _colline()
    acqua[:, ::60] = True
    assert not [c for c in CS.pianifica(h, acqua, seed=1, celle_per=100_000) if c.da_spianare]
