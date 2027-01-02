"""L'elenco dei portali (`poi`), che i server derivati da Paper guardano prima dei blocchi."""
import os
from types import SimpleNamespace as N

import numpy as np
import pytest
from amulet_nbt import ByteTag, CompoundTag, IntTag, ListTag, LongArrayTag, NamedTag, StringTag

from genworld import punti as PU
from genworld import sfumatura as SF

PORTALE = [(5, 93, -197), (5, 94, -197), (5, 93, -196), (5, 94, -196)]
ALTRI = ["minecraft:air", "minecraft:obsidian"] + [f"minecraft:finto_{i}" for i in range(30)]       # cinque bit, non quattro


def _chunk(blocchi, voce, y_sezione=5):
    bit = 6
    per = 64 // bit
    dati = np.zeros((4096 + per - 1) // per, np.uint64)
    for x, y, z in blocchi:
        i = (y & 15) * 256 + (z & 15) * 16 + (x & 15)
        dati[i // per] |= np.uint64(len(ALTRI)) << np.uint64(i % per * bit)
    palette = [StringTag(a) if isinstance(voce, StringTag) else CompoundTag({"Name": StringTag(a)}) for a in ALTRI]
    return NamedTag(CompoundTag({"sections": ListTag([
        CompoundTag({"Y": ByteTag(0), "block_states": CompoundTag({"palette": ListTag([palette[0]])})}),
        CompoundTag({"Y": ByteTag(y_sezione), "block_states": CompoundTag({
            "palette": ListTag(palette + [voce]), "data": LongArrayTag(dati.view(np.int64))})})])}), "").save_to(compressed=False)


@pytest.mark.parametrize("voce", [
    StringTag("minecraft:nether_portal[axis=z]"),
    CompoundTag({"Name": StringTag("minecraft:nether_portal"), "Properties": CompoundTag({"axis": StringTag("z")})})])
@pytest.mark.parametrize("versione, cartelle", [
    (5020, ("dimensions/minecraft/overworld", "dimensions/minecraft/the_nether")), (4189, ("", "DIM-1"))])
def test_i_portali_finiscono_nell_elenco_delle_due_dimensioni(tmp_path, voce, versione, cartelle):
    for c in cartelle:
        os.makedirs(tmp_path / c / "region")
        SF._scrivi_regione(str(tmp_path / c / "region" / "r.0.-1.mca"), {(0, -13): (_chunk(PORTALE, voce), 0)})
    luoghi = [N(tipo="portale", x=5, z=-196), N(tipo="torre", x=400, z=400)]
    assert PU.scrivi(str(tmp_path), luoghi, versione) == {"overworld": 4, "the_nether": 4}
    for c in cartelle:
        tag = PU.leggi_chunk(str(tmp_path / c / "poi"), 0, -13)
        assert int(tag["DataVersion"]) == versione and list(tag["Sections"]) == ["5"]
        s = tag["Sections"]["5"]
        assert int(s["Valid"]) == 0                     # il gioco la rifa' dai blocchi, letti e campane compresi
        assert sorted(tuple(int(v) for v in r["pos"].np_array) for r in s["Records"]) == sorted(PORTALE)
        assert {(str(r["type"]), int(r["free_tickets"])) for r in s["Records"]} == {("minecraft:nether_portal", 0)}


def test_senza_portali_niente_elenco(tmp_path):
    assert PU.scrivi(str(tmp_path), [N(tipo="portale", x=5, z=-196), N(tipo="torre", x=0, z=0)], 5020) == {}
    assert not os.path.exists(tmp_path / "dimensions")
