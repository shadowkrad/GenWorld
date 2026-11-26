# Scheda Tecnica v3: Piramide del Deserto con Cripta e Trappole (Fase 7)

Piramide monumentale desertica in arenaria scolpita e terracotta policroma, affiancata da due torri-pilone d'ingresso, con sala ipostila superiore presidiata da scheletri/`husk`, corridoio di trappole a dardi e profonda camera funeraria sotterranea con sarcofago aureo, trappola a pressione su TNT e **4 forzieri del tesoro**.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` o `genworld/piramidi.py` (`disegna_piramide`)
- **Bioma**: `DESERTO` pianeggiante.
- **Ingombro Pianta**: **23 × 23 blocchi** (`x - 11 .. x + 11`, `z - 11 .. z + 11`).
- **Altezza Fuori Terra**: **13 blocchi** (`y .. y + 12`), gradonata di 1 blocco per lato a ogni quota fino al pyramidion sommitale 3×3 coronato in `gold_block` / `chiseled_sandstone`.
- **Profondità Ipogea**: **11 blocchi sotto il piano di calpestio** (`y - 11 .. y - 1`).
- **Architettura Esterna**:
  - Paramento in `sandstone`, `cut_sandstone` e `smooth_sandstone` con geroglifici in `chiseled_sandstone` e motivi geometrici in `orange_terracotta` e `blue_terracotta`.
  - **2 Torri-Pilone Frontali (Sud, `z + 9 .. z + 11`)**: corpi 5×5 alti 9 blocchi ai lati del pronao centrale 5×4 con portale alto 3 blocchi e 2 bracieri (`campfire` su `chiseled_sandstone`).

---

## 2. Articolazione Interna, Mostri e Trappole

1. **Sala Ipostila Superiore (`y + 1 .. y + 5`, 15 × 15 interna)**:
   - 4 colonne in `cut_sandstone` con capitelli in `chiseled_sandstone`;
   - Al centro del pavimento: **mosaico a stella in `orange_terracotta` e `blue_terracotta`** con blocco centrale che cela il pozzo verticale 3×3 verso la cripta;
   - Allestimento: 4 vasi antichi (`decorated_pot`), teschi (`skeleton_skull`), ragnatele (`cobweb`), **1 Forziere dell'Anticamera** dietro una trappola a filo (`tripwire_hook` + `string` collegata a 2 `dispenser` con frecce incassati nei piloni);
   - Guardiani: **2 Scheletri (`skeleton`) e 2 Zombi secchi (`husk`)** persistenti (più 1 `spawner` opzionale in nicchia nord).
2. **Pozzo di Discesa e Cripta del Faraone (`y - 10 .. y - 1`, vano 9 × 9)**:
   - Scala perimetrale a spirale in `sandstone_stairs` lungo le pareti del pozzo (così il giocatore accorto può scendere senza cadere sulla pedana centrale!);
   - **Sarcofago Reale**: a Nord in `smooth_sandstone`, `chiseled_sandstone` e intarsi di `gold_block` con `skeleton_skull`;
   - **Trappola Centrale Mortale**: al centro esatto `(x, y - 9, z)` una `stone_pressure_plate` sopra `cut_sandstone` e uno strato 3×3 di **`tnt` (`y - 11`)**;
   - **4 Forzieri del Faraone**: disposti sui 4 lati cardinali della cripta (`north`, `south`, `east`, `west` rivolti al centro), affiancati da vasi e cataste di `gold_block`.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Struttura piramide e piloni | `minecraft:sandstone`, `minecraft:cut_sandstone`, `minecraft:smooth_sandstone`, `minecraft:sandstone_stairs` | Gradoni esterni e colonne interne |
| Rilievi e fregi | `minecraft:chiseled_sandstone`, `minecraft:orange_terracotta`, `minecraft:blue_terracotta` | Geroglifici e mosaico centrale |
| Trappole attive | `minecraft:stone_pressure_plate`, `minecraft:tnt`, `minecraft:tripwire_hook`, `minecraft:string`, `minecraft:dispenser` | Trappola esplosiva in cripta + frecce in sala |
| Tesoro, vasi e ossa | `minecraft:chest` (x5 totali), `minecraft:gold_block`, `minecraft:decorated_pot`, `minecraft:skeleton_skull`, `minecraft:bone_block`, `minecraft:cobweb` | Ricchissimo corredo funerario |
| Illuminazione | `minecraft:campfire`, `minecraft:soul_torch` / `minecraft:torch` | Bracieri esterni e fiaccole |
| Guardiani | `minecraft:skeleton`, `minecraft:husk` | Presidio ostile interno |

---

## 4. Bottino (`piramide_tesoro` in `bauli.py`)
- Diamanti (2–5), lingotti d'oro (6–16), smeraldi (4–10), mela d'oro / mela d'oro incantata (rara), ossa, carne marcia, sella, armatura da cavallo d'oro/diamante, libri incantati.
