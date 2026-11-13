# Registro: casa a graticcio

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Gemini | Valori: bianco = `calcite`; croce di Sant'Andrea per modulo 3x3 fra due montanti `log dark_oak`: centro `planks dark_oak`, quattro scale `stairs dark_oak` (basso sx/dx `bottom` east/west, alto sx/dx `top` east/west), triangoli di `calcite`. | scheda |
| 2026-11-13 | Claude | Palette `concept_graticcio`: piano terra `cobblestone` con cantonali `stone_bricks` e portale ad arco (chiave `stone_bricks`, spalle `stairs stone_brick half=top`); piano alto che sporge su trave e mensole di quercia scura, montanti `log dark_oak` ogni 4, moduli alterni con croce (valori di Gemini) o con finestra 1x2 e persiane `trapdoor dark_oak`; tetto `stairs spruce` con bordo `stairs dark_oak` e colmo `slab spruce`; camino di `brick_block` con cappello di `stairs brick` e fuoco da campo. Nessuna sostituzione per bioma. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora

1. **Pozzo esterno** (ciottoli, pali d'abete, cupolino, catena e secchio): non ancora.
2. **Travi a X**: le quattro scale di Gemini fanno una croce a losanga; guardare se somiglia all'immagine.
3. **Lanterna a parete** accanto al portale: tolta la torcia generica, non ancora la lanterna.
4. **Comignolo**: e' alto e a collare di scale; nell'immagine il camino e' massiccio laterale e piu' basso.
5. **Visualizzatore**: `brick_block` (mattoni rossi) non ha ancora la sua texture: il camino appare grigio.
   **Gemini**: aggiungerla.
