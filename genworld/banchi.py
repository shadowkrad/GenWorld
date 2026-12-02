"""Il banco del mercato del concept, come l'ha rifatto Alessio in gioco il 2026-11-28 (docs/concept/banchi).

Un chiosco di 6 x 5: un banco di 5 x 5 (quattro pali di abete, parete di fondo di lastre con tre librerie incise, bancone di
assi di quercia con il vasetto di papaveri, botti e un forziere dietro, un tendone a due falde di lana a righe che scende dalla
trave centrale, la lanterna sotto) e a fianco un cavalletto con la merce. Il pavimento e' di ciottoli. E' un disegno a mano:
il tendone prende il colore della merce, la merce del fianco cambia con essa.

Riferimento locale con il bancone a SUD (u verso est lungo il bancone, v dal fondo al bancone, yy sopra il pavimento di
ciottoli, che sta a yy = -1). Per gli altri versi si gira il disegno intero (`quarti` giri in senso orario, nord -> est)."""

from __future__ import annotations

from .botteghe import _ruota

LARGHEZZA, PROFONDITA = 6, 5          # in u (bancone + fianco) e in v (dal fondo al bancone)
_LIBRI = {"facing": "south", "slot_0_occupied": "false", "slot_1_occupied": "false", "slot_2_occupied": "false",
          "slot_3_occupied": "false", "slot_4_occupied": "false", "slot_5_occupied": "false"}

# (u, v, yy, blocco, proprieta'): "@0" e "@1" nei materiali sono i due colori del tendone (lana rossa e bianca nel disegno)
_PEZZI = (
    (0, 0, 0, 'fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (1, 0, 0, 'slab', {'material': 'spruce', 'type': 'double'}),
    (2, 0, 0, 'slab', {'material': 'spruce', 'type': 'double'}),
    (3, 0, 0, 'slab', {'material': 'spruce', 'type': 'double'}),
    (4, 0, 0, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    (1, 1, 0, 'barrel', {'facing': 'up', 'open': 'false'}),
    (2, 1, 0, 'barrel', {'facing': 'up', 'open': 'false'}),
    (3, 1, 0, 'chest', {'connection': 'none', 'facing': 'south', 'material': 'wood'}),
    (0, 4, 0, 'fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (1, 4, 0, 'planks', {'material': 'oak'}),
    (2, 4, 0, 'planks', {'material': 'oak'}),
    (3, 4, 0, 'planks', {'material': 'oak'}),
    (4, 4, 0, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    (0, 0, 1, 'fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (1, 0, 1, 'chiseled_bookshelf', _LIBRI),
    (2, 0, 1, 'chiseled_bookshelf', _LIBRI),
    (3, 0, 1, 'chiseled_bookshelf', _LIBRI),
    (4, 0, 1, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    (0, 4, 1, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (1, 4, 1, 'flower_pot', {'plant': 'poppy', 'update': 'false'}),
    (4, 4, 1, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (0, 0, 2, 'fence', {'east': 'true', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (1, 0, 2, 'slab', {'material': 'spruce', 'type': 'double'}),
    (2, 0, 2, 'slab', {'material': 'spruce', 'type': 'double'}),
    (3, 0, 2, 'slab', {'material': 'spruce', 'type': 'double'}),
    (4, 0, 2, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'true'}),
    (0, 4, 2, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (4, 4, 2, 'fence', {'east': 'false', 'material': 'spruce', 'north': 'false', 'south': 'false', 'west': 'false'}),
    (0, 0, 3, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (1, 0, 3, 'slab', {'material': 'spruce', 'type': 'double'}),
    (2, 0, 3, 'slab', {'material': 'spruce', 'type': 'double'}),
    (3, 0, 3, 'slab', {'material': 'spruce', 'type': 'double'}),
    (4, 0, 3, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (0, 1, 3, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (4, 1, 3, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (0, 2, 3, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (4, 2, 3, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (0, 3, 3, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (4, 3, 3, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (0, 4, 3, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (1, 4, 3, 'stairs', {'facing': 'west', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    (2, 4, 3, 'lantern', {'hanging': 'true', 'material': 'iron'}),
    (3, 4, 3, 'stairs', {'facing': 'east', 'half': 'top', 'material': 'spruce', 'shape': 'straight'}),
    (4, 4, 3, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (1, 0, 4, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': '@0', 'shape': 'straight'}),
    (2, 0, 4, 'slab', {'material': 'spruce', 'type': 'double'}),
    (3, 0, 4, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': '@0', 'shape': 'straight'}),
    (1, 1, 4, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': '@1', 'shape': 'straight'}),
    (2, 1, 4, 'slab', {'material': 'spruce', 'type': 'top'}),
    (3, 1, 4, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': '@1', 'shape': 'straight'}),
    (1, 2, 4, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': '@0', 'shape': 'straight'}),
    (2, 2, 4, 'slab', {'material': 'spruce', 'type': 'top'}),
    (3, 2, 4, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': '@0', 'shape': 'straight'}),
    (1, 3, 4, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': '@1', 'shape': 'straight'}),
    (2, 3, 4, 'slab', {'material': 'spruce', 'type': 'top'}),
    (3, 3, 4, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': '@1', 'shape': 'straight'}),
    (1, 4, 4, 'stairs', {'facing': 'east', 'half': 'bottom', 'material': 'spruce', 'shape': 'outer_left'}),
    (2, 4, 4, 'stairs', {'facing': 'north', 'half': 'bottom', 'material': 'spruce', 'shape': 'straight'}),
    (3, 4, 4, 'stairs', {'facing': 'west', 'half': 'bottom', 'material': 'spruce', 'shape': 'outer_right'}),
    (2, 0, 5, 'slab', {'material': '@0', 'type': 'bottom'}),
    (2, 1, 5, 'slab', {'material': '@1', 'type': 'bottom'}),
    (2, 2, 5, 'slab', {'material': '@0', 'type': 'bottom'}),
    (2, 3, 5, 'slab', {'material': '@1', 'type': 'bottom'}),
)

# il pavimento di ciottoli (yy = -1): il banco di 5 x 5, una fila davanti al bancone e tre celle davanti ancora
_PAVIMENTO = tuple((u, v) for v in range(PROFONDITA + 1) for u in range(5)) + tuple((u, PROFONDITA + 1) for u in (1, 2, 3))

# il cavalletto del fianco (u = 5, v = 1..3): per ogni merce, i blocchi dal basso (nome, proprieta')
_FIENO = ("hay_block", {"axis": "y"})
_BOTTE = ("barrel", {"facing": "up", "open": "false"})
_FIANCO = {
    "frutta": ((_FIENO,), (("melon", {}), ("melon", {})), (_BOTTE,)),
    "carne": ((("campfire", {"facing": "north", "lit": "true", "signal_fire": "false", "waterlogged": "false"}),),
              (("smoker", {"facing": "west", "lit": "false"}),), (_BOTTE,)),
    "pesce": ((_BOTTE,), (("cauldron", {"level": "0"}),), (_BOTTE,)),
    "verdura": ((("composter", {"level": "0"}),), (_FIENO,), (("composter", {"level": "0"}),)),
}


def misure(verso: int) -> tuple[int, int]:
    """(dimensione in x, dimensione in z) del chiosco con il fianco: il bancone corre lungo x con il bancone a nord o a sud."""
    return (LARGHEZZA, PROFONDITA) if verso in (0, 2) else (PROFONDITA, LARGHEZZA)


def _quarti(b) -> int:
    """I giri del disegno (bancone a sud) per il banco `b`: `verso` e' il lato del cliente (`Banco`), quindi con verso NORD
    il bancone guarda a nord e il disegno fa mezzo giro. Prima si girava di `verso` e basta: i banchi davano le spalle
    alla piazza (segnalato da Alessio in Italia v5, 2026-12-02)."""
    return (b.verso + 2) % 4


def _cella(b, u: int, v: int) -> tuple[int, int]:
    """La cella del mondo del punto (u, v) del disegno, girato di `_quarti(b)` in senso orario: con verso SUD (zero giri)
    il bancone e' a sud (z massimo), con verso NORD a nord, con verso EST a est."""
    if _quarti(b) == 0:
        return b.x + u, b.z + v
    if _quarti(b) == 1:
        return b.x + PROFONDITA - 1 - v, b.z + u
    if _quarti(b) == 2:
        return b.x + LARGHEZZA - 1 - u, b.z + PROFONDITA - 1 - v
    return b.x + v, b.z + LARGHEZZA - 1 - u


def posto_venditore(b) -> tuple[float, float]:
    """Dove sta il venditore: nel corridoio fra la parete di fondo e il bancone, in mezzo."""
    gx, gz = _cella(b, 2, 3)
    return gx + 0.5, gz + 0.5


def disegna(posa, vuoto, tav, b, colori: tuple[str, str], merce: str) -> None:
    """Posa il banco `b` (`Banco`) con `posa(gx, gy, gz, blocco)`; `vuoto(gx, gy, gz)` dice se la cella e' libera."""
    quarti = _quarti(b)
    y = b.base

    def blocco(nome, prop):
        prop = {k: (colori[int(v[1])] + "_wool" if isinstance(v, str) and v.startswith("@") else v) for k, v in prop.items()}
        return tav.b(nome, **_ruota(nome, prop, quarti))

    ciottoli = tav.b("cobblestone")
    for u, v in _PAVIMENTO:
        gx, gz = _cella(b, u, v)
        posa(gx, y - 1, gz, ciottoli)
    for u, v, yy, nome, prop in _PEZZI:
        gx, gz = _cella(b, u, v)
        posa(gx, y + yy, gz, blocco(nome, prop))
    palo = tav.b("fence", material="spruce", north="false", south="false", east="false", west="false")
    for u, v in ((0, 0), (4, 0), (0, 4), (4, 4)):          # un palo sospeso scende fino a terra
        gx, gz = _cella(b, u, v)
        for k in range(2, 9):
            if not vuoto(gx, y - k, gz):
                break
            posa(gx, y - k, gz, palo)
    for v, pila in zip((1, 2, 3), _FIANCO.get(merce, _FIANCO["frutta"])):
        gx, gz = _cella(b, 5, v)
        for yy, (nome, prop) in enumerate(pila):
            posa(gx, y + yy, gz, blocco(nome, prop))


# --------------------------------------------------------------------------
# La cornice con la merce sul davanti del bancone (e' un'entita', non un blocco)
# --------------------------------------------------------------------------

_MERCE_IN_CORNICE = {"frutta": "wheat", "carne": "beef", "pesce": "cod", "verdura": "carrot"}
_FACCIA = {"up": 1, "north": 2, "south": 3, "west": 4, "east": 5}
_VERSO = {"up": (0, 0), "north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}


from dataclasses import dataclass  # noqa: E402


@dataclass
class Cornice:
    """Un `item_frame` sul davanti del bancone con la merce dentro: stessa interfaccia di `Manichino` (`x/y/z` e
    `nbt_tag()`), cosi' si scrive con gli altri abitanti. `x, y, z` e' il centro della cornice; `faccia` dove guarda."""
    x: float
    y: float
    z: float
    faccia: str = "south"
    oggetto: str = "wheat"
    seme: int = 0

    def nbt_tag(self):
        import math

        from amulet_nbt import (ByteTag, CompoundTag, DoubleTag, FloatTag, IntArrayTag, IntTag, ListTag, ShortTag,
                                StringTag)

        from .entita import _uuid
        fx, fz = _VERSO[self.faccia]
        cx, cz = math.floor(self.x + fx * 0.46875), math.floor(self.z + fz * 0.46875)   # la cella che la contiene
        return CompoundTag({
            "id": StringTag("minecraft:item_frame"),
            "Pos": ListTag([DoubleTag(self.x), DoubleTag(self.y), DoubleTag(self.z)]),
            "Motion": ListTag([DoubleTag(0.0), DoubleTag(0.0), DoubleTag(0.0)]),
            "Rotation": ListTag([FloatTag(0.0), FloatTag(-90.0 if self.faccia == "up" else 0.0)]),
            "UUID": _uuid(self.seme),
            "Facing": ByteTag(_FACCIA[self.faccia]),
            "block_pos": IntArrayTag([cx, math.floor(self.y), cz]),
            "Item": CompoundTag({"id": StringTag(f"minecraft:{self.oggetto}"), "count": IntTag(1)}),
            "ItemRotation": ByteTag(0),
            "ItemDropChance": FloatTag(1.0),
            "Air": ShortTag(300),
            "Fire": ShortTag(0),
            "Invisible": ByteTag(0),
            "Fixed": ByteTag(0),
            "Invulnerable": ByteTag(0),
            "OnGround": ByteTag(0),
        })


def cornice(b) -> Cornice:
    """La cornice del banco `b`: davanti al bancone, al centro, rivolta verso il cliente."""
    gx, gz = _cella(b, 2, PROFONDITA)                     # la cella davanti al bancone, a meta'
    faccia = _ruota("", {"facing": "south"}, _quarti(b))["facing"]
    fx, fz = _VERSO[faccia]
    return Cornice(x=gx + 0.5 - fx * 0.46875, y=b.base + 0.5, z=gz + 0.5 - fz * 0.46875, faccia=faccia,
                   oggetto=_MERCE_IN_CORNICE.get(b.merce, "wheat"), seme=b.seme)
