# Scheda: casa sull'albero (PROVA di concept scritta da Claude, 2026-11-20)

**Questa non e' un concept di Gemini.** Non ho un generatore di immagini: la "immagine" e' un **mockup a blocchi** disegnato in
codice (`siti.disegna_casa_albero`) e catturato dal viewer (`mockup_voxel.jpg`). Serve per provare il flusso, non per
sostituire il contratto visivo: se piace, Gemini ne fa il concept vero e il codice si adegua.

Ingombro: 7 x 7 di piattaforma, 13 x 13 di lotto, altezza ~ 18 (chioma compresa). Mezzo 6. Terreno: bosco. Porta a sud (+z).
Non si pianifica ancora (`maschera: None`): e' solo nel viewer.

| Regione | Blocco universale | Note |
|---|---|---|
| Tronco 3 x 3 (fino a y + 6), poi 1 x 1 fino alla chioma | `log material=oak axis=y stripped=false` | il tronco attraversa la piattaforma e la stanza |
| Radici | `log material=oak` | quattro ciocchi a terra |
| Piattaforma 7 x 7 (y + 6) | `planks material=spruce` | foro per la scala a sud |
| Capanna 5 x 5 (y + 7..y + 9) | `planks material=oak`, `log` agli angoli | pilastro di tronco al centro |
| Finestre | `glass` | tre (ovest, est, nord) |
| Porta | vuoto 1 x 2 a sud | + `lantern hanging=true` sopra |
| Tetto a padiglione (y + 10..y + 12) | `stairs material=spruce`, `planks`, `slab material=spruce` | due anelli e la cima |
| Ringhiera | `fence material=spruce` | sul bordo della piattaforma, varco davanti alla scala |
| Scala | `ladder facing=north` | lungo il lato sud del tronco, dal suolo alla piattaforma |
| Chioma | `leaves material=oak` | ellissoide 12 x 8 x 12 attorno alla cima |
| A terra | `hay_block`, `barrel` | vicino alla scala |

## Differenze note
- nessun ponte di corda ne' secondo albero; la chioma e' un ellissoide liscio;
- la porta e' solo un vuoto (niente porta vera); mancano interni arredati.
