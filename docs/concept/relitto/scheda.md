# Scheda Tecnica v3: Relitto Marino Affondato (Fase 7)

Galeone/veliero antico naufragato e adagiato sul fondale marino o costiero, con scafo spezzato in due tronconi leggermente inclinati, albero maestro infranto, incrostazioni di alghe e coralli, presidio di Annegati (`drowned`) e **3 forzieri distinti** (tesoro, carte nautiche e provviste) circondati da barili, catene e ragnatele/reti.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/siti.py` o `genworld/monumenti.py` (`disegna_relitto`)
- **Bioma / Posizione**: Fondale marino (`MARE`, `COSTA` sommersa) con almeno 4 blocchi d'acqua sopra il punto più alto dello scafo (oppure affiorante con l'albero spezzato sui bassifondi).
- **Ingombro Pianta**: **23 × 9 blocchi** (lunghezza prua-poppa $u \in [-11, +11]$, larghezza $v \in [-4, +4]$).
- **Altezza Totale**: **11 blocchi** dal fondale (`y .. y + 10`), interamente sommersi (`water` e blocchi `waterlogged=true`).
- **Struttura in 2 Tronconi**:
  - **Troncone di Prua ($u \in [-11, -2]$)**: prua in `dark_oak_planks` e `dark_oak_stairs` incassata di 1 blocco nella sabbia/ghiaia (`sand`, `gravel`), bompresso spezzato, stiva anteriore sventrata con **Forziere del Tesoro** nascosto sotto assi crollate e `gold_block` / `raw_gold_block` semi-sepolto.
  - **Spaccatura Centrale ($u \in [-1, +1]$)**: squarcio nello scafo da collisione su uno scoglio (`mossy_cobblestone`, `prismarine`), travi di chiglia scoperte in `stripped_dark_oak_log`, barili rovesciati sul fondale e alghe (`kelp`, `seagrass`).
  - **Troncone di Poppa e Cassero ($u \in [+2, +11]$)**: ponte in `spruce_planks` parzialmente sfondato, moncone dell'albero di maestra alto 8 blocchi (`spruce_log`) con strbrandelli di vela (`white_wool`, `chain`), stiva posteriore con cataste di `barrel` e **Forziere delle Provviste**, e **Cabina del Capitano** allagata nel cassero di poppa con `lectern`, tavolo rotto, scheletro/teschio (`skeleton_skull`) e **Forziere delle Carte Nautiche**.

---

## 2. Pianta Quotata sul Fondale (23 × 9)

```
            [Prua Ovest: u = -11]                        [Poppa Est: u = +11]
       . . . . ~ ~ ~ ~ . . .   (Scoglio)   . . . +-------------------+
     . . +---------------+ .    # # #    . +-----+  B  B   |  [L] [C3]|
   ==+---+  .  [C1] [G]  | ~   # ~ # #   ~ |  B  [C2]  (M) |  Teschio |
     . . +---------------+ .    # # .    . +-----+  B  .   |  Cabina  |
       . . . . ~ ~ ~ ~ . . .               . . . +-------------------+
Legenda:
[C1] = Forziere del Tesoro (prua nascosta)    [G] = Blocco d'oro grezzo/oro
[C2] = Forziere delle Provviste (stiva)       B   = Barili di carico (barrel)
[C3] = Forziere Carte Nautiche (poppa)        [L] = Leggio sommerso (lectern)
(M)  = Moncone albero maestro (spruce_log)    #   = Scoglio d'impatto (mossy_cobblestone)
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Chiglia e ordinate | `minecraft:stripped_dark_oak_log` | Travi longitudinali e costole scoperte |
| Fasciame scafo | `minecraft:dark_oak_planks`, `minecraft:dark_oak_stairs`, `minecraft:dark_oak_slab` | Scafo scuro spezzato (`waterlogged=true`) |
| Ponti, paratie e cassero | `minecraft:spruce_planks`, `minecraft:spruce_stairs`, `minecraft:spruce_fence` | Tavolati e parapetti rotti |
| Albero spezzato e sartie | `minecraft:spruce_log`, `minecraft:chain`, `minecraft:white_wool` | Moncone d'albero H=8 e brandelli di vela |
| Scoglio e incrostazioni | `minecraft:mossy_cobblestone`, `minecraft:mossy_stone_bricks`, `minecraft:prismarine` | Scoglio centrale e concrezioni marine |
| Flora e fondale | `minecraft:sand`, `minecraft:gravel`, `minecraft:seagrass`, `minecraft:kelp`, `minecraft:brain_coral_block` | Sedimenti e vegetazione sottomarina |
| Illuminazione debole | `minecraft:sea_lantern`, `minecraft:lantern` | `[waterlogged=true]` lanterna di poppa |
| Accessori e bottino | `minecraft:chest` (x3), `minecraft:barrel` (x5), `minecraft:lectern`, `minecraft:skeleton_skull`, `minecraft:raw_gold_block` | Ricco allestimento esplorabile |
| Guardiani ostili | `minecraft:drowned` (2–3 entità) | Annegati persistenti a presidio |

---

## 4. Bottino (3 Forzieri Dedicati in `bauli.py`)
- **`relitto_tesoro` (`C1`)**: Lingotti d'oro (3–8), smeraldi (3–8), diamanti (1–3), pepite d'oro/ferro, bottiglie d'esperienza, cuore del mare o nautilus.
- **`relitto_provviste` (`C2`)**: Patate/carote, merluzzo, grano, polvere da sparo, pelle, carbone, frecce.
- **`relitto_mappe` (`C3`)**: Bussola, orologio, carta (6–14), libri, penna e calamaio, cannocchiale.
