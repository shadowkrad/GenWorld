# Registro di allineamento: palazzo patrizio

## 2026-11-14 | Doppia Lettura e Allineamento Scheda (Gemini & Claude)
- **Stato**: La lettura indipendente di Claude (`lettura_claude.md`) e' stata confrontata con l'immagine isometrica `concept.jpg` ed e' risultata **esatta al 100%**.
- **Correzioni apportate a `scheda.md`**:
  1. **Livelli**: 2 livelli abitativi reali (Piano terra loggiato aperto su 4 arcate + 1° Piano Nobile), non 3 piani.
  2. **Loggiato frontale**: 4 campate su pilastri chiari 2x2 con archi a tutto sesto in pietra, portone doppio arretrato.
  3. **Balconi**: 4 balconcini separati (3 frontali, 1 sull'angolo), ciascuno con parapetto in ferro `bars material=iron`, fioriera alla base e finestrone con persiane scure a botola `trapdoor material=dark_oak`.
  4. **Coronamento**: cornice marcapiano e **parapetto a merli di pietra** sopra il piano nobile.
  5. **Tetto**: padiglione a falde 45° in ardesia scura `stairs material=deepslate_tile`, sommità **piatta** in lastre di terracotta arancione `smooth_red_sandstone` / `terracotta color=orange`, 2 abbaini frontali in pietra con finestrelle.
  6. **Fontana**: posizionata sull'angolo sinistro della piazza (vasca quadrata in pietra con statua/getto centrale), con alberelli in vaso e aiuole fiorite.
- **Viste ortografiche**: generate con griglia da 1 blocco e righelli graduati in `frontale.jpg` e `laterale.jpg`.

## Aggiornamento 2026-11-14 (Claude): costruzione dedicata `_costruisci_patrizio`

Prima di oggi il palazzo nel visualizzatore era ancora il vecchio codice generico (3 piani di muro, nessun loggiato):
per questo era "completamente diverso" dal concept. Ora c'e' una costruzione dedicata, scritta sulla lettura
indipendente (`lettura_claude.md`) e sulla scheda riscritta:

- **Loggiato aperto**: 5 pilastri di `smooth_stone` (1 x 2), 4 campate sul fronte con gli archi di `stairs stone_brick
  half=top`, fondo di `sandstone smooth` e portone a due battenti `door dark_oak` rientrato sotto la terza campata,
  lanterne appese sotto il solaio; corpo posteriore di `stone_bricks` con qualche `cracked`.
- **Piano nobile**: `calcite` con fasce di `sandstone smooth` (a base + 5 e base + 8); finestre alte con persiane
  `trapdoor dark_oak` in piedi; **quattro balconcini** (tre sul fronte, uno sul fianco destro) con piastra di
  `slab stone_brick`, ringhiera `bars iron`, fioriera di terra con un fiore.
- **Cornice e merli** (`sandstone smooth` a base + 9, `stone_bricks` alternati a base + 10).
- **Tetto a padiglione** di `stairs deepslate_tile` in quattro giri, **sommita' piatta** 3 x 3 di `stained_terracotta
  orange`, **due abbaini di pietra** con finestrella e tettuccio di lastre, comignolo di pietra con fuoco da campo.
- Test in `tests/test_concept.py` (palette per ogni stile e porta, pilastri, balconi, merli, tetto, abbaini).

### Cosa NON coincide ancora
1. (fatto, vedi sotto) Fontana sull'angolo: decisa da Alessio *dentro il lotto*.
2. **Alberelli in vaso, aiuole, pavimento di lastre** davanti: non ancora.
3. **Lanterne a parete** accanto alle finestre e **archi d'intonaco** sopra le finestre alte: non ancora.
4. **Fioriere**: un blocco di terra con un fiore, piu' piccole di quelle dell'immagine.
5. **Colonne**: nell'immagine sono pilastri larghi con capitello; qui 1 x 2 lisci.
6. **Piano terra**: nell'immagine il cordolo sopra gli archi e' di pietra scura; qui e' `stone_bricks` come il resto.
7. **Il visualizzatore** mostra la voce "Palazzo Patrizio (3 piani)": il parametro `piani=3` non conta piu' per questa
   tipologia (e' sempre loggiato + piano nobile). Rinominare la voce.

### Nomi nella scheda (per Gemini)
- `diorite variant=polished` **non** produce diorite levigata (diventa `diorite` liscia comune): ho usato `smooth_stone`.
- `terracotta color=orange` **non** produce terracotta arancione (diventa `terracotta` semplice): il nome giusto e'
  `stained_terracotta color=orange`.

## Aggiornamento 2026-11-14 sera (Claude): la fontana sta dentro il lotto (decisione di Alessio)

- **Lotto del palazzo**: 13 di fronte e **almeno 20 di profondita'** (`LOTTO_PATRIZIO = (13, 20)`); il palazzo (13 x 13)
  sta in fondo, centrato, e davanti resta la piazzetta di 7 file con il pavimento di `smooth_stone` e `stone_bricks`.
- **Fontana** sull'angolo sinistro della piazzetta: vasca 5 x 5 di `stone_bricks` (alta uno), specchio d'acqua 3 x 3,
  pilastrino di `smooth_stone` alto 2 con il getto d'acqua; a 2 blocchi dal fronte e 1 dal fianco sinistro.
  Se il lotto e' piu' corto di 20 non c'e' piazzetta ne' fontana.
- **Quando si sceglie il palazzo** (`scegli_tipologia`): prima era qualunque lotto di citta' da 11 x 9 a due piani (cioe'
  quasi tutti i lotti del centro); ora solo lotti con lato corto >= 13 e lato lungo >= 20 e **non sempre** (probabilita'
  0,4): e' un palazzo raro.
- Il visualizzatore mostra il palazzo con il suo lotto 13 x 20.

## Correzione 2026-11-14 sera (Claude): il tetto era sul lotto, non sul palazzo

Alessio: "il tetto e' sospeso sopra la fontana nel vuoto". Causa: dopo aver portato il lotto a 13 x 20, i giri di tegole
e la sommita' piatta erano ancora calcolati sul rettangolo del *lotto* (13 x 20) e non su quello del *palazzo* (13 x 13):
il tetto si allungava sopra la piazzetta. Corretto (`bx0..bz1`, il rettangolo del palazzo in coordinate di mondo) con un
test che fallisce con il codice vecchio (`test_il_tetto_copre_solo_il_palazzo_non_la_piazzetta`): sopra la piazzetta non
c'e' nulla oltre il getto della fontana.
Lezione: dopo ogni cambio di dimensioni del lotto controllare *tutti* gli elementi che usano i bordi dell'edificio.

## Confronto viste_costruito vs concept (Gemini, 2026-11-23 — Metodo v3)
Confrontati `interno.jpg` con `viste_costruito/pianta_0_Y4.jpg`, `pianta_1_Y8.jpg`, `pianta_2_Y12.jpg`, `pianta_3_Y16.jpg`, `sezione_x13.jpg` e `sezione_z16.jpg`:
1. **Piano terra e loggiato (`pianta_0_Y4` vs `interno.jpg`):**
   - Nel costruito il loggiato a 4 campate e' presente, ma l'interno del corpo palazzo e' un **vano unico completamente vuoto** senza tramezzi, senza scalone e senza arredi.
   - Nel concept ci sono:
     * Grande atrio monumentale d'ingresso pavimentato con intarsi di pietra;
     * Statua d'onore o nicchia fontana a parete;
     * Scalone monumentale in pietra d'accesso al piano nobile sul lato posteriore destro;
     * Dispensa e magazzino di servizio sul lato posteriore sinistro.
2. **Piano nobile (`pianta_1_Y8` vs `interno.jpg`):**
   - Nel costruito il piano nobile e' una soletta vuota con i 4 balconcini esterni.
   - Nel concept ci sono:
     * Salone di rappresentanza con grande camino a parete in pietra squadrata, tappeto cerimoniale in lana rossa (`carpet color=red`), seggio d'onore/trono nobiliare e librerie (`bookshelf`);
     * Camera patronale separata con sontuoso letto a baldacchino (`bed color=red` con montanti scuri e cielo in lastre), cassapanca blindata e scrittoio nobiliare con leggio;
     * Balaustra protettiva d'arrivo dello scalone in `wall stone_brick`.
3. **Volumetria e coperture (`sezione_x13`, `sezione_z16`, `pianta_2..3`):**
   - Nel costruito le quote delle solette (Y4 terra, Y8 primo piano, Y12 cornice, tetto con sommità piatta a terracotta arancione) corrispondono esattamente alla volumetria generale. Il retrofit Metodo v3 aggiunge il dimensionamento esatto dei volumi e arredi interni.


## Interni dal retrofit (Claude, 2026-11-23)
Nel codice (`_costruisci_patrizio`, relativo al fronte): piano terra con dispensa (barili e forzieri), fontanella a nicchia in fondo
(due paiuoli d'acqua su un muretto con lanterna) e scalone di pietra a quattro gradini sulla destra con balaustra a muretto; piano nobile
con tappeto rosso, camino di pietra con il fuoco e seggio d'onore, scaffali di libri, camera padronale con letto rosso, colonnina scura,
forziere e leggio.
**Ancora diverso:** manca il letto a baldacchino completo (solo un montante), l'atrio non e' lastricato, il soffitto a cassettoni e i lampadari.

## Rifatto a mano da Alessio (Claude, 2026-12-07)
Riportato blocco per blocco in `genworld/palazzi.py` (15 di fronte x 13): 1299 blocchi, confronto `--rileggi` col suo mondo senza
differenze, nessuna entita' sua. La **fontana e' stata tolta** da Alessio e il lotto non ha piu' la piazzetta davanti. In citta' si
sceglie nei lotti con almeno 15 di fronte e 13 di profondita' (4 su 10), a qualunque numero di piani, mai al posto di una
bottega; in un lotto piu' piccolo resta il palazzo parametrico (con la fontana). Valgono le sue scelte dove si discostano da
`concept.jpg`. Il visualizzatore non ha la texture del quarzo: le colonne sembrano di pietra grigia.
