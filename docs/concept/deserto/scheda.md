# Scheda Tecnica Metodo v3: Dimora del Deserto — Riad / Casbah Arabo-Moresco

Immagini di riferimento: `concept.jpg` (vista isometrica esterna 3/4) e `interno.jpg` (spaccato 1:1 degli interni su due livelli e della corte).
Ingombro raccomandato: **14 × 12** blocchi, altezza massima **H = 11** al pinnacolo della torretta del vento (*Badgir*); per lotti piccoli (`< 14 × 12`) si può mantenere la variante compatta parametrica, analogamente a `baita`, `locanda` e `graticcio`.
Palette: **canonica = quella dell'immagine** (arenaria chiara, mattoni di fango caldi, travi scure d'abete sporgenti, dettagli in terracotta turchese; **eliminato** il vecchio tendone rosso-giallo).

## 1. Descrizione Architettonica e Articolazione dei Volumi
Dimora desertica articolata a **L** attorno a un **cortiletto murato ombreggiato (Riad)**, ispirata alle *Casbah* maghrebine e alle case con torre del vento (*Badgir*):
1. **Ala Ovest — Sala Principale del Riad (`8 × 12`, `x = 0..7`, `z = 0..11`, `H = 5` + merlatura a `y + 6`)**:
   - **Zoccolo basamentale (`y + 1`)**: corso continuo in mattoni di fango (`mud_bricks`) che radica l'edificio sulla sabbia.
   - **Muratura (`y + 2 .. y + 4`)**: pareti in `smooth_sandstone` con cantonali in `cut_sandstone` e fascia marcapiano superiore in `sandstone` / `chiseled_sandstone`.
   - **Travi lignee sporgenti**: teste di travi scure (`log material=spruce` o `log material=dark_oak`) che sporgono di `1 blocco` fuori dal filo facciata a quota `y + 4`.
   - **Aperture moresche**: ingresso secondario/principale ad arco ribassato (`stairs material=sandstone` capovolte) con porta `door material=spruce`, affiancato da finestre ad arco moresco chiuse da griglie *mashrabiya* in `trapdoor material=spruce`.
   - **Terrazza anteriore e Pergola in legno (`8 × 6`, pavimento a `y + 5`)**: parapetto merlato in `sandstone` / `slab material=sandstone` (`y + 6`) e **pergola d'ombra traforata** (`4 × 4`, alta `2` blocchi) in `fence material=spruce` e copertura a graticcio di `trapdoor material=spruce` (senza lane rosse/gialle), arredata con tappeto `carpet color=cyan`, vaso decorato (`decorated_pot`) e `lantern` sospesa.
2. **Torretta del Vento / *Badgir* (`6 × 6`, `x = 1..6`, `z = 0..5`, `2° piano` da `y + 5` a `y + 11`)**:
   - Si innesta sul retro dell'ala Ovest salendo fino a quota `y + 8`, con feritoie verticali di captazione della brezza su tutti i lati (`sandstone_wall` / `fence material=spruce` incassate tra lesene d'arenaria) e posatoi/travi in legno scuro sporgenti agli angoli.
   - **Cupoletta a gradoni (`y + 9 .. y + 11`)**: copertura piramidale ribassata in `stairs material=spruce` / `slab material=spruce` su cornice `smooth_sandstone_slab`, coronata al vertice da `1` blocco di `terracotta color=cyan` (`minecraft:cyan_terracotta`) e pinnacolo in `wall material=sandstone` (`minecraft:sandstone_wall`).
3. **Ala Bassa Est — Cucina e Dispensa (`6 × 6`, `x = 8..13`, `z = 0..5`, `H = 4`)**:
   - Volume più basso costruito interamente in `mud_bricks` con fila di travi scure `log material=spruce` sporgenti sotto il cordolo sommitale in `smooth_sandstone` (`y + 4`).
   - Sul fronte verso il cortile si appoggia un **portico a 2 archi** in `sandstone` / `stairs material=sandstone` e una **rampa esterna di `stairs material=sandstone`** larga `2` blocchi che sale dal cortile alle terrazze superiori.
4. **Cortiletto Murato del Riad (`6 × 6`, `x = 8..13`, `z = 6..11`)**:
   - Cinta perimetrale alta `2` blocchi in `mud_bricks` coronata da `slab material=smooth_sandstone`, interrotta sul fronte da un **portale d'ingresso ad arco moresco** (`stairs material=sandstone` e `cut_sandstone`).
   - Pavimentazione fresca in `smooth_sandstone` con **vasca/fontana quadrata incassata `3 × 3`** al centro (`stairs material=sandstone` perimetrali, `water` e colonnina centrale d'arenaria), vasi con cactus (`potted_cactus`), cespugli fioriti (`flowering_azalea` / vasi) e anfore.

## 2. Spaccato Interno su Due Livelli (`interno.jpg`)
1. **Sala del Riad al Piano Terra (Ala Ovest)**:
   - Pavimento in `smooth_sandstone` con tappeto/mosaico geometrico centrale (`glazed_terracotta color=cyan` / `carpet color=cyan` e `carpet color=orange`).
   - Alcova ad arco con letto turchese (`bed color=cyan`), libreria `bookshelf`, leggio `lectern`, `2` forzieri `chest`, anfora `decorated_pot`, `lantern` a parete e `ladder` di salita alla terrazza e alla torretta.
2. **Camera Ventilata nella Torretta *Badgir* (2° Piano)**:
   - Loggia fresca sotto le feritoie del vento con tappeto `carpet color=cyan`, `2` forzieri `chest` e `lantern` posata.
3. **Ala Cucina e Dispensa (Ala Est in `mud_bricks`)**:
   - Zona cottura e provviste con `smoker`, `furnace`, `crafting_table`, `cauldron` d'acqua e catasta di `barrel`.

## 3. Tabella Universale dei Materiali (Minecraft Java 1.20.4)

| Regione / Elemento | Blocco universale (codice) | ID Java 1.20.4 | Ruolo |
|---|---|---|---|
| Pareti principali, archi e merli | `sandstone variant=smooth`, `sandstone variant=cut`, `sandstone variant=chiseled`, `stairs material=sandstone`, `slab material=sandstone` | `minecraft:smooth_sandstone`, `minecraft:cut_sandstone`, `minecraft:chiseled_sandstone`, `minecraft:sandstone_stairs`, `minecraft:sandstone_slab` | Muratura chiara, archi moreschi, scalinata esterna e parapetti |
| Zoccolo, ala Est e muro corte | `mud_bricks`, `stairs material=mud_brick`, `slab material=mud_brick` | `minecraft:mud_bricks`, `minecraft:mud_brick_stairs`, `minecraft:mud_brick_slab` | Basamento caldo in mattoni di fango, ala bassa e cinta del Riad |
| Travi sporgenti, pergola e cupola | `log material=spruce`, `fence material=spruce`, `trapdoor material=spruce`, `stairs material=spruce`, `slab material=spruce`, `door material=spruce` | `minecraft:spruce_log`, `minecraft:spruce_fence`, `minecraft:spruce_trapdoor`, `minecraft:spruce_stairs`, `minecraft:spruce_slab`, `minecraft:spruce_door` | Teste di travi *Casbah*, griglie *mashrabiya*, pergola d'ombra e tetto della torretta |
| Pinnacolo e accenti cromatici | `terracotta color=cyan`, `wall material=sandstone`, `glazed_terracotta color=cyan`, `carpet color=cyan` | `minecraft:cyan_terracotta`, `minecraft:sandstone_wall`, `minecraft:cyan_glazed_terracotta`, `minecraft:cyan_carpet` | Cupolino turchese del *Badgir*, mosaico interno e tappeti freschi |
| Fontana e verde della corte | `water`, `decorated_pot`, `flower_pot plant=cactus`, `flowering_azalea` | `minecraft:water`, `minecraft:decorated_pot`, `minecraft:potted_cactus`, `minecraft:flowering_azalea` | Vasca d'acqua centrale del Riad, anfore e piante da oasi |
| Arredi interni e illuminazione | `bed color=cyan`, `bookshelf`, `lectern`, `chest`, `barrel`, `smoker`, `furnace`, `crafting_table`, `cauldron`, `ladder`, `lantern` | `minecraft:cyan_bed`, `minecraft:bookshelf`, `minecraft:lectern`, `minecraft:chest`, `minecraft:barrel`, `minecraft:smoker`, `minecraft:furnace`, `minecraft:crafting_table`, `minecraft:water_cauldron`, `minecraft:ladder`, `minecraft:lantern` | Sala Riad, studio nel *Badgir* e cucina nell'ala Est |

## 4. Storico Decisioni
- **2026-11-13 / 2026-11-18**: prima versione compatta `9 × 10` a cubo singolo con baldacchino rosso-giallo (`_terrazza_deserto`).
- **2026-12-06 (richiesta di Alessio)**: scartato il vecchio cubo col tendone rosso-giallo e riprogettata da zero la dimora del deserto come **Riad / Casbah arabo-moresco `14 × 12`** su volumi sfalsati (`mud_bricks` + `smooth_sandstone`), travi in abete sporgenti, pergola lignea traforata, torretta del vento (*Badgir*) con pinnacolo turchese e cortiletto murato con fontana.
