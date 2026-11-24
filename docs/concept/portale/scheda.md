# Scheda Tecnica v3: Portale del Nether in Rovina (Fase 6)

Antico portale dimensionale in rovina procedurale, caratterizzato da un arco d'ossidiana spezzato e fessurato con innesti di ossidiana piangente, basamento corrotto in pietra del Nether e blocchi di magma, blocco d'oro votivo e forziere ancestrale delle ceneri.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/avamposti.py` (`RAGGIO_PORTALE = 4`)
- **Ingombro Pianta**: 9 x 9 blocchi (da $dx \in [-4, 4]$ a $dz \in [-4, 4]$).
- **Altezza Totale**: 8 blocchi (da quota suolo `base` a vertice arco `base + 7`).
- **Piastra d'Influenza Infernale (Suolo)**: Raggio 4 blocchi attorno al varco, con manto corrotto che sostituisce l'erba con pietra del Nether (`netherrack`), blocchi di magma (`magma_block`) e pietra nera levigata (`polished_blackstone`).
- **Cornice del Portale**:
  - Arco verticale 5 x 7 blocchi (luce netta 3 x 5) parzialmente eroso e spezzato (alcuni segmenti crollati a terra).
  - Materiali della cornice: ossidiana pura (`obsidian`) e ossidiana piangente (`crying_obsidian`, 30% dei blocchi).
- **Offerta Votiva / Reperto Aureo**: 1 blocco d'oro massiccio (`gold_block`) incastonato nel piedistallo d'imposta dell'arco.
- **Forziere del Portale**: Baule in pietra/legno antico posizionato a terra sul basamento corrotto in $(dx = 2, dz = 1)$ rivolto verso l'arco.

---

## 2. Prospetto e Pianta Quotata

```
                   [Prospetto Frontale dell'Arco]
                          O   O  (Cima crollata)
                      O           C
                      O           O
                      C           O   (C = Crying Obsidian)
                      O           C   (O = Obsidian)
                      O           O
                    [G] O       O O   ([G] = Gold Block)
               ~~~~~~~~~~~~~~~~~~~~~~~~~
              [Piattaforma Netherrck/Magma 9x9]
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Architettonica | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Fusto arco integro | `ossidiana` | `minecraft:obsidian` | Blocchi neri ad altissima resistenza |
| Fessure dimensionali | `ossidiana_piangente` | `minecraft:crying_obsidian` | Blocchi viola fluorescenti |
| Suolo corrotto vulcanico | `netherrack` | `minecraft:netherrack` | Roccia rossa infernale |
| Crosta magmatica ardente | `magma` | `minecraft:magma_block` | Blocco caldo luminescente |
| Basamento lastricato | `pietranera` | `minecraft:polished_blackstone` | Zoccolo di fondazione |
| Tesoro votivo ancestrale | `blocco_oro` | `minecraft:gold_block` | Blocco massiccio alla base |
| Forziere antico | `forziere` | `minecraft:chest` | Forziere del portale in rovina |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `ruined_portal` (o `mago_tesoro` / `portale`)
- **Contenuto tipico**: Pepite d'oro (8-24), lingotti d'oro (2-6), acciarino (`flint_and_steel`), ossidiana (1-4), mela d'oro (1), ascia/spada/armatura d'oro con incantamenti d'alto livello.
