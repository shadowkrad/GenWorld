# Scheda: bottega dell'artigiano

Immagini: `concept.jpg` (vista isometrica esterna), `interno.jpg` (spaccato 3D su due livelli). Due piani: laboratorio/bottega in pietra sotto, abitazione a intonaco sopra, tetto di ardesia.
Ingombro consigliato: 9 x 9 (piano terra) con sbalzo a 11 x 11 al primo piano, H=11 blocchi al colmo.
Palette canonica = quella dell'immagine.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA PIANO TERRA — BOTTEGA E LABORATORIO (quota base + 0..base + 3):
Ingombro interno netto: 7 x 7.
  +---+---+---+---+---+---+---+---+---+
  | M | M | M | M | M | M | M | S | M |  M = muro stone_bricks / cracked (cantonali chiseled)
  | M | F | F | . | . | . | . | S | M |  F = fornace / forno di fusione (furnace lit=true)
  | M | c | . | . | . | . | . | S | M |  c = banco da lavoro (crafting_table) + mola (grindstone)
  | M | . | . | . | . | . | . | . | M |  S = scala d'accesso in legno (stairs oak)
  | M | B | B | B | . | . | . | . | M |  B = bancone vendita interno a L (planks oak)
  | M | . | . | B | . | . | . | . | M |  R = scaffalature e casse merci (chest + barrel)
  | M | R | R | B | . | . | . | . | M |  D = porta d'ingresso in legno (door oak)
  | M | M | M | M | D | M | M | M | M |  K = bancone esterno bancarella (planks oak + smooth_stone slab)
  +---+---+---+---+---+---+---+---+---+  T = tendalino lana rossa e bianca (wool red / white)
          | K | K | K | K |              P = pali di sostegno tendalino (fence oak)
          | P | T | T | P |
          fronte strada (+z)

PIANTA PRIMO PIANO — ABITAZIONE ARTIGIANO (quota base + 4..base + 7):
Ingombro netto sbalzato: 9 x 9. Pareti in smooth_sandstone e calcite, montanti log oak.
  - Zona notte (lato Est): letto singolo in lana rossa/verde (`bed color=red`), comodino con vaso fiorito (`flower_pot`), armadio per vestiti (`barrel` e `chest`).
  - Zona giorno (lato Ovest): camino riscaldante a parete in mattoni/pietra (`brick_block` / `stone_bricks`) con fuoco da campo protetto, tavolo con panca (`stairs oak`).
  - Arrivo scala al piano (lato Nord-Est) con botola o balaustra protettiva (`fence oak`).
  - Finestre con vista su fronte strada dotate di fioriere esterne (`dirt` + `flower_pot` / fiori racchiusi da `trapdoor oak`).
```

## Materiali bloccati

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Pareti piano terra | `stone_bricks`, `stone_bricks variant=cracked` | muratura regolare |
| Angoli piano terra | `stone_bricks variant=chiseled` o `cobblestone` | |
| Bancone esterno | `planks material=oak`, `slab material=smooth_stone` | bancarella all'aperto |
| Sostegni della bancarella | `fence material=oak` | |
| Tendalino a strisce | `wool color=red`, `wool color=white` | a strisce alternate, inclinato |
| Mensole / sbalzo 1° piano | `stairs material=oak half=top`, `log material=oak` | travi aggettanti |
| Pareti 1° piano (intonaco beige) | `sandstone variant=smooth` | telaio in quercia, macchie `calcite` |
| Macchie chiare | `calcite` | screziature dell'intonaco |
| Finestre | `bars material=iron` (piano terra), `glass_pane` (1° piano) | |
| Fioriere | `dirt` racchiuso da `trapdoor material=oak open=false`, fiori sopra | pensili, sotto le finestre |
| Tetto | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | ardesia scura, non legno |
| Bordo gronda | `stairs material=deepslate_brick` | |
| Abbaino frontale | `planks material=oak` con cornice di scale `deepslate_tile` | finestrella con vetro |
| Insegna | `fence material=oak` + `lantern` (o insegna appesa) | a bandiera |

## Decisioni

- (risolto) Intonaco beige: `sandstone variant=smooth`, telaio in quercia, macchie di `calcite`.
- Pareti del 1° piano: sbalzo volumetrico con puntoni in legno di quercia.
