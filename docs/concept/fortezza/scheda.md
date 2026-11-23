# Scheda: fortezza isolata

Immagini: `concept.jpg` (isometrica d'insieme), `prospetti.jpg` / `frontale.jpg` (elevazioni ortografiche quotate), `interno.jpg` (spaccato 3D su 4 livelli del maschio e cortile).
Ingombro complessivo: cinta quadrata **29 x 29** (mezzo lato F=14, con cortile interno 25 x 25 netto).
Altezza mura cinta: **7 blocchi** (cammino di ronda merlato a quota Y7).
Altezza 4 torri angolari: **12 blocchi** (5 x 5 con tettoie piramidali in ardesia scura `deepslate_tile`).
Maschio centrale (Keep): **9 x 9**, altezza **20 blocchi** su 4 livelli (4 piani regolari da 5 blocchi, allineati al modulo di `torri.py`), posizionato arretrato sull'asse (u = -5, v = 0) per lasciare ampio cortile frontale.
Palette: **canonica = quella delle immagini**. Nessuna sostituzione automatica per bioma.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA D'INSIEME DELLA FORTEZZA (29 x 29):
  +---+---+---+-----------------------------+---+---+---+
  | T | T | T | . . . . MURA NORD . . . . . | T | T | T |  T = Torri angolari 5x5 (H=12)
  | T | T | T |                             | T | T | T |  M = Mura merlate spessore 2 (H=7)
  | T | T | T |   +---------------------+   | T | T | T |  K = Maschio centrale (9x9, H=20)
  +---+---+---+   | K | K | K | K | K | |   +---+---+---+  P = Portale d'accesso con saracinesca
  | .         |   | K | . | . | . | K | |         . | . |  C = Cortile interno lastricato
  | M         |   | K | . | M | . | K | |         M | M |  W = Pozzo d'acqua / cisterna (3x3)
  | U         |   | K | . | A | . | K | |         U | U |  S = Stalle e rastrelliere
  | R         |   | K | K | S | K | K | |         R | R |  F = Focolare/forgia da campo
  | A         |   +---------------------+         A | A |
  |           |        (u=-5, v=0)                  |   |
  | O         |                                   E | E |
  | V         |       [CORTILE INTERNO]           S | S |
  | E         |                                   T | T |
  | S         |     [W]               [F]           |   |
  | T         |   (pozzo)           (forgia)        |   |
  | .         |                                   . | . |
  +---+---+---+-------------------+---+---+---+---+---+---+
  | T | T | T | . . . . . | P | P | P | . . . | T | T | T |
  | T | T | T |           | P | P | P |       | T | T | T |
  | T | T | T |               (porta)         | T | T | T |
  +---+---+---+-------------------------------+---+---+---+
                       fronte ingresso (+u)

SCANSIONE VERTICALE E INTERNI DEL MASCHIO (9 x 9, H=20, 4 LIVELLI DA 5 BLOCCHI):
- Livello 0 — Armeria, deposito e carcere (quota Y0..Y4, solaio a Y5):
  * Pavimento e volte in mattoni di pietra (stone_bricks);
  * Cella con inferriate in ferro (`bars material=iron`) e cancello rinforzato;
  * Rastrelliere d'armi con manichini corazza (`armor_stand`), barili di provviste (`barrel`) e forzieri munizioni (`chest`);
  * Scalone d'accesso in pietra al livello superiore.
- Livello 1 — Sala del Consiglio e Trono del Comandante (quota Y5..Y9, solaio a Y10):
  * Quartier generale del Barone Rotger / Signore di Roccanera;
  * Grande camino monumentale in pietra (`stone_bricks` / `cobblestone`) con fuoco ardente;
  * Tavolo tattico delle mappe in quercia scura con sedie e candele;
  * Tappeto cerimoniale centrale in lana rossa (`carpet color=red`);
  * Pareti decorate con stendardi e librerie strategiche (`bookshelf`).
- Livello 2 — Alloggio privato del Castellano (quota Y10..Y14, solaio a Y15):
  * Letto a baldacchino padronale con drappeggi rossi (`bed color=red`);
  * Forziere privato blindato (`chest` / `ender_chest`);
  * Scrittoio con leggio (`lectern`), pergamene e candele;
  * Feritoie d'avvistamento ad arco sui quattro lati.
- Livello 3 — Ballatoio merlato sommitale scoperto (quota Y15..Y19, merli a Y20):
  * Camminamento di ronda aperto protetto da merlature guelfe in pietra squadrata;
  * Archetto in pietra con campana d'allarme (`bell`) orientata verso la corte;
  * Bersagli da tiro per arcieri (`target`) su cavalletti;
  * Bracieri o lanterne d'angolo appese per segnalazioni a distanza.
```

## Materiali bloccati

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Mura di cinta e basamenti | `stone_bricks`, `stone_bricks variant=cracked`, `cobblestone` | muratura massiccia regolare |
| Cammino di ronda cinta | `slab material=stone_brick`, `planks material=dark_oak` | camminamento perimetrale a quota Y7 |
| Merlatura cinta e torri | `wall material=stone_brick`, `stone_bricks` | merli e feritoie per arcieri |
| 4 Torri angolari | `stone_bricks`, montanti `log material=spruce axis=y` | pianta 5x5, altezza 12 blocchi |
| Tettoie torri angolari | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | padiglione piramidale 4 falde |
| Portale e saracinesca | `bars material=iron` (grata saracinesca), doppio battente `door material=dark_oak` | passaggio fortificato carraio |
| Pavimentazione cortile | `cobblestone`, `gravel`, `coarse_dirt`, `stone` | selciato militare drenante |
| Pozzo del cortile | `stone_bricks`, `water`, tettoia `fence material=dark_oak` + lastre | cisterna d'acqua d'emergenza |
| Maschio centrale (Keep) | `stone_bricks`, `stone_bricks variant=cracked`, `stone_bricks variant=mossy` | torre principale 9x9 su 4 piani |
| Sala del consiglio | grande camino in pietra, tavolo tattico, `carpet color=red`, `bookshelf` | quartier generale militare |
| Camera del comandante | letto a baldacchino `bed color=red`, `lectern`, forziere `chest` | alloggio nobile fortificato |
| Allarme e difesa sommitale | `bell`, `target`, `fletching_table`, `lantern hanging=true` | allestimento tattico vedetta |

## Decisioni
- 2026-11-20: inserita nel piano generale come prima grande struttura della Fase 3.
- 2026-11-23: approvato concept ufficiale `concept.jpg`, spaccato 3D `interno.jpg` su 4 livelli, elevazioni ortografiche `prospetti.jpg` e quote fisse (cinta 29x29 H=7, torri angolari 5x5 H=12, maschio 9x9 H=18).
