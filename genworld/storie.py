"""Le storie: avventure di piu' tappe, ognuna con un nemico e un finale, e la grande avventura che le lega.

Fino alla v6 c'era una pista sola di libri che toccava tutti i luoghi del mondo in fila, dal piu' vicino al piu' vicino:
in Italia piu' di 280 tappe senza un finale. Adesso ogni regione ha la sua storia:

  1. un CANTASTORIE in piazza vende il primo libro;
  2. ogni tappa (da 3 a 6) ha nel forziere il libro e la mappa per la successiva, col pericolo che cresce;
  3. l'ultima e' una fortezza o un castello: il suo signore e' il nemico della storia, nel forziere c'e' il premio.

LA GRANDE AVVENTURA. Se di fortezze e castelli ce n'e' piu' d'uno, le storie si legano: fino a sette dei loro signori
portano una GEMMA della Corona, e il castello piu' lontano e' la tana di chi l'ha spezzata. Nella citta' di partenza il
CUSTODE della Corona racconta dove cominciano le storie, e con la Corona Spenta e tutte le gemme la rifa'.

L'ULTIMO MONDO. Il re custodiva anche un OCCHIO. Vicino al suo castello c'e' il VARCO: di qua e' murato, ma nel
Sottosopra (il Nether specchio, `sottosopra.py`) gli manca un occhio solo. Chi lo mette passa nella Dimensione X, dove
sta Vecna (`end.py`). Mondo, Sottosopra, mondo finale: tre strati dello stesso posto.

Tutto con oggetti del gioco (libri, scambi, `custom_data`): niente comandi."""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np

from . import cimeli as CI
from . import luoghi as LU
from . import nomi as NM

FINALI = ("castello", "fortezza")
GEMME = 7                        # quante storie al massimo portano una gemma
TAPPE = (4, 6)                   # tappe prima del finale: quante ne servono e quante se ne vogliono
DISTANZA_IDEALE = 350            # fra la citta' dove comincia una storia e il suo finale
SCARTO = 900                     # quanto puo' allungare la strada una tappa fuori mano

GEMMA = {"id": "echo_shard", "nome": "Gemma della Corona",
         "lore": ["Batte piano, come un cuore.", "Il Custode della Corona la sta cercando."], "uid": "gemma_corona"}
CORONA_SPENTA = {"id": "golden_helmet", "nome": "Corona Spenta",
                 "lore": ["Ha i castoni vuoti.", "Il Custode sa come riaccenderla."], "uid": "corona_spenta"}
CORONA = {"id": "golden_helmet", "nome": "La Corona dei Re", "uid": "corona_dei_re",
          "lore": ["Tutte le gemme sono al loro posto.", "Chi la porta ha riunito il regno."],
          "componenti": {"enchantments": {"minecraft:protection": 4, "minecraft:respiration": 3,
                                          "minecraft:aqua_affinity": 1, "minecraft:unbreaking": 3,
                                          "minecraft:mending": 1, "minecraft:thorns": 3}}}
OCCHIO = {"id": "ender_eye", "nome": "L'Occhio del Re", "uid": "occhio_re",
          "lore": ["Guarda sempre in basso.", "Manca al Varco, dall'altra parte."]}
CUORE = {"id": "fermented_spider_eye", "nome": "Cuore di Vecna", "uid": "cuore_vecna",
         "lore": ["Segna ancora le 4:44.", "Il Custode lo aspetta."]}
FARO = {"id": "beacon", "nome": "Faro dell'Alba", "uid": "faro_alba",
        "lore": ["Il Sottosopra non lo sopporta.", "Fine della grande avventura."]}

# (titolo, come comincia, cosa si scopre a ogni tappa). {c} e' la citta' dove comincia. Il nemico: {n} con
# l'articolo, {N} a inizio frase, {da_n}, {di_n}; il finale: {a_f}, {f}
TEMI = (
    ("Il pedaggio di sangue",
     "Da un anno {n} chiede a {c} un pedaggio che nessuno puo' pagare. Chi e' andato a trattare non e' tornato.",
     ("Un registro del pedaggio: accanto a ogni nome, una croce.",
      "Una lettera: '{N} non vuole l'oro. Cerca qualcuno, casa per casa.'",
      "I sigilli rotti delle carovane di {c}. Nessuna e' mai arrivata.",
      "Un ordine firmato: 'Quando la strada sara' vuota, bruciate i ponti.'",
      "Una mappa di {c}, con la piazza cerchiata di rosso.",
      "L'ultima riscossione e' passata di qui. Il forziere andava {a_f}.")),
    ("La campana rubata",
     "La campana di {c} e' sparita in una notte senza luna. Da allora si sente suonare lontano, dove sta {n}.",
     ("Le funi della campana, tagliate di netto.",
      "Un fabbro prigioniero ha scritto: 'Vogliono fonderla, ma il bronzo non si scalda.'",
      "Chi la suona, dice un diario, chiama i morti per nome.",
      "Il carro che l'ha portata si e' spezzato qui. Le tracce proseguono.",
      "Un foglio di musica: tre rintocchi, una pausa, uno.",
      "'Domani la appendiamo {a_f}', dice l'ultima nota. Era ieri.")),
    ("L'erede scambiato",
     "In punto di morte la balia di {c} ha confessato: l'erede non e' lui. Quello vero lo tiene {n}.",
     ("Una culla, uno stemma grattato via con un coltello.",
      "Una ricevuta: 'Un bambino, consegnato vivo.' La firma e' {di_n}.",
      "Disegni di un ragazzo: sempre la stessa torre, vista da dentro.",
      "Una spada di legno con inciso il nome di {c}.",
      "'E' cresciuto', scrive un carceriere. 'Comincia a fare domande.'",
      "Il ragazzo e' scappato una volta. L'hanno ripreso qui, e riportato {a_f}.")),
    ("La peste d'argento",
     "A {c} chi beve al pozzo si copre di macchie d'argento. Il male viene {da_n}, e forse anche la cura.",
     ("Fiale rotte. Nel fondo, polvere che luccica.",
      "Un medico: 'Non e' una malattia. E' un veleno, e qualcuno lo migliora.'",
      "L'elenco dei pozzi. {c} e' il primo di undici.",
      "Una gabbia di corvi tutti bianchi. Uno e' ancora vivo.",
      "La ricetta della cura, ma manca l'ultima riga.",
      "'L'ultima riga la tengo io', ha scritto {n}. 'Venite a prenderla {a_f}.'")),
    ("La lega dei Senzanome",
     "Tre banditi senza nome si sono fatti un padrone: {n}. Le strade attorno a {c} non sono piu' sicure.",
     ("Un giuramento firmato con tre impronte di pollice.",
      "Il primo Senzanome e' morto qui. In tasca, la paga {di_n}.",
      "Una mappa delle ronde di {c}: qualcuno li informa.",
      "Il secondo ha lasciato un biglietto: 'Io mi fermo. Il padrone non e' umano.'",
      "Il terzo ha scavato la propria fossa, e l'ha lasciata vuota.",
      "Le tre strade dei Senzanome finiscono tutte {a_f}.")),
    ("Il patto del mugnaio",
     "Il mugnaio di {c} firmo' un patto: sette raccolti grassi, poi {n} avrebbe riscosso. Sono passati sette anni.",
     ("Il patto, bruciato a meta'. L'inchiostro non prende fuoco.",
      "Altri patti, altri nomi. Alcuni di cento anni fa.",
      "'Non si puo' rompere', dice un appunto, 'ma si puo' uccidere chi lo tiene.'",
      "Un sacco di grano che pesa come il piombo.",
      "La firma {di_n} cambia a ogni patto. Il sigillo mai.",
      "Tutti i patti sono custoditi {a_f}. Basta un cerino, se ci arrivi.")),
    ("La strada che non c'e'",
     "Una carovana partita da {c} e' stata vista passare tre volte, sempre nello stesso posto. La guida {n}.",
     ("Impronte di ruote che girano in tondo.",
      "Il diario di un mercante: ogni pagina ha la stessa data.",
      "Una bussola che indica sempre {f}.",
      "'Non parlate con la guida', ha inciso qualcuno sulla pietra.",
      "Il mercante si e' ricordato il proprio nome, ed e' riuscito a fermarsi. Qui.",
      "La carovana si accampa {a_f}. Chi la guida non dorme.")),
    ("Il debito dei morti",
     "Nel cimitero di {c} le tombe si sono aperte dall'interno. Un nome solo su tutte le lapidi: {n}.",
     ("Una lapide portata fin qui a braccia.",
      "'Ci ha promesso il riposo', c'e' scritto col carbone.",
      "Monete sugli occhi di chi non e' ancora morto.",
      "Un elenco di soldati caduti. Accanto, la paga di questo mese.",
      "Un tamburo. A toccarlo batte da solo, piano.",
      "L'esercito si raduna {a_f}. Manca solo chi lo comanda.")),
    ("I bambini d'inverno",
     "Ogni inverno a {c} sparisce un bambino. Quest'anno sono tre, e sulla neve c'erano le impronte {di_n}.",
     ("Una scarpetta. E' stata rattoppata da poco.",
      "Un gioco di legno appeso a un ramo, come un'esca.",
      "'Canta sempre la stessa ninna nanna', ha scritto un cacciatore.",
      "Un letto fatto con cura. Le lenzuola sono pulite.",
      "Nomi incisi sul muro. Il piu' vecchio ha duecento anni, e la mano e' la stessa.",
      "Un disegno a carbone: {n}, tre bambini, e una finestra che da' {a_f}.")),
    ("L'orologiaio cieco",
     "L'orologiaio di {c} ha costruito una macchina che predice le morti. {N} se l'e' presa, con lui dentro.",
     ("Un ingranaggio d'oro. Gira ancora.",
      "Una lista di nomi e date. Le prime dieci sono gia' passate.",
      "L'orologiaio ha lasciato una vite a ogni bivio. Vuole essere trovato.",
      "La macchina sbaglia, dice un appunto, ma solo su chi la guarda.",
      "Il tuo nome, scritto oggi. La data e' stata grattata via.",
      "'Portatemi {a_f}', ha ordinato {n}. 'Voglio sapere la mia.'")),
    ("Il vino nero",
     "Le botti di {c} danno vino nero, e chi lo assaggia obbedisce {a_n}. Meta' del consiglio l'ha gia' bevuto.",
     ("Un tralcio d'uva che cresce senza terra.",
      "Il registro delle consegne: una botte per ogni citta' del regno.",
      "'Non ha sapore', scrive l'oste. 'E' questo che mi ha spaventato.'",
      "Un antidoto, gia' bevuto da qualcun altro.",
      "Sigilli del consiglio di {c}, veri, su ordini mai votati.",
      "La vigna e' una sola, e le radici arrivano {a_f}.")),
    ("Il quadro che cambia",
     "Nel municipio di {c} c'e' un ritratto {di_n}. Ogni notte e' un passo piu' vicino alla cornice.",
     ("Un pennello con i peli bianchi, umidi.",
      "Il pittore ha ritratto anche se stesso. La sedia adesso e' vuota.",
      "Una tela tagliata dall'interno.",
      "'Il primo ritratto e' l'originale', dice una lettera. 'Bruciate quello.'",
      "Una galleria di volti. Riconosci due persone di {c}.",
      "L'originale e' appeso {a_f}, davanti a chi l'ha ordinato.")),
    ("Il giudice di sale",
     "{N} ha processato {c} in contumacia. La sentenza e' arrivata ieri: colpevole. Si esegue alla luna nuova.",
     ("L'atto d'accusa. Il reato e' avere dimenticato.",
      "Una statua di sale col martelletto in mano.",
      "Un testimone ha ritrattato. Di lui resta un mucchietto bianco.",
      "Il codice delle leggi: l'ultima pagina vieta di leggere l'ultima pagina.",
      "La difesa di {c}, mai aperta. Chi l'ha scritta aveva ragione.",
      "Il tribunale siede {a_f}. L'appello si presenta di persona.")),
    ("Le tre chiavi",
     "Il tesoro di {c} si apre con tre chiavi. Due le ha {n}. La terza e' stata rubata stanotte.",
     ("Una serratura forzata col fuoco.",
      "Il ladro era il guardiano. Ha lasciato le scuse, e il cane.",
      "Un calco di cera. Qualcuno sta facendo delle copie.",
      "La seconda chiave non apre: chiude.",
      "'Non e' un tesoro', confessa il vecchio tesoriere. 'E' una cella.'",
      "Le chiavi adesso sono tutte {a_f}. Manca solo chi le giri.")),
    ("Il faro spento",
     "Da quando {n} ha spento le luci, chi viaggia di notte verso {c} non arriva. Qualcuno le riaccende altrove.",
     ("Una lanterna col vetro dipinto di nero.",
      "Il conto delle carovane perse: una per ogni notte senza luna.",
      "Specchi, a decine, puntati verso la strada sbagliata.",
      "L'ultimo guardiano ha scritto: 'Non e' buio. E' qualcosa che sta davanti.'",
      "Una fiamma che non scalda e non si spegne.",
      "La luce vera l'hanno portata {a_f}. Da li' si vede ovunque.")),
    ("La voce nel pozzo",
     "Dal pozzo di {c} una voce chiama la gente per nome. Chi risponde parte la notte stessa per servire {n}.",
     ("Un secchio pieno di biglietti: sono tutte risposte.",
      "Un cantiere abbandonato. Scavavano verso il basso, senza un progetto.",
      "'Ha la voce di mia madre', dice un diario. 'Mia madre e' viva.'",
      "Tappi di cera, consumati.",
      "Una mappa di pozzi collegati fra loro. Al centro non c'e' acqua.",
      "Tutte le gallerie salgono {a_f}. E' da li' che chiama.")),
)


def _inc(**liv) -> dict:
    return {"enchantments": {f"minecraft:{k}": v for k, v in liv.items()}}


# il premio nel forziere del finale: un oggetto unico, diverso per ogni storia finche' ce ne sono
PREMI = (
    ("elytra", "Ali del Falco", _inc(unbreaking=3)),
    ("diamond_pickaxe", "Piccone del Gigante", _inc(efficiency=5, fortune=3, unbreaking=3)),
    ("diamond_chestplate", "Corazza dell'Alba", _inc(protection=4, unbreaking=3, mending=1)),
    ("diamond_boots", "Stivali delle Sette Leghe", _inc(feather_falling=4, depth_strider=3, soul_speed=2)),
    ("trident", "Tridente della Tempesta", _inc(riptide=3, impaling=4, unbreaking=3)),
    ("diamond_sword", "Spada del Giuramento", _inc(sharpness=5, looting=3, unbreaking=3)),
    ("crossbow", "Balestra dei Tre Venti", _inc(multishot=1, quick_charge=3, unbreaking=3)),
    ("diamond_shovel", "Vanga del Becchino", _inc(efficiency=5, silk_touch=1, unbreaking=3)),
    ("bow", "Arco della Luna", _inc(power=5, infinity=1, flame=1)),
    ("diamond_helmet", "Elmo del Custode", _inc(protection=4, respiration=3, aqua_affinity=1)),
    ("diamond_axe", "Ascia del Bosco Antico", _inc(efficiency=5, sharpness=4, unbreaking=3)),
    ("fishing_rod", "Canna del Vecchio Lago", _inc(luck_of_the_sea=3, lure=3, mending=1)),
)


@dataclass
class Storia:
    uid: str
    titolo: str
    citta: LU.Luogo              # dove sta il cantastorie
    cantastorie: str
    nemico: str
    tappe: list                  # i luoghi in ordine; l'ultimo e' il finale
    gemma: bool                  # il finale porta una gemma della Corona
    premio: dict                 # l'oggetto unico nel forziere del finale
    trofeo: dict                 # cio' che lascia il nemico: la gemma o un sigillo
    paga: tuple                  # cosa da' il cantastorie per il sigillo
    libri: list = field(default_factory=list)      # uno in piu' delle tappe: il primo lo vende il cantastorie

    @property
    def finale(self):
        return self.tappe[-1]


@dataclass
class Saga:
    storie: list = field(default_factory=list)
    partenza: LU.Luogo | None = None
    custode: str = ""
    ultimo: LU.Luogo | None = None     # il castello del re
    re: str = ""
    prologo: LU.Libro | None = None
    varco: LU.Luogo | None = None      # il passaggio per la Dimensione X (vedi `siti.disegna_varco`)
    epilogo: LU.Libro | None = None
    leggio: LU.Libro | None = None     # il libro sul leggio accanto al Varco

    @property
    def gemme(self) -> int:
        return sum(s.gemma for s in self.storie)

    def coppie(self) -> list:
        """(luogo, luogo successivo) di ogni storia: a ogni coppia una mappa."""
        return [(a, b) for s in self.storie for a, b in zip(s.tappe, s.tappe[1:])]

    def luoghi_usati(self) -> set:
        u = {chiave(l) for s in self.storie for l in s.tappe}
        return u | ({chiave(self.ultimo)} if self.ultimo is not None else set())

    def ancora(self):
        """Vicino a che cosa si apre il Varco: il castello del re, o l'ultimo finale che c'e'."""
        return self.ultimo or (self.storie[-1].finale if self.storie else self.partenza)


def chiave(l) -> tuple:
    return (l.tipo, l.x, l.z)


# --------------------------------------------------------------------------
# La trama: quali luoghi, in che ordine
# --------------------------------------------------------------------------

def _sparsi(elenco: list, quanti: int) -> list:
    """`quanti` luoghi ben distribuiti: il primo, poi ogni volta il piu' lontano dai gia' scelti."""
    scelti = list(elenco[:1])
    while len(scelti) < min(quanti, len(elenco)):
        resto = [l for l in elenco if l not in scelti]
        scelti.append(max(resto, key=lambda l: min(LU.distanza(l, s) for s in scelti)))
    return scelti


def _in_fila(da, tappe: list, finale) -> list:
    """L'ordine che cammina di meno, preferendo che il pericolo cresca."""
    def costo(ordine):
        giro = [da, *ordine, finale]
        passi = sum(LU.distanza(a, b) for a, b in zip(giro, giro[1:]))
        return passi + 80 * sum(max(0, a.pericolo - b.pericolo) for a, b in zip(ordine, ordine[1:]))
    return list(min(itertools.permutations(tappe), key=costo)) if len(tappe) > 1 else list(tappe)


def _tappe(da, finale, liberi: list, quante: int) -> list:
    """I luoghi fra la citta' e il finale: poco fuori strada, di tipi diversi e mai piu' duri del finale (se bastano)."""
    diretta = LU.distanza(da, finale)
    vicini = sorted(((LU.distanza(da, l) + LU.distanza(l, finale) - diretta, l.x, l.z, l) for l in liberi),
                    key=lambda v: v[:3])
    vicini = [v[3] for v in vicini if v[0] <= SCARTO]
    scelti: list = []
    facili = [l for l in vicini if l.pericolo <= finale.pericolo]
    for gruppo, per_tipo in ((facili, 1), (facili, 2), (vicini, 1), (vicini, 2), (vicini, quante)):
        for l in gruppo:
            if len(scelti) >= quante:
                break
            if l not in scelti and sum(s.tipo == l.tipo for s in scelti) < per_tipo:
                scelti.append(l)
    return _in_fila(da, scelti, finale)


def pianifica(luoghi: list, strutture: dict, capi: dict, seed: int = 0, usati: set | None = None) -> Saga:
    """La saga del mondo. `luoghi` con il pericolo gia' misurato (`cimeli.misura`); `strutture` come per
    `incarichi.pianifica`; `capi`: {(tipo, x, z): nome del signore}; `usati`: nomi di persona gia' presi."""
    rng = np.random.default_rng(seed + 9191)
    usati = usati if usati is not None else set()
    citta = [l for l in luoghi if l.tipo == "citta"]
    mete = [l for l in luoghi if l.tipo in LU.TIPI_AVVENTURA and chiave(l) in strutture]
    if not citta:
        return Saga()
    partenza = LU.citta_di_partenza(luoghi)
    con_capo = [l for l in mete if strutture[chiave(l)][0] is not None and chiave(l) in capi]
    finali = [l for l in con_capo if l.tipo in FINALI] or [l for l in con_capo if l.tipo == "torre"][:3]
    saga = Saga(partenza=partenza, custode=NM.notabile(rng, usati))
    if not finali:
        return saga
    finali.sort(key=lambda l: (LU.distanza(partenza, l), l.x, l.z))
    if len(finali) >= 2:
        castelli = [l for l in finali if l.tipo == "castello"] or finali
        saga.ultimo = max(castelli, key=lambda l: (LU.distanza(partenza, l), l.x))
        saga.re = capi[chiave(saga.ultimo)]
        finali.remove(saga.ultimo)
    con_gemma = {chiave(l) for l in _sparsi(finali, GEMME)} if saga.ultimo is not None else set()

    # castelli e fortezze sono solo finali: una tappa intermedia non deve essere piu' dura della fine
    riservati = {chiave(l) for l in finali}
    liberi = [l for l in mete if chiave(l) not in riservati and l.tipo not in FINALI]
    citta_prese: set = set()
    temi = [int(i) for i in rng.permutation(len(TEMI))]
    premi = [int(i) for i in rng.permutation(len(PREMI))]
    for n, fine in enumerate(finali):
        if n == 0:
            da = partenza                              # la prima storia comincia dove comincia il gioco
        else:
            aperte = [c for c in citta if (c.x, c.z) not in citta_prese] or citta
            da = min(aperte, key=lambda c: (abs(LU.distanza(c, fine) - DISTANZA_IDEALE), c.x, c.z))
        # in un mondo piccolo le tappe non bastano per tutti: meta' dei luoghi resta agli incarichi
        quante = max(TAPPE[0], min(TAPPE[1], len(liberi) // (2 * (len(finali) - n))))
        tappe = _tappe(da, fine, liberi, quante)
        presi = {chiave(l) for l in tappe}
        liberi = [l for l in liberi if chiave(l) not in presi]
        citta_prese.add((da.x, da.z))
        gemma = chiave(fine) in con_gemma
        uid = f"storia{n + 1}_{abs(fine.x * 31 + fine.z) % 9973}"
        nemico = capi[chiave(fine)]
        tema = TEMI[temi[n % len(TEMI)]]
        titolo = tema[0] if n < len(TEMI) else f"{tema[0]} di {da.nome}"
        id_p, nome_p, comp_p = PREMI[premi[n % len(PREMI)]]
        giro = n // len(PREMI)
        s = Storia(
            uid=uid, titolo=titolo, citta=da, cantastorie=NM.notabile(rng, usati), nemico=nemico,
            tappe=[*tappe, fine], gemma=gemma,
            premio={"id": id_p, "nome": nome_p + (f" {NM.romano(giro + 1)}" if giro else ""),
                    "lore": [f"Era {NM.con('a', fine.nome)}."[:60], f"Storia: {titolo}."[:60]], "uid": f"{uid}_premio",
                    "componenti": comp_p},
            trofeo=GEMMA if gemma else {
                "id": "gold_ingot", "nome": f"Sigillo {CI.di(nemico)}"[:48],
                "lore": [f"{NM.maiuscola(NM.con('', nemico))} non fara' piu' del male."[:60],
                         f"Mostralo al cantastorie di {da.nome}."[:60]],
                "uid": uid},
            paga=("diamond", CI.premio(fine.pericolo, 0)[1]))
        saga.storie.append(s)
    for n, s in enumerate(saga.storie):                 # i libri per ultimi: adesso si sa quante sono le gemme
        s.libri = _libri(s, TEMI[temi[n % len(TEMI)]], saga)
    if saga.ultimo is not None:
        saga.prologo = _prologo(saga)
    return saga


def apri_varco(saga: Saga, varco: LU.Luogo, portali: list) -> None:
    """Il Varco ha un posto: si scrive il libro che lo racconta. Solo nei mondi col Sottosopra."""
    saga.varco = varco
    pagine = []
    if saga.ultimo is not None:
        pagine.append(f"{NM.maiuscola(NM.con('', saga.re))} non regnava senza aiuto. Una voce gli dettava le leggi, sempre alla stessa ora: le 4:44. "
                      f"Quella voce ha un nome. Vecna.")
    else:
        pagine.append("Da anni gli orologi si fermano alle 4:44. Chi ascolta bene, a quell'ora, sente una voce. "
                      "Ha un nome. Vecna.")
    pagine.append("Sotto il nostro mondo ce n'e' un altro, uguale pietra per pietra, ma morto. Lo chiamano Sottosopra. "
                  "Ci si entra dai portali di ossidiana.")
    if portali:
        p = min(portali, key=lambda l: LU.distanza(saga.partenza, l))
        pagine.append(f"Il piu' vicino e' {NM.con('', p.nome)}, {LU._passi(saga.partenza, p)}. Se e' spento serve un acciarino, se e' "
                      f"rotto anche l'ossidiana. Di la' conta i passi: sono gli stessi di qui.")
    pagine.append(f"Il Varco e' vicino {NM.con('a', saga.ancora().nome)}, {LU._passi(saga.partenza, varco)}. Di qua e' murato. "
                  f"Di la' gli manca un occhio solo.")
    if saga.ultimo is not None:
        pagine.append(f"Quell'occhio lo tiene {NM.con('', saga.re)}, nel suo forziere. Va bene anche un occhio di ender qualunque, "
                      f"ma quello e' il suo.")
    pagine.append("Oltre il Varco c'e' il mondo finale: isole nel vuoto e un ponte che respira. Seguilo fino alla "
                  "cittadella, dove l'orologio e' fermo. Portami il cuore di Vecna e l'alba tornera'.")
    saga.epilogo = LU.Libro("Il Sottosopra", saga.custode, tuple(_pagina(p) for p in pagine))

    # chi arriva al Varco senza la storia vede solo lava: il leggio, uguale nei due mondi, dice che cosa manca
    pagine = ["Questa porta ha due facce. Nel mondo di sopra e' murata di ossidiana e non passa nessuno. Nel Sottosopra, in "
              "questo stesso punto, e' quasi aperta.",
              "Dodici cornici, undici occhi. Quella vuota e' la prima a destra, per chi arriva dal viale. Finche' resta "
              "vuota c'e' solo lava. Non e' rotta: aspetta."]
    if saga.ultimo is not None:
        pagine.append(f"Il dodicesimo occhio lo tiene {NM.con('', saga.re)} nel suo forziere. Cercalo {NM.con('a', saga.ultimo.nome)}, "
                      f"{LU._passi(varco, saga.ultimo)}, ma nel mondo di sopra.")
        pagine.append("Va bene anche un altro occhio di ender. Posalo nella cornice vuota e la lava diventera' un cielo nero "
                      "pieno di stelle. Poi salta.")
    else:
        pagine.append("Serve un occhio di ender. Posalo nella cornice vuota e la lava diventera' un cielo nero pieno di "
                      "stelle. Poi salta.")
    pagine.append("Di la' c'e' Vecna. Io ho finito gli occhi e il coraggio. Tu no, se sei arrivato a leggere fin qui.")
    saga.leggio = LU.Libro("Undici occhi su dodici", "Uno che e' tornato indietro", tuple(_pagina(p) for p in pagine))


# --------------------------------------------------------------------------
# I libri
# --------------------------------------------------------------------------

PAGINA_MAX = 255


def _pagina(testo: str) -> str:
    return testo if len(testo) <= PAGINA_MAX else testo[:PAGINA_MAX - 3].rsplit(" ", 1)[0] + "..."


def _libri(s: Storia, tema: tuple, saga: Saga) -> list:
    """Il primo lo vende il cantastorie; gli altri stanno nei forzieri, uno per tappa, l'ultimo nel finale."""
    (_, inizio, scoperte), titolo = tema, s.titolo
    voci = {"c": s.citta.nome, "f": NM.con("", s.finale.nome), "a_f": NM.con("a", s.finale.nome),
            "n": NM.con("", s.nemico), "N": NM.maiuscola(NM.con("", s.nemico)), "a_n": NM.con("a", s.nemico),
            "da_n": NM.con("da", s.nemico), "di_n": NM.con("di", s.nemico)}
    n = len(s.tappe)

    def prossima(da, a, k):
        chi = (f"Li' aspetta {voci['n']}: e' la fine della storia." if a is s.finale else f"E' la tappa {k} di {n}.")
        return (_pagina(f"Vai {NM.con('a', a.nome)}, {LU._passi(da, a)}. {chi}"), _pagina(CI.avviso(a)))

    fuori = [LU.Libro(titolo[:32], s.cantastorie,
                      (_pagina(f"{titolo}. Come la racconta {s.cantastorie} nella piazza di {s.citta.nome}."),
                       _pagina(inizio.format(**voci)), *prossima(s.citta, s.tappe[0], 1)))]
    # l'ultima scoperta parla del finale: va sempre nella tappa prima
    ordine = list(range(len(scoperte) - 1))[:max(0, n - 2)] + [len(scoperte) - 1]
    for k in range(n - 1):
        fuori.append(LU.Libro(f"{k + 1} di {n}. {titolo}"[:32], "Un viaggiatore",
                              (_pagina(scoperte[ordine[k]].format(**voci)),
                               *prossima(s.tappe[k], s.tappe[k + 1], k + 2))))
    fine = [_pagina(f"{voci['N']} comanda qui. Chi vince finira' nella storia che si racconta a {s.citta.nome}."),
            _pagina(f"In questo forziere c'e' il tuo premio: {s.premio['nome']}.")]
    if s.gemma:
        u, g = saga.ultimo, saga.gemme
        quante = "E' l'unica" if g == 1 else f"Sono {g}, servono tutte"
        fine += [_pagina(f"{voci['N']} porta una Gemma della Corona. {quante}. Portala a {saga.custode}, a "
                         f"{saga.partenza.nome}, {LU._passi(s.finale, saga.partenza)}."),
                 _pagina(f"La gemma trema verso {LU.direzione(u.x - s.finale.x, u.z - s.finale.z)}: la' sta "
                         f"{NM.con('', saga.re)}, che spezzo' la Corona. Vive {NM.con('a', u.nome)}, "
                         f"{LU._passi(s.finale, u)}.")]
    else:
        fine.append(_pagina(f"Porta il suo sigillo a {s.cantastorie}, a {s.citta.nome}, "
                            f"{LU._passi(s.finale, s.citta)}: c'e' una taglia."))
    fuori.append(LU.Libro(f"Fine. {titolo}"[:32], "Un viaggiatore", tuple(fine)))
    return fuori


def _prologo(saga: Saga) -> LU.Libro:
    g = saga.gemme
    pagine = [f"C'era una Corona che teneva insieme il regno. {NM.maiuscola(NM.con('', saga.re))} la spezzo', e chi lo serviva si divise le gemme.",
              (f"Le gemme sono {g}, in mano ai suoi vassalli. Ogni storia qui sotto finisce davanti a uno di loro."
               if g > 1 else "La gemma e' in mano a un suo vassallo. La storia qui sotto finisce davanti a lui."),
              f"Quando le avrai tutte, vai {NM.con('a', saga.ultimo.nome)}, {LU._passi(saga.partenza, saga.ultimo)}. "
              f"Strappa {NM.con('a', saga.re)} la Corona Spenta e riportamela con le gemme.",
              CI.avviso(saga.ultimo)]
    for s in saga.storie:
        if s.gemma:
            dove = ("qui in piazza" if s.citta is saga.partenza
                    else f"{s.citta.nome}, {LU._passi(saga.partenza, s.citta)}")
            pagine.append(f"{s.titolo}. La racconta {s.cantastorie}: {dove}.")
    return LU.Libro("La Corona Spezzata", saga.custode, tuple(_pagina(p) for p in pagine))


def libri_nei_forzieri(saga: Saga, sedi: dict) -> dict:
    """{(x, y, z) di gioco del forziere: Libro}. `sedi`: {(tipo, x, z): forziere del libro}."""
    return {sedi[chiave(l)]: libro for s in saga.storie for l, libro in zip(s.tappe, s.libri[1:])
            if chiave(l) in sedi}


def trofei(saga: Saga, strutture: dict) -> dict:
    """{chiave del capo: oggetto}, come `incarichi.trofei`: gemme, sigilli e la Corona Spenta del re."""
    fuori = {strutture[chiave(s.finale)][0]: s.trofeo for s in saga.storie}
    if saga.ultimo is not None:
        fuori[strutture[chiave(saga.ultimo)][0]] = CORONA_SPENTA
    return fuori


def premi_nei_forzieri(saga: Saga, sedi: dict) -> dict:
    """{forziere del finale: [premio]}, e nel castello del re l'Occhio che manca al Varco."""
    fuori = {sedi[chiave(s.finale)]: [s.premio] for s in saga.storie if chiave(s.finale) in sedi}
    if saga.ultimo is not None and saga.varco is not None and chiave(saga.ultimo) in sedi:
        fuori[sedi[chiave(saga.ultimo)]] = [OCCHIO]
    return fuori


# --------------------------------------------------------------------------
# Chi le racconta
# --------------------------------------------------------------------------

def _libro_in_vendita(libro: LU.Libro) -> dict:
    return {"compra": ("emerald", 1), "vende": ("written_book", 1, {"written_book_content": {
        "title": {"raw": libro.titolo}, "author": libro.autore, "pages": [{"raw": p} for p in libro.pagine]}}),
        "usi": 8}


def _chiede(oggetto: dict, quanti: int = 1) -> tuple:
    return (oggetto["id"], quanti, {"custom_data": {"incarico": oggetto["uid"]}})


def offerte_cantastorie(s: Storia) -> tuple:
    libro = _libro_in_vendita(s.libri[0])
    if s.gemma:
        return (libro,)
    return (libro, {"compra": _chiede(s.trofeo), "vende": (s.paga[0], s.paga[1], None), "usi": 1})


def offerte_custode(saga: Saga) -> tuple:
    from .bauli import componenti_oggetto
    fuori = []
    if saga.prologo is not None:
        fuori += [_libro_in_vendita(saga.prologo),
                  {"compra": _chiede(CORONA_SPENTA), "compra2": _chiede(GEMMA, saga.gemme),
                   "vende": (CORONA["id"], 1, componenti_oggetto(CORONA)), "usi": 1}]
    if saga.epilogo is not None:
        fuori += [_libro_in_vendita(saga.epilogo),
                  {"compra": _chiede(CUORE), "vende": (FARO["id"], 1, componenti_oggetto(FARO)), "usi": 1}]
    return tuple(fuori)


def abitanti(saga: Saga, strade, altezze, citta: list, meta: int, occupati: set, seed: int = 0) -> list:
    """I cantastorie e il Custode, in piazza. Aggiunge a `occupati` le celle che prende."""
    from .entita import Abitante
    from .incarichi import posto_in_piazza
    da_mettere = [(s.citta, s.cantastorie, offerte_cantastorie(s), "libraio") for s in saga.storie]
    del_custode = offerte_custode(saga)
    if del_custode:
        da_mettere.append((saga.partenza, saga.custode, del_custode, "speziale"))
    fuori = []
    per_posto = {(c.x - meta, c.z - meta): c for c in citta}
    for n, (l, nome, offerte, mestiere) in enumerate(da_mettere):
        c = per_posto.get((l.x, l.z))
        p = posto_in_piazza(strade, c.piazza, occupati) if c is not None and strade is not None else None
        if p is None:
            continue
        x, z = p
        fuori.append(Abitante(x=x + 0.5, y=float(altezze[z, x]), z=z + 0.5, mestiere=mestiere, livello=5,
                              seme=(seed * 6007 + n * 104729 + 41) & 0x7FFFFFFF, nome=nome, offerte=offerte))
    return fuori


def sezione_elenco(saga: Saga) -> str:
    """Per `luoghi.md`: le storie con tutte le tappe (attenzione: svela tutto)."""
    if not saga.storie and saga.varco is None:
        return ""
    righe = ["", "## Storie", ""]
    p = saga.partenza
    if saga.ultimo is not None:
        righe += [f"**La Corona Spezzata.** {saga.gemme} gemme da portare a **{saga.custode}** ({p.nome}, {p.x}, {p.z}) "
                  f"con la Corona Spenta di **{saga.re}**, a {saga.ultimo.nome} ({saga.ultimo.x}, {saga.ultimo.z}).", ""]
    if saga.varco is not None:
        righe += [f"**Il Sottosopra.** Il Varco e' a ({saga.varco.x}, {saga.varco.z}), vicino a {saga.ancora().nome}: "
                  f"con un occhio si apre sulla Dimensione X. Il cuore di Vecna va a **{saga.custode}**, a {p.nome}.", ""]
    for s in saga.storie:
        righe += [f"### {s.titolo} - {s.nemico}{' (gemma)' if s.gemma else ''}", "",
                  f"Comincia da **{s.cantastorie}** a {s.citta.nome} ({s.citta.x}, {s.citta.z}). "
                  f"Premio: {s.premio['nome']}.", ""]
        righe += [f"{k}. {l.nome} ({l.x}, {l.z}), pericolo {l.pericolo}" for k, l in enumerate(s.tappe, 1)] + [""]
    return "\n".join(righe) + "\n"
