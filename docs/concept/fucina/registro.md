# Registro: fucina del fabbro

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-14 | Gemini | Doppia lettura: scheda e immagine coincidono. | verifica |
| 2026-11-14 | Claude | Palette `concept_fucina` e costruzione dedicata (`_muri_fucina`, `_forgia`): tettoia aperta su quattro pilastri di `log dark_oak` (e uno a meta' dei lati lunghi), trave in cima tutt'attorno, retro di `stone_bricks` (qualche `cracked`), fianchi bassi di ciottoli e pietra, davanti aperto; pavimento di `coarse_dirt`, `gravel` e qualche `cobblestone`; tetto `stairs deepslate_tile` con bordo `stairs deepslate_brick` e colmo `deepslate_tiles`; camino di `brick_block` con cappello di `stairs brick` e fuoco da campo; forgia con `blast_furnace lit=true` sotto una cappa di mattoni, `cauldron level=3` accanto, `anvil` su un ceppo di `log dark_oak`, `grindstone`, `barrel`, `chest`, lanterna appesa alla trave. Niente mestiere in casa (letto, ecc.). Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora

1. **Pilastri**: nel concept sono molto piu' grossi (circa 2 x 2) e con capitello di assi; nel codice 1 x 1.
2. **Tetto**: nel concept e' a L con una seconda falda sul lato destro e grandi sbalzi; nel codice e' a due falde semplici.
3. **Camino**: nel concept sta sul lato sinistro del retro, vicino alla forgia; nel codice sul muro di testata vicino al colmo.
4. **Arredi mancanti**: banco da lavoro con rastrelliere di attrezzi, cataste di legna e di carbone, barili con le scritte
   COAL e IRON, recinto di staccionata a sinistra: non ancora.
5. **Forgia**: nell'immagine e' una cappa di mattoni piu' grande con il focolare di pietra e il fuoco in vista; nel codice
   un altoforno sotto un blocco di mattoni.
6. **Pavimento**: nel concept terra rossa battuta con un vialetto di ciottoli; nel codice ghiaia, terra e ciottoli sparsi.
