# Scheda Tecnica v3: Porto Marittimo con Pontili Articolati e Gru (Fase 7)

Evoluzione del semplice molo costiero per le città sul mare (`genworld/porti.py`): complesso portuale su palafitte con **banchina principale e pontili trasversali a T / doppio braccio**, piazzola di carico con **gru girevole in legno e catene**, reti da pesca stese, cataste di barili, balle, **2 forzieri portuali** e piccole barchette ormeggiate.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Modulo di destinazione**: `genworld/porti.py` (`porto_con_pontili`, evoluzione per le città portuali accanto/al posto del singolo `molo` lineare dei piccoli villaggi).
- **Ingombro Tipico**: **18 × 17 blocchi** (lunghezza verso il largo $x \in [0, 17]$, larghezza complessiva coi pontili laterali $z \in [-8, +8]$).
- **Altezza**: pali sommersi `PALI = 5` (`y = 0 .. 4`), tavolato a `y = 5` (`PIANO_MOLO = 63`), gru fino a `y = 12` (7 blocchi sopra il tavolato).
- **Articolazione Funzionale**:
  1. **Passerella d'Attacco a Riva ($x \in [0, 5], z \in [-2, +2]$, largh. 5)**: imbocco ampio lastricato/tavolato senza barriere a $x=0..1$, poi parapetti laterali e rastrelliera per **reti da pesca ad asciugare** (`spruce_fence` + `cobweb`/`string`).
  2. **Piazzola Centrale di Carico ($x \in [6, 11], z \in [-4, +4]$, 6 × 9)**:
     - **Gru Portuale a Braccio**: fusto verticale in `spruce_log` e `spruce_stairs` alto 6 blocchi con braccio a sbalzo sull'acqua, catena di ferro (`chain`) pendente e cassa/balla (`barrel` / `hay_block`) sospesa sopra il punto d'ormeggio;
     - **Deposito Merci**: catasta di 4 `barrel`, 3 `hay_block`, banco del nostromo e **2 Forzieri Portuali (`chest`)** ricchi di pesce, corde, bussole e smeraldi.
  3. **Due Pontili d'Ormeggio Trasversali ($x \in [8, 10]$ oppure in testata a T $x \in [13, 15]$, estesi fino a $z = \pm 8$, largh. 3)**:
     - Pali di tronco con lanterne (`lantern`) sulle bitte d'ormeggio;
     - **2 Barchette da Pesca Procedurali** (scafi 6 × 3 in assi e scale con panca e piccolo barile/forziere di bordo) affiancate ai pontili, lasciando libera la testata esterna ($x = 17$) per l'attracco dei grandi velieri.

---

## 2. Tabella Materiali Universali (Java 1.20.4)

| Componente | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|
| Pali sommersi e bitte | `minecraft:spruce_log` (o legno locale) | `[axis=y]`, salgono di 1 sopra il tavolato sotto le lanterne |
| Tavolato banchina e pontili | `minecraft:spruce_planks`, `minecraft:spruce_slab` | Piano di calpestio continuo a quota `PIANO_MOLO` |
| Parapetti e telaio reti | `minecraft:spruce_fence`, `minecraft:cobweb` | Ringhiere e reti stese ad asciugare |
| Gru di carico | `minecraft:spruce_log`, `minecraft:spruce_fence`, `minecraft:spruce_stairs`, `minecraft:chain` | Braccio sporgente con carico appeso |
| Merci, barchette e bottino | `minecraft:chest` (x2–3), `minecraft:barrel` (x5), `minecraft:hay_block` (x3), `minecraft:oak_planks`, `minecraft:oak_stairs` | Piazzola viva e barchette ormeggiate |
| Illuminazione | `minecraft:lantern` | Posate sulle bitte e appese al braccio della gru |

---

## 3. Bottino (`porto` in `bauli.py`)
- Merluzzi e salmoni cotti/crudi, canne da pesca (anche incantate), smeraldi (2–8), bussola, mappa/carta, secchi, lingotti di ferro, corde (`lead` / `string`).
