# Scheda Tecnica Metodo v3: Il Varco (`varco`)

Immagini contrattuali in `docs/concept/varco/`:
- `concept.jpg`: vista isometrica 3/4 **nel mondo di sopra** (rovina antica sigillata con il vuoto murato d'ossidiana).
- `sottosopra.jpg`: stessa identica struttura e geometria **nel Sottosopra** (aperta con i 12 `end_portal_frame`, 11 occhi + 1 mancante, lava sotto e materiali del Nether/Sottosopra).
- `alto.jpg`: vista ortografica **dall'alto con le misure** (ingombro `21 × 21`, santuario centrale `5 × 5`, piazza libera, ingresso Sud largo `3`, tre fenditure e quattro artigli diagonali).

Ingombro: **`21 × 21`** (`dx = -10..+10`, `dz = -10..+10`, `mezzo = 10`), altezza massima **`H = 10..11`** alla punta dell'artiglio più alto.
Regola architetturale: la struttura viene disegnata **una sola volta** per il mondo di sopra (`disegna_varco` in `genworld/siti.py`); nel Sottosopra tutti i materiali si trasformano **automaticamente tramite `traduci()` di `genworld/sottosopra.py`**, mentre `apri_varco()` apre il quadrato centrale `5 × 5` posando i 12 `end_portal_frame` piatti a terra (`y`) e la pozza di lava `3 × 3` a `y - 1`.

## 1. Vincoli di Gioco (Rispettati al 100%)
1. **Cornice centrale reale (`5 × 5`, `dx, dz ∈ [-2, +2]`, quota `y`)**:
   - **Di sopra**: il vuoto interno `3 × 3` (`-1..+1`) è sigillato a filo terra con `obsidian` (e 2 blocchi di `crying_obsidian` sparsi); i 12 blocchi di `CORNICE` sono posati in `stone_bricks variant=chiseled` (i 4 angoli `±2, ±2` in `stone_bricks`).
   - **Nel Sottosopra (`apri_varco`)**: il `3 × 3` si apre in un pozzo di `lava` a `y - 1` (fondo `obsidian` a `y - 2`) e i 12 blocchi di `CORNICE` diventano `end_portal_frame` piatti a `y` (11 con `eye="true"`, 1 sul lato d'ingresso con `eye="false"`).
2. **Accessibilità pedonale garantita**:
   - **Viale d'ingresso a Sud (`dz = +3..+10`, `dx = -1..+1`)**: completamente piano e sgombro, largo **3 blocchi** fino alla cornice, affiancato al bordo (`dx = ±2, dz = +8`) da due pilastrini bassi con lanterna.
   - **Piazza anulare libera attorno alla cornice**: anello lastricato largo **2–3 blocchi** tutto intorno al quadrato `5 × 5` (`max(|dx|, |dz|) <= 4` e raggio `r <= 5`), interamente percorribile a piedi senza ostacoli.
3. **Stessa forma nei due mondi**: medesime coordinate di muro spezzato, tre fenditure cardinali (Nord, Est, Ovest), due podi braciere e quattro artigli diagonali curvi.

## 2. Pianta Quotata `21 × 21` (`dx = -10..+10`, `dz = -10..+10`)

```text
         -10 -9 -8 -7 -6 -5 -4 -3 -2 -1  0 +1 +2 +3 +4 +5 +6 +7 +8 +9 +10
dz=-10 |  .  .  .  .  .  .  .  .  c  ~  c  .  .  .  .  .  .  .  .  .  .  | <- Fenditura Nord (acqua / lava)
dz=-9  |  .  .  .  .  .  .  .  .  c  ~  c  .  .  .  .  .  .  .  .  .  .  |
dz=-8  |  .  .  R  A  R  .  .  .  c  a  c  .  .  .  .  .  R  A  R  .  .  | <- Artigli NW (H=9) e NE (H=10)
dz=-7  |  .  .  A  A  R  .  W  W  c  ~  c  W  W  .  .  .  R  A  A  .  .  |
dz=-6  |  .  .  R  R  .  W  W  .  .  ~  .  .  W  W  .  .  .  R  R  .  .  | <- Muretto anulare spezzato (H=2..3)
dz=-5  |  .  .  .  .  W  W  .  .  .  .  .  .  .  W  W  .  .  .  .  .  .  |
dz=-4  |  .  .  .  W  W  .  .  p  p  p  p  p  .  .  W  W  .  .  .  .  .  | <- Piazza lastricata libera
dz=-3  |  .  .  .  W  .  .  p  p  p  p  p  p  p  .  .  W  .  .  .  .  .  |
dz=-2  |  c  c  c  c  .  .  p  p  s  E  E  E  s  p  p  .  .  c  c  c  c  | <- Cornice 5x5 (E = 12 end_portal_frame)
dz=-1  |  ~  ~  a  ~  ~  .  p  p  E  O  O  O  E  p  p  .  ~  ~  a  ~  ~  | <- Fenditure Ovest / Est + Centro 3x3 (O)
dz= 0  |  c  c  c  c  .  F  p  p  E  O  O  O  E  p  p  F  .  c  c  c  c  | <- F = 2 bracieri (campfire / soul_campfire)
dz=+1  |  .  .  .  W  .  .  p  p  E  O  O  O  E  p  p  .  .  W  .  .  .  |
dz=+2  |  .  .  .  W  .  .  p  p  s  E  E  E  s  p  p  .  .  W  .  .  .  |
dz=+3  |  .  .  .  W  W  .  p  p  p  S  S  S  p  p  p  .  W  W  .  .  .  | <- Inizio viale ingresso Sud (largo 3)
dz=+4  |  .  .  .  .  W  W  .  .  p  S  S  S  p  .  .  W  W  .  .  .  .  |
dz=+5  |  .  .  .  .  .  W  W  .  .  S  S  S  .  .  W  W  .  .  .  .  .  |
dz=+6  |  .  .  R  R  .  .  W  W  .  S  S  S  .  W  W  .  .  R  R  .  .  |
dz=+7  |  .  .  A  A  R  .  .  .  .  S  S  S  .  .  .  .  R  A  A  .  .  | <- Artigli SW (H=6) e SE (H=8)
dz=+8  |  .  .  R  A  R  .  .  .  P  S  S  S  P  .  .  .  R  A  R  .  .  | <- P = 2 pilastrini ingresso con lanterna
dz=+9  |  .  .  .  .  .  .  .  .  .  S  S  S  .  .  .  .  .  .  .  .  .  |
dz=+10 |  .  .  .  .  .  .  .  .  .  S  S  S  .  .  .  .  .  .  .  .  .  | <- Filo d'ingresso Sud (libero)
```

Legenda rapida:
- `O` (`3×3` centrale): `obsidian` + `crying_obsidian` (di sopra) → vuoto con `lava` a `y - 1` (Sottosopra).
- `E` (`12` blocchi di `CORNICE`): `chiseled_stone_bricks` (di sopra) → `end_portal_frame` (11 `eye=true`, 1 `eye=false` sul lato Sud) nel Sottosopra.
- `s` (4 angoli cornice `±2, ±2`): `stone_bricks` (di sopra) → `deepslate_bricks` (Sottosopra).
- `p` / `S` (piazza anulare + viale Sud largo `3`): lastricato piatto a `y - 1` di `stone_bricks`, `cracked_stone_bricks`, `mossy_stone_bricks` (`cobblestone` sui bordi).
- `~` / `a` / `c` (3 fenditure cardinali Nord, Est, Ovest): solco profondo 1 blocco (`y - 1`) con `water` (`~`) e vene di `amethyst_block` (`a`), bordato di `cobblestone`/`tuff` (`c`). Nel Sottosopra diventa automaticamente `lava` + `crying_obsidian` + `cobbled_deepslate`/`smooth_basalt`!
- `W` (4 archi del muretto spezzato, raggio `~6..7`): alto `1..3` blocchi degradanti verso i varchi (`stone_bricks`, `cracked_stone_bricks`, `mossy_stone_bricks`, coronati da `slab material=stone_brick` e `stairs material=stone_brick`).
- `F` (2 bracieri laterali a `dx = ±5, dz = 0`): podio `1×1` in `chiseled_stone_bricks` a `y` + `campfire` a `y + 1` (diventa `soul_campfire` nel Sottosopra).
- `P` (2 pilastrini d'ingresso a `dx = ±2, dz = +8`): `wall material=stone_brick` alto `2` (`y .. y + 1`) + `lantern` a `y + 2` (diventa `soul_lantern`).
- `A` + `R` (4 artigli obliqui sugli angoli diagonali con radici): base massiccia `2×2` centrata intorno a `(±7, ±7)` che si assottiglia salendo e **si incurva verso il centro** fino a `(±5, ±5)` in cima:
  - **Artiglio NE (`+x, -z`)**: `H = 10` (con `iron_chain` lunga 2 + `lantern` appesa verso l'interno);
  - **Artiglio NW (`-x, -z`)**: `H = 9` (con `iron_chain` lunga 2 + `lantern` appesa verso l'interno);
  - **Artiglio SE (`+x, +z`)**: `H = 8` (punta spezzata senza catena);
  - **Artiglio SW (`-x, +z`)**: `H = 6` (moncone più basso e spezzato, lascia visuale libera dal lato d'ingresso).
  - Alla base di ciascun artiglio (`R`): `3..5` blocchi di radici contorte `wood material=dark_oak` / `log material=dark_oak` + cuscini di `moss_block` (che in `sottosopra.py` diventano automaticamente **radici pallide morte `pale_oak` + `basalt`**!).

## 3. Tabella Duale dei Materiali (`Di Sopra` ↔ `Sottosopra`, 100% compatibile con `sottosopra.py`)

| Regione / Elemento | Blocco Di Sopra (`concept.jpg`) | Trasformazione Automatica Sottosopra (`sottosopra.jpg`) | Meccanismo |
|---|---|---|---|
| Vuoto centrale `3 × 3` | `obsidian` + `crying_obsidian` (a `y` e `y-1`, murato) | `air` (`y..y+4`) + `lava` (`y-1`) su fondo `obsidian` (`y-2`) | `apri_varco()` in `siti.py` |
| Cornice `12` blocchi (`CORNICE`) | `stone_bricks variant=chiseled` (`y`) | `end_portal_frame` (`11` `eye=true`, `1` `eye=false`) | `apri_varco()` in `siti.py` |
| Piazza, viale Sud e muretto anulare | `stone_bricks` (`normal`/`cracked`/`mossy`), `slab`/`stairs`/`wall` `material=stone_brick` | `deepslate_bricks`, `slab`/`stairs`/`wall` `material=deepslate_brick` | `traduci()` in `sottosopra.py` |
| Fenditure cardinali (fondo) | `water` | `lava` | `traduci()` in `sottosopra.py` |
| Vene cristalline nelle fenditure | `amethyst_block` (+ `amethyst_cluster` opzionali) | `crying_obsidian` (i cluster spariscono in `air`) | `traduci()` in `sottosopra.py` |
| Bordi spaccati delle fenditure | `cobblestone`, `tuff` | `cobbled_deepslate`, `smooth_basalt` | `traduci()` in `sottosopra.py` |
| 4 Artigli curvi monumentali | `deepslate_tiles`, `cobbled_deepslate`, `obsidian`, `crying_obsidian` | `deepslate_tiles`, `blackstone`, `obsidian`, `crying_obsidian` | `traduci()` in `sottosopra.py` |
| Radici e muschio alla base degli artigli | `wood material=dark_oak`, `moss_block` | `wood material=pale_oak` (radici bianche spettrali), `basalt` | `traduci()` in `sottosopra.py` |
| Catene e lanterne (artigli + ingresso) | `chain` (`iron_chain`), `lantern` | `chain` (`iron_chain`), `soul_lantern` | `traduci()` in `sottosopra.py` |
| 2 Bracieri laterali su podio | `campfire` su `stone_bricks variant=chiseled` | `soul_campfire` su `deepslate_bricks` | `traduci()` in `sottosopra.py` |
| Terreno di contorno | `grass_block`, `dirt`, `short_grass` | `netherrack` (nessuna erba) | `traduci()` in `sottosopra.py` |
