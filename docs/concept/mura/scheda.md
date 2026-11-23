# Scheda Tecnica v3: Mura Urbane e Fortificazioni Cittadine (Fase 5)

Sistema completo delle fortificazioni difensive per le città murate di GenWorld: cortina muraria, camminamento di ronda merlato, scalinate e pioli d'accesso, portali monumentali (varchi), ponti carrabili sul fossato, torrette d'interasse 4x4 e grandi torrioni di guardia 5x5 con tetti a cuspide.

---

## 1. Dati Generali e Parametri Ingegneristici
- **Codici generatori**: `genworld/citta.py` (`_mura`, `_scale`, `_pioli`, `_porte_esterne`), `genworld/motore.py` (`_varco_canon`, `_ponte_canon`, `_torre_canon`, `_torre_piccola_canon`, `_posa_torri_guardia`, `_posa_ponti_porta`)
- **Spessore della Cortina Muraria**: 3 blocchi lineari (`SPESSORE_MURA = 3`).
- **Altezza della Cortina**: 7 blocchi netti (`ALTEZZA_MURA = 7`).
- **Camminamento di Ronda**: Solaio continuo calpestabile a quota `base + 7` largo 3 blocchi.
- **Coronamento Difensivo**:
  - Tratti rettilinei: merli a dente alterno (un merlo pieno ogni 2 blocchi) in mattoni di pietra.
  - Tratti curvi/diagonali: parapetto continuo in muretti di mattoni di pietra (`stone_brick_wall`).
- **Accessi al Camminamento**:
  - Scalinate monumentali in pietra di 7 gradini disposte aderenti alla parete interna della cinta (`LUNGHEZZA_SCALA = 7`).
  - Scale a pioli verticali (`ladder`) a tutta altezza (da `base` a `base + 7`).

---

## 2. Componenti Architettoniche delle Mura

### A. Portale Monumentale (Varco Luce 3x4 con Arco)
- **Ingombro Pianta**: 5 blocchi di larghezza trasversale x 3 blocchi di spessore lungo la gola della cinta.
- **Quota e Luce**:
  - Varco carrabile centrale largo 3 blocchi (asse $b \in [-1, 1]$) alto fino a 3 blocchi ad aria.
  - Arco d'intradosso a quota `dy = 3` e `dy = 4` con scale rovesciate in mattoni di pietra.
  - Pilastri d'imposta scavati a nicchia: setto centrale resistente con basamento in pietra liscia (`smooth_stone`) a `dy = 0`.
- **Chiusura e Serramenti**:
  - Fronte interno verso la città: porta a due ante in legno d'abete (`spruce_door`) al centro (`b = 0, dy = 0..1`), affiancata da pannellature di botole d'abete aperte (`spruce_trapdoor`).
- **Allestimento Esterno**:
  - Lanterna a sospensione (`lantern`) appesa a `b = 0, dy = 3`.
  - Mola da taglio e affilatura (`grindstone`) agganciata al soffitto esterno a `b = 0, dy = 4`.
  - Parapetto sommitale di vedetta in lastre di pietra (`stone_brick_slab`) a quota `dy = 7`.

### B. Ponte Fisso/Levatoio sul Fossato
- **Ingombro Pianta**: Lunghezza 5 blocchi (da $a = -7$ a $a = -3$ davanti al portale), larghezza 3 blocchi ($b \in [-1, 1]$).
- **Attraversamento**: Scavalca il fossato perimetrale della città (largo 3 blocchi, profondo 3) raccordando la porta con la strada di campagna.
- **Impalcato Carrabile**:
  - Testate d'attacco alle rive con gradini/scale di quercia scura (`dark_oak_stairs`) a `dy = 0`.
  - Campata centrale a doppio livello di lastre di quercia scura (`dark_oak_slab`) a `dy = 0` (top) e `dy = 1` (bottom).
- **Parapetti Laterali**:
  - Bordi protetti a $b = \pm 2$ con lastre doppie di mattoni di pietra a `dy = 1` e scale di pietra alle estremità.

### C. Torrette Piccole d'Interasse (4 x 4)
- **Posizione**: Distribuite ogni 22.5° lungo le cinte curve/ovali.
- **Ingombro Pianta**: 4 x 4 blocchi (aggettanti all'esterno e all'interno).
- **Struttura sopra il Cammino di Ronda ($dy \ge 7$)**:
  - Varchi di transito per il cammino di ronda a `dy = 7..8` (calcolati parametricamente da `_aperture_piccola`).
  - Muratura in mattoni di pietra fino a `dy = 11`.
  - Scala a pioli interna continua a $i = 2, j = 1$ con soppalco in lastre di mattoni a `dy = 10`.
  - Altana panoramica a quota `dy = 12..13` sorretta da 4 montanti angolari in tronchi d'abete (`spruce_log`).
  - Tetto a falda piramidale: gronda a sbalzo a `dy = 14`, spioventi in scale di quercia scura a `dy = 15` e vertice cuspidato a `dy = 16`.

### D. Grandi Torrioni di Guardia (5 x 5 / 3x3 celle)
- **Posizione**: Agli angoli della cinta, a metà lato e a guardia immediata dei 4 portali cittadini.
- **Ingombro Pianta**: 5 x 5 blocchi (ingombro cella 3 x 3).
- **Basamento a Mensola**:
  - A quota `dy = 6` (livello d'imposta del cammino di ronda), mensole sporgenti con scale rovesciate in mattoni di pietra a beccatello.
- **Fusto Superiore ($dy = 7 .. 11$)**:
  - Pareti perimetrali in mattoni di pietra con feritoie per arcieri a quota `dy = 8`.
  - Vano interno cavo 3 x 3 con scala a pioli a Est, torcia a parete a `dy = 9` e soppalco intermedio in lastre a `dy = 11`.
  - Passaggio continuo del cammino di ronda che attraversa la torre da parte a parte.
- **Coronamento e Tettoia ($dy = 12 .. 19$)**:
  - Balconata di ronda con parapetto in lastre e 4 montanti d'angolo in tronchi di quercia scura (`dark_oak_log`) a `dy = 12..14`.
  - Tetto piramidale a padiglione in scale di quercia scura da `dy = 15` a `dy = 17`.
  - Lanterna appesa all'intradosso del colmo interno a `dy = 15`.
  - Cuspide sommitale decorata con pinnacolo di staccionate d'abete a `dy = 18..19`.

---

## 3. Schemi Assonometrici e Sezioni

### Sezione Trasversale Cortina Muraria
```
          [Esterno: Fosso]             [Interno: Città]
                                  
                |#|  (Merlo/Parapetto Y+8)
              =======  Camminamento calpestabile Y+7 (Largh=3)
              |# # #|
              |# # #|
              |# # #|  Cortina spessore 3, altezza 7
              |# # #|  (stone_bricks, cracked, mossy)
              |# # #|
              |# # #|          /|  (Scalinata 7 gradini
           ===|# # #|=========//|   in pietra dal suolo)
    ~~~~~~/   |# # #|
  Fossato     Basamento roccioso
```

### Sezione Portale con Arco e Ponte
```
       [Fronte Esterno]                    [Fronte Interno Città]
               === Parapetto sommitale ===
               | # # # # # # # # # # # # |
               |     /\        /\        |  Arco a scale rovesciate
          [G]  |    /  \      /  \       |
          [L]  |   /    \====/    \      |
               |  |      ARIA      | [D] |  [D] = Porta e botole abete
  Ponte ===---=== |                | === |  [L] = Lanterna
  (Legno scuro)   |____Pietra_liscia_____|  [G] = Mola da filo
```

---

## 4. Tabella Materiali Universali (Java 1.20.4)

| Componente Difensiva | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Muratura cortina e torri | `mattoni` | `minecraft:stone_bricks` | Muratura portante principale |
| Muratura screziata e usura | `pietra_c`, `pietra` | `minecraft:cracked_stone_bricks`, `minecraft:stone` | Tessitura sfaccettata |
| Merlatura rettilinea | `mattoni` | `minecraft:stone_bricks` | Dente alterno a quota `base + 7` |
| Parapetto cinta curva | `muretto` | `minecraft:stone_brick_wall` | Quota `base + 7` |
| Scalinate interne d'accesso | `scala_pietra` | `minecraft:stone_brick_stairs` | 7 gradini a salire verso il cammino |
| Scale a pioli veloci | `pioli` | `minecraft:ladder` | Ancorate alla parete verso l'interno |
| Archi portale e mensole beccatelli | `scala_pietra` | `minecraft:stone_brick_stairs` | `[half=top]` (scale rovesciate) |
| Basamento pilastri portale | `pietra_liscia` | `minecraft:smooth_stone` | Zoccolo anti-sfondamento |
| Porta interna del portale | `porta_ab` | `minecraft:spruce_door` | `[hinge=left,open=false]` |
| Schermatura portale | `botola_ab` | `minecraft:spruce_trapdoor` | `[open=true]` |
| Lanterna del portale | `lanterna_app` | `minecraft:lantern` | `[hanging=true]` sotto l'arco |
| Mola d'armeria del varco | `mola` | `minecraft:grindstone` | `[face=ceiling,facing=north]` |
| Impalcato ponte carrabile | `lastra_ds`, `scala_ds` | `minecraft:dark_oak_slab`, `minecraft:dark_oak_stairs` | Tavolato e rampe in quercia scura |
| Parapetto del ponte | `lastra_pietra`, `scala_pietra` | `minecraft:stone_brick_slab`, `minecraft:stone_brick_stairs` | Cordoli laterali a `dy = 1` |
| Montanti torrette 4x4 | `tronco_ab` | `minecraft:spruce_log` | `[axis=y]` a `dy = 12..13` |
| Montanti torrioni 5x5 | `tronco_ds` | `minecraft:dark_oak_log` | `[axis=y]` a `dy = 12..14` |
| Tetti a piramide torri | `scala_ds`, `assi_ds` | `minecraft:dark_oak_stairs`, `minecraft:dark_oak_planks` | Coperture a spioventi scuri |
| Pinnacolo torrioni | `recinto_ab` | `minecraft:spruce_fence` | Cuspide sommitale a `dy = 18..19` |
