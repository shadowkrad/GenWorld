"""Le storie di piu' tappe, la Corona e il Varco."""
import collections
import json

import numpy as np

from genworld import cimeli as CI
from genworld import luoghi as LU
from genworld import mappe as MP
from genworld import siti as SI
from genworld import sottosopra as SP
from genworld import storie as RA
from genworld.citta import Citta
from genworld.torri import Combattente


def _mondo(finali=5, seme=3):
    rng = np.random.default_rng(seme)
    luoghi = [LU.Luogo(f"Citta {i}", "citta", int(x), int(z))
              for i, (x, z) in enumerate([(0, 0), *rng.integers(-1800, 1800, (9, 2))])]
    tipi = [t for t in LU.TIPI_AVVENTURA if t not in RA.FINALI]
    for i in range(90):
        x, z = (int(v) for v in rng.integers(-1900, 1900, 2))
        luoghi.append(LU.Luogo(f"Luogo {i}", tipi[i % len(tipi)], x, z))
    for i in range(finali):
        x, z = (int(v) for v in rng.integers(-1900, 1900, 2))
        luoghi.append(LU.Luogo(f"Rocca {i}" if i % 2 else f"Fortezza {i}", "castello" if i % 2 else "fortezza", x, z))
    CI.misura(luoghi)
    con_capo = ("torre", "strega", "arena", "sommersa", *RA.FINALI)
    strutture = {RA.chiave(l): ((l.x + 2000, l.z + 2000) if l.tipo in con_capo else None, (l.x, 60, l.z))
                 for l in luoghi if l.tipo != "citta"}
    capi = {RA.chiave(l): f"Barone {l.nome}" for l in luoghi if l.tipo in con_capo}
    return luoghi, strutture, capi


def saga(finali=5, seme=3):
    luoghi, strutture, capi = _mondo(finali, seme)
    return RA.pianifica(luoghi, strutture, capi, seed=seme, usati=set()), luoghi, strutture


def test_una_storia_per_finale_e_il_re_nel_castello_piu_lontano():
    s, luoghi, _ = saga(5)
    assert len(s.storie) == 4 and s.gemme == 4
    castelli = [l for l in luoghi if l.tipo == "castello"]
    assert s.ultimo is max(castelli, key=lambda l: LU.distanza(s.partenza, l))
    assert s.storie[0].citta is s.partenza
    assert all(st.finale.tipo in RA.FINALI and st.finale is not s.ultimo for st in s.storie)


def test_le_tappe_non_si_ripetono_e_variano():
    s, _, _ = saga(6)
    tutte = [RA.chiave(l) for st in s.storie for l in st.tappe] + [RA.chiave(s.ultimo)]
    assert len(tutte) == len(set(tutte)) and set(tutte) == s.luoghi_usati()
    for st in s.storie:
        assert RA.TAPPE[0] < len(st.tappe) <= RA.TAPPE[1] + 1
        assert max(collections.Counter(l.tipo for l in st.tappe).values()) <= 2
        assert not any(l.tipo in RA.FINALI for l in st.tappe[:-1])


def test_nessuna_tappa_piu_dura_del_finale():
    s, _, _ = saga(4)
    for st in s.storie:
        assert max(l.pericolo for l in st.tappe[:-1]) <= st.finale.pericolo, st.titolo


def test_al_massimo_sette_gemme_gli_altri_pagano_una_taglia():
    s, _, strutture = saga(14)
    assert len(s.storie) == 13 and s.gemme == RA.GEMME
    for st in s.storie:
        assert len(RA.offerte_cantastorie(st)) == (1 if st.gemma else 2)
    tr = RA.trofei(s, strutture)
    conta = collections.Counter(o["uid"] for o in tr.values())
    assert conta["gemma_corona"] == RA.GEMME and conta["corona_spenta"] == 1
    corona = RA.offerte_custode(s)[1]
    assert corona["compra2"][:2] == ("echo_shard", RA.GEMME) and corona["vende"][2]["custom_name"] == "La Corona dei Re"
    assert len({st.titolo for st in s.storie}) == 13 and len({st.premio["uid"] for st in s.storie}) == 13


def test_i_titoli_restano_diversi_anche_oltre_i_temi():
    s, _, _ = saga(len(RA.TEMI) + 5)
    assert len({st.titolo for st in s.storie}) == len(s.storie) > len(RA.TEMI)


def test_ogni_libro_porta_alla_tappa_dopo_e_sta_nelle_pagine():
    s, _, strutture = saga(8)
    for st in s.storie:
        assert len(st.libri) == len(st.tappe) + 1
        for libro, tappa in zip(st.libri, st.tappe):
            assert tappa.nome in " ".join(libro.pagine)
        assert st.premio["nome"] in " ".join(st.libri[-1].pagine)
    for libro in [s.prologo, *(l for st in s.storie for l in st.libri)]:
        assert len(libro.titolo) <= 32 and all(0 < len(p) <= 255 and "{" not in p for p in libro.pagine)
    sedi = {k: v[1] for k, v in strutture.items()}
    assert len(RA.libri_nei_forzieri(s, sedi)) == sum(len(st.tappe) for st in s.storie)
    assert len(MP.pianifica(s.coppie(), sedi)) == sum(len(st.tappe) - 1 for st in s.storie)
    assert RA.premi_nei_forzieri(s, sedi)[sedi[RA.chiave(s.storie[0].finale)]] == [s.storie[0].premio]


def test_mondi_poveri():
    assert RA.pianifica([], {}, {}).storie == []
    s, _, _ = saga(0)                                   # senza castelli il finale e' una torre
    assert s.storie and all(st.finale.tipo == "torre" for st in s.storie)
    s, _, _ = saga(1)                                   # un finale solo: una storia, niente Corona
    assert len(s.storie) == 1 and s.ultimo is None and s.prologo is None and not s.storie[0].gemma
    assert RA.offerte_custode(s) == ()


def test_i_narratori_stanno_in_piazza_senza_pestarsi():
    s, luoghi, _ = saga(9)
    strade = np.ones((4000, 4000), np.uint8)
    citta = [Citta(z=l.z + 2000, x=l.x + 2000, raggio=30, piazza=(l.z + 2000, l.x + 2000))
             for l in luoghi if l.tipo == "citta"]
    occ: set = set()
    a = RA.abitanti(s, strade, np.full(strade.shape, 70), citta, 2000, occ, seed=1)
    assert len(a) == len(s.storie) + 1 == len(occ)
    assert {x.nome for x in a} == {s.custode} | {st.cantastorie for st in s.storie}
    celle = [(int(x.x), int(x.z)) for x in a]
    assert min(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for i, p in enumerate(celle) for q in celle[:i]) >= 2
    for x in a:
        x.nbt_tag()


def test_il_varco_si_racconta_e_porta_il_cuore_al_custode():
    s, luoghi, strutture = saga(5)
    varco = LU.Luogo("Il Varco", "varco", s.ultimo.x + 60, s.ultimo.z)
    RA.apri_varco(s, varco, [LU.Luogo("Portale Antico", "portale", 100, 0)])
    testo = " ".join(s.epilogo.pagine)
    assert "al" in testo and "Portale Antico" in testo and s.ultimo.nome in testo and "Vecna" in testo
    assert all(len(p) <= 255 for p in s.epilogo.pagine)
    ultima = RA.offerte_custode(s)[-1]
    assert ultima["compra"][2] == {"custom_data": {"incarico": RA.CUORE["uid"]}} and ultima["vende"][0] == "beacon"
    sedi = {k: v[1] for k, v in strutture.items()}
    assert RA.premi_nei_forzieri(s, sedi)[sedi[RA.chiave(s.ultimo)]] == [RA.OCCHIO]
    assert "## Storie" in RA.sezione_elenco(s) and "Varco" in RA.sezione_elenco(s)


class _Mondo:
    """Uno scrittore finto: un numero per blocco."""
    id_aria = 0

    def __init__(self):
        self.voci = {}

    def blocco(self, nome, **p):
        return self.voci.setdefault((nome, tuple(sorted(p.items()))), len(self.voci) + 1)


def test_il_varco_del_sottosopra_e_una_cornice_vera_a_cui_manca_un_occhio():
    v = SI.pianifica_varco(np.full((600, 600), 70), np.zeros((600, 600), bool), (300, 300), seed=1)
    d = np.hypot(v.x - 300, v.z - 300)
    assert 50 <= d <= 52
    m, meta = _Mondo(), 0
    b = np.full((48, 384, 48), 99, np.uint32)
    ox0, oz0 = (v.x - 16) // 16 * 16, (v.z - 16) // 16 * 16
    for cx in range(3):
        for cz in range(3):
            SI.apri_varco(b[cx * 16:cx * 16 + 16, :, cz * 16:cz * 16 + 16], v, m, ox0 + cx * 16, oz0 + cz * 16, -64, meta)
    nome = {n: k for k, n in m.voci.items()}
    x, y, z = v.x - ox0, v.y + 64, v.z - oz0
    cornici = {}
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            k = nome.get(int(b[x + dx, y, z + dz]))
            if k and k[0] == "end_portal_frame":
                cornici[(dx, dz)] = dict(k[1])
    assert len(cornici) == 12 and sum(c["eye"] == "false" for c in cornici.values()) == 1
    verso = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}
    for (dx, dz), c in cornici.items():                 # ognuna guarda dentro
        vx, vz = verso[c["facing"]]
        assert max(abs(dx + vx), abs(dz + vz)) == 1
    assert (b[x - 1:x + 2, y, z - 1:z + 2] == 0).all()   # il vuoto da riempire
    assert nome[int(b[x, y - 1, z])][0] == "lava"


def test_senza_posto_niente_varco():
    assert SI.pianifica_varco(np.full((600, 600), 70), np.ones((600, 600), bool), (300, 300)) is None


def test_datapack_del_varco(tmp_path):
    SP.scrivi_varco(str(tmp_path), (10, 72, -20, 45.0))
    radice = tmp_path / "datapacks" / "sottosopra" / "data" / "genworld"
    f = (radice / "function" / "dimensione_x.mcfunction").read_text(encoding="utf8").splitlines()
    assert f == ["execute in minecraft:the_end run tp @s 10.5 72 -19.5 45.0 0",
                 "advancement revoke @s only genworld:dimensione_x"]
    a = json.loads((radice / "advancement" / "dimensione_x.json").read_text(encoding="utf8"))
    assert a["rewards"]["function"] == "genworld:dimensione_x"
    assert a["criteria"]["varco"]["conditions"] == {"from": "minecraft:the_nether", "to": "minecraft:the_end"}


def test_nel_sottosopra_niente_doppioni_degli_oggetti_unici():
    capo = Combattente(x=0, y=0, z=0, specie="vindicatore", capo=True, nome="A", trofeo=RA.GEMMA,
                       cimelio=CI.cimelio("vindicatore", "A", 4))
    strega = Combattente(x=0, y=0, z=0, specie="strega", capo=True, nome="B", trofeo=RA.GEMMA)
    for c in SP.specchia_creature([capo, strega]):
        assert c.capo and c.trofeo is None and c.cimelio is None
    assert capo.trofeo is RA.GEMMA


def test_i_forzieri_del_sottosopra_non_hanno_oggetti_unici():
    from amulet.api.block_entity import BlockEntity
    from amulet_nbt import CompoundTag, ListTag, NamedTag

    from genworld import bauli as BA
    voci = [BA._voce((0, "bread", 3, None)), BA._voce((1, "echo_shard", 1, BA.componenti_oggetto(RA.GEMMA)))]
    be = BlockEntity("universal_minecraft", "chest", 0, 0, 0,
                     NamedTag(CompoundTag({"utags": CompoundTag({"Items": ListTag(voci)})})))
    rimasti = SP.specchia_be(be).nbt.compound["utags"]["Items"]
    assert [str(v["id"]) for v in rimasti] == ["minecraft:bread"]
