# Scheda Tecnica v3: Rovine Archeologiche Sottomarine (Fase 7)

Antico borgo sommerso di pietra e mattoni scolpiti adagiato sul fondale oceanico, composto da un padiglione centrale a volta spezzata, due edicole minori laterali, colonnato sommerso, pavimentazione sepolta da sabbia e ghiaia, vasi antichi (`decorated_pot`), lanterne marine e **3 forzieri sommersi**.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` (`disegna_rovine_sommerse`)
- **Ingombro Pianta**: **19 × 19 blocchi** (`x - 9 .. x + 9`, `z - 9 .. z + 9`).
- **Altezza Totale**: **9 blocchi** dal fondale (`y - 1 .. y + 7`), interamente sott'acqua.
- **Articolazione in 3 Strutture + Piazza**:
  1. **Padiglione Maggiore (Nord, 9 × 7, H=7)**: Mura sbrecciate in `stone_bricks`, `mossy_stone_bricks` e `cracked_stone_bricks` con cantonali in `chiseled_stone_bricks`, arco frontale a scale rovesciate, `sea_lantern` incastonata nel pavimento di `polished_granite`, 2 vasi (`decorated_pot`) e **Forziere Principale** sul podio interno.
  2. **Edicola Ovest (5 × 5, H=5)**: Cameretta semidiroccata con tetto parzialmente crollato, `magma_block` sul pavimento (corrente discendente/bolle), barile marcio e **2° Forziere**.
  3. **Portico Est a Colonne (5 × 7, H=6)**: Fila di 4 colonne spezzate di altezze diverse (2..6 blocchi) con un architrave superstite, `sea_lantern` caduta sul fondale e **3° Forziere** seminascosto sotto ghiaia/muschio.
  4. **Selciato Centrale Sconnesso**: Lastricato frammentato di mattoni muschiosi, `gravel`, `sand`, alghe (`kelp`, `seagrass`) e coralli, pattugliato da 2–3 `drowned`.

---

## 2. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Murature rovine | `minecraft:stone_bricks`, `minecraft:mossy_stone_bricks`, `minecraft:cracked_stone_bricks` | Miscela antica erosa dall'acqua |
| Fregi e pavimenti nobili | `minecraft:chiseled_stone_bricks`, `minecraft:polished_granite`, `minecraft:stone_brick_stairs` | Archi, cornici e mosaici |
| Sedimenti sul fondale | `minecraft:sand`, `minecraft:gravel`, `minecraft:mossy_cobblestone` | Accumuli attorno ai muri crollati |
| Sorgenti luminose e termali | `minecraft:sea_lantern`, `minecraft:magma_block` | Punti luce subacquei e colonne di bolle |
| Reperti, vasi e forzieri | `minecraft:chest` (x3), `minecraft:decorated_pot` (x3), `minecraft:barrel` (x2) | Tutti `waterlogged=true` dove applicabile |
| Flora e mob | `minecraft:seagrass`, `minecraft:kelp`, `minecraft:drowned` | Atmosfera abissale viva |

---

## 3. Bottino
- **Tabella Loot**: `rovine_sommerse` (3 forzieri: canna da pesca incantata, carbone, grano, pepite d'oro, smeraldi, bussola, prismarino, mappe/libri).
