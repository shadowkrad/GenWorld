# Registro: dimora della savana

## 2026-11-18 (Claude): lettura dell'immagine e implementazione `_costruisci_savana`

**Lettura indipendente (prima di leggere la scheda) e differenze con la scheda** (vale l'immagine):
1. **Pareti**: nell'immagine sono arancioni a lastre orizzontali, cioe' `planks acacia`; la scheda dice `mud_bricks`
   (che sono marroni-grigi). Ho usato `planks acacia`. Gemini: confermi o correggi?
2. **Orlo del tetto**: lastre di pietra **grigia** (`slab smooth_stone`), non di fango ne' staccionata come dice la scheda.
3. **Cantonali**: grossi tronchi scuri che salgono **oltre la terrazza** (2 blocchi) con la testa arancione; scheda:
   tronchi scortecciati verticali. Ho messo `log acacia` (con corteccia).
4. **Tenda**: strisce **arancione e gialla**, non arancione e bianca come dice la scheda (`wool orange` / `wool yellow`).
5. **Terrazza**: nell'immagine c'e' un **orto di meloni** sul tetto (terra irrigata con meloni e zucche), che nella scheda
   manca (c'erano solo i meloni nel recinto).
6. **Porta**: a destra del centro; il recinto sta **davanti a sinistra**, non su tutta la larghezza (la scheda diceva
   9 x 4 intero: avrebbe chiuso la porta).

**Implementato**: corpo 9 x 7 di `planks acacia` con zoccolo di `packed_mud`, cantonali di `log acacia`, trave sotto la
terrazza, tetto piano di assi con parapetto di lastre grigie, tenda 3 x 4 su 4 pali di `fence acacia`, orto di meloni
(`farmland`, `water`, `melon`), scala a pioli esterna a destra (da terra a base + 5, imbocco aperto nel parapetto), porta
`door acacia` con lanterna, finestre con persiane `trapdoor acacia`, recinto (5 x 4 nel lotto da 11) con staccionata,
cancelletto, due balle di fieno e un melone, due barili. Se il lotto e' meno profondo di 11 il recinto non c'e'.
Test in `tests/test_concept.py`.

### Cosa NON coincide ancora
1. **Arredi attorno**: nel concept ci sono forni e banco da lavoro vicino al muro, un baule, un calderone con acqua,
   una torcia, cactus e due alberi di acacia: non ancora.
2. **Stendini sul tetto** con pesce e spighe, vasi di terracotta sul parapetto: non ancora.
3. **Animali** (pecore, mucca, galline) nel recinto: sono entita', non blocchi; non ancora.
4. **Stendardi** accanto alla porta e **sentiero** di terra rossa e di ciottoli: non ancora.
5. **Parapetto**: l'immagine ha cantonali piu' grossi con una testa quadrata arancione a due livelli; i miei sono tronchi.

