# Scheda: capanno del pescatore

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: **9 x 13 x 1 piano** (capanno 7 x 7 + molo a sbalzo 5 x 3 su acqua).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Misure e Quote Geometriche di Dettaglio
- **Sedime e Inviluppo Complessivo:** Pianta **9 x 13** a cavallo tra riva e specchio d'acqua:
  - **Piattaforma / Palafitta:** a quota `base`, tavolato continuo in assi d'abete `planks material=spruce` sostenuto da pali verticali immersi in acqua in tronchi d'abete `log material=spruce axis=y stripped=false` che scendono fino al fondale.
  - **Molo / Pontile d'attracco:** si protende dalla facciata sull'acqua per una lunghezza di **5 blocchi** e larghezza di **3 blocchi** (a quota `base`), con palo terminale alto 3 blocchi in `fence material=spruce` sormontato da lanterna `lantern hanging=true`.
  - **Corpo del Capanno:** ingombro **7 x 7** a 1 piano (altezza utile interna 3-4 blocchi, da `base + 1` a `base + 4`).
- **Pareti e Telaio:**
  - Montanti d'angolo: tronchi d'abete verticali con corteccia `log material=spruce axis=y stripped=false`.
  - Muratura perimetrale: assi d'abete orizzontali `planks material=spruce`.
  - Finestre: feritoie 1x1 con botole d'abete `trapdoor material=spruce open=true` o vetri singoli verso il lago.
- **Copertura e Tetto a Capanna (2 Falde):**
  - Tetto a spiovente a 45 gradi con scale d'abete `stairs material=spruce` e colmo centrale in lastre `slab material=spruce`.
  - Il colmo corre perpendicolare al pontile (falde che scendono sui fianchi, timpano sul fronte che guarda il molo).
  - Sporgenza frontale (avancorpo / tettoia): la falda sopra la porta si prolunga in avanti di 1-2 blocchi a proteggere il banco di sfilettatura e la porta sul pontile.
- **Arredi da Pesca & Allestimento Pontile:**
  - **Stenditoi di reti e pesce:** montanti in staccionata `fence material=spruce` con catenelle `chain` o fili `tripwire_hook` a simulare le reti stese ad asciugare.
  - **Barili del pescato:** 3 barili `barrel` (due verticali `facing=up` e uno coricato `facing=north`) sul pontile e contro la parete esterna.
  - **Vasca salagione:** 1 calderone `cauldron` con acqua a quota `base + 1`.
  - **Cassa attrezzi:** 1 forziere `chest` per reti ed esche.
  - **Illuminazione:** lanterna `lantern hanging=true` appesa sotto la tettoia d'ingresso e una in cima al palo del molo.

| Regione dell'immagine | Blocco universale (nome nel codice) | Nome Java | Note e Misure |
|---|---|---|---|
| Pali palafitta in acqua | `log material=spruce axis=y stripped=false` | `minecraft:spruce_log` | montanti immersi nel fondale |
| Piattaforma e molo | `planks material=spruce`, `slab material=spruce` | `minecraft:spruce_planks`, `minecraft:spruce_slab` | tavolato pontile 5x3 |
| Pareti capanno | `planks material=spruce` | `minecraft:spruce_planks` | pareti invecchiate in abete |
| Cantonali telaio | `log material=spruce axis=y stripped=false` | `minecraft:spruce_log` | tronchi d'abete con corteccia |
| Tetto a falda spiovente | `stairs material=spruce`, `slab material=spruce` | `minecraft:spruce_stairs`, `minecraft:spruce_slab` | tetto a capanna con avancorpo |
| Porta e botole finestre | `door material=spruce`, `trapdoor material=spruce` | `minecraft:spruce_door`, `minecraft:spruce_trapdoor` | infissi in abete scuro |
| Barili di pesce | `barrel facing=up`, `barrel facing=north` | `minecraft:barrel` | stoccaggio pesce sul molo |
| Tinozza / salagione | `cauldron` | `minecraft:cauldron` | vasca di lavaggio |
| Forziere attrezzi | `chest facing=north` | `minecraft:chest` | deposito reti e lenze |
| Stenditoi reti | `fence material=spruce`, `chain` | `minecraft:spruce_fence`, `minecraft:chain` | rastrelliera per reti |
| Lanterne di segnalazione | `lantern hanging=true` | `minecraft:lantern` | guida notturna sul molo |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): capanno su palafitta con molo avanzato su acqua.
- 2026-11-18: doppia lettura e quote quantitative (piattaforma molo 5x3, capanno 7x7 con avancorpo coperto, pali immersi `spruce_log` con `stripped=false`, barili, calderone e lanterna).
