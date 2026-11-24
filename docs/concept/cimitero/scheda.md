# Scheda Tecnica v3: Cimitero Rurale Procedurale (Fase 6)

Cimitero solitario di campagna procedurale, cinto da mura in ciottoli con cancello in quercia, vialetto centrale, lapidi ordinate in muretto di ciottoli, rovi secchi e cripta sepolcrale 3x3 in mattoni di pietra incrinati e muschiosi con ragnatele.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/avamposti.py` (`_carica_cimitero_procedurale`, `RAGGIO_CIMITERO = 5`)
- **Ingombro Pianta**: 11 x 11 blocchi (da $dx \in [-5, 5]$ a $dz \in [-5, 5]$, centro $(0, 0)$).
- **Altezza Totale**: 4 blocchi (da quota calpestio `base` a colmo tetto cripta `base + 3`).
- **Muro di Cinta**: Spessore 1 blocco, altezza 2 blocchi (`base .. base + 1`) in ciottoli (`cobblestone`).
- **Cancello d'Ingresso**: Posizionato a Sud su $dz = +5, dx = 0$ in staccionata/cancello di quercia (`oak_fence_gate`).
- **Vialetto Centrale di Spianamento**: Asse $dx = 0$ da $dz = +5$ a $dz = +1$ completamente sgombro per l'accesso diretto alla cripta.
- **Lapidi Sepolcrali**: Disposte a griglia geometrica rada per $dx \ne 0$, con passi pari ($dx \pmod 2 == 0$ e $dz \pmod 2 == 0$) realizzate in muretti di ciottoli (`cobblestone_wall`).
- **Rovi e Arbusti Spenti**: Cespugli secchi (`dead_bush`) posizionati agli angoli intermedi $(|dx|, |dz|) = (3, 3)$.
- **Cripta Centrale Sepolcrale**:
  - Ingombro: 3 x 3 blocchi al centro ($dx \in [-1, 1], dz \in [-1, 1]$).
  - Pareti: altezza 3 blocchi (`base .. base + 2`) alternate a scacchi tra mattoni di pietra spaccati (`cracked_stone_bricks`) e mattoni di pietra muschiosi (`mossy_stone_bricks`).
  - Varco d'ingresso: aperto a Sud in $dx = 0, dz = +1$ per consentire l'accesso interno.
  - Camera sepolcrale interna: cuore centrale con ragnatela (`cobweb`) a quota `base`.
  - Copertura: tetto piano 3 x 3 a quota `base + 3` in mattoni di pietra incrinati.

---

## 2. Pianta Quotata del Cimitero

```
                   [Nord: dz = -5]
        +-----+-----+-----+-----+-----+-----+
        |  #  |  #  |  #  |  #  |  #  |  #  |  (Muro di cinta H=2)
        |  #  | [L] |  .  | [L] |  .  | [L] |  Legenda:
        |  #  |  .  | [R] |  .  | [R] |  .  |  # = Muro in ciottoli (H=2)
        |  #  | [L] | C C | C C | [L] |  #  |  [L] = Lapide (cobblestone_wall)
        |  #  |  .  | C X | C . |  .  |  #  |  [R] = Rovo secco (dead_bush)
        |  #  | [L] | C = | C C | [L] |  #  |  C = Cripta 3x3 (mattoni spaccati/muschiosi)
        |  #  |  .  |  .  |  .  |  .  |  #  |  X = Cuore cripta con ragnatela
        |  #  | [L] | [R] | [L] | [R] | [L] |  = = Varco d'accesso alla cripta
        |  #  |  .  |  .  |  .  |  .  |  #  |  . = Terreno/vialetto naturale
        |  #  |  #  |  #  | === |  #  |  #  |  === = Cancello in quercia a Sud
        +-----+-----+-----+-----+-----+-----+
                   [Sud: dz = +5]
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Architettonica | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Muro di cinta perimetrale | `muro` | `minecraft:cobblestone` | Muratura piena H=2 |
| Cancello del cimitero | `cancello` | `minecraft:oak_fence_gate` | `[facing=south,in_wall=false,open=false]` |
| Lapidi sepolcrali | `lapide` | `minecraft:cobblestone_wall` | `[up=true,north=none,south=none,...]` |
| Muratura cripta (variante A) | `cripta_a` | `minecraft:cracked_stone_bricks` | Pareti e solaio tetto a `base + 3` |
| Muratura cripta (variante B) | `cripta_b` | `minecraft:mossy_stone_bricks` | Pareti a scacchi d'angolo |
| Sepoltura interna cripta | `ragnatela` | `minecraft:cobweb` | Al centro a quota `base` |
| Vegetazione incolta | `rovo` | `minecraft:dead_bush` | A $(|dx|, |dz|) = (3, 3)$ |

---

## 4. Note di Popolamento
- Il cimitero è concepito senza illuminazione artificiale (torce o lanterne): di notte il buio favorisce lo spawn tematico e spontaneo di scheletri e zombie, preservando l'atmosfera misteriosa e spettrale delle campagne di GenWorld.
