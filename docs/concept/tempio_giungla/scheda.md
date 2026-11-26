# Scheda Tecnica v3: Fortezza / Tempio Indigeno della Giungla (Fase 7)

Antica fortezza-tempio a gradoni immersa nella giungla fitta, edificata in ciottoli e mattoni muschiosi scolpiti e avvolta da liane (`vine`) e fogliame tropicale, con altare del fuoco sulla terrazza superiore, sala interna degli idoli e sotterraneo difeso da **trappole a dardi**, **parete enigma a 3 leve** e **camera segreta del tesoro**.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` (`disegna_tempio_giungla`)
- **Bioma**: `GIUNGLA` / foreste fitte calde.
- **Ingombro Pianta**: **19 × 23 blocchi** (`x - 9 .. x + 9`, `z - 11 .. z + 11`).
- **Altezza Totale**: **18 blocchi** (da sotterraneo `y - 5` a fastigio altare sommitale `y + 12`).
- **Articolazione su 3 Livelli**:
  1. **Basamento e Terrazze Esterne (`y .. y + 12`)**:
     - Scalinata monumentale centrale a Sud (`z + 11` verso `z + 4`) fiancheggiata da 2 pilastri totemici in `chiseled_stone_bricks` sormontati da bracieri accesi (`campfire`);
     - Corpo a 2 gradoni massicci in `mossy_cobblestone`, `cobblestone` e `mossy_stone_bricks` con liane pendenti (`vine`) su tutte le facciate e ciuffi di `jungle_leaves` e `bamboo`.
  2. **Sala Superiore dell'Idolo (`y + 1 .. y + 6`)**:
     - Totem scolpito sul fondo in `chiseled_stone_bricks`, `gold_block` ed `emerald_block`, teschi (`skeleton_skull`), vasi (`decorated_pot`), **1° Forziere delle Offerte** e scala che scende nel sottosuolo;
     - Presidio di **2 Scheletri** e **1 Ragno delle caverne**.
  3. **Sotterraneo delle Trappole e Camera del Tesoro (`y - 5 .. y - 1`)**:
     - **Corridoio a L delle Trappole**: 2 linee di `tripwire` (`tripwire_hook` + `string`) camuffate sul pavimento muschioso collegate a `dispenser` mimetizzati tra `mossy_cobblestone` e `vine`, più **1 Forziere esca/secondario**;
     - **Sala dell'Enigma & Tesoro Segreto**: parete con **3 leve (`lever`)** su `chiseled_stone_bricks` accanto al varco (o pistone/passaggio semi-nascosto) che conduce al **Sancta Sanctorum del Tesoro** con **2 Forzieri Indigeni**, cataste di `gold_block` ed `emerald_block`, barili e statue/manichini tribali.

---

## 2. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Muratura principale | `minecraft:mossy_cobblestone`, `minecraft:cobblestone`, `minecraft:mossy_stone_bricks`, `minecraft:cracked_stone_bricks` | Pietra antica invasa dalla vegetazione |
| Totem, scale e fregi | `minecraft:chiseled_stone_bricks`, `minecraft:mossy_cobblestone_stairs`, `minecraft:mossy_stone_brick_stairs` | Bassorilievi indigeni e gradoni |
| Vegetazione avvolgente | `minecraft:vine`, `minecraft:jungle_leaves`, `minecraft:moss_block`, `minecraft:bamboo` | Liane pendenti sulle pareti esterne e interne |
| Meccanismi e trappole | `minecraft:tripwire_hook`, `minecraft:string`, `minecraft:dispenser`, `minecraft:redstone_wire`, `minecraft:lever` (x3), `minecraft:iron_door` | Corridoio dardi + enigma a 3 leve e porta blindata del caveau |
| Tesoro e arredi | `minecraft:chest` (x4 totali), `minecraft:gold_block`, `minecraft:emerald_block`, `minecraft:decorated_pot`, `minecraft:skeleton_skull`, `minecraft:barrel` | Ricco bottino mesoamericano |
| Fuochi e guardiani | `minecraft:campfire`, `minecraft:torch`, `minecraft:skeleton`, `minecraft:cave_spider` | Bracieri rituali e mostri a guardia |

---

## 3. Bottino (`tempio_giungla` in `bauli.py`)
- Smeraldi (5–14), lingotti d'oro (4–12), diamanti (1–4), bambù, cacao, ossa, arco/spada incantati, sella, armatura per cavallo.
