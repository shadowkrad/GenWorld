"""Pericolo dei luoghi, premi e oggetti unici dei capi."""
from amulet_nbt import CompoundTag

from genworld import castello as CS
from genworld import cimeli as CI
from genworld import luoghi as LU
from genworld.torri import Combattente


def _luoghi():
    l = [LU.Luogo("Aldona", "citta", 0, 0), LU.Luogo("Isola", "isola", 50, 0), LU.Luogo("Torre", "torre", 500, 0),
         LU.Luogo("Rocca", "castello", 1000, 0), LU.Luogo("Cripta", "rovina", 990, 0), LU.Luogo("Mulino", "mulino", 9, 9)]
    CI.misura(l)
    return l


def test_il_pericolo_cresce_con_la_distanza_e_dipende_dal_tipo():
    p = {l.nome: l.pericolo for l in _luoghi()}
    assert p == {"Aldona": 0, "Isola": 1, "Torre": 3, "Rocca": 5, "Cripta": 3, "Mulino": 0}


def test_ogni_tipo_d_avventura_ha_pericolo_e_consiglio():
    assert set(CI.BASE) == set(CI.CONSIGLIO) == set(LU.TIPI_AVVENTURA)
    for l in _luoghi():
        assert len(CI.avviso(l)) <= 255


def test_il_premio_non_scende_mai_col_pericolo():
    def valore(p, d):
        cosa, n = CI.premio(p, d)
        return n * (8 if cosa == "diamond" else 1)
    for d in (0, 300, 2000):
        v = [valore(p, d) for p in range(1, 6)]
        assert v == sorted(v) and len(set(v)) == 5


def test_cimelio_piu_forte_dove_e_piu_pericoloso():
    debole, forte = CI.cimelio("vindicatore", "Aldric", 2), CI.cimelio("vindicatore", "Aldric", 5)
    assert debole["id"] == "iron_axe" and forte["id"] == "diamond_axe" and forte["nome"] == "Ascia di Aldric"
    inc = "minecraft:sharpness"
    assert debole["componenti"]["enchantments"][inc] < forte["componenti"]["enchantments"][inc] == 5
    assert CI.cimelio("scheletro_nero", "Re Ugo", 5, re=True)["id"] == "netherite_sword"
    for specie in ("zombie", "scheletro", "strega", "evocatore", "devastatore", "guardiano_anziano"):
        for p in range(1, 6):
            comp = CI.cimelio(specie, "X", p)["componenti"]
            assert all(v > 0 for e in comp.values() for v in e.values())


def test_arma_capi_solo_i_capi_vicini_a_un_luogo_e_il_re_piu_di_tutti():
    meta = 2000
    def c(x, specie="zombie", capo=True, nome="A"):
        return Combattente(x=meta + x, y=70, z=meta, specie=specie, capo=capo, nome=nome)
    torre, re, guardia, custode, perso = CI.arma_capi(
        [c(502), c(1003, "scheletro_nero", nome="Re Ugo"), c(501, capo=False), c(1001, nome=CS.CUSTODE_CAVEAU), c(-900)],
        _luoghi(), meta, (1000, 0))
    assert torre.vita == CI.VITA[3] and torre.cimelio["nome"] == "Spada di A"
    assert re.vita == CI.VITA_RE and re.cimelio["id"] == "netherite_sword"
    assert guardia.cimelio is None and custode.cimelio is None and perso.cimelio is None


def test_il_cimelio_sta_in_mano_o_sul_petto_e_cade_sempre():
    for specie, posto in (("zombie", "mainhand"), ("strega", "chest"), ("devastatore", "chest")):
        t = Combattente(x=0, y=0, z=0, specie=specie, capo=True, nome="B", vita=140,
                        cimelio=CI.cimelio(specie, "B", 5), trofeo={"id": "gold_ingot", "nome": "S", "uid": "u"}).nbt_tag()
        assert isinstance(t, CompoundTag)
        assert "di B" in str(t["equipment"][posto]["components"]["minecraft:custom_name"])
        assert float(t["drop_chances"][posto]) >= 1 and float(t["drop_chances"]["offhand"]) >= 1
        assert float(t["Health"]) == 140
