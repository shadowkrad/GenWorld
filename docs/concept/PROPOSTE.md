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

## F. Fase 7 — Nuovi Luoghi d'Esplorazione & Arricchimento (richiesti da Alessio, 2026-11-26)
| # | Struttura / Intervento | Cartella concept | Contenuto & Gameplay |
|---|---|---|---|
| 1 | **Relitto marino affondato** | `docs/concept/relitto` | Galeone spezzato 23×9 sul fondale marino su scoglio muschioso, 3 forzieri (tesoro, provviste, mappe), barili e `drowned` |
| 2 | **Rovine archeologiche sottomarine** | `docs/concept/rovine_sommerse` | Borgo sommerso 19×19 (padiglione, edicola con magma, colonnato), `sea_lantern`, vasi `decorated_pot`, 3 forzieri e `drowned` |
| 3 | **Piramide del deserto** | `docs/concept/piramide` | Piramide 23×23 H=13 con 2 piloni, sala ipostila con scheletri/`husk` e dardi, cripta a -10 con sarcofago, trappola TNT e 5 forzieri |
| 4 | **Fortezza / Tempio indigeno della giungla** | `docs/concept/tempio_giungla` | Fortezza a gradoni 19×23 in pietra muschiosa e liane, altare totemico, corridoio sotterraneo con fili/dardi, enigma a 3 leve e 4 forzieri |
| 5 | **Casa fungo abitabile nei boschi** | `docs/concept/casa_fungo` | Fungo rosso gigante cavo su 2 piani (radura 13×13, cappella 11×11 H=12), laboratorio erborista/alchemico, camera in mansarda e 2 forzieri |
| 6 | **Porto articolato con pontili e gru** | `docs/concept/porto` | Banchina 18×17 con pontili trasversali a T, gru di carico a catena, reti stese, barili, 2 forzieri portuali e 2 barchette ormeggiate |
| 7 | **Grande Stonehenge monumentale** | `docs/concept/stonehenge` | Anello sarsen 25×25 con architravi continui, 5 triliti giganti H=7, altare con candele e cripta ipogea 5×5 con 2 forzieri antichi |
| 8 | **Arricchimento Castelli, Forzieri & Accessori** | `docs/concept/arricchimento_bottini` | +25..35% densità e più forzieri/armerie/`armor_stand`/vasi/barili nei 3 castelli (`fortezza`, `castello`, `castello_monumentale`) e nei siti esistenti |

## Come procediamo
Per ogni voce: Gemini fa `concept.jpg` + `scheda.md`, io costruisco, lo guardo nel viewer e lo registro
in `STATO.md`. L'ordine consigliato e' A1..A5, poi C (fortezza, castello), poi B, poi D/E.
