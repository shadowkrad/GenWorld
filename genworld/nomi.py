"""I nomi di luoghi e persone, che in un mondo non si ripetono mai.

Fino alla v6 ogni modulo aveva la sua lista corta: finita quella si ricominciava, o si attaccava un numero. In Italia
(143 citta', 1286 luoghi) dodici committenti si dividevano 143 incarichi, 940 popolani si chiamavano "Anonimo" e c'erano
otto "Rovina sommersa del Tridente". Qui le liste scritte a mano si usano per prime, poi si compone: un nome base e un
complemento per i luoghi, un titolo e un nome proprio per le persone. Chi chiama tiene l'insieme `usati`."""

from __future__ import annotations


# --------------------------------------------------------------------------
# Persone
# --------------------------------------------------------------------------

UOMINI = ("Ugo", "Ottavio", "Remigio", "Tullio", "Osvaldo", "Aldo", "Baldo", "Nestore", "Gualtiero", "Amerigo",
          "Rolando", "Cunibert", "Ottone", "Anselmo", "Corvino", "Lamberto", "Gervasio", "Orsino", "Tebaldo",
          "Almerico", "Arduino", "Bartolomeo", "Berengario", "Bonifacio", "Brunello", "Calogero", "Cesario",
          "Corrado", "Dagoberto", "Desiderio", "Donato", "Egidio", "Ermanno", "Ettore", "Fabrizio", "Federigo",
          "Ferruccio", "Folco", "Galvano", "Gaspare", "Gerardo", "Goffredo", "Guidobaldo", "Iacopo", "Ildebrando",
          "Jacopone", "Landolfo", "Leandro", "Leonzio", "Loreto", "Manfredi", "Melchiorre", "Neri", "Oddone",
          "Oliviero", "Onofrio", "Pandolfo", "Petronio", "Procopio", "Quirino", "Raimondo", "Ranieri", "Rinaldo",
          "Romualdo", "Ruggero", "Saverio", "Sigismondo", "Silvestro", "Taddeo", "Tancredi", "Ubaldo", "Uberto",
          "Valeriano", "Vitale", "Zaccaria", "Zeno")
DONNE = ("Berta", "Livia", "Agnese", "Ginevra", "Perpetua", "Clelia", "Ildegarda", "Fosca", "Lucilla", "Teodora",
         "Viola", "Dina", "Berenice", "Isotta", "Fiammetta", "Clotilde", "Adelaide", "Alfonsina", "Amalia",
         "Assunta", "Aurora", "Beatrice", "Bianca", "Brigida", "Camilla", "Caterina", "Cesira", "Clementina",
         "Costanza", "Cunegonda", "Delfina", "Diamante", "Domitilla", "Donatella", "Elettra", "Emerenziana",
         "Ermelinda", "Eufemia", "Filomena", "Flaminia", "Gemma", "Gertrude", "Giacinta", "Gioconda", "Griselda",
         "Imelda", "Iride", "Lavinia", "Leonilde", "Loredana", "Lucrezia", "Marzia", "Matilde", "Melania", "Nella",
         "Nunziata", "Olimpia", "Orsola", "Ottavia", "Palmira", "Petronilla", "Porzia", "Quintilia", "Rosalba",
         "Rosmunda", "Sabina", "Serafina", "Sibilla", "Smeralda", "Tecla", "Tosca", "Ursula", "Veronica", "Violante",
         "Zelinda", "Zita")

TITOLI_UOMO = ("Mastro", "Frate", "Notaio", "Ser", "Cancelliere", "Podesta'", "Scriba", "Messer", "Capitano")
TITOLI_DONNA = ("Dama", "Madonna", "Suor", "Monna", "Donna", "Badessa")

# valgono per un uomo e per una donna: cosi' il nome non sbaglia mai il genere
SOPRANNOMI = ("Mano di Ferro", "l'Esule", "Spezzaossa", "Senzaterra", "Cuordipietra", "Lamarotta", "Occhio di Gufo",
              "Senzavolto", "Mezzaluna", "Boccachiusa", "Tagliagole", "Pelle di Lupo", "Passo Lento", "Denti d'Oro",
              "Sette Lame", "Testa di Cinghiale", "Voce di Corvo", "Senzapatria", "Barba di Cenere", "Mangiafuoco",
              "Pugno di Selce", "Tre Dita", "Malasorte", "Guardaluna", "Rompicatene", "Nottelunga", "Senzasonno",
              "Lingua di Vipera", "Spallalarga", "Ferro Freddo")
VOCI_MAGO = ("della Nebbia", "Occhio di Gufo", "Cenere", "Ombraviva", "delle Sette Stelle", "del Fuoco Azzurro",
             "dei Mille Libri", "della Luna Nera", "Senzaspecchio", "del Vento Gelido", "della Torre Muta",
             "dei Sussurri", "Mano di Cera", "delle Rune", "del Sale Nero", "Cuordivetro")
NOBILI_UOMO = ("Barone", "Conte", "Duca", "Marchese", "Maresciallo", "Castellano", "Principe")
NOBILI_DONNA = ("Baronessa", "Contessa", "Duchessa", "Marchesa", "Castellana", "Principessa")
RE_UOMO = ("Re", "Lord", "Il Reggente")
RE_DONNA = ("La Regina", "Lady", "La Reggente")
VOCI_RE = ("Senzacorona", "delle Ceneri", "del Lungo Inverno", "Senzasonno", "della Cripta", "dei Corvi",
           "delle Catene", "del Trono Vuoto", "Mano d'Osso", "dell'Ultima Notte")
STREGA_CHI = ("Nonna", "Zia", "Madama", "Comare", "Vecchia", "Mamma")
STREGA_ERBA = ("Ortica", "Verbena", "Acetosella", "Cicuta", "Mandragora", "Ginestra", "Malva", "Artemisia", "Genziana",
               "Ruta", "Bardana", "Felce", "Digitale", "Assenzio", "Rovo", "Edera", "Salvia", "Aconito", "Prugnola",
               "Muschio")
BESTIA = ("Zanna", "Corno", "Zoccolo", "Muso", "Furia", "Pelle", "Artiglio")
BESTIA_DI = ("di Ferro", "di Pietra", "di Tuono", "di Brace", "di Cenere", "di Selce", "di Grandine", "d'Ebano",
             "di Burrasca", "di Frana", "d'Ossidiana", "di Catrame")


def _pesca(rng, elenco, usati: set):
    """Un elemento a caso mai usato, o None."""
    liberi = [n for n in elenco if n not in usati]
    if not liberi:
        return None
    n = liberi[int(rng.integers(0, len(liberi)))]
    usati.add(n)
    return n


def _componi(rng, prime, seconde, usati: set, giunto: str = " ") -> str:
    """Una coppia a caso mai usata; se le coppie sono finite, un numero romano la distingue."""
    for _ in range(60):
        n = prime[int(rng.integers(0, len(prime)))] + giunto + seconde[int(rng.integers(0, len(seconde)))]
        if n not in usati:
            usati.add(n)
            return n
    n = _pesca(rng, [a + giunto + b for a in prime for b in seconde], usati)
    if n is not None:
        return n
    base = prime[int(rng.integers(0, len(prime)))] + giunto + seconde[int(rng.integers(0, len(seconde)))]
    k = 2
    while f"{base} {romano(k)}" in usati:
        k += 1
    usati.add(f"{base} {romano(k)}")
    return f"{base} {romano(k)}"


def romano(n: int) -> str:
    fuori = ""
    for v, s in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                 (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            fuori, n = fuori + s, n - v
    return fuori


def _uomo_o_donna(rng, uomo, donna, usati: set, nomi_u=UOMINI, nomi_d=DONNE) -> str:
    if rng.random() < len(uomo) / (len(uomo) + len(donna)):
        return _componi(rng, uomo, nomi_u, usati)
    return _componi(rng, donna, nomi_d, usati)


def notabile(rng, usati: set) -> str:
    """Un committente, un cantastorie: 'Notaio Corvino', 'Dama Berenice'."""
    return _uomo_o_donna(rng, TITOLI_UOMO, TITOLI_DONNA, usati)


def popolano(rng, titolo: str, citta: str, usati: set) -> str:
    """'Fabbro Ugo'. Se tutti i fabbri hanno gia' un nome, 'Fabbro Ugo di Perugia'."""
    n = _pesca(rng, [f"{titolo} {p}" for p in UOMINI + DONNE], usati)
    if n is None and citta:
        n = _pesca(rng, [f"{titolo} {p} di {citta}" for p in UOMINI + DONNE], usati)
    return n or _componi(rng, (titolo,), UOMINI + DONNE, usati)


def capo(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _componi(rng, UOMINI + DONNE, SOPRANNOMI, usati)


def mago(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _componi(rng, UOMINI + DONNE, VOCI_MAGO, usati)


def nobile(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _uomo_o_donna(rng, NOBILI_UOMO, NOBILI_DONNA, usati)


def re(rng, usati: set, mano: tuple = ()) -> str:
    n = _pesca(rng, mano, usati)
    if n:
        return n
    chi, nomi = (RE_UOMO, UOMINI) if rng.random() < 0.5 else (RE_DONNA, DONNE)
    prime = [f"{c} {p}" for c in chi for p in nomi]
    return _componi(rng, prime, VOCI_RE, usati)


def strega(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _componi(rng, STREGA_CHI, STREGA_ERBA, usati)


def bestia(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _componi(rng, BESTIA, BESTIA_DI, usati)


# l'articolo di un nome, dalla sua prima parola: chi non c'e' (una persona, una citta', "Castel Cenere") non ne vuole
ARTICOLI = {parola: articolo for articolo, parole in {
    "il": (*NOBILI_UOMO, "Signore", "Re", "Reggente", "Guardiano", "Vecchio", "Pozzo", "Sepolcro", "Campo", "Bivacco",
           "Covo", "Cimitero", "Camposanto", "Portale", "Varco", "Castello", "Maniero", "Tempio", "Labirinto", "Dedalo",
           "Relitto", "Galeone", "Borgo", "Cerchio", "Santuario", "Capanno", "Molo", "Museo", "Mulino", "Giardino"),
    "lo": ("Scavo", "Scoglio"),
    "la": (*NOBILI_DONNA, "Miniera", "Cava", "Cripta", "Tomba", "Catacomba", "Secca", "Rocca", "Rovina", "Torre",
           "Vedetta", "Grotta", "Caverna", "Piramide", "Cappella", "Radura", "Stazione", "Casa", "Fattoria", "Cascina",
           "Tenuta", "Fortezza", "Capanna"),
    "l'": ("Ipogeo", "Accampamento", "Ossario", "Isolotto", "Isola", "Arco", "Arena"),
    "le": ("Rovine",),
}.items() for parola in parole}
PREPOSIZIONI = {
    "a": {"il": "al ", "lo": "allo ", "la": "alla ", "l'": "all'", "le": "alle ", "": "a "},
    "di": {"il": "del ", "lo": "dello ", "la": "della ", "l'": "dell'", "le": "delle ", "": "di "},
    "da": {"il": "dal ", "lo": "dallo ", "la": "dalla ", "l'": "dall'", "le": "dalle ", "": "da "},
    "": {"il": "il ", "lo": "lo ", "la": "la ", "l'": "l'", "le": "le ", "": ""},
}


def con(preposizione: str, nome: str) -> str:
    """Il nome con preposizione e articolo giusti: con("a", "Tempio dei Guardiani") = "al Tempio dei Guardiani",
    con("da", "Il Rovinatore") = "dal Rovinatore", con("di", "Dama Isolda") = "di Dama Isolda"."""
    for inizio, articolo in (("il ", "il"), ("lo ", "lo"), ("la ", "la"), ("l'", "l'"), ("le ", "le")):
        if nome.lower().startswith(inizio):
            return PREPOSIZIONI[preposizione][articolo] + nome[len(inizio):]
    return PREPOSIZIONI[preposizione][ARTICOLI.get(nome.split(" ", 1)[0], "")] + nome


def di(nome: str) -> str:
    return con("di", nome)


def maiuscola(testo: str) -> str:
    return testo[:1].upper() + testo[1:]


CITTA_PRIMA = ("Monte", "Valle", "Rocca", "Colle", "Borgo", "Villa", "Ponte", "Fonte", "Selva", "Pietra", "Campo",
               "Torre")
CITTA_POI = ("lupo", "falco", "corvo", "orso", "cervo", "ferro", "sole", "luna", "vento", "fiore", "pino", "rovere",
             "spino", "grano", "miele", "sale", "neve", "stella", "fumo", "gelo")


def citta(rng, usati: set, mano: tuple = ()) -> str:
    return _pesca(rng, mano, usati) or _componi(rng, CITTA_PRIMA, CITTA_POI, usati, giunto="")


# --------------------------------------------------------------------------
# Luoghi
# --------------------------------------------------------------------------

# i complementi: quelli cupi per i posti da temere, quelli sereni per i posti dove ci si riposa
CUPI = ("del Corvo", "dell'Eco", "della Lanterna", "del Nano Muto", "dei Tre Pozzi", "dell'Ultima Vena", "del Lupo",
        "del Re Cieco", "del Fumo", "dell'Argento Nero", "del Vento", "del Gufo", "della Pioggia", "del Sale",
        "del Sole Spento", "dell'Orso", "della Volpe Rossa", "dei Sospiri", "del Falco", "della Luna Cava",
        "del Ghiaccio", "del Cinghiale", "della Brace", "dell'Eremita", "dei Due Fratelli", "del Salice", "dell'Osso",
        "dei Cento", "della Veglia", "dei Sussurri", "del Silenzio", "dei Dimenticati", "del Boia", "della Cenere",
        "del Ferro Freddo", "della Vipera", "dell'Ombra Lunga", "del Traditore", "della Spada Rotta", "dei Mendicanti",
        "del Monco", "della Vedova", "dell'Impiccato", "del Pozzo Secco", "della Campana Muta", "dei Corvi Bianchi",
        "del Teschio", "della Ruggine", "del Viandante Perso", "dei Sette Chiodi", "della Notte Lunga",
        "del Cane Nero", "dell'Alba Rossa", "della Catena", "del Giuramento", "dei Senzanome", "della Bilancia",
        "del Barone Matto", "delle Tre Croci", "del Cervo Morto", "della Tarantola", "dei Pipistrelli",
        "della Fiamma Azzurra", "del Tuono", "della Selce", "del Carbonaio", "dell'Orologio Fermo", "della Moneta",
        "dei Ladri", "della Nebbia", "del Muschio", "dell'Edera", "del Piombo", "delle Ossa Cantanti", "del Serpente",
        "della Porta Murata", "del Fabbro Cieco", "dell'Uomo di Pietra", "della Mano Nera", "dei Naufraghi",
        "della Tempesta", "del Capitano", "dell'Ancora", "della Sirena", "del Tridente", "della Conchiglia",
        "dell'Anziano", "del Corallo", "delle Acque Nere", "della Marea", "del Sette di Spade", "del Drago Dormiente",
        "della Stella Caduta", "del Giudizio", "dell'Oste Avaro", "della Regina Bianca")
SERENI = ("della Quiete", "del Viandante", "delle Candele", "dei Pellegrini", "della Luce", "della Sorgente",
          "del Vento", "della Piana", "del Mugnaio", "del Grano", "dei Tre Fienili", "del Ruscello", "del Colle",
          "dei Venti", "del Vecchio Signore", "del Gufo", "dello Scoiattolo", "della Quercia Antica",
          "del Bosco Alto", "del Sottobosco", "dell'Erborista", "delle Rugiade", "delle Lucciole", "dei Pescatori",
          "della Barca Rossa", "dell'Anguilla", "del Gabbiano", "della Rondine", "dell'Airone", "della Lepre",
          "del Tasso", "delle Api", "del Miele", "della Menta", "del Biancospino", "del Noce", "del Castagno",
          "dell'Olmo", "dei Papaveri", "delle Viole", "della Ginestra", "del Trifoglio", "del Pane", "delle Mele",
          "del Sidro", "della Vendemmia", "del Fieno", "della Lana", "del Gregge", "del Cavallo Bianco",
          "della Fontana", "del Ponte Vecchio", "delle Due Strade", "dell'Arcobaleno", "del Mattino", "della Sera",
          "del Sole", "della Luna Piena", "delle Stelle", "del Tiglio", "della Cicogna", "del Picchio", "del Cuculo",
          "della Civetta", "dell'Usignolo", "del Merlo", "delle Cicale", "del Grillo", "della Trota", "del Mulo",
          "delle Oche", "della Nonna", "dei Bambini", "del Pastore", "della Bussola", "dell'Orto", "delle Ortensie",
          "del Rosmarino", "della Lavanda", "del Melograno")

# tipo -> (nomi base, complementi)
LUOGHI: dict[str, tuple] = {
    "miniera": (("Miniera", "Cava", "Pozzo", "Scavo"), CUPI),
    "rovina": (("Cripta", "Tomba", "Sepolcro", "Catacomba", "Ipogeo"), CUPI),
    "accampamento": (("Campo", "Accampamento", "Bivacco", "Covo"), CUPI),
    "cimitero": (("Cimitero", "Camposanto", "Ossario"), CUPI),
    "isola": (("Isola", "Isolotto", "Scoglio", "Secca"), CUPI),
    "portale": (("Portale", "Varco", "Arco"), CUPI),
    "castello": (("Rocca", "Castello", "Maniero in rovina"), CUPI),
    "sommersa": (("Rovina sommersa", "Tempio sommerso"), CUPI),
    "segnale": (("Torre di segnalazione", "Vedetta"), CUPI),
    "labirinto": (("Labirinto", "Dedalo"), CUPI),
    "grotta": (("Grotta", "Caverna"), CUPI),
    "piramide": (("Piramide",), CUPI),
    "tempio_giungla": (("Tempio",), CUPI),
    "relitto": (("Relitto", "Galeone"), CUPI),
    "rovine_sommerse": (("Rovine sommerse", "Borgo sommerso"), CUPI),
    "stonehenge": (("Cerchio",), CUPI),
    "santuario": (("Santuario", "Cappella"), SERENI),
    "pesca": (("Capanno", "Molo"), SERENI),
    "radura": (("Radura",), SERENI),
    "museo": (("Museo",), SERENI),
    "stazione": (("Stazione",), SERENI),
    "mulino": (("Mulino",), SERENI),
    "casa_fungo": (("Casa fungo",), SERENI),
    "casa_albero": (("Casa sull'albero",), SERENI),
    "fattoria": (("Fattoria", "Cascina"), SERENI),
    "maniero": (("Maniero", "Tenuta"), SERENI),
}


def luogo(tipo: str, rng, usati: set, mano: tuple = ()) -> str:
    """Il nome di un luogo: prima quelli scritti a mano (`mano`), poi 'base + complemento'."""
    basi, complementi = LUOGHI[tipo]
    return _pesca(rng, mano, usati) or _componi(rng, basi, complementi, usati)
