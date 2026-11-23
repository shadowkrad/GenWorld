# Scheda: palazzo patrizio

Immagini: `concept.jpg` (vista isometrica esterna), `interno.jpg` (spaccato 3D su due livelli e loggiato).
Ingombro consigliato: 13 x 20 (edificio 13 x 13 a 2 piani + piazzetta frontale 13 x 7 con fontana).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA PIANO TERRA — LOGGIATO E ATRIO MONUMENTALE (quota base + 0..base + 4):
Ingombro corpo palazzo: 13 x 13 (dietro alla piazzetta 13 x 7).
  +---+---+---+---+---+---+---+---+---+---+---+---+---+
  | M | M | M | M | M | M | M | M | M | M | M | M | M |  M = muro stone_bricks / smooth_stone
  | M | D | D | . | . | . | . | . | . | . | S | S | M |  D = dispensa/deposito nobiliare (chest + barrel)
  | M | D | D | . | . | . | . | . | . | . | S | S | M |  S = scalone monumentale in pietra (stairs stone_brick)
  | M | . | . | . | . | . | . | . | . | . | . | . | M |  N = fontanella interna a nicchia / statua d'onore
  | M | . | . | . | . | N | N | . | . | . | . | . | M |  P = pilastri loggiato frontale (smooth_stone 2x2)
  | M | . | . | . | . | N | N | . | . | . | . | . | M |  A = arco a tutto sesto (stairs stone_brick half=top)
  | M | M | M | M | d | d | M | M | M | M | M | M | M |  d = portone nobiliare doppio (door dark_oak)
  | . | . | . | . | . | . | . | . | . | . | . | . | . |  L = loggiato coperto aperto
  | P | P | . | A | P | P | . | A | P | P | . | A | P |
  +---+---+---+---+---+---+---+---+---+---+---+---+---+
                      fronte piazzetta (+z)

PIANTA PRIMO PIANO — PIANO NOBILE (quota base + 5..base + 8):
Pareti in calcite con cornici in smooth_sandstone, soffitto a cassettoni.
  - Gran Salone d'Onore (zona centrale e fronte):
    * Pavimento lastricato con grande tappeto cerimoniale rosso (`carpet color=red`);
    * Camino monumentale a parete in pietra squadrata con cappa alta e fuoco da campo protetto;
    * Trono o seggiola d'onore in legno scuro lavorato con tavola delle udienze;
    * Scaffali di libri e tomi antichi (`bookshelf`) e lampadari a sospensione con catene e lanterne.
  - Balconi di rappresentanza: 4 balconcini con porta-finestra (3 sul fronte, 1 sull'angolo destro), parapetto in ferro (`bars iron`) e fioriere lussureggianti.
  - Camera Padronale (ala Ovest):
    * Letto a baldacchino matrimoniale (`bed color=red` con colonnine `fence dark_oak` e cielo di lana/lastre);
    * Cassapanca nobiliare blindata (`ender_chest` o `chest`);
    * Scrittoio privato con leggio (`lectern`) e candele profumate.
  - Arrivo dello scalone monumentale protetto da balaustra in pietra (`wall stone_brick`).
```

## Misure e Quote Geometriche di Dettaglio (Allineate alla lettura indipendente 2026-11-14)
- **Sedime e Inviluppo:** Lotto **13 x 20** a terra (corpo palazzo 13 x 13 + piazzetta antistante profonda 7 blocchi).
- **Piano Terra (Loggiato aperto a 4 arcate):**
  - Quota: da `base` a `base + 4` (altezza utile 4 blocchi, cordolo superiore a `base + 4`).
  - Pilastri: 4 campate frontali su pilastri 2 x 2 in pietra chiara `smooth_stone` o `stone_bricks`.
  - Archi a tutto sesto: con gradini rovesciati `stairs material=stone_brick half=top`.
  - Portone nobiliare: arretrato sotto la campata centrale, doppio battente scuro `door material=dark_oak`.
  - Illuminazione: `lantern hanging=true` appese sotto le volte delle arcate.
- **Piano Nobile (1° Piano):**
  - Quota: da `base + 5` a `base + 8` (altezza 4 blocchi).
  - Muratura: intonaco chiaro `calcite` con fasce decorative crema `sandstone variant=smooth`.
  - Balconi: **4 balconcini separati** (3 sul fronte, 1 sull'angolo/laterale), ciascuno sporgente 1 blocco, con ringhiera in `bars material=iron` e fioriera alla base.
  - Finestre alte: ciascuna affacciata su un balconcino, con persiane laterali scure in `trapdoor material=dark_oak` e arco superiore di gradini d'intonaco.
  - Lanterne: a parete accanto a ciascuna apertura.
- **Cornice e Merlatura Sommitale:**
  - A quota `base + 9`: cornice aggettante con **parapetto a merli** in `wall material=stone_brick` o `stone_bricks` che corona il piano nobile lungo tutto il perimetro.
- **Copertura (Tetto a Padiglione con Sommità Piatta):**
  - Quota falde: da `base + 10` a salire in ardesia scura `stairs material=deepslate_tile`.
  - Sommità: **piatta**, pavimentata con lastre di terracotta arancione `stained_terracotta color=orange` o `smooth_red_sandstone`.
  - Abbaini: **2 abbaini simmetrici in pietra chiara** `stone_bricks` con finestrella in vetro e tettuccio a falde.
  - Comignolo: canna fumaria con `campfire lit=true` protetto per fumo costante.
- **Piazza e Fontana Antistante (Dentro il Lotto):**
  - Posizione fontana: **sull'angolo sinistro** della piazzetta antistante (staccata di 2 blocchi dal fronte del palazzo).
  - Vasca: quadrata 5 x 5 bassa in pietra chiara `stone_bricks` con `water`.
  - Elemento centrale: pilastrino/statua con getto d'acqua.
  - Decorazioni piazza: pavimentazione in lastre di pietra, aiuole fiorite e due alberelli in vaso ai lati dell'ingresso.

| Regione dell'immagine | Blocco universale (nome nel codice) | Nome Java | Note e Misure |
|---|---|---|---|
| Pilastri del loggiato | `smooth_stone` o `stone_bricks` | `minecraft:smooth_stone`, `minecraft:stone_bricks` | pilastri chiari a terra (4 campate) |
| Archi del loggiato | `stairs material=stone_brick half=top` | `minecraft:stone_brick_stairs` | archi a tutto sesto |
| Portone rientrato | `door material=dark_oak` | `minecraft:dark_oak_door` | doppio battente centrale |
| Pareti piano nobile | `calcite` con fasce `sandstone variant=smooth` | `minecraft:calcite`, `minecraft:smooth_sandstone` | intonaco chiaro nobiliare |
| 4 Balconcini separati | parapetto `bars material=iron`, base `slab material=stone_brick` | `minecraft:iron_bars`, `minecraft:stone_brick_slab` | 3 sul fronte + 1 sull'angolo, sporgenza 1 |
| Persiane delle finestre | `trapdoor material=dark_oak` | `minecraft:dark_oak_trapdoor` | persiane scure a lato dei finestroni |
| Fioriere dei balconi | `grass_block` con `poppy` / `dandelion` e botole | `minecraft:poppy`, `minecraft:spruce_trapdoor` | cassette fiorite sui balconcini |
| Merlatura sommitale | `wall material=stone_brick` | `minecraft:stone_brick_wall` | merli di coronamento sul piano nobile |
| Falde tetto padiglione | `stairs material=deepslate_tile` | `minecraft:deepslate_tile_stairs` | tegole ardesia scura |
| Sommità piatta tetto | `stained_terracotta color=orange` o `smooth_red_sandstone` | `minecraft:orange_terracotta` | colmo piatto terracotta arancione |
| Abbaini | pietra `stone_bricks` con `glass_pane` | `minecraft:stone_bricks`, `minecraft:glass_pane` | 2 abbaini frontali in pietra |
| Fontana ad angolo | vasca 5x5 `stone_bricks` con `water` | `minecraft:stone_bricks`, `minecraft:water` | sull'angolo sinistro della piazzetta |
| Pavimento piazza | `stone` e `smooth_stone` | `minecraft:stone`, `minecraft:smooth_stone` | lastricato urbano nobiliare |
| Lanterne | `lantern hanging=true` | `minecraft:lantern` | sotto le arcate e a parete |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): stile monumentale patrizio urbano.
- 2026-11-14: accolta la lettura indipendente di Claude a 2 piani (loggiato aperto + piano nobile), 4 balconcini separati con persiane e fioriere, merlatura di pietra, sommità piatta in terracotta arancione e fontana sull'angolo sinistro.
