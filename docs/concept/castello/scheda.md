# Scheda: castello in rovina

Ingombro complessivo in superficie: cinta quadrata **39 x 39** (mezzo lato `K = 19`, cortile interno 35 x 35 netto).
Altezza mura cinta: **8 blocchi** (`ALTEZZA_MURA = 8`, con merlature crollate, brecce e macerie).
Maschio sventrato: **15 x 15** (`MEZZO_MASCHIO = 7`, `CENTRO_MASCHIO = -6`), altezza residua 14-16 blocchi.
Profondità della cripta sotterranea: **14 blocchi** sotto il cortile (`PROFONDITA = 14`, `yf = ys - 14`), sviluppo lineare lungo l'asse `+u` per una lunghezza di circa 75 blocchi sull'asse `VC = -5`.
Palette: **canonica invecchiata/rovina**. Nessuna sostituzione automatica per bioma.

---

## Pianta e scansione architettonica (Metodo v3)

```
1. SUPERFICIE — CINTA E CORTE (39 x 39, quota ys):
  +---+---+---+-----------------------------------+---+---+---+
  | T | T | T | . . . . . BRECCIA NORD . . . . . . | T |   |   |  T = 4 Torri angolari (parzialmente crollate)
  | T | T |   |                                   |   | T |   |  M = Mura 8 blocchi in stone_bricks, cracked, mossy
  | T |   |   |   +---------------------------+   |   |   |   |  K = Maschio sventrato 15 x 15 (u = -6, v = 0)
  +---+---+---+   | K | K | K | K | K | K | K |   +---+---+---+  P = Portale sfondato (cancello divelto, catene)
  | .         |   | K | . | . | T | . | . | K |   |         . |  T = Trono del Re Spettro (Re Spettro Aldovrando)
  | M         |   | K | . | . | r | . | . | K |   |         M |  r = Scala a chiocciola scura verso la cripta
  | U         |   | K | . | . | . | . | . | K |   |         U |  C = Cortile invaso da erbacce, lapidi e ossa
  | R         |   | K | . | . | . | . | . | K |   |         R |  W = Pozzo prosciugato (forziere nascosto a Y-4)
  | E         |   +---------------------------+   |         E |  S = Torre con spawner scheletri/zombie
  |           |                                   |           |
  | C         |                                   |         C |
  | R         |        [CORTILE IN ROVINA]        |         R |
  | O         |                                   |         O |
  | L         |     [W]               [Alberi     |         L |
  | L         |   (pozzo)              Morti]     |         L |
  | .         |                                   |         . |
  +---+---+---+-------------------+---+---+---+---+---+---+---+
  | T |   |   | . . . . . | P | P | P | . . . . . | T | T | T |
  |   | T |   |           | P | P | P |           | T | T |   |
  |   |   |   |          (portale rotto)          | T |   |   |
  +---+---+---+-----------------------------------+---+---+---+
                       fronte ingresso (+u)

2. SOTTOSUOLO — CRIPTA E CAVEAU (quota yf = ys - 14, asse v = -5):
   La scala a chiocciola dal maschio scende da u=-10 a u=3 raggiungendo la quota della cripta (yf):
   - Stanza 1: ANTICAMERA (u = 4..12, larghezza 7):
     * Sala ipogea con pilastri in pietra squadrata e sarcofagi muschiosi;
   - Stanza 2: CORRIDOIO DELLE TRAPPOLE (u = 13..28, larghezza 5):
     * Due stazioni con fili d'inciampo a u=17 e u=24 (`tripwire_hook` + `string`);
     * Distributori di frecce incassati nei muri a quota yf+1 (`dispenser facing=inward`);
     * Piastre di pressione su TNT nascosto sotto il pavimento;
   - Stanza 3: IL BARATRO / FOSSA (u = 29..39, larghezza 7):
     * Pavimento assente tra u=32 e u=36 con sponda di salto; fondo della fossa con spuntoni/stalagmiti;
   - Stanza 4: CAMERA DELLO SPAWNER (u = 40..48, larghezza 7):
     * Spawner centrale (scheletri o zombie), ragnatele dense (`cobweb`) e due forzieri;
   - Stanza 5: PRIGIONI ANCESTRALI (u = 49..63, larghezza 9):
     * Corridoio centrale con 4 celle laterali chiuse da sbarre in ferro (`bars material=iron`), scheletri e forziere segreto;
   - Stanza 6: CAVEAU DEL TESORO FINALE (u = 64..72, larghezza 7):
     * Guardiano finale (spawner di cave_spider), forziere del tesoro (`chest` tipo="tesoro"), blocchi d'oro e urne antiche.
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Mura diroccate | `stone_bricks`, `stone_bricks variant=cracked`, `stone_bricks variant=mossy`, `cobblestone` | muratura antica degradata con crepe |
| Macerie e detriti | `cobblestone`, `mossy_cobblestone`, `gravel`, `coarse_dirt` | cumuli di crollo nei varchi e nel cortile |
| Portale sfondato | `dark_oak_fence`, `chain`, `iron_bars`, travi `log material=dark_oak` | battenti divelti e macerie d'arco |
| Cortile in rovina | `coarse_dirt`, `grass_block`, `short_grass`, `fern`, scheletri `bone_block` | vegetazione incolta, lapidi e ossa |
| Maschio sventrato | `stone_bricks` con brecce, travi spezzate `log dark_oak`, `cobweb` | muri crollati con interno esposto |
| Trono del Re Spettro | `stairs material=stone_brick`, `slab stone_brick`, drappi neri/rossi | trono antico su pedana a quota ys+1 |
| Cripta: muratura | `deepslate_bricks`, `cracked_deepslate_bricks`, `stone_bricks` | sale ipogee umide e buie |
| Cripta: trappole | `tripwire_hook`, `string`, `dispenser`, `arrow`, `tnt` | congegni di difesa sotterranea attivi |
| Cripta: prigioni | `bars material=iron`, porte di ferro arrugginite | celle carcerarie con catene |
| Cripta: tesoro | `chest`, `gold_block`, `raw_gold_block` | ricompensa finale nel caveau |
| Illuminazione spettrale | `soul_lantern`, `soul_torch`, `redstone_torch` | luce fredda bluastra e flebile |

## Decisioni
- 2026-11-20: inserito come seconda grande struttura della Fase 3.
- 2026-11-23: bloccate le quote e i percorsi definiti in `genworld/castello.py`: cinta 39x39, maschio 15x15 e cripta a 6 stanze a profondità -14.
