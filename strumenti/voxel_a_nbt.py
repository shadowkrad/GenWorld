"""Bridge bidirezionale Voxel JSON <-> NBT Minecraft Structure Block (.nbt).

Consente di:
1. Convertire i modelli voxel di GenWorld (esportati da `viewer.html` o da `strutture.json`)
   in file `.nbt` standard leggibili nativamente da Minecraft (Structure Block) e da `genworld/template.py`.
2. Riconvertire file `.nbt` Minecraft in formato Voxel JSON per consentirne la visualizzazione
   e l'editing 3D in `viewer.html`.
3. Esportare in blocco tutti i concept contrattualizzati dentro `templates/concept/`.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

import amulet_nbt as nbt
import numpy as np

# Aggiungi cartella radice per importare moduli genworld se necessario
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import template as T


def _ottieni_traduttore(versione: tuple[int, int, int] = (1, 21, 4)):
    return T.traduttore(versione)


def _crea_blocco_universale(nome: str, props: dict[str, Any] | None = None):
    import amulet.api.block
    prop_nbt = {}
    if props:
        for k, v in props.items():
            prop_nbt[k] = nbt.StringTag(str(v).lower())
    return amulet.api.block.Block("universal_minecraft", nome, prop_nbt)


def universale_a_game(nome: str, props: dict[str, Any] | None = None,
                      versione: tuple[int, int, int] = (1, 21, 4)) -> tuple[str, dict[str, str]]:
    """Converte un blocco universale di GenWorld in nome Minecraft Java (es. minecraft:spruce_stairs)
    e relativo dizionario di proprietà stringa.
    """
    props = dict(props or {})
    ver = _ottieni_traduttore(versione)

    # Alcuni mapping diretti ed eccezioni note per Minecraft Java
    # Se il nome ha prefisso minecraft: toglilo prima
    if nome.startswith("minecraft:"):
        nome = nome.split(":", 1)[1]

    # Mappe dirette vaniglia comuni per evitare warning PyMCTranslate
    MAPPING_DIRETTO = {
        "dirt_path": "minecraft:dirt_path",
        "short_grass": "minecraft:short_grass",
        "grass": "minecraft:short_grass",
        "oak_leaves": "minecraft:oak_leaves",
        "spruce_leaves": "minecraft:spruce_leaves",
        "birch_leaves": "minecraft:birch_leaves",
        "jungle_leaves": "minecraft:jungle_leaves",
        "acacia_leaves": "minecraft:acacia_leaves",
        "dark_oak_leaves": "minecraft:dark_oak_leaves",
        "mangrove_leaves": "minecraft:mangrove_leaves",
        "cherry_leaves": "minecraft:cherry_leaves",
        "pale_oak_leaves": "minecraft:pale_oak_leaves",
        "smooth_sandstone": "minecraft:smooth_sandstone",
        "cut_sandstone": "minecraft:cut_sandstone",
        "polished_andesite": "minecraft:polished_andesite",
        "deepslate_tiles": "minecraft:deepslate_tiles",
        "deepslate_bricks": "minecraft:deepslate_bricks",
    }
    if nome in MAPPING_DIRETTO:
        return MAPPING_DIRETTO[nome], {k: str(v) for k, v in props.items()}

    # Blocchi specifici con proprietario / materiale
    mat = props.get("material")
    if nome == "planks" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_planks", props
    if nome == "stairs" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_stairs", props
    if nome == "slab" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_slab", props
    if nome == "fence" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_fence", props
    if nome == "fence_gate" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_fence_gate", props
    if nome == "door" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_door", props
    if nome == "trapdoor" and mat:
        props.pop("material", None)
        return f"minecraft:{mat}_trapdoor", props
    if nome == "bars" and mat == "iron":
        props.pop("material", None)
        return "minecraft:iron_bars", props
    if nome == "wool" and "color" in props:
        c = props.pop("color")
        return f"minecraft:{c}_wool", props
    if nome == "log" and mat:
        props.pop("material", None)
        stripped = (props.pop("stripped", "false") == "true")
        pref = "stripped_" if stripped else ""
        return f"minecraft:{pref}{mat}_log", props

    try:
        b_uni = _crea_blocco_universale(nome, props)
        b_game, _, _ = ver.block.from_universal(b_uni)
        g_name = f"{b_game.namespace}:{b_game.base_name}"
        g_props = {k: str(v.py_str if hasattr(v, "py_str") else v) for k, v in b_game.properties.items()}
        return g_name, g_props
    except Exception:
        # Fallback generico
        g_name = f"minecraft:{nome}" if ":" not in nome else nome
        return g_name, {k: str(v) for k, v in props.items()}


def voxel_a_nbt(dati_voxel: dict[str, Any] | list[dict[str, Any]],
                percorso_nbt: str,
                dimensioni: tuple[int, int, int] | None = None,
                versione: tuple[int, int, int] = (1, 21, 4),
                data_version: int = 3953) -> tuple[int, tuple[int, int, int]]:
    """Converte un modello voxel in file .nbt Structure Block compresso gzip.

    Ritorna: (totale_blocchi_scritti, (dx, dy, dz))
    """
    if isinstance(dati_voxel, dict):
        voxels = dati_voxel.get("voxels", [])
        if dimensioni is None and "dimensioni" in dati_voxel:
            dims = dati_voxel["dimensioni"]
            dimensioni = (int(dims[0]), int(dims[1]), int(dims[2]))
    else:
        voxels = dati_voxel

    if not voxels:
        raise ValueError("Nessun voxel fornito per l'esportazione.")

    # Se dimensioni non specificate, calcola bounding box
    min_x = min(v["x"] for v in voxels)
    min_y = min(v["y"] for v in voxels)
    min_z = min(v["z"] for v in voxels)

    max_x = max(v["x"] for v in voxels)
    max_y = max(v["y"] for v in voxels)
    max_z = max(v["z"] for v in voxels)

    # Se le coordinate hanno offset negativo o spostato, normalizza a 0,0,0
    offset_x = min_x if min_x < 0 else 0
    offset_y = min_y if min_y < 0 else 0
    offset_z = min_z if min_z < 0 else 0

    if dimensioni is None:
        dx = (max_x - offset_x) + 1
        dy = (max_y - offset_y) + 1
        dz = (max_z - offset_z) + 1
    else:
        dx, dy, dz = dimensioni

    palette_list: list[nbt.CompoundTag] = []
    palette_map: dict[tuple[str, tuple], int] = {}
    blocks_list: list[nbt.CompoundTag] = []

    for v in voxels:
        vx = int(v["x"]) - offset_x
        vy = int(v["y"]) - offset_y
        vz = int(v["z"]) - offset_z

        nome_blocco = v.get("name", "stone")
        props = v.get("props", {})

        g_name, g_props = universale_a_game(nome_blocco, props, versione=versione)

        # Crea chiave univoca per la palette
        chiave = (g_name, tuple(sorted(g_props.items())))
        if chiave not in palette_map:
            idx = len(palette_list)
            palette_map[chiave] = idx
            comp_prop = {k: nbt.StringTag(val) for k, val in g_props.items()}
            tag_blocco = {"Name": nbt.StringTag(g_name)}
            if comp_prop:
                tag_blocco["Properties"] = nbt.CompoundTag(comp_prop)
            palette_list.append(nbt.CompoundTag(tag_blocco))
        else:
            idx = palette_map[chiave]

        blocks_list.append(nbt.CompoundTag({
            "state": nbt.IntTag(idx),
            "pos": nbt.ListTag([nbt.IntTag(vx), nbt.IntTag(vy), nbt.IntTag(vz)])
        }))

    radice = nbt.CompoundTag({
        "size": nbt.ListTag([nbt.IntTag(dx), nbt.IntTag(dy), nbt.IntTag(dz)]),
        "DataVersion": nbt.IntTag(data_version),
        "palette": nbt.ListTag(palette_list),
        "blocks": nbt.ListTag(blocks_list),
        "entities": nbt.ListTag([]),
        "author": nbt.StringTag("GenWorld")
    })

    os.makedirs(os.path.dirname(os.path.abspath(percorso_nbt)), exist_ok=True)
    nbt.NamedTag(radice).save_to(percorso_nbt, compressed=True)
    return len(blocks_list), (dx, dy, dz)


def nbt_a_voxel(percorso_nbt: str,
                versione: tuple[int, int, int] = (1, 21, 4)) -> dict[str, Any]:
    """Legge un file .nbt Structure Block e restituisce la struttura Voxel JSON."""
    radice = nbt.load(percorso_nbt).compound
    dim = [int(v) for v in radice["size"]]
    dx, dy, dz = dim

    tavola = radice.get("palette")
    if tavola is None:
        tavole = radice.get("palettes")
        if tavole is None or len(tavole) == 0:
            raise ValueError(f"{percorso_nbt}: manca la palette")
        tavola = tavole[0]

    ver = _ottieni_traduttore(versione)
    tavolozza: list[tuple[str, dict[str, str]]] = []
    for voce in tavola:
        nome = str(voce["Name"])
        prop = {k: str(v) for k, v in dict(voce.get("Properties", {})).items()}
        base, proprieta, _ = T._traduci_o_ripara(ver, nome, prop)
        tavolozza.append((base, proprieta))

    voxels: list[dict[str, Any]] = []
    for voce in radice.get("blocks", []):
        px, py, pz = (int(v) for v in voce["pos"])
        stato = int(voce["state"])
        if stato < 0 or stato >= len(tavolozza):
            continue
        base_name, props = tavolozza[stato]
        if base_name in ("air", "cave_air", "void_air", "structure_void"):
            continue
        v_dict: dict[str, Any] = {"x": px, "y": py, "z": pz, "name": base_name}
        if props:
            v_dict["props"] = props
        voxels.append(v_dict)

    nome = os.path.splitext(os.path.basename(percorso_nbt))[0]
    return {
        "nome": nome,
        "dimensioni": [dx, dy, dz],
        "totale_blocchi": len(voxels),
        "voxels": voxels
    }


def esporta_tutti_da_json(file_json: str, cartella_output: str,
                          versione: tuple[int, int, int] = (1, 21, 4)) -> dict[str, str]:
    """Legge un file JSON con più strutture (come `strutture.json`) ed esporta ciascuna in .nbt."""
    with open(file_json, "r", encoding="utf-8") as f:
        database = json.load(f)

    os.makedirs(cartella_output, exist_ok=True)
    esportati: dict[str, str] = {}
    for chiave, dati in database.items():
        out_path = os.path.join(cartella_output, f"{chiave}.nbt")
        num, dims = voxel_a_nbt(dati, out_path, versione=versione)
        esportati[chiave] = out_path
        print(f"  [NBT] {chiave} -> {out_path} ({num} blocchi, dim: {dims[0]}x{dims[1]}x{dims[2]})")
    return esportati


def main():
    parser = argparse.ArgumentParser(description="Convertitore bidirezionale Voxel JSON <-> NBT Minecraft.")
    subparsers = parser.add_subparsers(dest="comando", required=True)

    # Esporta singola struttura da JSON a NBT
    p_esp = subparsers.add_parser("esporta", help="Converte un Voxel JSON in Minecraft Structure Block .nbt")
    p_esp.add_argument("--input", "-i", required=True, help="Percorso del file JSON")
    p_esp.add_argument("--chiave", "-k", default=None, help="Chiave della struttura dentro il JSON se file aggregato")
    p_esp.add_argument("--output", "-o", required=True, help="Percorso del file .nbt di destinazione")

    # Esporta tutte le strutture di strutture.json
    p_tutti = subparsers.add_parser("esporta-tutti", help="Esporta tutte le strutture di un catalogo JSON in .nbt")
    p_tutti.add_argument("--input", "-i", default="strumenti/strutture.json", help="File JSON aggregato")
    p_tutti.add_argument("--output-dir", "-o", default="templates/concept", help="Cartella destinazione file .nbt")

    # Importa da NBT a Voxel JSON
    p_imp = subparsers.add_parser("importa", help="Converte un file .nbt in Voxel JSON")
    p_imp.add_argument("--input", "-i", required=True, help="Percorso del file .nbt")
    p_imp.add_argument("--output", "-o", required=True, help="Percorso del file JSON di output")

    args = parser.parse_args()

    if args.comando == "esporta":
        with open(args.input, "r", encoding="utf-8") as f:
            dati = json.load(f)
        if args.chiave and args.chiave in dati:
            dati = dati[args.chiave]
        num, dims = voxel_a_nbt(dati, args.output)
        print(f"Esportazione riuscita: {args.output} ({num} blocchi, {dims})")

    elif args.comando == "esporta-tutti":
        print(f"Esportazione da {args.input} a {args.output_dir}...")
        res = esporta_tutti_da_json(args.input, args.output_dir)
        print(f"Completate {len(res)} strutture.")

    elif args.comando == "importa":
        res = nbt_a_voxel(args.input)
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2)
        print(f"Importazione riuscita: {args.output} ({res['totale_blocchi']} blocchi)")


if __name__ == "__main__":
    main()
