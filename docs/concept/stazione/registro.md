# Registro di Allineamento Metodo v3: Stazione Ferroviaria con Locomotiva

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (export viewer, sgancio template e confronto)
- **Riferimento Codice**: `genworld/siti.py:915-1007` (`disegna_stazione`, `_disegna_stazione_a_blocchi`)
- **Ultima Revisione**: 2026-11-25 (generato `concept.jpg`: sala d'attesa in abete, banchina su pali con pensilina e lanterne, binario di linea e binario morto con respingente, locomotiva a vapore, tender e 2 carrelli coincidono)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Asse U | $u \in [-12, 12]$ (lunghezza 25 blocchi) | 25 blocchi lungo il binario | Conforme |
| Ingombro Asse V | $v \in [-10, 9]$ (larghezza 20 blocchi) | 20 blocchi di traverso | Conforme |
| Banchina | Assi abete $u \in [-9, 9], v \in [-4, -2]$ a $h = -1$ | Banchina 19 x 3 | Conforme |
| Palafitte Banchina | Tronchi da $h = -6$ a $h = -2$ su $u \in \{-8, -4, 0, 4, 8\}$ | Palafitte d'abete | Conforme |
| Sala d'Attesa | $13 \times 5$ blocchi ($u \in [-6, 6], v \in [-9, -5]$), $h = 0..4$ | Sala coperta con tetto a sbalzo a $h=5$ | Conforme |
| Pensilina | Lastre abete $u \in [-9, 9], v \in [-4, -2]$ a $h = 4$ con staccionate | Pensilina con lanterne | Conforme |
| Binario Morto | Rotaia $u \in [-11, 12]$ a $v = 5, h = 0$ con respingente a $u = -12$ | Binario con respingente | Conforme |
| Locomotiva Caldaia | Carbone $u \in [-9, -1], v \in [4, 6], h \in [1, 3]$ + fasce ferro | Caldaia con ciminiera fumante | Conforme |
| Ruote Motrici | 10 blocchi di ferro a $h = 0$ ($u \in \{-7, -5, -3, 0, 2\}$ a $v = 3, 7$) | 10 ruote in ferro | Conforme |
| Cabina e Tender | Cabina $u \in [0, 3]$ + Tender $u \in [4, 7]$ con carbone | Cabina guidatore e tender | Conforme |
| Convoglio Rimorchio | 2 carrelli (`minecart`) a $u = 10$ e $u = 12$ | 2 minecart su rotaia | Conforme |

---

## 3. Note Costruttive
- La stazione ferroviaria è una delle strutture procedurali più dettagliate e ricche di GenWorld: combina architettura rurale in abete con ingegneria meccanica a blocchi per la locomotiva a vapore.
- Risolve l'orientamento parametricamente tramite le coordinate locali $(u, v)$ mappate su $x$ o $z$ secondo la direzione della linea ferrata.


## Modifica dal gioco, 2026-12-05
Il proprietario ha rifatto la stazione nella mini mappa "Stazione con locomotiva", per ora **senza il treno**, e l'ho riportata nel codice: ora la stazione e' un disegno a mano, `genworld/stazioni.py` (registrato in `siti.py` come gli alias `sta:<n>`), con test in `tests/test_ferrovie.py` (`TestStazione`). Rileggendo il suo mondo: 4221 blocchi uguali, 0 aggiunti, 0 tolti, 0 cambiati.

- **Sala d'attesa** di ciottoli e assi (8 x 4) con i pali d'angolo scortecciati, la porta di quercia, finestre e inferriate.
- **Banchina** con la pensilina di lastre e le staccionate, le lanterne e le scale di quercia.
- **Binario di corsa** al centro del sito (v = 0) e **binario morto** a v = 4 con il respingente di lastre e scale; tutto su un letto di ghiaia.
- **Il treno non c'e':** niente locomotiva, tender e carrelli (la locomotiva parametrica di prima e' stata tolta: era sul binario morto a v = 5 e non combaciava col nuovo). Anche il forziere dei bagagli non c'e' piu'.

**Orientamento:** con la linea est-ovest il disegno sta com'e' nel suo mondo (u lungo x, v lungo z); con la linea nord-sud gira di tre quarti (u verso -z, v verso +x), una rotazione vera e non uno specchio, e resta dentro l'ingombro che `ferrovie._stazione` lascia libero (u -12..12, v -10..8).

**Aperta:** il treno, quando Alessio lo rifa'; prova in gioco.
