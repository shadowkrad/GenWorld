"""Il grande Stonehenge del concept (docs/concept/stonehenge), disegnato da codice.

Un santuario megalitico 25 x 25: l'anello esterno di 12 pilastri (raggio 10, alti 4) con l'architrave continuo a
g + 5 (tre campate crollate a terra), il ferro di cavallo interno di cinque triliti (raggio 5, alti 6, quello di
sud-ovest piu' alto), l'altare di andesite levigata con candele, teschio e due bracieri, e sotto, dietro una
botola, la camera druidica 5 x 5 con due forzieri, vasi, ossa e lanterne dell'anima.

Coordinate: (x, z) il centro, g = s.y - 1 (l'ultimo strato del suolo).
"""
from __future__ import annotations

import numpy as np

from .siti import Disegno, Sito, _rng, _spazio


def disegna_stonehenge(s: Sito) -> Disegno:
    d = Disegno()
    x, z = s.x, s.z
    g = s.y - 1
    rng = _rng(s)
    _spazio(d, s, 12, 10, 8)
    pietre = ("pietra", "andesite", "ciottoli", "ciottoli_m", "mattoni_m")

    def pietra() -> str:
        return pietre[int(rng.integers(0, len(pietre)))]

    # --- il fossato di muschio e terra ruvida, attorno
    for dx in range(-12, 13):
        for dz in range(-12, 13):
            r = float(np.hypot(dx, dz))
            if 11.3 <= r <= 12.6:
                d.p(x + dx, g, z + dz, "muschio" if rng.random() < 0.55 else "terra_ruvida")
            elif 8.3 <= r < 11.3 and rng.random() < 0.18:
                d.p(x + dx, g, z + dz, "muschio")
    # --- l'anello esterno: 12 pilastri 2 x 1, alti 4, con l'architrave continuo a g + 5
    crolli = {2, 6, 9}                       # le campate cadute (fra il pilastro k e il k + 1)
    for k in range(12):
        th = np.radians(k * 30.0)
        n = (np.cos(th), np.sin(th))
        t = (-np.sin(th), np.cos(th))
        for a in (0, 1):
            px = int(round(10 * n[0] + a * t[0]))
            pz = int(round(10 * n[1] + a * t[1]))
            alt = 4 if k != 5 else 3         # un pilastro scheggiato
            d.b(x + px, g + 1, z + pz, x + px, g + alt, z + pz, pietra())
    for deg in range(0, 360):
        if (deg // 30) in crolli:
            continue
        th = np.radians(deg)
        px, pz = int(round(10 * np.cos(th))), int(round(10 * np.sin(th)))
        d.p(x + px, g + 5, z + pz, "pietra" if (deg // 3) % 3 else "andesite")
    for k in crolli:                         # gli architravi caduti, a terra sull'erba
        th = np.radians(k * 30 + 18)
        px, pz = int(round(11.4 * np.cos(th))), int(round(11.4 * np.sin(th)))
        d.p(x + px, g + 1, z + pz, "pietra")
        d.p(x + px + 1, g + 1, z + pz, "andesite")
    # --- il ferro di cavallo: cinque triliti (due monoliti 1 x 2 e un architrave), aperto a nord-est
    for i, deg in enumerate((135, 195, 255, 315, 15)):
        th = np.radians(deg)
        n = (np.cos(th), np.sin(th))
        t = (-np.sin(th), np.cos(th))
        alto = 7 if i == 2 else 6
        for a in (-2, 2):
            for b in (0, 1):
                px = int(round(5 * n[0] + a * t[0] + b * n[0]))
                pz = int(round(5 * n[1] + a * t[1] + b * n[1]))
                d.b(x + px, g + 1, z + pz, x + px, g + alto, z + pz, pietra())
        for a in range(-2, 3):
            for b in (0, 1):
                px = int(round(5 * n[0] + a * t[0] + b * n[0]))
                pz = int(round(5 * n[1] + a * t[1] + b * n[1]))
                d.p(x + px, g + alto + 1, z + pz, "andesite" if (a + b) % 2 else "pietra")
    # --- l'altare: la lastra di andesite levigata, le candele, il teschio, i due bracieri
    d.b(x - 1, g + 1, z, x + 1, g + 1, z, "andesite_l")
    d.p(x - 1, g + 2, z, "candela")
    d.p(x + 1, g + 2, z, "candela")
    d.p(x, g + 2, z, "teschio")
    for dx in (-3, 3):
        d.p(x + dx, g + 1, z, "pietra")
        d.p(x + dx, g + 2, z, "fuoco")
    # --- la botola e la camera druidica sotto l'altare
    d.b(x - 3, g - 5, z - 3, x + 3, g - 1, z + 3, "mattoni_m")
    for _ in range(18):
        d.p(x + int(rng.integers(-3, 4)), g - 5 + int(rng.integers(0, 5)), z + int(rng.integers(-3, 4)), "mattoni_c")
    d.b(x - 2, g - 4, z - 2, x + 2, g - 1, z + 2, "aria")
    d.b(x, g - 4, z + 2, x, g - 1, z + 2, "pioli:north")
    d.p(x, g, z + 2, "botola_ab_chiusa")
    d.forziere(x - 2, g - 4, z, "stonehenge", "east")
    d.forziere(x + 2, g - 4, z, "stonehenge", "west")
    for dx in (-2, 2):
        d.p(x + dx, g - 4, z - 2, "lanterna_anima")
        d.p(x + dx, g - 4, z + 2, "vaso_antico")
    d.p(x, g - 4, z - 1, "osso")
    d.p(x - 1, g - 4, z + 2, "candela")
    d.p(x + 1, g - 4, z + 2, "candela")
    return d
