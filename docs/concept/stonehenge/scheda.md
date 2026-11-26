# Scheda Tecnica v3: Grande Stonehenge Monumentale con Cripta (Fase 7)

Santuario megalitico monumentale ispirato a Stonehenge (distinto e più raro rispetto ai piccoli ruderi sparsi di `megaliti`), costituito da un **grande anello esterno di pilastri sarsen sormontati da architravi continui**, un **ferro di cavallo interno di 5 colossali triliti**, Pietra dell'Altare centrale con fuochi/candele rituali e **camera ipogea segreta sotto l'altare con 2 forzieri antichi**.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` o `genworld/ruderi.py` (`disegna_stonehenge`)
- **Bioma**: `PIANURA`, `PRATERIA`, altipiani erbosi lontani dagli abitati.
- **Ingombro Pianta**: **25 × 25 blocchi** (`x - 12 .. x + 12`, `z - 12 .. z + 12`), circondato da un leggero fossato/anello erboso di muschio (`moss_block`, `coarse_dirt`).
- **Altezza Fuori Terra**: **8 blocchi** (`y .. y + 7`); **Ipogeo**: `y - 5 .. y - 1`.
- **Geometria Megalitica**:
  1. **Anello Esterno Sarsen (Raggio 10, diametro 21)**:
     - **12 Pilastri verticali** spessi 2×1 e alti 4 blocchi (`y .. y + 3`) in miscela di `stone`, `andesite`, `cobblestone`, `mossy_cobblestone` e `mossy_stone_bricks`;
     - **Architrave anulare continuo (`y + 4`)** in blocchi e lastre di pietra che collega i pilastri a cerchio (con 2–3 campate realisticamente crollate a terra sull'erba per l'effetto millenario).
  2. **Ferro di Cavallo Interno di 5 Grandi Triliti (Raggio 5)**:
     - 5 coppie di monoliti giganti alti 6 blocchi (`y .. y + 5`) coronati da massicci architravi a `y + 6` (il trilite centrale d'asse Sud-Ovest sale fino a `y + 7`).
  3. **Pietra dell'Altare & Botola per l'Ipogeo (`centro 5 × 5`)**:
     - Lastra sacrificale orizzontale 3×1 in `polished_andesite` / `mossy_stone_bricks` con `candle` accese, `skeleton_skull` e 2 piccoli bracieri laterali (`campfire` su pietra);
     - Accanto all'altare: botola in quercia scura/pietra (`spruce_trapdoor` / scaletta nascosta) con `ladder` che scende nella **Camera Druidica Sotterranea (5 × 5 × 4, `y - 5 .. y - 1`)** rivestita di `mossy_stone_bricks` e `cracked_stone_bricks`, illuminata da `soul_lantern` e `candle`, con vasi (`decorated_pot`), ossa e **2 Forzieri Runici**.

---

## 2. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Monoliti ed architravi | `minecraft:stone`, `minecraft:andesite`, `minecraft:cobblestone`, `minecraft:mossy_cobblestone`, `minecraft:mossy_stone_bricks`, `minecraft:stone_slab`, `minecraft:stone_stairs` | Miscela megalitica grigio-muschiosa |
| Altare rituale | `minecraft:polished_andesite`, `minecraft:candle` (`lit=true`), `minecraft:skeleton_skull`, `minecraft:campfire` | Centro astronomico e cerimoniale |
| Suolo sacro | `minecraft:moss_block`, `minecraft:moss_carpet`, `minecraft:coarse_dirt` | Anello calpestato e muschio |
| Camera ipogea del tesoro | `minecraft:spruce_trapdoor`, `minecraft:ladder`, `minecraft:cracked_stone_bricks`, `minecraft:soul_lantern`, `minecraft:decorated_pot`, `minecraft:chest` (x2) | Nascondiglio esplorabile sotto l'altare |

---

## 3. Bottino (`stonehenge` in `bauli.py`)
- Smeraldi (4–10), lingotti d'oro (4–10), schegge d'ametista, ampolle d'esperienza (`experience_bottle`), mela d'oro, libri incantati antichi, ossa, candele, corno di capra o disco musicale.
