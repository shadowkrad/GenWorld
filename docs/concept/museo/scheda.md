# Scheda Tecnica v3: Museo delle Meraviglie (Sito d'Esplorazione)

Edificio neoclassico monumentale in arenaria e arenaria levigata, con cornicione aggettante, grande portale a Sud, sala espositiva con teche in vetro e librerie, archivio a parete a doppia quota, passatoia d'onore, leggio espositivo cerimoniale e forziere dei reperti antichi.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_museo`, `_spazio`)
- **Ingombro Pianta**:
  - Corpo di fabbrica: 15 x 11 blocchi (da `x - 7` a `x + 7`, da `z - 5` a `z + 5`).
  - Cornicione monumentale sommitale a sbalzo: 17 x 13 blocchi (da `x - 8` a `x + 8`, da `z - 6` a `z + 6`).
- **Altezza Totale**: 7 blocchi (da quota basamento `y` a cornicione `y + 6`).
- **Platea di Fondazione**: 15 x 11 in arenaria levigata (`smooth_sandstone`) a quota `y`.
- **Murature Perimetrali**: Arenaria naturale (`sandstone`) spessore 1 blocco, da quota `y + 1` a `y + 5`.
- **Sala Espositiva Interna**: Vano a pianta libera 13 x 9 x 4 blocchi ad aria (da `x - 6` a `x + 6`, da `z - 4` a `z + 4`, da `y + 1` a `y + 4`).
- **Copertura e Cornicione**:
  - Solaio di copertura: 15 x 11 in arenaria levigata a quota `y + 5`.
  - Fascia monumentale d'attico a sbalzo: 17 x 13 in arenaria levigata a quota `y + 6`.
- **Ingresso Monumentale**: Portale a Sud a tutta luce (larghezza 3 blocchi da `x - 1` a `x + 1`, altezza 3 blocchi da `y + 1` a `y + 3`) in `z + 5`.

---

## 2. Allestimento Museale ed Arredi Interni

- **Archivio Librario di Fondo (Parete Nord)**:
  - Fila continua di 13 blocchi da `x - 6` a `x + 6` a coordinata `z - 4`.
  - Doppio livello d'altezza per quote `y + 1` e `y + 2` (totale 26 blocchi libreria).
- **4 Teche Espositive per Reperti**:
  - Posizionate a `z - 3` alle ascisse $x \in \{-5, -3, +3, +5\}$.
  - Piedistallo in blocco di vetro a quota `y + 1`, capitello in libreria a quota `y + 2`.
- **Leggio Espositivo Centrale**:
  - Posizionato a `(x, y + 1, z - 2)` rivolto verso l'ingresso a Sud (`leggio:south`) per accogliere mappe e codici antichi.
- **Passatoia d'Onore**:
  - Tappeto rosso lungo l'asse trasversale da `x - 2` a `x + 2` a `z = 0, y + 1`.
- **Illuminazione a Soffitto**:
  - 3 lanterne storiche appese all'intradosso del soffitto a quota `y + 4`: una al centro `(x, z)` e due laterali a `(x - 4, z)` e `(x + 4, z)`.
- **Forziere dei Reperti**:
  - Custodia blindata del museo posta a `(x - 6, y + 1, z + 3)` rivolta verso l'interno sala a Est (`east`).

---

## 3. Pianta Quotata della Sala

```
                   [Nord: z - 5]
        +---------------------------------+
        |[B][B][B][B][B][B][B][B][B][B][B]|  (Archivio continuo su 2 quote)
        |  [T]   [T]    (L)    [T]   [T]  |  [T] = Teca reperto (vetro + libreria)
        |                                 |  (L) = Leggio cerimoniale (facing=south)
        |         =============           |  ==== = Passatoia d'onore in tappeto
        |                                 |
        | [F]                             |  [F] = Forziere museo (facing=east)
        |                                 |
        +-------------+     +-------------+
                      | === |  Ingresso luce 3 (x-1..x+1, z+5)
                   [Sud: z + 5]
```

---

## 4. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Basamento e pavimento | `arenaria_s` | `minecraft:smooth_sandstone` | 15 x 11 a quota `y` |
| Pareti perimetrali | `arenaria` | `minecraft:sandstone` | Quota `y + 1 .. y + 5` |
| Solaio tetto piano | `arenaria_s` | `minecraft:smooth_sandstone` | 15 x 11 a quota `y + 5` |
| Cornicione monumentale | `arenaria_s` | `minecraft:smooth_sandstone` | 17 x 13 a quota `y + 6` |
| Archivio a parete (26 blocchi) | `libreria` | `minecraft:bookshelf` | `x - 6 .. x + 6, z - 4, y + 1 .. y + 2` |
| Basamento teche reperti | `vetro` | `minecraft:glass` | A `(x ± 3/5, y + 1, z - 3)` |
| Cimasa teche reperti | `libreria` | `minecraft:bookshelf` | A `(x ± 3/5, y + 2, z - 3)` |
| Leggio cerimoniale | `leggio` | `minecraft:lectern` | `[facing=south]` a `(x, y + 1, z - 2)` |
| Passatoia d'onore | `tappeto` | `minecraft:red_carpet` | A `x - 2 .. x + 2, y + 1, z = 0` |
| Lanterne a soffitto (x3) | `lanterna_app` | `minecraft:lantern` | `[hanging=true]` a quota `y + 4` |
| Forziere dei reperti | `forziere` | `minecraft:chest` | `[facing=east]` a `(x - 6, y + 1, z + 3)` |

---

## 5. Bottino e Ricompense
- **Tabella Loot**: `museo`
- **Contenuto tipico**: Libri (2-6), carta (4-12), bussola (1), orologio (1), smeraldi (2-6), frammenti di mappa, ampolle d'esperienza, disco musicale.
