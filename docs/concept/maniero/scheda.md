# Scheda: maniero rurale fortificato (Fase 2 — Campagna)

Immagine: `concept.jpg` (in questa cartella).
Ingombro complessivo lotto: **13 x 13 x 13** blocchi.
- **Corpo maniero:** **9 x 9 x 10** a 2 piani.
- **Torretta d'angolo merlata:** **3 x 3 x 13** (integrata sull'angolo posteriore destro, svetta sopra il tetto).
- **Corte d'ingresso:** sagrato lastricato anteriore **9 x 4** delimitato da muretto basso (`wall material=stone_brick`).
Terreno canonico: **collina / altipiano campestre** (`windswept_hills`, `forest_hills`, colli aperti).
Porta: portale monumentale ad arco verso sud (`+z`) sormontato da balconata in pietra.
Palette: **canonica = quella dell'immagine**. Tutti i blocchi verificati su PyMCTranslate (Java 1.20.4).

---

## Pianta e scansione verticale (Metodo v3)

```
PIANTA PIANO TERRA (quota base + 0..base + 3, cantina e armeria):
  +---+---+---+---+---+---+---+---+---+
  | M | B | C | . | . | . | T | T | T |  M = muro stone_bricks / cobblestone
  | M | B | C | . | . | . | T | . | T |  T = base torretta 3x3 (con scala a pioli)
  | M | . | . | . | . | . | T | T | T |  B = barili (barrel) | C = forzieri (chest)
  | M | . | . | . | . | . | . | . | M |  F = feritoie strette (iron_bars)
  | M | . | . | . | . | . | . | . | M |
  | M | . | . | . | . | . | . | . | M |
  | M | . | . | D | D | . | . | . | M |  D = portone ad arco (door material=dark_oak)
  +---+---+---+---+---+---+---+---+---+
  | W | . | . | . | . | . | . | H | W |  W = muretto cortile (wall material=stone_brick)
  | W | P | . | . | . | . | P | . | W |  P = vasi da fiori | H = palo con fieno/cavallo
  +---+---+---+---+---+---+---+---+---+
       fronte Sud (+z)

PIANTA PRIMO PIANO / PIANO NOBILE (quota base + 4..base + 7):
  Pareti in stone_bricks con cantonali e travi dark_oak; finestre con trapdoor dark_oak.
  Balconata in pietra aggettante sopra il portone d'ingresso (+z) con parapetto.
  Interno: grande sala nobiliare con tappeto rosso centrale (carpet red), camino in mattoni rossi (bricks),
  scrivania/leggio (lectern), librerie (bookshelf) e letto a baldacchino (bed red).

SCANSIONE VERTICALE:
  Y+11..Y+13: Merlatura torretta (wall stone_brick) con asta/lanterna e comignolo fumante (bricks)
  Y+08..Y+10: Tetto a padiglione piramidale a 4 falde in stairs material=deepslate_tile
  Y+04..Y+07: Primo piano nobile con balconata e torretta
  Y+00..Y+03: Piano terra fortificato in pietra con feritoie metalliche e cortile
```

---

## Tabella materiali (verificati PyMCTranslate)

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Zoccolo e pareti piano terra | `stone_bricks`, `cobblestone` | muratura pesante da fortilizio |
| Feritoie piano terra | `bars material=iron` | aperture strette difensive |
| Pareti piano nobile | `stone_bricks`, `log material=dark_oak axis=y`, `planks material=dark_oak` | pietra nobile con travature scure |
| Finestre e persiane | `glass_pane`, `trapdoor material=dark_oak open=true` | finestre con scuri in rovere scuro |
| Balconata a sbalzo | `stone_bricks`, `stairs material=stone_brick` | terrazzino sopra l'arco d'ingresso |
| Torretta d'angolo di vedetta | `stone_bricks`, `wall material=stone_brick` | svetta di 1 piano con merli e lanterna |
| Tetto a padiglione | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | tegole scure d'ardesia a 4 falde |
| Comignolo | `brick_block` (o `bricks`) | canna fumaria in mattoni rossi |
| Portone principale | `door material=dark_oak` | doppio battente monumentale a sud |
| Cortile d'onore | `cobblestone`, `wall material=stone_brick`, `flower_pot` | selciato con muretti e vasi |
| Interni nobiliari | `carpet color=red`, `brick_block`, `lectern`, `bookshelf`, `bed color=red`, `chest`, `barrel` | sala padronale con camino, librerie e cantina |

## Decisioni
- 2026-11-22 (Gemini -> Claude): approvato concept ufficiale `concept.jpg` per il Maniero rurale fortificato (9x9 a 2 piani con torretta angolare 3x3 merlata, balconata, tetto d'ardesia, camino in mattoni e cortile d'onore).
