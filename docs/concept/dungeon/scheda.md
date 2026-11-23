# Scheda: rovina con cripta (dungeon sotterraneo)

Ingombro in superficie: rovina isolata **9 x 9** (`RUINA = 4`, da u=-4 a +4, v=-4 a +4).
Altezza rovina in superficie: 4-6 blocchi (muri spezzati, archi crollati, colonna mozza, vegetazione infestante).
Profondità della cripta: **14 blocchi** nel sottosuolo (`PROFONDITA = 14`, `yf = ys - 14`), discesa tramite ripida rampa di scale in pietra squadrata.
Sviluppo sotterraneo: catena di sale e corridoi snodati lungo l'asse `+u` per una lunghezza complessiva di circa **67 blocchi** (`LUNGHEZZA = 67`), con camere fuori asse e cunicoli laterali bassi generati dal seme.
Palette: **canonica sotterranea/antica**. Nessuna sostituzione automatica per bioma.

---

## Pianta e scansione architettonica (Metodo v3)

```
1. SUPERFICIE — LA ROVINA ISOLATA (9 x 9, quota ys):
  +---+---+---+---+---+---+---+---+---+
  | M | M |   | . | . | . |   | M | M |  M = Muro perimetrale diroccato (stone_bricks, mossy, cracked)
  | M |   |   | . | . | . |   |   | M |  C = Colonna spezzata in ciottoli (cobblestone 2x2)
  |   |   | . | . | . | . | . |   |   |  r = Rampa di discesa in pietra (stairs stone_brick) da u=-3 a u=14
  | . | . | . | r | r | r | . | . | . |  V = Rampicanti (vines) e muschio (moss_carpet)
  | . | . | . | r | r | r | . | . | . |  L = Lapide antica o sarcofago scoperchiato
  | . | . | . | r | r | r | . | . | . |
  |   |   | . | . | . | . | . |   |   |
  | M |   |   | . | . | . |   |   | M |
  | M | M |   | . | . | . |   | M | M |
  +---+---+---+---+---+---+---+---+---+
               fronte (+u)

2. SOTTOSUOLO — IL RETICOLO DELLA CRIPTA (quota yf = ys - 14):
   Dalla scala a quota ys si scende per 14 blocchi arrivando all'imbocco sotterraneo a u=14:
   
   - SALA 1: ANTICAMERA (u = 15..23, larghezza 7-9 blocchi):
     * Sala ipogea voltata con 4 pilastri massicci (`stone_bricks`);
     * Sarcofagi in pietra e lastre muschiose lungo le pareti;
     * Pavimento in ciottoli e mattoni crepati (`cracked_stone_bricks`).

   - TRATTO 2: PRIMO CORRIDOIO DI SNODO E TRAPPOLE (u = 24..36, larghezza 3-5 blocchi):
     * Il corridoio curva e devia sull'asse v con snodi ciechi;
     * Trappola procedurale d'accesso estratta dal seme:
       - `dardi`: filo d'inciampo (`tripwire_hook` + `string`) con 2 distributori di frecce (`dispenser`) a parete;
       - `fossa`: voragine con spuntoni/stalagmiti e passerella stretta laterale;
       - `ragnatele`: corridoio ostruito da ragnatele dense (`cobweb`);
       - `magma`: pavimento incandescente di blocchi di magma (`magma_block`);
       - `tnt`: piastre a pressione nascoste su dinamite interrata.

   - SALA 3: SALA DELLO SPAWNER (u = 37..45, larghezza 7-9 blocchi):
     * Stanza quadrata centrale con gabbia mostri (`mob_spawner` di zombie, scheletri o ragni);
     * Due forzieri d'esplorazione incassati negli angoli (`chest` con `BOTTINO_DUNGEON`);
     * Ragnatele e pareti muschiose con crepe.

   - TRATTO 4: SECONDO CORRIDOIO E CUNICOLI SEGRETI (u = 46..56, larghezza 3 blocchi):
     * Corridoio di disimpegno con diramazioni e cunicoli bassi (alti 1-2 blocchi) scavati nella roccia;
     * Piccole stanze laterali cieche con forzieri nascosti dietro muri crepati.

   - SALA 5: CAMERA DEL TESORO FINALE (u = 57..65, larghezza 7 blocchi):
     * Sancta Sanctorum della cripta su pedana in pietra levigata;
     * 1 Forziere autentico del tesoro (`chest` tipo="tesoro" con gemme, libri incantati, ferro, oro);
     * 2 Forzieri-esca trappola (`trapped_chest`) posizionati su blocchi di `tnt` pronti a esplodere se aperti incautamente;
     * Lanterne delle anime (`soul_lantern`) o torce di pietrarossa per illuminazione spettrale.
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Rovina in superficie | `stone_bricks`, `stone_bricks variant=cracked`, `stone_bricks variant=mossy`, `cobblestone` | muratura antica degradata |
| Dettagli diroccati | `mossy_cobblestone_wall`, `mossy_stone_brick_stairs`, `vines`, `moss_carpet` | vegetazione e crolli |
| Rampa di discesa | `stairs material=stone_brick`, `slab material=stone_brick` | scala di accesso che scende di 14 blocchi |
| Muratura cripta | `stone_bricks`, `cracked_stone_bricks`, `cobblestone`, `deepslate_bricks` | pareti e volte ipogee solide |
| Trappola dardi | `tripwire_hook`, `string`, `dispenser`, `arrow` | trappola ad attivazione meccanica |
| Trappola fossa | `pointed_dripstone`, `cobblestone` | baratro con spuntoni sul fondo |
| Trappola calore | `magma_block` | calore sotterraneo |
| Trappola esplosiva | `tnt`, `trapped_chest`, `stone_pressure_plate` | trappole a detonazione |
| Gabbia mostri | `spawner` | spawner centrale di mob |
| Forzieri sotterranei | `chest`, `trapped_chest` | forzieri stanza e forziere finale tesoro |
| Atmosfera spettrale | `cobweb`, `soul_lantern`, `soul_torch`, `redstone_torch` | illuminazione soffusa e ragnatele |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 3.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata al 100% con la logica procedurale di `genworld/dungeon.py` (rovina 9x9 in superficie, discesa H=14, catena di 5 macro-ambienti fino a u=67 con snodi, trappole e caveau con trappole di TNT).
