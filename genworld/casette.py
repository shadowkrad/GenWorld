"""La casetta rurale del concept, come l'ha rifatta Alessio in gioco il 2026-11-27 (docs/concept/rurale).

Una casa e' una funzione di poche misure, non un modello copiato: qui la porta sta sempre sotto la testata del
tetto (il colmo corre dalla porta verso il fondo) e il disegno e' scritto in un riferimento locale (u, v, y):

  u  = quanto si e' entrati dalla porta (0 = il muro della porta, L - 1 = il muro di fondo);
  v  = lo scarto laterale dall'asse della porta (la porta sta a v = 0, il muro di sinistra a v < 0);
  yy = la quota sopra il pavimento di ciottoli (yy = 0 e' il pavimento, si cammina a yy = 1).

Le quattro orientazioni sono rotazioni del riferimento: la casa di 9 x 9 con la porta a OVEST e' esattamente quella
costruita a mano; con altre misure le cose si adattano (finestre ogni tre blocchi, loft solo se la casa e' larga 9 o
piu', un colmo piu' basso se e' stretta).

Rispetto alla casetta di prima: il pavimento e' un podio di ciottoli (la porta e' un gradino piu' in su), i muri sono
cinque blocchi con soli i pali d'angolo in tronco, c'e' un loft sotto il tetto con due letti, il tetto ha le falde piene
(scale di quercia scura con il sottotetto riempito), il portico e' un solo filare di scale sorretto da due staccionate e
il camino esce dal fuoco di terra, passa per il loft e finisce in un cappello di botole sopra la falda."""

from __future__ import annotations

NORD, EST, SUD, OVEST = range(4)
_NOME = {(0, -1): "north", (0, 1): "south", (1, 0): "east", (-1, 0): "west"}
_COSTANTE = {"north": NORD, "south": SUD, "east": EST, "west": OVEST}


def misure_rurale(ed) -> tuple[int, int]:
    """(L, W): la lunghezza lungo l'asse della porta e la larghezza di traverso."""
    if ed.porta in (OVEST, EST):
        return ed.larghezza, ed.profondita
    return ed.profondita, ed.larghezza


def costruisci_rurale(posa, vuota, tav, pal, ed) -> None:
    """Posa la casetta (muri, loft, tetto, camino), il portico, la legnaia e l'orto."""
    x0, z0, x1, z1 = ed.x, ed.z, ed.x1 - 1, ed.z1 - 1
    L, W = misure_rurale(ed)
    vmin, vmax = -((W - 1) // 2), W // 2
    hv = -vmin                                  # mezza campata del tetto: i muri laterali stanno a v = -hv e +hv
    base = ed.base
    # il riferimento: dove sta l'origine e dove vanno u e v in coordinate di mondo
    if ed.porta == OVEST:
        ox, oz, du, dv = x0, z0 + (W - 1) // 2, (1, 0), (0, 1)
    elif ed.porta == EST:
        ox, oz, du, dv = x1, z1 - (W - 1) // 2, (-1, 0), (0, -1)
    elif ed.porta == NORD:
        ox, oz, du, dv = x1 - (W - 1) // 2, z0, (0, 1), (-1, 0)
    else:
        ox, oz, du, dv = x0 + (W - 1) // 2, z1, (0, -1), (1, 0)

    def cella(u: int, v: int) -> tuple[int, int]:
        return ox + u * du[0] + v * dv[0], oz + u * du[1] + v * dv[1]

    def verso(a: int, b: int) -> str:
        """Il nome del verso `(a, b)` del riferimento locale in coordinate di mondo."""
        return _NOME[(a * du[0] + b * dv[0], a * du[1] + b * dv[1])]

    def m(u: int, v: int, yy: int, blocco: int) -> None:
        gx, gz = cella(u, v)
        posa(gx, base + yy, gz, blocco)

    def aria(u: int, v: int, yy: int) -> None:
        m(u, v, yy, tav.aria)

    asse_u = "x" if du[0] else "z"
    asse_v = "z" if du[0] else "x"
    cobble = tav.b("cobblestone")
    muschio = tav.b("mossy_cobblestone")
    abete = tav.b("planks", material="spruce")
    quercia_s = tav.b("planks", material="dark_oak")
    palo = tav.b("log", axis="y", material="oak", stripped="false")

    def scala(mat: str, a: int, b: int, meta: str = "bottom") -> int:
        return tav.b("stairs", material=mat, facing=verso(a, b), half=meta, shape="straight")

    def lastra(tipo: str) -> int:
        return tav.b("slab", material="dark_oak", type=tipo, waterlogged="false")

    def scala_su_botola(a: int, b: int) -> int:
        return tav.botola(pal.legno, verso=_COSTANTE[verso(a, b)], meta="bottom", aperta=True)

    # ------------------------------------------------------------------ misure derivate
    vn, vp = vmin + 1, vmax - 1                 # le file interne contro i due muri laterali
    loft = hv >= 4                              # sotto un tetto basso non c'e' il posto per il loft
    uc = (L - 1) // 2
    vh = hv - 2                                 # la fila del camino (a 2 blocchi dal bordo della falda)

    # ------------------------------------------------------------------ pavimento e muri
    for u in range(L):
        for v in range(vmin, vmax + 1):
            m(u, v, 0, cobble)
    for u in range(L):
        for v in range(vmin, vmax + 1):
            sul_bordo = u in (0, L - 1) or v in (vmin, vmax)
            if not sul_bordo:
                for yy in range(1, 5):
                    aria(u, v, yy)
                continue
            angolo = u in (0, L - 1) and v in (vmin, vmax)
            for yy in range(0, 5):
                if angolo:
                    m(u, v, yy, palo)
                elif yy == 0 and (u, v) == (L - 1, -2):
                    m(u, v, yy, muschio)
                elif yy <= 1:
                    m(u, v, yy, cobble)
                else:
                    m(u, v, yy, abete)

    # finestre 1 x 2 sui muri lunghi (a u = 2 e a u = L - 3) e due sul muro di fondo (v = -2 e -1)
    for u in sorted({2, L - 3}):
        for v in (vmin, vmax):
            m(u, v, 2, tav.vetro)
            m(u, v, 3, tav.vetro)
    for v in (-2, -1):
        if vmin < v < vmax:
            m(L - 1, v, 2, tav.vetro)
            m(L - 1, v, 3, tav.vetro)

    # la porta (a quota del pavimento rialzato) con l'architrave di assi
    verso_porta = {NORD: SUD, SUD: NORD, EST: OVEST, OVEST: EST}[ed.porta]
    for meta, yy in (("lower", 1), ("upper", 2)):
        m(0, 0, yy, tav.b("door", material=pal.legno, facing=_NOME_PORTA[verso_porta], half=meta, hinge="right",
                          open="false", powered="false"))

    # ------------------------------------------------------------------ solaio, sottotetto, tetto
    for u in range(L):
        for v in range(-(hv - 1), hv):
            m(u, v, 5, abete)                    # il pavimento del loft = il soffitto del piano terra
    # le falde: scale di quercia scura, dal bordo (yy = 5) fino al colmo
    for k in range(hv):
        yy = 5 + k
        for u in range(-1, L + 1):
            m(u, -(hv - k), yy, scala("dark_oak", 0, 1))
            m(u, hv - k, yy, scala("dark_oak", 0, -1))
    if W % 2 == 0:
        for u in range(-1, L + 1):
            m(u, vmax, 5, scala("dark_oak", 0, -1))     # la fila in piu' del lato lungo: un secondo gradino in basso
    # il colmo: assi di quercia scura (di abete sulle testate), con le lastre sopra e agli sbalzi
    for u in range(L):
        m(u, 0, 4 + hv, abete if u in (0, L - 1) else quercia_s)
    for u in (-1, L):
        m(u, 0, 4 + hv, lastra("top"))
    for u in range(-1, L + 1):
        m(u, 0, 5 + hv, lastra("bottom"))
    # il sottotetto pieno sotto le falde: assi di quercia scura dentro, di abete sulle testate
    for k in range(1, hv - 1):
        for v in (-(hv - k), hv - k):
            for yy in range(6, 5 + k):
                for u in range(L):
                    m(u, v, yy, abete if u in (0, L - 1) else quercia_s)
    # i timpani: sulle due testate il muro di assi arriva fino sotto la falda
    for u in (0, L - 1):
        for v in range(-(hv - 1), hv):
            for yy in range(5, 5 + hv - abs(v)):
                m(u, v, yy, abete)
    if loft:
        m(0, 0, 7, tav.vetro)                    # la finestrella del loft, sopra la porta

    # ------------------------------------------------------------------ camino
    # canna 1 x 3 dal pavimento al solaio, nel loft un blocco di 2 x 2, poi una canna 1 x 1 che esce dalla falda
    for v in range(max(vh - 1, 1), vh + 2):
        for yy in range(1, 6):
            if (v, yy) != (vh, 1):                   # sopra il fuoco di terra la canna e' vuota: e' il focolare
                m(L - 2, v, yy, cobble)
    m(L - 2, vh, 0, tav.b("campfire", facing=verso(1, 0), lit="true", signal_fire="false", waterlogged="false"))
    if loft and hv == 4:
        for u in (L - 3, L - 2):
            for v in (1, 2):
                m(u, v, 6, cobble)
        m(L - 2, 1, 7, cobble)
        m(L - 3, 1, 7, tav.b("lantern", hanging="false"))
    y_falda = 5 + 2                              # la falda a due blocchi dal bordo sta sempre a yy = 7
    for yy in range(6, y_falda + 3):
        m(L - 2, vh, yy, cobble)
    m(L - 2, vh, y_falda + 3, tav.b("campfire", facing="north", lit="true", signal_fire="false", waterlogged="false"))
    for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        m(L - 2 + a, vh + b, y_falda + 3, scala_su_botola(a, b))

    # ------------------------------------------------------------------ dentro
    m(uc - 1, 0, 4, tav.b("lantern", hanging="true"))
    for u in range(2, L - 3):
        for v in (-1, 0, 1):
            m(u, v, 1, tav.b("carpet", color="gray"))
    for yy in (1, 2):
        m(1, vn, yy, tav.b("barrel", facing=verso(0, 1), open="false"))
    m(L - 2, vn, 1, tav.b("barrel", facing=verso(0, 1), open="false"))
    m(uc, vn, 1, tav.b("furnace", facing=verso(0, 1), lit="false"))
    for u in (uc - 1, uc + 1):
        m(u, vn, 1, scala("dark_oak", 0, -1, "top"))
        m(u, vp, 1, scala("dark_oak", 0, 1, "top"))
    m(uc, vp, 1, tav.b("cauldron", cauldron_liquid="water", level="3"))
    for yy in (1, 2):
        m(1, vp, yy, tav.b("bookshelf"))
    # il forziere doppio sotto la finestra di fondo (singolo nelle case strette) e la scala a pioli del loft
    if loft:
        m(L - 2, vn + 1, 1, tav.b("chest", facing=verso(-1, 0), connection="right", material="wood"))
        m(L - 2, vn + 2, 1, tav.b("chest", facing=verso(-1, 0), connection="left", material="wood"))
        for yy in range(1, 6):
            m(L - 2, 0, yy, tav.b("ladder", facing=verso(-1, 0)))
    else:
        m(L - 2, vn + 1, 1, tav.b("chest", facing=verso(-1, 0), connection="single", material="wood"))

    # ------------------------------------------------------------------ il loft: due letti, un tappeto, un vaso
    if loft:
        for v in (-1, 1):
            m(1, v, 6, tav.b("bed", facing=verso(-1, 0), occupied="false", part="head", color="light_gray"))
            m(2, v, 6, tav.b("bed", facing=verso(-1, 0), occupied="false", part="foot", color="light_gray"))
        m(1, 0, 6, tav.b("wood", axis="y", material="oak", stripped="false"))
        m(1, 0, 7, tav.b("flower_pot", plant="blue_orchid", update="false"))
        for u in range(3, L - 3):
            for v in (-1, 0, 1):
                m(u, v, 6, tav.b("carpet", color="gray"))

    # ------------------------------------------------------------------ il portico
    for v in range(-(hv - 1), hv):
        if abs(v) <= 1:
            m(-1, v, 0, scala("cobblestone", 1, 0))
        else:
            m(-1, v, 0, cobble)
        m(-1, v, 4, scala("dark_oak", 1, 0))
    for v in (-(hv - 1), hv - 1):
        for yy in (1, 2, 3):
            m(-1, v, yy, tav.staccionata(pal.legno))
    m(-1, 0, 3, tav.b("lantern", hanging="true"))
    m(-1, -2, 1, tav.b("flower_pot", plant="dandelion", update="false"))
    m(-1, 2, 1, tav.b("flower_pot", plant="poppy", update="false"))

    # ------------------------------------------------------------------ legnaia, compostiera e orto
    for v in (vmax + 1, vmax + 2):
        m(0, v, 0, tav.b("log", axis=asse_v, material="oak", stripped="false"))
        for u in (1, 2):
            m(u, v, 0, tav.b("log", axis=asse_u, material="oak", stripped="false"))
    for u in (1, 2):
        m(u, vmax + 1, 1, tav.b("log", axis=asse_u, material="oak", stripped="false"))
    m(L - 1, vmax + 1, 0, tav.b("composter", level="0"))
    u0, u1, v0, v1 = 3, L - 2, vmax + 1, vmax + 5
    for u in range(u0, u1 + 1):
        for v in range(v0, v1 + 1):
            if u in (u0, u1) or v in (v0, v1):
                if (u, v) == ((u0 + u1) // 2, v1):
                    m(u, v, 0, tav.b("fence_gate", material=pal.legno, facing=verso(0, 1), in_wall="false",
                                     open="false", powered="false"))
                else:
                    m(u, v, 0, tav.staccionata(pal.legno))
            else:
                if u == (u0 + u1) // 2:
                    m(u, v, -1, tav.b("water"))
                else:
                    m(u, v, -1, tav.b("farmland", moisture="7"))
                    m(u, v, 0, tav.b("wheat", age="7") if u < (u0 + u1) // 2 else tav.b("carrots", age="7"))


_NOME_PORTA = {NORD: "north", SUD: "south", EST: "east", OVEST: "west"}
