# Scheda Tecnica v3: Casa Fungo Abitabile dei Boschi (Fase 7)

Grande fungo rosso fiabesco cavo e abitabile su due livelli immerso nei boschi fitti, con gambo arrotondato in `mushroom_stem` dotato di portoncino e finestre con persiane, ampia cappella rossa a pois bianchi con comignolo fumante, giardino di muschio e felci, e interno caldo arredato con laboratorio d'erboristeria/alchimia, soppalco notte e **2 forzieri**.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` (`disegna_casa_fungo`)
- **Bioma**: `FORESTA` / boschi temperati e scuri.
- **Ingombro Pianta**:
  - Giardino muschioso di base: **13 × 13 blocchi** (`x - 6 .. x + 6`, `z - 6 .. z + 6`) in `moss_block` con piccoli funghi, felci e muretto/staccionata rada.
  - Gambo abitabile (pareti): pianta ottagonale **7 × 7 blocchi** (`x - 3 .. x + 3`, `z - 3 .. z + 3`, senza i 4 spigoli estremi), vano utile interno **5 × 5**, alto 6 blocchi (`y + 1 .. y + 6`).
  - Cappella a cupola (tetto): falda inferiore **11 × 11** a `y + 6 .. y + 7`, anello medio **9 × 9** a `y + 8 .. y + 9` e colmo **5 × 5** a `y + 10` in `red_mushroom_block` punteggiato di blocchi bianchi di `mushroom_stem`, con comignolo laterale in `cobblestone` + `campfire` (`y + 11`).
- **Altezza Totale**: **12 blocchi** (`y .. y + 11`).

---

## 2. Articolazione Interna su 2 Piani

1. **Piano Terra – Cucina Silvana & Erboristeria (`y + 1 .. y + 4`, vano 5 × 5)**:
   - Pavimento in `spruce_planks` con tappeto centrale in `moss_carpet` / `red_carpet`;
   - Ingresso a Sud con `spruce_door` sotto piccola pensilina di `spruce_slab` e `lantern` esterna; 2 finestre laterali in `glass_pane` con persiane di `spruce_trapdoor` e fioriere con funghi rossi/marroni;
   - Angolo alchemico ed erboristico: `brewing_stand` su `barrel`, `cauldron` colmo d'acqua, `crafting_table`, `furnace` / `smoker`, scaffale con 2 `barrel` a parete e **1° Forziere dell'Erborista**;
   - Scala a pioli (`ladder`) addossata al montante nord per salire in mansarda.
2. **Soppalco Sottocupola – Camera da Letto (`y + 5 .. y + 9`)**:
   - Solaio in `spruce_slab` (`type=top`) con botola di sbarco;
   - Allestimento sotto la volta rossa del cappello: letto rosso (`red_bed`), 3 `bookshelf`, `lectern` con erbario, vasi (`flower_pot`) con funghetti, `lantern` appesa al colmo e **2° Forziere Segreto del Bosco**.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Pareti del gambo e pois | `minecraft:mushroom_stem` | Gambo cavo ottagonale 7×7 e macchie bianche |
| Cappella a cupola | `minecraft:red_mushroom_block` | Cupola a 3 ordini (11×11, 9×9, 5×5) |
| Solai, porta e persiane | `minecraft:spruce_planks`, `minecraft:spruce_slab`, `minecraft:spruce_door`, `minecraft:spruce_trapdoor` | Carpenteria calda in abete |
| Finestre e comignolo | `minecraft:glass_pane`, `minecraft:cobblestone`, `minecraft:cobblestone_wall`, `minecraft:campfire` | Fumo dal cappello |
| Giardino silvano | `minecraft:moss_block`, `minecraft:moss_carpet`, `minecraft:red_mushroom`, `minecraft:brown_mushroom`, `minecraft:fern`, `minecraft:oak_fence` | Radura 13×13 attorno al gambo |
| Arredi Piano Terra | `minecraft:brewing_stand`, `minecraft:cauldron`, `minecraft:crafting_table`, `minecraft:smoker`, `minecraft:barrel` (x3), `minecraft:chest` | Laboratorio completo |
| Arredi Soppalco | `minecraft:ladder`, `minecraft:red_bed`, `minecraft:bookshelf` (x3), `minecraft:lectern`, `minecraft:flower_pot`, `minecraft:lantern`, `minecraft:chest` | Camera accogliente con 2° baule |

---

## 4. Bottino (`casa_fungo` in `bauli.py`)
- Zuppa di funghi / zuppa sospetta, funghi rossi e marroni, ampolle di vetro/pozioni di rigenerazione o visione notturna, smeraldi (3–8), mele d'oro, polvere luminosa (`glowstone_dust`), libri.
