# Scheda: bordostrada (Fase 2 — Campagna)

Immagine: `concept.jpg` (sheet catalogo dei 3 elementi in questa cartella).
Elementi: **Pietra Miliare**, **Santella Votiva**, **Carrozza / Carovana dei Viandanti**.
Collocazione: lungo le strade extraurbane e i sentieri di campagna (`bordostrada.py`).
Palette: **canonica = quella dell'immagine**. Tutti i blocchi verificati su PyMCTranslate (Java 1.20.4).

---

## 1. Pietra Miliare (`pietra_miliare`) — 1 x 1 x 2 (o con lanterna 1 x 1 x 3)
- **Basamento (Y+0):** `stone_bricks variant=mossy` (o `cobblestone`).
- **Fusto (Y+1):** `stone_bricks` con cartello in quercia (`oak_sign`) indicante le miglia/direzione.
- **Cimasa / Illuminazione (Y+2):** lanterna `lantern hanging=false` (o `slab material=stone_brick`).

---

## 2. Santella Votiva (`santella_votiva`) — 3 x 1 x 4 (o con gradino 3 x 2 x 4)
```
PROSPETTO FRONTALE (rivolto alla strada):
    [S]           S = slab material=spruce / stone_brick (colmo)
  [S][S][S]       S = stairs material=stone_brick (tetto a due falde)
  [M][N][M]       M = stone_bricks | N = nicchia aperta con candela accesa
  [B][B][B]       B = cobblestone / mossy_cobblestone (zoccolo con flower_pot)
```
- **Nicchia interna:** 1 `candle candles=2 lit=true` e immagine/decorazione.
- **Fianco:** 1 `flower_pot` con fiore (`plant plant_type=poppy`).

---

## 3. Carro / Carovana dei Viandanti (`carovana`) — 3 x 5 x 3
```
PIANTA PIANALE (fronte traino verso strada/sinistra):
  +---+---+---+---+---+
  | W | . | . | . | W |  W = ruote (trapdoor material=oak open=true o oak_log)
  | P | C | H | B | P |  P = pianale/sponde (planks material=spruce / trapdoor)
  | W | . | . | . | W |  C = cassa (chest) | H = fieno (hay_block) | B = botte (barrel)
  +---+---+---+---+---+
       retro con lanterna appesa (lantern hanging=true)

PROFILO LATERALE (H=3..4 blocchi):
  Y+2..Y+3: Tendone a botte curvo in lana avorio/bianca (wool color=white / yellow)
  Y+1:      Pianale carico con forziere (chest), balle di fieno (hay_block), barile (barrel)
  Y+0:      4 ruote laterali in trapdoor material=oak (o slab/fence) e stanghe di traino anteriori
```

---

## Tabella materiali riassuntiva (verificati PyMCTranslate)

| Elemento | Blocco universale | Note |
|---|---|---|
| Pietra miliare e shrine base | `stone_bricks`, `stone_bricks variant=mossy`, `cobblestone` | cippi e basamenti resistenti |
| Cornici e falde della santella | `stairs material=stone_brick`, `slab material=stone_brick` | tettuccio dell'edicola sacra |
| Candele e lanterne | `candle candles=2 lit=true`, `lantern hanging=true`, `lantern hanging=false` | ceri nella nicchia e luce notturna carro |
| Pianale e ruote carro | `planks material=spruce`, `trapdoor material=oak open=true`, `fence material=oak` | legno d'abete e ruote in quercia |
| Tendone a volta | `wool color=white`, `wool color=yellow` | copertura in tela cerata della carovana |
| Carico mercanzie | `chest`, `barrel facing=up`, `hay_block axis=y`, `flower_pot`, `plant plant_type=poppy` | forzieri scorte, botti e foraggio |

## Decisioni
- 2026-11-21 (Gemini -> Claude): approvato lo sheet catalogo con i 3 elementi di bordostrada (pietra miliare, santella votiva, carovana) con piante, prospetti quotati e materiali verificati.
