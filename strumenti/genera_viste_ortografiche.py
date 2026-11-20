"""Generatore di viste ortografiche di servizio (frontale e laterale) con griglia da 1 blocco.

Proietta ortograficamente i modelli voxel salvati in `strumenti/strutture.json`
disegnando ogni singolo blocco a scala definita con griglia e numerazione degli assi,
consentendo a sviluppatori e costruttori di contare esattamente le quote senza ambiguità.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from PIL import Image, ImageDraw, ImageFont

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Palette colori approssimata fedele a Minecraft (RGB)
COLORI_RGB = {
    "stone": (124, 124, 124),
    "cobblestone": (118, 118, 118),
    "mossy_cobblestone": (100, 120, 100),
    "stone_bricks": (130, 130, 130),
    "deepslate_tiles": (55, 55, 60),
    "deepslate_bricks": (45, 45, 50),
    "calcite": (224, 222, 215),
    "smooth_sandstone": (220, 210, 165),
    "cut_sandstone": (210, 200, 155),
    "sandstone": (216, 203, 155),
    "brick_block": (158, 67, 55),
    "bricks": (158, 67, 55),
    "planks": (160, 115, 65),
    "spruce_planks": (111, 74, 42),
    "dark_oak_planks": (60, 39, 18),
    "oak_planks": (162, 130, 78),
    "birch_planks": (197, 182, 123),
    "jungle_planks": (160, 116, 85),
    "acacia_planks": (173, 93, 50),
    "log": (108, 83, 49),
    "spruce_log": (59, 39, 19),
    "dark_oak_log": (52, 36, 19),
    "stairs": (140, 100, 60),
    "slab": (140, 100, 60),
    "fence": (130, 95, 55),
    "fence_gate": (130, 95, 55),
    "door": (120, 80, 45),
    "trapdoor": (120, 80, 45),
    "glass": (168, 213, 229),
    "glass_pane": (168, 213, 229),
    "bars": (138, 146, 150),
    "lantern": (229, 155, 43),
    "torch": (255, 196, 0),
    "chain": (61, 62, 66),
    "campfire": (218, 96, 21),
    "blast_furnace": (77, 77, 82),
    "furnace": (109, 109, 109),
    "anvil": (58, 58, 58),
    "cauldron": (62, 63, 66),
    "water": (42, 89, 168),
    "grass_block": (88, 136, 49),
    "dirt": (134, 96, 67),
    "dirt_path": (147, 113, 67),
    "grass_path": (147, 113, 67),
    "farmland": (72, 48, 28),
    "wheat": (223, 185, 62),
    "carrots": (65, 145, 49),
    "oak_leaves": (56, 107, 32),
    "wool": (233, 236, 236),
    "red_wool": (158, 43, 39),
    "orange_wool": (235, 106, 19),
    "smooth_red_sandstone": (181, 97, 31),
    "terracotta": (152, 94, 67),
}


def risolvi_colore_blocco(v: dict[str, Any]) -> tuple[int, int, int]:
    nome = v.get("name", "stone")
    props = v.get("props", {})
    mat = props.get("material")
    var = props.get("variant")

    if nome in ("planks", "stairs", "slab", "fence", "fence_gate", "door", "trapdoor"):
        if mat and f"{mat}_planks" in COLORI_RGB:
            return COLORI_RGB[f"{mat}_planks"]
        if mat == "dark_oak":
            return (60, 39, 18)
        if mat == "spruce":
            return (111, 74, 42)
        if mat == "brick":
            return COLORI_RGB["brick_block"]
        if mat == "deepslate_tile":
            return COLORI_RGB["deepslate_tiles"]
        if mat == "stone_brick":
            return COLORI_RGB["stone_bricks"]
        return COLORI_RGB["planks"]

    if nome == "log":
        if mat == "spruce":
            return COLORI_RGB["spruce_log"]
        if mat == "dark_oak":
            return COLORI_RGB["dark_oak_log"]
        return COLORI_RGB["log"]

    if nome == "sandstone" and var == "smooth":
        return COLORI_RGB["smooth_sandstone"]

    if nome == "bars" and mat == "iron":
        return COLORI_RGB["bars"]

    if nome == "wool" and props.get("color") == "red":
        return COLORI_RGB["red_wool"]

    if nome in COLORI_RGB:
        return COLORI_RGB[nome]

    return (140, 140, 140)


def genera_proiezione(voxels: list[dict[str, Any]],
                      asse_orizz: str,
                      asse_prof: str,
                      titolo: str,
                      dim_blocco: int = 24,
                      margine: int = 40) -> Image.Image:
    """Genera un'immagine ortografica 2D lungo l'asse orizzontale vs quota Y."""
    min_h = min(v[asse_orizz] for v in voxels)
    max_h = max(v[asse_orizz] for v in voxels)
    min_y = min(v["y"] for v in voxels)
    max_y = max(v["y"] for v in voxels)

    lunghezza = (max_h - min_h) + 1
    altezza = (max_y - min_y) + 1

    img_w = lunghezza * dim_blocco + margine * 2
    img_h = altezza * dim_blocco + margine * 2

    # Canvas di sfondo blu scuro tecnico
    img = Image.new("RGB", (img_w, img_h), (24, 27, 34))
    draw = ImageDraw.Draw(img)

    # Depth buffer: per ogni (h, y), teniamo il voxel con asse_prof minimo (più vicino a noi)
    griglia_frontale: dict[tuple[int, int], dict[str, Any]] = {}
    for v in voxels:
        coord = (v[asse_orizz] - min_h, v["y"] - min_y)
        prof = v[asse_prof]
        if coord not in griglia_frontale or prof < griglia_frontale[coord][asse_prof]:
            griglia_frontale[coord] = v

    # Disegna ogni blocco visibile
    for (ch, cy), v in griglia_frontale.items():
        colore = risolvi_colore_blocco(v)
        px0 = margine + ch * dim_blocco
        # Inverti Y perché l'origine delle immagini è in alto a sinistra
        py0 = margine + (altezza - 1 - cy) * dim_blocco
        px1 = px0 + dim_blocco
        py1 = py0 + dim_blocco

        draw.rectangle([px0, py0, px1, py1], fill=colore)

    # Disegna griglia sovrapposta (1 blocco)
    colore_griglia = (60, 70, 85)
    for ch in range(lunghezza + 1):
        x = margine + ch * dim_blocco
        draw.line([(x, margine), (x, margine + altezza * dim_blocco)], fill=colore_griglia, width=1)
    for cy in range(altezza + 1):
        y = margine + cy * dim_blocco
        draw.line([(margine, y), (margine + lunghezza * dim_blocco, y)], fill=colore_griglia, width=1)

    # Disegna righelli graduati e numerazione coordinate
    colore_testo = (180, 195, 215)
    # Asse orizzontale (in basso)
    for ch in range(lunghezza):
        val_reale = min_h + ch
        x_centro = margine + ch * dim_blocco + dim_blocco // 2
        y_pos = margine + altezza * dim_blocco + 8
        draw.text((x_centro - 4, y_pos), str(val_reale), fill=colore_testo)

    # Asse verticale (a sinistra)
    for cy in range(altezza):
        val_reale = min_y + cy
        x_pos = margine - 28
        y_centro = margine + (altezza - 1 - cy) * dim_blocco + dim_blocco // 2 - 5
        draw.text((x_pos, y_centro), f"Y{val_reale:02d}", fill=colore_testo)

    # Titolo in alto
    draw.text((margine, 12), f"{titolo} [Griglia 1 blocco | {lunghezza}x{altezza} blocchi]", fill=(74, 222, 128))
    return img


TERRENO = {"grass_block", "dirt", "stone", "water", "coarse_dirt", "podzol", "mud", "sand", "gravel", "grass_path",
           "dirt_path", "plant", "short_grass", "tall_grass", "poppy", "dandelion"}


def _costruito(voxels: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """I voxel della costruzione, senza il terreno del diorama."""
    return [v for v in voxels if v["name"] not in TERRENO]


def _disegna_griglia(img: Image.Image, draw: ImageDraw.ImageDraw, n_x: int, n_y: int, dim: int, marg: int) -> None:
    for i in range(n_x + 1):
        draw.line([(marg + i * dim, marg), (marg + i * dim, marg + n_y * dim)], fill=(60, 70, 85), width=1)
    for j in range(n_y + 1):
        draw.line([(marg, marg + j * dim), (marg + n_x * dim, marg + j * dim)], fill=(60, 70, 85), width=1)


def genera_pianta(voxels: list[dict[str, Any]], y: int, titolo: str, dim_blocco: int = 24, margine: int = 40,
                  riquadro: tuple | None = None) -> Image.Image:
    """Pianta a quota `y`: un quadrato per cella con il blocco che sta esattamente a quella quota (gli interni si
    vedono perche' si taglia il solido: i muri sono pieni, il resto e' vuoto). X verso destra, Z verso il basso."""
    cost = _costruito(voxels)
    x0, x1, z0, z1 = riquadro or (min(v["x"] for v in cost), max(v["x"] for v in cost),
                                  min(v["z"] for v in cost), max(v["z"] for v in cost))
    nx, nz = x1 - x0 + 1, z1 - z0 + 1
    img = Image.new("RGB", (nx * dim_blocco + margine * 2, nz * dim_blocco + margine * 2), (24, 27, 34))
    draw = ImageDraw.Draw(img)
    cella = {(v["x"], v["z"]): v for v in voxels if v["y"] == y}
    for (cx, cz), v in cella.items():
        if x0 <= cx <= x1 and z0 <= cz <= z1:
            px = margine + (cx - x0) * dim_blocco
            py = margine + (cz - z0) * dim_blocco
            draw.rectangle([px, py, px + dim_blocco, py + dim_blocco], fill=risolvi_colore_blocco(v))
    _disegna_griglia(img, draw, nx, nz, dim_blocco, margine)
    for i in range(nx):
        draw.text((margine + i * dim_blocco + 4, margine + nz * dim_blocco + 8), str(x0 + i), fill=(180, 195, 215))
    for j in range(nz):
        draw.text((margine - 28, margine + j * dim_blocco + 6), str(z0 + j), fill=(180, 195, 215))
    draw.text((margine, 12), f"{titolo} - PIANTA a quota Y{y} [X ->, Z giu']", fill=(74, 222, 128))
    return img


def genera_sezione(voxels: list[dict[str, Any]], asse: str, valore: int, titolo: str, dim_blocco: int = 24,
                   margine: int = 40) -> Image.Image:
    """Sezione: si prende il piano `asse = valore` e si disegnano solo i blocchi che stanno su quel piano (la
    faccia di taglio), cosi' si vede l'interno. `asse` e' 'x' o 'z'; l'orizzontale e' l'altro asse."""
    orizz = "z" if asse == "x" else "x"
    cost = _costruito(voxels)
    h0, h1 = min(v[orizz] for v in cost), max(v[orizz] for v in cost)
    y0, y1 = min(v["y"] for v in voxels), max(v["y"] for v in cost)
    nh, ny = h1 - h0 + 1, y1 - y0 + 1
    img = Image.new("RGB", (nh * dim_blocco + margine * 2, ny * dim_blocco + margine * 2), (24, 27, 34))
    draw = ImageDraw.Draw(img)
    for v in voxels:
        if v[asse] != valore or not (h0 <= v[orizz] <= h1) or v["y"] > y1:
            continue
        px = margine + (v[orizz] - h0) * dim_blocco
        py = margine + (y1 - v["y"]) * dim_blocco
        draw.rectangle([px, py, px + dim_blocco, py + dim_blocco], fill=risolvi_colore_blocco(v))
    _disegna_griglia(img, draw, nh, ny, dim_blocco, margine)
    for i in range(nh):
        draw.text((margine + i * dim_blocco + 4, margine + ny * dim_blocco + 8), str(h0 + i), fill=(180, 195, 215))
    for j in range(ny):
        draw.text((margine - 28, margine + (y1 - (y0 + j)) * dim_blocco + 6), f"Y{y0 + j:02d}", fill=(180, 195, 215))
    draw.text((margine, 12), f"{titolo} - SEZIONE {asse}={valore} [{orizz} ->]", fill=(74, 222, 128))
    return img


def genera_interni(tipo: str, dati_struttura: dict[str, Any], passo: int = 4) -> list[str]:
    """Piante a piu' quote (dal primo livello costruito, ogni `passo` blocchi) e le due sezioni passanti per il centro
    della costruzione: servono per comporre gli interni e per confrontarli con quelli del concept."""
    voxels = dati_struttura.get("voxels", [])
    cost = _costruito(voxels)
    if not cost:
        return []
    cartella = os.path.join(RADICE, "docs", "concept", tipo, "viste_costruito")
    os.makedirs(cartella, exist_ok=True)
    scritti = []
    ymin, ymax = min(v["y"] for v in cost), max(v["y"] for v in cost)
    for n, y in enumerate(range(ymin + 1, ymax + 1, passo)):
        path = os.path.join(cartella, f"pianta_{n}_Y{y}.jpg")
        genera_pianta(voxels, y, tipo.upper()).save(path, "JPEG", quality=90)
        scritti.append(path)
    cx = (min(v["x"] for v in cost) + max(v["x"] for v in cost)) // 2
    cz = (min(v["z"] for v in cost) + max(v["z"] for v in cost)) // 2
    for asse, val in (("x", cx), ("z", cz)):
        path = os.path.join(cartella, f"sezione_{asse}{val}.jpg")
        genera_sezione(voxels, asse, val, tipo.upper()).save(path, "JPEG", quality=90)
        scritti.append(path)
    return scritti


def genera_viste_per_struttura(tipo: str, dati_struttura: dict[str, Any]):
    voxels = dati_struttura.get("voxels", [])
    if not voxels:
        print(f"Nessun voxel per {tipo}")
        return

    cartella = os.path.join(RADICE, "docs", "concept", tipo)
    os.makedirs(cartella, exist_ok=True)

    # Vista Frontale (asse X orizzontale, asse Z profondità, asse Y verticale)
    img_front = genera_proiezione(voxels, asse_orizz="x", asse_prof="z", titolo=f"{tipo.upper()} - VISTA FRONTALE (X-Y)")
    path_front = os.path.join(cartella, "frontale.jpg")
    img_front.save(path_front, "JPEG", quality=92)

    # Vista Laterale (asse Z orizzontale, asse X profondità, asse Y verticale)
    img_lat = genera_proiezione(voxels, asse_orizz="z", asse_prof="x", titolo=f"{tipo.upper()} - VISTA LATERALE (Z-Y)")
    path_lat = os.path.join(cartella, "laterale.jpg")
    img_lat.save(path_lat, "JPEG", quality=92)

    print(f"[{tipo}] Viste ortografiche generate con successo:")
    print(f"  - Frontale: {path_front} ({img_front.width}x{img_front.height})")
    print(f"  - Laterale: {path_lat} ({img_lat.width}x{img_lat.height})")


def main():
    parser = argparse.ArgumentParser(description="Genera viste ortografiche con griglia 1 blocco.")
    parser.add_argument("--tipo", "-t", default=None, help="Tipo specifico (es. patrizio, fucina, baita, deserto)")
    parser.add_argument("--tutti", action="store_true", help="Genera per tutte le strutture")
    parser.add_argument("--interni", action="store_true",
                        help="Genera invece le piante a piu' quote e le sezioni (docs/concept/<tipo>/viste_costruito/)")
    args = parser.parse_args()

    json_path = os.path.join(RADICE, "strumenti", "strutture.json")
    with open(json_path, "r", encoding="utf-8") as f:
        catalogo = json.load(f)

    if args.interni:
        tipi = [args.tipo] if args.tipo else list(catalogo.keys())
        for t in tipi:
            if t in catalogo:
                for f in genera_interni(t, catalogo[t]):
                    print(f"[{t}] {f}")
        return
    if args.tipo:
        if args.tipo in catalogo:
            genera_viste_per_struttura(args.tipo, catalogo[args.tipo])
        else:
            print(f"Tipo {args.tipo} non trovato in strutture.json")
    else:
        # Per impostazione predefinita genera per fucina, baita, deserto, patrizio come richiesto da Claude
        target = ["fucina", "baita", "deserto", "patrizio"] if not args.tutti else list(catalogo.keys())
        for t in target:
            if t in catalogo:
                genera_viste_per_struttura(t, catalogo[t])


if __name__ == "__main__":
    main()
