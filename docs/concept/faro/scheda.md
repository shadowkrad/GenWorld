# Scheda Tecnica v3: Faro Costiero Procedurale (Fase 6)

Torre marittima monumentale procedurale a pianta circolare rastremata, caratterizzata da fasce bicolori bianco/rosso in calcestruzzo, scala a pioli interna continua, galleria panoramica con ringhiera in quercia scura, camera ottica in vetro con lanterne marine centrali, tetto in lastre e parafulmine sommitale.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/porti.py` (`faro`, `_faro_da_modello`)
- **Ingombro Pianta**: 7 x 7 blocchi ($x \in [0, 6], z \in [0, 6]$, centro $c = 3$, `LATO_FARO = 7`).
- **Altezza Totale**: 19 blocchi (da quota suolo $y = 0$ a vertice parafulmine $y = 18$).
- **Fusto Circolare a Due Ordini**:
  - Ordine inferiore ($y = 0 .. 5$): raggio esterno 3.2 blocchi, raggio interno 2.1 blocchi.
  - Ordine superiore ($y = 6 .. 13$): raggio esterno 2.2 blocchi, raggio interno 1.1 blocchi.
- **Fasce Segnaletiche Bicolori**: Fasce alternate di 3 blocchi di quota in calcestruzzo bianco (`white_concrete`) e rosso (`red_concrete`).
- **Ingresso**: Varco aperto luce 1 x 2 a Sud in $(x = 3, z = 6)$ per $y \in [0, 1]$.
- **Salita Interna**: Scala a pioli continua addossata a Nord a $(x = 3, z = 2)$ da $y = 1$ a $y = 13$ rivolta a Sud (`facing=south`).
- **Galleria di Vedetta Panoramica ($y = 14 .. 15$)**:
  - Camminamento ad anello a sbalzo in lastre di mattoni di pietra a $y = 14$ ($dist \le 3.2$).
  - Ringhiera protettiva in staccionata di quercia scura a $y = 15$ ($2.4 < dist \le 3.2$).
- **Camera Ottica / Fanale ($y = 15 .. 16$)**:
  - Vetrata circolare perimetrale in blocchi di vetro trasparente ($1.0 < dist \le 1.6$).
  - Nucleo luminoso: colonna di 2 lanterne marine (`sea_lantern`) al centro $(3, 3)$ a quote $y = 15$ e $y = 16$.
- **Copertura e Parafulmine ($y = 17 .. 18$)**:
  - Calotta del tetto in lastre di mattoni di pietra a $y = 17$ ($dist \le 2.3$).
  - Parafulmine in asta di rame a $y = 18$ in $(3, 18, 3)$ (`lightning_rod`, `facing=up`).

---

## 2. Spaccato Assonometrico e Sezione Verticale

```
                       | (Parafulmine y=18: lightning_rod)
                   ========= (Tetto lastre y=17)
                  [V][S][S][V] (Lanterna: sea_lantern + vetro y=15..16)
               ========#======== (Galleria e ringhiera quercia scura y=14..15)
                 |   |   |   |
                 |   |   |   |  (Fusto superiore R=2.2, y=6..13)
                 |   |   |   |  Fasce alternate Bianco / Rosso
                 |   |   |   |  Scala a pioli interna a Nord
                 |           |
                /             \
               /               \ (Fusto inferiore R=3.2, y=0..5)
              |                 | Fasce alternate Bianco / Rosso
              |                 |
              |____   ===   ____| (Varco d'ingresso a Sud y=0..1)
             ~~~~~~~~~~~~~~~~~~~~~
               [Costa / Scogliera]
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Architettonica | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Fasce bianche fusto | `white_concrete` | `minecraft:white_concrete` | Blocchi cilindrici di calcestruzzo |
| Fasce rosse fusto | `red_concrete` | `minecraft:red_concrete` | Blocchi cilindrici di calcestruzzo |
| Scala a pioli interna | `ladder` | `minecraft:ladder` | `[facing=south]` da $y = 1$ a $y = 13$ |
| Pavimento galleria vedetta | `stone_brick_slab` | `minecraft:stone_brick_slab` | `[type=bottom,waterlogged=false]` a $y = 14$ |
| Ringhiera galleria | `dark_oak_fence` | `minecraft:dark_oak_fence` | Perimetro esterno a quota $y = 15$ |
| Cilindro vetrato del fanale | `glass` | `minecraft:glass` | A quote $y = 15$ e $y = 16$ |
| Nucleo ottico luminoso | `sea_lantern` | `minecraft:sea_lantern` | 2 blocchi al centro a $y = 15, 16$ |
| Calotta tetto sommitale | `stone_brick_slab` | `minecraft:stone_brick_slab` | `[type=bottom,waterlogged=false]` a $y = 17$ |
| Parafulmine marittimo | `lightning_rod` | `minecraft:lightning_rod` | `[facing=up,powered=false]` a $y = 18$ |

---

## 4. Note Visive e Funzionali
- La combinazione tra fasce bicolori ad alto contrasto e il nucleo luminoso a lanterne marine rende il faro visibile a centinaia di blocchi di distanza al buio e attraverso la nebbia marina.
- La scaletta interna consente ai giocatori di salire agevolmente sulla balconata panoramica per dominare il paesaggio costiero.
