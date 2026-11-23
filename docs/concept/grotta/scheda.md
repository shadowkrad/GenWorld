# Scheda Tecnica v3: Grotta dei Cristalli (Sito d'Esplorazione)

Geode sotterraneo monumentale di calcite e blocchi di ametista con lago ipogeo, piedistallo del tesoro, pozzo d'accesso verticale dalla superficie con scala a pioli e guardiano ipogeo.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_grotta`)
- **Quota del fondo ipogeo**: `y = s.extra["fondo"]` (profondità ipogea, tipicamente a quota Y=15..30).
- **Quota della superficie montuosa**: `sup = s.y` (terreno montuoso soprastante, Y=65..120).
- **Involucro Geode Esterno**: Ellissoide raggio 15 x 9 x 15 blocchi in calcite (`calcite`) centrato in `(x, y + 5, z)`.
- **Cavitá Interna**: Ellissoide scavato ad aria raggio 14 x 8 x 14 blocchi.
- **Basamento Roccioso Inferiore**: Zoccolo 21 x 21 blocchi in tufo (`tuff`) da `y - 4` a `y - 3`.
- **Lago Ipogeo Centrale**: Bacino d'acqua ellissoidale raggio 8 x 1.5 x 8 blocchi a quota `y` centrato in `(x, y, z)`.
- **Incrostazioni di Cristalli**: 70 formazioni parametriche di ametista (`amethyst_block`) e ametista madre rigenerante (`budding_amethyst`, 30%) sulle pareti interne della volta.
- **Piedistallo del Tesoro**: Pedana 3 x 3 in blocchi di ametista a quota `y + 1` in mezzo al lago.
- **Forziere del Bottino**: A quota `y + 2` in `(x, y + 2, z)` rivolto a Sud (`south`).
- **Pozzo di Calata Verticale**: Pozzo di discesa dalla superficie `sup` fino al fondo `y + 4` a coordinate `(x + 11 .. x + 12, z - 1 .. z + 1)`:
  - Vano discesa ad aria con parete di contenimento in ciottoli a `x + 13`.
  - Scala a pioli in legno (`ladder`) ancorata sulla parete `x + 12` rivolta a Ovest (`pioli:west`).
- **Guardiano**: Ragno delle caverne ostile (`cave_spider`) posizionato su una cengia a `(x - 3, y + 2, z + 3)`.

---

## 2. Spaccato Assonometrico e Sezione Verticale

```
           [Superficie Montuosa: sup = s.y]
               |      #|   (x+11..x+13)
               |  ||  #|   Pozzo di discesa verticale
               |  ||  #|   con scala a pioli continua (pioli:west)
               |  ||  #|   lungo la roccia
               v  ||  #|
     ..~-~-~-~-~-~-~-~-~-~-~-~-~-~-~-~-~-~..
    /   C C C C C C C C C C C C C C C C C    \   Involucro geode
   /  C                                   C   \  Calcite (R=15, H=9)
  | C      *             *                 C |   * = Cristalli d'ametista
  | C   *         [T]          *       ||  C |   [T] = Forziere su pedana (y+2)
  | C         ~~~~~~~~~~~~~            ||  C |   ~~ = Lago ipogeo (R=8, y)
  | C        ~ ~ ~ ~ ~ ~ ~ ~           ||  C |   || = Arrivo scala a pioli (y+4)
   \  C     T T T T T T T T T T       C   /   T = Basamento in tufo (y-4..y-3)
    \___C_C_C_C_C_C_C_C_C_C_C_C_C_C_C_C__/
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Note & Proprietà |
|---|---|---|---|
| Involucro geode esterno | `calcite` | `minecraft:calcite` | Ellissoide raggio 15 x 9 x 15 |
| Basamento fondo caverna | `tufo` | `minecraft:tuff` | Piastra 21 x 21 da `y - 4` a `y - 3` |
| Bacino d'acqua ipogeo | `acqua` | `minecraft:water` | Specchio acqueo calmo a quota `y` |
| Matrice di cristalli (70%) | `ametista` | `minecraft:amethyst_block` | Cristalli decorativi sulla volta |
| Cristalli vivi madri (30%) | `ametista_madre` | `minecraft:budding_amethyst` | Generano schegge d'ametista |
| Pedana centrale forziere | `ametista` | `minecraft:amethyst_block` | 3 x 3 a quota `y + 1` |
| Forziere dei cristalli | `forziere` | `minecraft:chest` | `[facing=south]` a quota `y + 2` |
| Parete rinforzo pozzo | `ciottoli` | `minecraft:cobblestone` | Muratura a `x + 13` da `y + 4` a `sup` |
| Scala a pioli calata | `pioli:west` | `minecraft:ladder` | `[facing=west]` da `sup` giù a `y + 4` |
| Guardiano ipogeo | mob | `minecraft:cave_spider` | Appostato a `(x - 3, y + 2, z + 3)` |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `grotta`
- **Contenuto tipico**: Schegge d'ametista (8-24), diamanti (1-4), smeraldi (2-6), ferro grezzo, lapislazzuli, piccone di ferro/diamante incantato.
