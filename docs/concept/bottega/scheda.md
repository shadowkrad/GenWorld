# Scheda: bottega dell'artigiano

Immagine: `concept.jpg`. Due piani: laboratorio in pietra sotto, abitazione a intonaco sopra, tetto di ardesia.
Palette canonica = quella dell'immagine.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Pareti piano terra | `stone_bricks`, `stone_bricks variant=cracked` | muratura regolare |
| Angoli piano terra | `stone_bricks variant=chiseled` o `cobblestone` | |
| Bancone esterno | `planks material=oak`, `slab material=smooth_stone` | bancarella all'aperto |
| Sostegni della bancarella | `fence material=oak` | |
| Tendalino a strisce | `wool color=red`, `wool color=white` | a strisce alternate, inclinato |
| Mensole / sbalzo 1° piano | `stairs material=oak half=top`, `log material=oak` | travi aggettanti |
| Pareti 1° piano (intonaco beige) | `sandstone variant=smooth` / `log material=birch stripped=true` | **da confermare** |
| Macchie chiare | `calcite` o `log material=birch` | screziature dell'intonaco |
| Finestre | `bars material=iron` (piano terra), `glass_pane` (1° piano) | |
| Fioriere | `dirt` racchiuso da `trapdoor material=oak open=false`, fiori sopra | pensili, sotto le finestre |
| Tetto | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | ardesia scura, non legno |
| Bordo gronda | `stairs material=deepslate_brick` | |
| Abbaino frontale | `planks material=oak` con cornice di scale `deepslate_tile` | finestrella con vetro |
| Insegna | `fence material=oak` + `lantern` (o insegna appesa) | a bandiera |

## Da confermare

- (risolto) Intonaco beige: `sandstone variant=smooth`, telaio in quercia, macchie di `calcite`.
- Macchie bianche: `calcite` o tronchi di betulla visibili?
- Pareti del 1° piano: travi verticali in legno (quale)?

## Per Claude (motore)

Serve estendere `casa()`: materiali per piano, tetto con materiale e bordo propri, abbaino, tendalino, fioriere.
