# Scheda: torre di segnalazione costiera

Torre faro di avvistamento e segnalazione luminosa posata sulle coste e sui promontori marini (`genworld/siti.py:disegna_segnale`):
- Ingombro alla base: 7 x 7 (`x-3..x+3`, `z-3..z+3`) a quota `y`, fusto 5 x 5 (`x-2..x+2`, `z-2..z+2`) fino a quota `y+14`;
- Altezza complessiva: **18 blocchi** (`y..y+17`);
- Canna interna cava: 3 x 3 (`x-1..x+1`, `z-1..z+1`) con scala a pioli a parete (`ladder`) illuminata da torce alle quote Y+4, Y+8, Y+12;
- Camminamento di ronda sommitale: sbalzo 5 x 5 a quota `y+15` con lastre di mattoni di pietra (`stone_brick_slab`), botola/pozzetto centrale e parapetto merlato di muretti in pietra (`stone_brick_wall`) a quota `y+16`;
- Faro luminoso sommitale: colonna di luminite (`glowstone`) a quota `y+15..y+16` coronata da lanterna (`lantern`) a quota `y+17`;
- Forzieri di servizio: 1 forziere al piano terra (`x+1, y+1, z-1`) e 1 forziere sul camminamento di ronda sommitale (`x, y+16, z`).

Palette: **canonica costiera in muratura solida** (mattoni di pietra, muretti di pietra, luminite, torce e lanterne). Nessuna sostituzione automatica per bioma.

---

## Pianta e scansione architettonica (Metodo v3)

```
1. PIANTA BASE E PIANO TERRA (5 x 5 con basamento 7 x 7, quota y+1):
  +---+---+---+---+---+
  | M | M | M | M | M |  M = Muratura fusto in mattoni di pietra (stone_bricks)
  | M | . | . | F | M |  p = Scala a pioli a parete nord (ladder facing=north)
  | M | . | . | . | M |  F = Forziere da magazzino al piano terra (chest tipo="faro")
  | M | . | . | p | M |  D = Porta d'accesso aperta a nord (y+1..y+2)
  | M | M | D | M | M |
  +---+---+---+---+---+
       fronte nord (-z)

2. SCANSIONE VERTICALE:
   - Quota y: basamento 7x7 in mattoni di pietra (`stone_bricks`);
   - Quota y+1..y+14: fusto snello 5x5 esterno, interno cavo 3x3;
   - Quota y+4, y+8, y+12: torce a parete (`torch`) sul lato sud per illuminare la salita;
   - Quota y+15: soletta del ballatoio 5x5 con lastre di mattoni di pietra e foro centrale per pozzetto;
   - Quota y+16: parapetto perimetrale di muretti in pietra (`stone_brick_wall`) e forziere di vedetta;
   - Quota y+15..y+17: cuore luminoso del faro con blocco di luminite (`glowstone`) e lanterna in cima (`lantern`) visibile dal mare.
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Basamento e fusto | `stone_bricks` | muratura solida resistente ai venti marini |
| Soletta ballatoio | `slab material=stone_brick` | camminamento a sbalzo sommitale |
| Parapetto merlato | `wall material=stone_brick` | protezione contro le cadute a quota Y16 |
| Scala di salita interna | `ladder facing=north` | pioli verticali per salire i 15 blocchi |
| Faro luminoso | `glowstone`, `lantern` | fascio di luce per le navi in mare |
| Torce interne | `torch` | illuminazione del vano scala a pioli |
| Forzieri faro | `chest` | scorte di vedetta e provviste |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 4 come punto di riferimento costiero.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata alle coordinate esatte di `genworld/siti.py:disegna_segnale` (base 7x7, fusto 5x5 H=18, canna interna 3x3 con pioli, faro di luminite e due forzieri).
