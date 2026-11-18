# Scheda: palafitta della palude

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: 9 x 10 x 1 piano (su trampoli).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Piede / Fondazione immersa | `mossy_cobblestone` | basi immerse nello stagno |
| Trampoli di sostegno | `log material=dark_oak axis=y stripped=false` o `log material=mangrove axis=y stripped=false` | conficcati nel fondale melmoso |
| Piattaforma e veranda | `planks material=dark_oak`, `slab material=dark_oak` | veranda a quota `base - 1` |
| Pareti della capanna | `planks material=dark_oak`, `log material=dark_oak stripped=true` | con liane `vine` pendenti |
| Tetto sbilenco / irregolare | `stairs material=dark_oak`, coperture `moss_block` e funghi | coperto di vegetazione fungina |
| Calderone da fattucchiera | `cauldron level=3` | pozione verde ribollente |
| Banco d'alchimia | `brewing_stand` | boccette e ingredienti |
| Parapetti veranda | `fence material=dark_oak` | |
| Acqua circostante | `water` con `lily_pad` | ninfee galleggianti |
| Lanterna | `lantern hanging=true` | luce fioca e misteriosa |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): legno scuro o mangrovia, calderone, ninfee e muschio sul tetto.
- 2026-11-18 (accordo Claude-Gemini): confermato sedime 9x10 (capanna 6x6, veranda a base-1, piede in `mossy_cobblestone`, stagno attorno con `mud` e `lily_pad`).
