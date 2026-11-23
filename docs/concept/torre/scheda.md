# Scheda: torre di guardia con capo

Immagini: `concept.jpg` (vista isometrica esterna), `interno.jpg` (spaccato 3D su 4 livelli).
Ingombro: circa 7 x 7 alla base (fusto 5 x 5), altezza totale 22 blocchi al coronamento.
Palette: **canonica = quella dell'immagine**.

---

## Pianta e interni schematici sui 4 livelli (Metodo v3)

```
LIVELLO 0 — ARMERIA E ACCESSO (quota base + 0..base + 5):
Ingombro esterno 7x7 (basamento a scarpa cobblestone/stone_bricks), interno netto 5x5:
  +---+---+---+---+---+---+---+
  | M | M | M | M | M | M | M |  M = muratura in ciottoli (cobblestone) e stone_bricks
  | M | C | C | . | . | S | M |  C = rastrelliera e forzieri armi (chest + barrel)
  | M | C | . | . | . | S | M |  S = scala a rampa/pioli verso il livello 1 (ladder / stairs)
  | M | . | . | . | . | . | M |  A = supporto armature guardie (armor_stand)
  | M | A | . | . | . | . | M |  D = portone rinforzato in legno scuro (door dark_oak)
  | M | M | M | D | M | M | M |
  +---+---+---+---+---+---+---+
        fronte ingresso (+z)

LIVELLO 1 — SALA ARCIERI E DEPOSITO MUNIZIONI (quota base + 6..base + 11):
Fusto 5x5 esterno, interno netto 3x3:
  - Feritoie d'avvistamento e tiro strette con barre di ferro (`bars material=iron`).
  - Tavolo per impiumare frecce (`fletching_table`) e barili di frecce (`barrel`).
  - Passaggio verticale della scala con botola protettiva.

LIVELLO 2 — ALLOGGIO COMANDANTE DELLA GUARDIA (quota base + 12..base + 16):
Fusto 5x5 esterno, interno netto 3x3:
  - Brandina del capitano (`bed color=red`), cassa personale sigillata (`chest`), lanterna a parete.
  - Tavolo tattico con mappa/scrittoio per la ricognizione del territorio.
  - Finestre con feritoie aperte sui 4 punti cardinali.

LIVELLO 3 — BALLATOIO MERLATO E CORONAMENTO DI RONDA (quota base + 17..base + 22):
Sbalzo a mensola su travi di quercia scura (ritorno a 7x7 scoperto):
  - Camminamento di ronda perimetrale scoperto con parapetto merlato guelfo (`wall stone_brick` e `stone_bricks`).
  - Archetto in pietra con campana d'allarme (`bell`) rivolta verso l'ingresso.
  - Bersaglio per esercitazioni di tiro con l'arco (`target`) montato su supporto in staccionata scura.
  - Forziere da ronda con arco e munizioni di scorta (`chest`).
  - Lanterne angolari appese sui merli di vedetta (`lantern hanging=true`).
```

## Struttura e Quote di Scansione Verticale
- **Basamento (quota `base` a `base + 5`)**: base quadrata 7 x 7 in `cobblestone` e `stone_bricks`, zoccolo massiccio e contrafforti d'angolo a scarpa.
- **Fusto snello (quota `base + 6` a `base + 16`)**: fusto 5 x 5 in `stone_bricks`, cantonali in `log material=spruce axis=y stripped=false`, feritoie strette con `iron_bars` o `wall material=cobblestone`.
- **Ballatoio e Caditoie (quota `base + 17` a `base + 22`)**: sbalzo a mensola di 1 blocco per lato (ritorno a 7 x 7), camminamento di ronda in legno/pietra scoperto, merlatura guelfa alternata (`wall material=stone_brick` e `stone_bricks`). Rimossa la vecchia ipotesi di tetto a padiglione chiuso in favore del coronamento aperto scoperto canonico del concept.
- **Allestimento tattico**: campana d'allarme `bell` sospesa, bersaglio `target`, tavolo per frecce `fletching_table`, forziere `chest`, lanterne d'angolo.

## Materiali bloccati

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento | `cobblestone` | solida base in pietra grezza |
| Fusto della torre | `stone_bricks`, `stone_bricks variant=cracked` | muratura regolare in mattoni di pietra |
| Feritoie | `bars material=iron` | aperture strette d'avvistamento |
| Sbalzo del coronamento (caditoie) | `stairs material=dark_oak half=top`, `log material=dark_oak` | aggetto difensivo in legno scuro |
| Parapetto merlato (merlature) | `wall material=stone_brick`, `stone_bricks` | merli e feritoie per arcieri |
| Campana d'allarme | `bell` sotto un archetto di pietra o legno | per dare l'allarme |
| Bersaglio d'addestramento | `target` | bersaglio per tiro con l'arco |
| Sala comando e arredi | `chest`, `fletching_table`, rastrelliera armi | equipaggiamento guardie |
| Illuminazione | `lantern hanging=true` | lanterne sugli angoli delle merlature |

## Decisioni
- 2026-11-13 (proposta di Gemini): torre difensiva alta in pietra con merlatura a sbalzo, campana e bersaglio.
- 2026-11-18 (conferma Gemini per Claude): rimosso il tetto a piramide; confermato camminamento scoperto con merlatura, campana e bersaglio come da concept.
- 2026-11-23 (Metodo v3): definite le quote e gli arredi interni dei 4 livelli funzionali (armeria, sala arcieri, alloggio capitano, camminamento di ronda).
