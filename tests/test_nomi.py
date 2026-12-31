"""Nomi di luoghi e persone: mai due uguali nello stesso mondo, e con l'articolo giusto."""
import numpy as np

from genworld import nomi as NM


def test_mille_nomi_per_ogni_genere_di_persona_senza_ripetizioni():
    rng = np.random.default_rng(1)
    for crea in (NM.notabile, NM.capo, NM.mago, NM.nobile, NM.re, NM.strega, NM.bestia, NM.citta):
        usati: set = set()
        fatti = [crea(rng, usati) for _ in range(1000)]
        assert len(set(fatti)) == 1000 and set(fatti) == usati, crea.__name__


def test_i_nomi_scritti_a_mano_escono_per_primi():
    rng, usati = np.random.default_rng(2), set()
    mano = ("Aldric il Cupo", "Corvo Nero")
    assert {NM.capo(rng, usati, mano) for _ in range(2)} == set(mano)
    assert NM.capo(rng, usati, mano) not in mano


def test_popolani_prima_col_solo_nome_poi_con_la_citta():
    rng, usati = np.random.default_rng(3), set()
    quanti = len(NM.UOMINI + NM.DONNE)
    primi = [NM.popolano(rng, "Fabbro", "Perugia", usati) for _ in range(quanti)]
    assert len(set(primi)) == quanti and all(" di " not in n for n in primi)
    assert NM.popolano(rng, "Fabbro", "Perugia", usati).endswith("di Perugia")


def test_ogni_tipo_di_luogo_ha_nomi_a_volonta():
    rng, usati = np.random.default_rng(4), set()
    fatti = [NM.luogo(t, rng, usati) for t in NM.LUOGHI for _ in range(120)]
    assert len(set(fatti)) == len(fatti)


def test_articoli_e_preposizioni():
    casi = {("a", "Tempio del Lupo"): "al Tempio del Lupo", ("di", "Contessa Aurelia"): "della Contessa Aurelia",
            ("da", "Isola del Falco"): "dall'Isola del Falco", ("a", "Scoglio del Lupo"): "allo Scoglio del Lupo",
            ("di", "Il Rovinatore"): "del Rovinatore", ("da", "La Regina Pallida"): "dalla Regina Pallida",
            ("di", "Dama Isolda"): "di Dama Isolda", ("a", "Castel Cenere"): "a Castel Cenere",
            ("", "Barone Rotger"): "il Barone Rotger", ("a", "Rovine sommerse di Nereo"): "alle Rovine sommerse di Nereo"}
    for (prep, nome), atteso in casi.items():
        assert NM.con(prep, nome) == atteso
    assert NM.maiuscola("il Barone") == "Il Barone" and NM.maiuscola("") == ""


def test_ogni_nome_base_di_luogo_ha_il_suo_articolo():
    assert {b.split()[0] for basi, _ in NM.LUOGHI.values() for b in basi} <= set(NM.ARTICOLI)
