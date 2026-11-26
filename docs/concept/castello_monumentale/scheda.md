# Scheda Tecnica v3: Castello Monumentale Regio (Fase 6)

Grandiosa reggia feudale fortificata procedurale (in sostituzione del vecchio template monumentale `.schem`), composta da una cinta bastionata 45x45 con 4 grandi torrioni angolari cilindrici coperti da cuspidi in ardesia, cortile d'onore con chiostro porticato e fontana centrale, e mastio monumentale su 4 piani con salone del trono, grandi camini, vetrate policrome e tesoro della corona.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/monumenti.py` (`pianifica_castello`, `appiana`)
- **Ingombro Pianta Complessivo**: 45 x 45 blocchi (da $x - 22$ a $x + 22$, da $z - 22$ a $z + 22$).
- **Altezza Totale**: 28 blocchi (da quota basamento `base` a vertice cuspidi `base + 27`).
- **Piattaforma di Spianamento**: Zoccolo roccioso appianato con scarpate di raccordo (`appiana`).

---

## 2. Componenti Architettoniche della Reggia

### A. Cinta Bastionata Esterna (45 x 45)
- **Cortina Muraria**: Spessore 3 blocchi, altezza 10 blocchi (`base .. base + 9`) in mattoni di pietra (`stone_bricks`) e mattoni di pietra cesellati.
- **Camminamento di Ronda e Beccatelli**: Quota `base + 9` largo 3 blocchi su mensole aggettanti di scale rovesciate in pietra, protetto da merlatura merlata a dente alterno.
- **Portale d'Onore**: Grande arco a tutto sesto a Sud (luce 5 x 6) con saracinesca in inferriate (`iron_bars`) e battenti in quercia scura.

### B. 4 Grandi Torrioni Angolari Cilindrici (8 x 8)
- **Posizione**: Agli angoli Nord-Ovest, Nord-Est, Sud-Ovest e Sud-Est della cinta.
- **Pianta**: Cilindro di diametro 8 blocchi (raggio 3.8).
- **Fusto**: Pareti in mattoni di pietra alte 18 blocchi (`base .. base + 17`) con feritoie a croce per arcieri.
- **Tetti a Cono**: Cuspidi coniche rastremate da quota `base + 18` a `base + 24` in tegole d'ardesia (`deepslate_tiles`), coronate da stendardi e pennacchi.

### C. Cortile d'Onore e Chiostro
- **Pavimentazione**: Selciato nobiliare in mattoni di pietra levigata e ciottoli muschiosi a quota `base`.
- **Porticato ad Arcate**: Chiostro perimetrale lungo le ali del cortile con colonne binate in mattoni e archi a crociera.
- **Fontana Monumentale**: Vasca centrale ottagonale in pietra levigata con getto d'acqua continuo e lanterne sui bordi.

### D. Mastio Palatino Centrale (19 x 19)
- **Ingombro Mastio**: 19 x 19 blocchi centrato nel cortile, altezza 26 blocchi (`base .. base + 25`):
  - **Piano Terra (Quota +1)**: Atrio d'armi con pavimento a scacchi in calcite e ardesia, rastrelliere per armature e scale monumentali d'accesso.
  - **Piano Nobile (Quota +7)**: Grande Salone del Trono, con trono in quarzo e blocchi d'oro, tappeto cerimoniale rosso, lampadario in ferro battuto con lanterne e maestoso camino a parete.
  - **Piano Reale (Quota +13)**: Appartamenti principeschi con letto a baldacchino, librerie, leggio, e cassaforte dei forzieri della corona.
  - **Terrazza e Cuspide di Vetta (Quota +19..+26)**: Tetto a 4 falde in tegole d'ardesia con abbaini panoramici e torre dell'orologio/campanile.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Regia | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Murature portanti e fusti torri | `mattoni` | `minecraft:stone_bricks` | Muratura principale |
| Dettagli e cornici ornamentali | `mattoni_s` | `minecraft:chiseled_stone_bricks` | Cantonali e marcapiani |
| Coperture a cono e tetto mastio | `tegole_ardesia` | `minecraft:deepslate_tiles` / `deepslate_tile_stairs` | Tetti monumentali scuri |
| Basamento atrio | `ardesia_lucida`, `calcite` | `minecraft:polished_deepslate`, `minecraft:calcite` | Mosaico a scacchi nobile |
| Saracinesca portale | `inferriata` | `minecraft:iron_bars` | Grata metallica difensiva |
| Trono monumentale | `quarzo`, `oro` | `minecraft:smooth_quartz_stairs`, `minecraft:gold_block` | Seduta regale |
| Passatoia d'onore | `tappeto` | `minecraft:red_carpet` | Asse cerimoniale del trono |
| Illuminazione di palazzo | `lanterna_app`, `catena` | `minecraft:lantern`, `minecraft:chain` | Lampadari sospesi e lanterne del chiostro |
| Forzieri e Tesoro Regio | `forziere`, `oro`, `smeraldo` | `minecraft:chest`, `minecraft:gold_block`, `minecraft:emerald_block` | 2 forzieri e cataste nel caveau del 3° livello |
| Arredi Atrio, Salone e Alloggi | `manichino`, `fuoco`, `letto`, `libreria`, `leggio`, `campana` | `minecraft:armor_stand`, `minecraft:campfire`, `minecraft:red_bed`, `minecraft:bookshelf`, `minecraft:lectern`, `minecraft:bell` | Atrio (q.+1), camino trono (q.+7), camera reale (q.+13), campanile |
| Fontana e Giardino Chiostro | `acqua`, `roseto` | `minecraft:water`, `minecraft:rose_bush` | Fontana ottagonale centrale e aiuole della corte |

---

## 4. Bottino e Ricompense Reali
- **Tabella Loot**: `reggia_tesoro` (o `castello`)
- **Contenuto tipico**: Diamanti (4-12), smeraldi (8-24), blocchi d'oro, mela d'oro incantata, armature complete di diamante incantate, armi nobili e corone dorate.
