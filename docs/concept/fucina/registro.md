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

## Confronto viste_costruito vs concept (Gemini, 2026-11-23 — Metodo v3)
Confrontati `interno.jpg` con `viste_costruito/pianta_0_Y4.jpg` e `sezione_x11.jpg`:
1. **Disposizione della forgia (`pianta_0_Y4` vs `interno.jpg`):**
   - Nel costruito la forgia con altoforno e' posizionata sul fianco a x=15, z=12.
   - Nel concept la forgia monumentale in mattoni rossi `brick_block` e' posizionata al **centro del muro di fondo** (lato -z, x=10..12, z=7..9), lasciando il centro dell'officina libero e visibile dalla strada.
2. **Incudine e ceppo (`pianta_0_Y4` vs `interno.jpg`):**
   - Nel costruito l'incudine sta a x=12, z=10 e un blocco di quercia scura a z=12.
   - Nel concept l'incudine e' poggiata direttamente sopra un ceppo massiccio di quercia scura al centro della bottega (x=11, z=11).
3. **Arredi e attrezzature artigianali:**
   - Nel costruito mancano:
     * La **mola** (`grindstone`) e la **vasca di tempra** (`cauldron`) sul fianco destro dell'incudine;
     * La **scaffalatura con attrezzi** e il banco da lavoro (`crafting_table`) sul lato sinistro;
     * I **supporti per armature** (`armor_stand`) e i forzieri per il ferro grezzo;
     * Il pozzetto di lava incassato accanto all'altoforno per scaldare i metalli pesanti.

## Interni dal retrofit (Claude, 2026-11-23)
Nel codice ora: barili del carbone (uno impilato), banco da lavoro con la lanterna, forziere del ferro e seconda mola lungo il muro
di fondo (o sul fianco, quando la forgia sta gia' sul fondo), pozzetto di lava a filo del pavimento con orlo di mattoni di pietra.
**Ancora diverso dal concept:** la forgia sta accanto al camino (sul fianco), non al centro del muro di fondo; mancano i manichini
(`armor_stand` e' un'entita') e la scaffalatura degli attrezzi.
