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
from genworld import varchi as VA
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


def _varco_di_la():
    """Il Varco come si scrive nel Sottosopra: (blocco(dx, dy, dz), sito)."""
    v = SI.pianifica_varco(np.full((600, 600), 70), np.zeros((600, 600), bool), (300, 300), seed=1)
    m = _Mondo()
    b = np.full((64, 384, 64), 99, np.uint32)
    ox0, oz0 = (v.x - 24) // 16 * 16, (v.z - 24) // 16 * 16
    for cx in range(4):
        for cz in range(4):
            SI.apri_varco(b[cx * 16:cx * 16 + 16, :, cz * 16:cz * 16 + 16], v, m, ox0 + cx * 16, oz0 + cz * 16, -64, 0)
    nome = {n: (k[0], dict(k[1])) for k, n in m.voci.items()}
    nome.update({0: ("air", {}), 99: ("roccia", {})})
    return (lambda dx, dy, dz: nome[int(b[v.x - ox0 + dx, v.y + 64 + dy, v.z - oz0 + dz])]), v


def test_il_varco_del_sottosopra_e_una_cornice_vera_a_cui_manca_un_occhio():
    blocco, v = _varco_di_la()
    assert 50 <= np.hypot(v.x - 300, v.z - 300) <= 52
    cornici = {(dx, dz): blocco(dx, -1, dz)[1] for dx in range(-3, 4) for dz in range(-3, 4)
               if blocco(dx, -1, dz)[0] == "end_portal_frame"}
    assert len(cornici) == 12
    assert [q for q, c in cornici.items() if c["eye"] == "false"] == [VA.SENZA_OCCHIO] and VA.SENZA_OCCHIO[1] == 2
    verso = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}
    for (dx, dz), c in cornici.items():                 # ognuna guarda dentro
        vx, vz = verso[c["facing"]]
        assert max(abs(dx + vx), abs(dz + vz)) == 1
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            assert [blocco(dx, dy, dz)[0] for dy in (-3, -2, -1, 0, 1)] == ["obsidian", "lava", "lava", "air", "air"]


def test_la_lava_delle_fenditure_non_scola():
    blocco, _ = _varco_di_la()
    for ux, uz in VA.FENDITURE:
        assert all(blocco(ux * t, -1, uz * t)[0] == "lava" for t in range(5, VA.MEZZO + 1))
        assert {blocco(ux * (VA.MEZZO + 1), dy, uz * (VA.MEZZO + 1))[0] for dy in (-1, -2)} == {"cobbled_deepslate"}


def _varco_di_qua(seme=5):
    s = SI.Sito("varco", 100, 100, 70, seme=seme)
    celle = {}
    for q in SI.disegna(s).prim:
        _, x0, y0, z0, x1, y1, z1, k, vuoto = q
        if vuoto:
            continue
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    celle[(x - 100, y - 70, z - 100)] = k
    return celle


def test_il_varco_di_sopra_e_come_nel_concept():
    c = _varco_di_qua()
    assert set(c.values()) <= set(SI.BLOCCHI) | {"aria"}
    assert all(c[(dx, -1, dz)] in ("ossidiana", "var:piange") and c[(dx, -2, dz)] == "ossidiana"
               for dx in (-1, 0, 1) for dz in (-1, 0, 1))
    assert sum(k == "mattoni_s" for k in c.values()) == 16              # la cornice, a filo del lastricato
    # la punta di ogni artiglio sta a cinque blocchi dal centro, alla sua altezza
    for sx, sz, alto, _ in VA.ARTIGLI:
        assert c[(sx * 7, 0, sz * 7)] != "aria"
        assert max(y for (x, y, z), k in c.items() if k != "aria" and x * sx > 3 and z * sz > 3) <= 9
        assert any(c.get((sx * a, alto - 1, sz * a), "aria") != "aria" for a in (5, 6))
    # l'acqua delle fenditure ha pietra o terra attorno e sotto
    for (x, y, z), k in c.items():
        if k == "acqua":
            for q in ((x + 1, y, z), (x - 1, y, z), (x, y, z + 1), (x, y, z - 1), (x, y - 1, z)):
                assert c.get(q, "aria") != "aria", (x, y, z, q)


def test_al_varco_si_arriva_a_piedi_e_ci_si_gira_attorno():
    for seme in range(4):
        c = _varco_di_qua(seme)
        molli = {"aria", "var:erba_alta", "felce", "tappeto_muschio"}
        libera = {(x, z) for x in range(-10, 11) for z in range(-10, 11)
                  if c[(x, -1, z)] not in ("aria", "acqua", "var:gemma") and c[(x, 0, z)] in molli and c[(x, 1, z)] in molli}
        visti, coda = {(0, 10)}, [(0, 10)]
        while coda:
            x, z = coda.pop()
            for q in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
                if q in libera and q not in visti:
                    visti.add(q)
                    coda.append(q)
        assert {(dx, dz) for dx in range(-3, 4) for dz in range(-3, 4)} <= visti


def test_accanto_al_varco_un_leggio_dice_che_cosa_manca():
    s, _, _ = saga(5)
    varco = LU.Luogo("Il Varco", "varco", s.ultimo.x + 60, s.ultimo.z)
    assert s.leggio is None
    RA.apri_varco(s, varco, [])
    testo = " ".join(s.leggio.pagine)
    assert "occhio" in testo and s.ultimo.nome in testo and s.re in testo and "ovest" in testo
    assert all(len(p) <= 255 and not p.endswith("...") for p in s.leggio.pagine) and len(s.leggio.titolo) <= 32
    # sta di qua e di la', col libro; chi lo legge ha il posto davanti e la cornice vuota dalla stessa parte
    c = _varco_di_qua()
    x, z = VA.LEGGIO
    assert c[(x, 0, z)] == "var:leggio" and SI.BLOCCHI["var:leggio"][1]["has_book"] == "true"
    assert c[(x, -1, z + 1)] != "aria" and c.get((x, 0, z + 1), "aria") == "aria" and VA.SENZA_OCCHIO[0] * x > 0
    assert SP.traduci(*SI.BLOCCHI["var:leggio"]) == SI.BLOCCHI["var:leggio"]


def test_il_libro_del_leggio_finisce_in_un_chunk_solo():
    libro = LU.Libro("Titolo", "Autore", ("prima", "seconda"))
    v = SI.Sito("varco", 300, 300, 70)
    tutti = [(ox, oz, b) for ox in range(-32, 64, 16) for oz in range(-32, 64, 16)
             for b in VA.entita_leggio([v], libro, ox, oz, 300)]
    assert len(tutti) == 1
    ox, oz, b = tutti[0]
    assert (b.x, b.y, b.z) == (VA.LEGGIO[0], 70, VA.LEGGIO[1]) and ox <= b.x < ox + 16 and oz <= b.z < oz + 16
    pila = SP.specchia_be(b).nbt.compound["utags"]["Book"]
    assert str(pila["id"]) == "minecraft:written_book" and "Slot" not in pila
    assert [str(p["raw"]) for p in pila["components"]["minecraft:written_book_content"]["pages"]] == ["prima", "seconda"]
    assert VA.entita_leggio([v], None, 0, 0, 300) == []


def test_il_varco_cerca_il_piano():
    h = np.full((600, 600), 70)
    h[:, 300:380:2] = 73                                # vicino e' ondulato, piu' in la' e' piano
    v = SI.pianifica_varco(h, np.zeros((600, 600), bool), (340, 300), seed=1)
    assert np.ptp(h[v.z - 10:v.z + 11, v.x - 10:v.x + 11]) == 0


def test_la_piazza_del_varco_non_va_in_rovina():
    varco = SI.Sito("varco", 8, 8, 0)
    assert VA.impronta([varco], 160, 0, 0) is None
    tutto = VA.impronta([varco], 0, 0, 0)
    assert tutto.all()                                  # 21 blocchi: copre il chunk intero
    lato = VA.impronta([varco], 16, 0, 0)
    assert lato[:4].all() and not lato[4:].any()

    from test_sottosopra import Finto
    s = Finto()
    pieno = np.full((16, 8, 16), s.blocco("stone_bricks", variant="normal"), np.uint32)
    pieno[:, 4:, :] = s.id_aria
    rotto, sano = SP.Specchio(s, 3.0).specchia(pieno), SP.Specchio(s, 3.0).specchia(pieno, intatto=tutto)
    assert (rotto[:, :4] == s.id_aria).any() and not (sano[:, :4] == s.id_aria).any()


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
