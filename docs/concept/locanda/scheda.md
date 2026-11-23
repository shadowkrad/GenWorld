# Scheda: locanda medievale

Immagini: `concept.jpg` (vista isometrica esterna), `interno.jpg` (spaccato 3D su due livelli).
Ingombro consigliato: 12 x 12 x 2 piani (altezza totale 14 blocchi al colmo).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA PIANO TERRA — TAVERNA (quota base + 0..base + 3):
  +---+---+---+---+---+---+---+---+---+---+---+---+
  | M | C | C | C | M | M | M | M | M | S | S | M |  M = muro cobblestone / stone_bricks
  | M | F | F | . | . | . | . | . | . | S | S | M |  C = camino in pietra | F = focolare aperto
  | M | . | . | . | . | . | . | . | . | . | . | M |  S = scala in abete (stairs spruce con ringhiera)
  | M | . | t | t | . | . | B | B | B | B | B | M |  t = tavoli clienti (fence + carpet)
  | M | . | p | p | . | . | B | . | . | . | . | M |  p = panche clienti (stairs spruce)
  | M | . | . | . | . | . | B | . | R | R | R | M |  B = bancone taverna (planks spruce)
  | M | . | t | t | . | . | . | . | R | R | R | M |  R = scaffale di botti e scorte (barrel facing=north)
  | M | . | p | p | . | . | . | . | . | . | . | M |
  | M | . | . | . | . | . | . | . | . | . | . | M |
  | M | M | M | M | D | D | M | M | M | M | M | M |  D = portone doppio quercia (door oak facing=south)
  +---+---+---+---+---+---+---+---+---+---+---+---+
       fronte strada (+z)

PIANTA PRIMO PIANO — CAMERE OSPITI (quota base + 4..base + 7):
  Pavimento e pareti in planks spruce con travi log dark_oak.
  - Camera 1 (Ovest): 1 letto singolo bianco (bed white), comodino con flower_pot (poppy), forziere (chest).
  - Camera 2 (Nord): 1 letto singolo, tavolo da lavoro (crafting_table), forziere e finestra.
  - Camera 3 (Est): 1 letto singolo, comodino con candela (candle), cassa scorte.
  - Disimpegno centrale con lanterne appese (lantern hanging=true) e arrivo della scala da piano terra.
```

## Materiali bloccati

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Piano terra (taverna) | `cobblestone` con cantonali `stone_bricks` | solida muratura rustica |
| Portone d'accesso | doppio `door material=oak` | ingresso principale accogliente |
| Insegna a sbalzo | `fence material=oak` + `lantern` (o `hanging_sign`) | insegna della locanda |
| Tavoli esterni e panche | `fence material=spruce` con `carpet color=brown` o botole | tavoli all'aperto con barili `barrel` |
| Piano superiore (alloggi) | `planks material=spruce`, montanti `log material=dark_oak axis=y` | pareti calde con travi a contrasto |
| Finestre | `glass_pane` | con imposte `trapdoor material=spruce open=true` |
| Fioriere | `flower_pot` con fiori o botole con terra | sotto le finestre |
| Tetto a falde ampie | `stairs material=dark_oak`, colmo `slab material=dark_oak` | con abbaini a capanna |
| Camino taverna | `cobblestone` con comignolo e `campfire` | fumo visibile |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): piano terra pietra rustica, piano superiore abete, tetto quercia scura.
