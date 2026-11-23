# Scheda: fucina del fabbro

Immagini: `concept.jpg` (vista isometrica esterna), `interno.jpg` (spaccato 3D dell'officina).
Ingombro consigliato: 10 x 10 x 1 piano (tettoia aperta su pilastri, H=6..7 blocchi).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

---

## Pianta e arredi dell'officina (Metodo v3)

```
PIANTA OFFICINA (quota base + 0..base + 3):
  +---+---+---+---+---+---+---+---+---+---+
  | M | M | M | C | C | C | M | M | M | M |  M = muro stone_bricks / cobblestone (chiuso sul retro)
  | M | B | B | F | F | F | . | B | C | M |  C = cappa camino in mattoni rossi (brick_block)
  | M | c | . | F | L | F | . | B | C | M |  F = altoforno (blast_furnace) / focolare ardente
  | M | . | . | . | . | . | . | . | . | M |  L = pozzetto di lava da fusione (lava)
  | P | . | . | . | A | . | . | . | . | P |  A = incudine (anvil) su ceppo di legno scuro
  | . | . | . | . | . | . | . | G | . | . |  G = mola d'affilatura (grindstone)
  | . | . | . | . | . | . | . | K | . | . |  K = vasca di tempra fumante (cauldron level=3)
  | P | . | . | . | . | . | . | . | . | P |  P = pilastri portanti (log material=dark_oak 2x2)
  +---+---+---+---+---+---+---+---+---+---+  B = barili carbone (barrel) | C = forzieri ferro (chest)
       fronte aperto verso la strada (+z)     c = banco da lavoro (crafting_table) + armor_stand
```

## Materiali bloccati

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento e pavimento | `cobblestone`, `stone_bricks` | lastrico in pietra resistente al fuoco |
| Pilastri portanti della tettoia | `log material=dark_oak axis=y` | montanti massicci a vista |
| Tettoia aperta | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | tegole scure resistenti a scintille |
| Canna fumaria e cappa | `brick_block` | mattoni rossi d'argilla |
| Comignolo | `stairs material=brick` con `campfire lit=true` in cima | fumo costante |
| Altoforno da forgia | `blast_furnace lit=true` | cuore termico dell'officina |
| Incudine | `anvil facing=north damage=0` | posata su ceppo o pavimento |
| Mola d'affilatura | `grindstone face=floor facing=north` | |
| Vasca di tempra | `cauldron level=3` | colmo d'acqua per raffreddare il metallo |
| Arredi e scorte | `barrel`, `chest`, `lantern` | ceste di carbone e barre di ferro |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): camino in mattoni rossi `brick_block` e tetto in ardesia `deepslate_tile`.
