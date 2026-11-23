# Scheda Tecnica v3: Radura dei Funghi Giganti (Sito d'Esplorazione)

Radura circolare incantata immersa nelle foreste fitte, caratterizzata da un soffice manto di muschio, funghi giganti monumentali rossi e marroni con cappelle a gradoni e un forziere silvano nascosto tra gli stipiti.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_radura`)
- **Ingombro Pianta**: 17 x 17 blocchi (da `x - 8` a `x + 8`, da `z - 8` a `z + 8`).
- **Altezza Totale Radura**: 14 blocchi (da `y - 1` a `y + 12`).
- **Tappeto di Calpestio**: Platea continua 17 x 17 in blocchi di muschio (`moss_block`) a quota `y - 1`.
- **Svuotamento Aereo Silvano**: Spazio libero ad aria da quota `y` a quota `y + 12`.
- **Fungo Gigante Sovrano (Centro)**:
  - Posizione: `(x, z)` al centro della radura.
  - Gambo: colonna 1 x 1 in gambo di fungo (`mushroom_stem`) alta 9 blocchi (`y .. y + 9`).
  - Cappa: falda larga 7 x 7 (raggio 3) in blocco di fungo rosso (`red_mushroom_block`) a quota `y + 9` con cupola sommitale 5 x 5 a quota `y + 10`.
- **5 Funghi Giganti Satelliti**:
  - Posizioni parametriche con scarto casuale entro `dx, dz ∈ [-6, 6]`.
  - Altezze steli variabili tra 4 e 8 blocchi.
  - Cappe a campana alternanti: rosso (`red_mushroom_block`) e marrone/bruno (`brown_mushroom_block`), larghe 5 x 5 (raggio 2) con cupola 3 x 3.
- **Forziere Nascosto della Radura**:
  - Posizionato a terra tra i gambi in `(x + 1, y, z + 1)` rivolto a Sud (`south`).

---

## 2. Spaccato e Sezione Assonometrica

```
               [Fungo Sovrano Rosso - H=10]
                  (R=3: 7x7)  c c c
                             c c c c c
                            ===========
                                ||
                                ||      [Fungo Bruno Satellite]
                                ||          b b b
                                ||         =======
                                ||           ||
                                ||           ||
                                ||  [F]      ||
   ~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.~.
    [Platea di Muschio 17x17 a quota y - 1: moss_block]

Legenda:
|| = Gambo di fungo (mushroom_stem)
c = Cappa fungo rosso (red_mushroom_block)
b = Cappa fungo marrone (brown_mushroom_block)
[F] = Forziere nascosto (radura, facing=south)
~.~ = Manto soffice di muschio naturale
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Suolo della radura | `muschio` | `minecraft:moss_block` | 17 x 17 a quota `y - 1` |
| Gambi dei funghi | `fungo_gambo` | `minecraft:mushroom_stem` | `[up=true,down=true,...]` |
| Cappella fungo sovrano e satelliti rossi | `fungo_rosso` | `minecraft:red_mushroom_block` | Blocchi decorativi fungini |
| Cappella satelliti marroni | `fungo_bruno` | `minecraft:brown_mushroom_block` | Blocchi decorativi fungini |
| Forziere nascosto | `forziere` | `minecraft:chest` | `[facing=south]` a `(x + 1, y, z + 1)` |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `radura`
- **Contenuto tipico**: Funghi rossi (4-12), funghi marroni (4-12), zuppa di funghi (1-3), cesoie, smeraldi, blocchi di micelio, mele dorate.
