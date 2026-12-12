# Scheda Tecnica Metodo v3: La Casa del Fornaio (`fornaio`)

Immagini contrattuali: `concept.jpg` (isometrica esterna 3/4), `interno.jpg` (spaccato 1:1 su due livelli), `frontale.jpg` (prospetto su strada) e `laterale.jpg` (prospetto destro lato forno e legnaia).
Ingombro totale nel lotto: **11 di fronte × 10 di profondità** (`x = 0..10`, `z = 0..9`), **2 piani** + sottotetto a capanna (**H = 11** al colmo del tetto, **H = 13** al comignolo in mattoni). Tutto — scalino, banco col tendalino, covoni, legnaia e forno a cupola — resta **interamente dentro l'ingombro `11 × 10`**, con la facciata principale rivolta verso la strada (`z = 9`, Sud).
Palette: **canonica unica (`concept_fornaio`) = quella dell'immagine**, 100% blocchi vanilla costruibili (nessun elemento non-vanilla).

## 1. Decisioni di Posizionamento nel Mondo
- **Insediamenti**: compare **sia nelle città** (lotti su strada `>= 11 × 10`, tipicamente 1 per quartiere/città) **sia nei villaggi medio-grandi** (1 lotto dedicato `11 × 10` / `12 × 12` affacciato sulla via principale o piazzetta, come fucina e locanda).
- **Variante**: **unica variante canonica** a graticcio medievale, pietra e forno in mattoni rossi (`bricks`), senza sostituzione automatica dei materiali per bioma.
- **Mestiere del villico**: in Minecraft il pane, i biscotti e le torte sono venduti dal villico contadino (`farmer`), il cui blocco di lavoro è il **`composter`**, collocato nella dispensa del laboratorio al piano terra.

## 2. Pianta Quotata e Articolazione Volumetrica (`11 × 10`)

Coordinate locali con `x = 0..10` (fronte `11`, da sinistra a destra guardando la facciata) e `z = 0..9` (profondità `10`, con `z = 0` retro Nord e `z = 9` filo strada Sud):

```text
PIANO TERRA (y + 1 .. y + 4) — Bottega, Forno a cupola e Legnaia
z=0  [T][M][M][M][M][M][M][T] [B][B][B]   <- Retro: muro pietra + spalla forno
z=1  [M][D][C][B][.][S][K][M] [B][O][B]   <- D=dispensa/baule, C=composter, S=2x smoker, K=furnace, O=camera forno
z=2  [M][A][.][.][.][.][K][M] [B][O][M_f] <- A=water_cauldron, M_f=bocca ardente esterna (smoker acceso)
z=3  [M][L][.][I][I][.][.][M] [B][B][B]   <- L=scala/ladder 2° piano, I=tavolo impasto (crafting_table + lastra + cake)
z=4  [M][L][.][.][.][.][.][M] [.][.][.]
z=5  [M][.][.][.][.][.][.][T] [P][W][P]   <- Inizio tettoia legnaia (x=8..10, z=5..8)
z=6  [T][M][P_i][M][V][V][V][T] [W][W][P] <- P_i=porta abete incassata (x=2), V=vetrina aperta sul banco (x=4..6)
z=7  [.][G][G][.][E][E][E][H] [W][W][P]   <- G=gradino pietra, E=banco esterno con 2x cake sotto tendalino, W=catasta spruce_log
z=8  [.][.][.][F][T_a][T_a][F][H] [P][.][P] <- F=pali spruce_fence tendalino arancio/bianco, H=hay_block + barrel
z=9  [.][.][.][.][.][.][.][B_r][.][.][.]  <- Filo strada: ciottoli/ghiaia, B_r=barrel/hay_block dentro il lotto
     x=0 1  2  3  4  5  6  7   8  9 10
```

### Dettaglio dei tre corpi nell'ingombro `11 × 10`
1. **Corpo Principale — Bottega al Piano Terra (`x = 0..7`, `z = 0..6`, `y + 1 .. y + 4`)**:
   - Muratura in `stone_bricks` miscelati a `cobblestone` con pilastri angolari verticali in `log material=spruce axis=y`.
   - **Ingresso (`x = 1..3`, `z = 6..7`)**: porta `door material=spruce` incassata di 1 blocco con gradino esterno in `stairs material=stone_brick` e `lantern` appesa.
   - **Vetrina, Banco del Pane e Tendalino (`x = 3..7`, `z = 6..8`)**: ampia apertura sul laboratorio con bancone esterno in `slab material=spruce` / `trapdoor material=spruce` su cui poggiano **`2` torte vanilla (`cake`)**; sopra, a quota `y + 4`, **tendalino inclinato a strisce alternate** in `wool color=orange` e `wool color=white` retto da `2` montanti in `fence material=spruce`. Accanto al montante destro (`x = 7`, `z = 7..9`): **`2` covoni di grano (`hay_block`)** e **`1` barile di farina (`barrel`)**.
2. **Annesso Laterale Destro — Forno a Cupola, Canna Fumaria e Legnaia (`x = 8..10`, `z = 0..8`)**:
   - **Forno esterno in mattoni a gradoni (`x = 8..10`, `z = 0..3`, `y + 1 .. y + 5`)**: corpo bombato in `brick_block` (`minecraft:bricks`), `stairs material=brick` e `slab material=brick`, con bocca ardente visibile sul fianco destro (`smoker lit=true` / `furnace lit=true`).
   - **Alta canna fumaria (`x = 8..9`, `z = 1..2`, sale fino a `y + 13`)**: fusto verticale in `brick_block` che attraversa la falda destra del tetto e termina con un comignolo di `campfire` fumante schermato su 4 lati da `trapdoor material=spruce` chiuse in verticale.
   - **Legnaia coperta (`x = 8..10`, `z = 5..8`, `y + 1 .. y + 4`)**: tettoia inclinata in `stairs material=spruce` / `slab material=spruce` su montanti `fence material=spruce`, con catasta ordinata di ceppi d'abete orizzontali (`log material=spruce axis=z`).
3. **Secondo Piano a Graticcio e Tetto a Capanna (`x = 0..7`, `z = 0..7`, `y + 5 .. y + 11`)**:
   - **Aggetto anteriore sinistro (`x = 0..3`, `z = 0..7`)** con timpano secondario frontale che sporge di `1` blocco sopra il portoncino d'ingresso (`z = 7`), mentre la campata sopra il tendalino resta a filo `z = 6` con **fioriera sottofinestra** (`grass_block` fasciato da `trapdoor material=spruce` con `2` papaveri `plant plant_type=poppy`).
   - **Muratura a graticcio**: telaio di travi `log material=spruce` con specchiature d'intonaco chiaro in `calcite` e `terracotta color=white` (`minecraft:white_terracotta`), finestre `glass_pane` con scuri aperti `trapdoor material=spruce`.
   - **Tetto incrociato**: falda principale Est-Ovest + timpano d'innesto frontale a sinistra in `stairs material=spruce`, bordati lungo tutte le gronde e il colmo da `stairs material=dark_oak` / `slab material=dark_oak`.

## 3. Allestimento Interno (`interno.jpg`)
- **Piano Terra — Laboratorio del Fornaio (`y + 1 .. y + 4`)**:
  - Pavimento rustico in `stone_bricks` e `planks material=oak`.
  - Parete destra del fuoco (`x = 6..7`, addossata al forno in mattoni): paramento interno in `brick_block` con **`2` `smoker`** e **`1` `furnace`** per la panificazione.
  - Centro stanza: **banco da impasto** (`crafting_table` affiancato da `slab material=smooth_stone` con sopra una `cake`).
  - Angolo dispensa e lavoro: **`composter`** (posto di lavoro del villico), barili di farina (`barrel`), covone `hay_block`, `cauldron` con acqua, `chest` delle provviste, `lantern` sospesa e rampa/scala (`stairs material=spruce` o `ladder`) per salire all'alloggio.
- **Secondo Piano — Alloggio del Fornaio (`y + 5 .. y + 8`)**:
  - Solai in `planks material=spruce`, camera calda con **`2` letti** (`bed color=red` o `bed color=orange`), libreria `bookshelf`, baule `chest`, tappeto `carpet color=orange` / `carpet color=white` e tavolino con `lantern`.

## 4. Tabella Universale dei Materiali (Minecraft Java 1.20.4+)

| Regione / Elemento | Blocco universale (codice) | ID Java 1.20.4 | Note |
|---|---|---|---|
| Muratura piano terra e soglia | `stone_bricks`, `cobblestone`, `stairs material=stone_brick` | `minecraft:stone_bricks`, `minecraft:cobblestone`, `minecraft:stone_brick_stairs` | Zoccolo e bottega al piano terra |
| Forno a cupola e camino | `brick_block`, `stairs material=brick`, `slab material=brick`, `campfire` | `minecraft:bricks`, `minecraft:brick_stairs`, `minecraft:brick_slab`, `minecraft:campfire` | Cupola esterna, cappa interna e comignolo fumante |
| Telaio a graticcio e legnaia | `log material=spruce` (`axis=y`, `axis=x`, `axis=z`) | `minecraft:spruce_log` | Montanti, travi orizzontali e catasta di legna |
| Intonaco chiaro 2° piano | `calcite`, `terracotta color=white` | `minecraft:calcite`, `minecraft:white_terracotta` | Tamponature chiare tra i travetti d'abete |
| Tetto a capanna e bordature | `stairs material=spruce`, `slab material=spruce`, `stairs material=dark_oak`, `slab material=dark_oak` | `minecraft:spruce_stairs`, `minecraft:spruce_slab`, `minecraft:dark_oak_stairs`, `minecraft:dark_oak_slab` | Falde d'abete con cornice in quercia scura e tettoia legnaia |
| Tendalino della panetteria | `wool color=orange`, `wool color=white`, `fence material=spruce` | `minecraft:orange_wool`, `minecraft:white_wool`, `minecraft:spruce_fence` | Tenda a strisce sopra il banco vendita |
| Infissi, banco, fioriera | `door material=spruce`, `trapdoor material=spruce`, `glass_pane`, `grass_block`, `plant plant_type=poppy` | `minecraft:spruce_door`, `minecraft:spruce_trapdoor`, `minecraft:glass_pane`, `minecraft:grass_block`, `minecraft:poppy` | Porta, scuri, mensola esterna e fioriera |
| Prodotti esposti e sacchi/farina | `cake`, `hay_block`, `barrel` | `minecraft:cake`, `minecraft:hay_block`, `minecraft:barrel` | Dolci/pane esposti sul banco, grano e barili di farina |
| Attrezzatura interna forno | `smoker`, `furnace`, `crafting_table`, `slab material=smooth_stone`, `composter`, `cauldron`, `chest` | `minecraft:smoker`, `minecraft:furnace`, `minecraft:crafting_table`, `minecraft:smooth_stone_slab`, `minecraft:composter`, `minecraft:water_cauldron`, `minecraft:chest` | Forni, banco impasto, stazione villico e dispensa |
| Camera 2° piano e luci | `planks material=spruce`, `planks material=oak`, `bed color=orange`, `bookshelf`, `carpet color=orange`, `ladder`, `lantern` | `minecraft:spruce_planks`, `minecraft:oak_planks`, `minecraft:orange_bed`, `minecraft:bookshelf`, `minecraft:orange_carpet`, `minecraft:ladder`, `minecraft:lantern` | Solai, zona notte (2 letti arancio) e illuminazione |
