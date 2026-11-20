# Cosa resta da portare nel concept e nel viewer (giro completo, 2026-11-20)

Gia' fatte (concept + codice + viewer): rurale, bottega, graticcio, ranch, mulino, fucina, locanda, pescatore, baita,
palude, giungla, savana, deserto, patrizio, torre, avamposto, mulino_vento.
Fatti a mano da Alessio in gioco (non in viewer): porta/varco, ponte, torri piccole e torrioni delle mura, parapetto.

## A. Si vede dappertutto: conviene prima (priorita' alta)
| # | Struttura | Dove nel codice | Perche' |
|---|---|---|---|
| 1 | **Santuario dei pellegrini** (gia' in richiesta a Gemini) | `siti.disegna_santuario` | oggi spento: 84 nel mondo, legato ai libri dei pellegrini |
| 2 | **Arredi urbani**: lampione, lampione a braccio, campana, fontana, fontana piccola, pozzo, braciere, panchina, piazzetta, giardino | `arredi.py` | ci sono in ogni citta' e villaggio |
| 3 | **Banchi del mercato** (tendone a scacchi, bancone) | `edifici.Banco` | in ogni citta' |
| 4 | **Bordo strada**: pietra miliare, santella, carovana | `bordostrada.py` | lungo tutte le strade |
| 5 | **Case isolate** (fattoria, casa sull'albero, maniero): oggi NON nascono piu' senza template | `isolate.py` | buco lasciato dall'uscita dei template di terzi |

## B. Luoghi da esplorare (siti.py, un concept ciascuno)
Capanna della strega (palafitta), tempio sommerso, torre del segnale (costa), labirinto di siepi, arena, grotta di cristalli,
capanno di pesca, radura dei funghi, stazione ferroviaria (la locomotiva Steamtrain e' di terzi), museo.

## C. Strutture grandi
Fortezza isolata (cinta + maschio), castello in rovina (cinta, maschio sventrato, cripta), rovina con cripta (dungeon),
megaliti e ruderi, ingresso delle miniere, vulcano (cono, cratere, lava).

## D. Oggi da modelli di terzi (restano di terzi finche' non si decide di farli nostri)
Molo, faro, navi, cimitero, portale, castello monumentale. Per sostituirli servono concept dedicati.

## E. Mura e porte
Disegnate da Alessio a mano (varco, ponte, torri). Se vuoi renderle "ufficiali" servono i concept per il viewer
(oggi esistono solo nel codice di `motore.py`).

## Come procediamo
Per ogni voce: Gemini fa `concept.jpg` + `scheda.md`, io costruisco, lo guardo nel viewer e lo registro
in `STATO.md`. L'ordine consigliato e' A1..A5, poi C (fortezza, castello), poi B, poi D/E.
