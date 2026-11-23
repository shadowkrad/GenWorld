# Scheda: tempio sommerso

Tempio antico sottomarino allagato nelle profondità marine (`genworld/siti.py:disegna_sommersa`):
- Ingombro fondale: piattaforma 15 x 15 (`x-7..x+7`, `z-7..z+7`) a quota `y-2..y-1` in prismarino;
- Sala del tempio: 13 x 13 x 8 (`x-6..x+6`, `z-6..z+6`, quota `y..y+7`), interamente allagata d'acqua;
- 4 Colonne angolari monumentali: alte 10 blocchi (`y..y+9`) in prismarino scuro (`dark_prismarine`) coronate da lanterne marine (`sea_lantern`) a quota Y10;
- 4 Colonne interne: alte 4 blocchi in prismarino con lanterne marine a quota Y5;
- Ingressi aperti: a Nord e Sud larghi 3 blocchi e alti 4;
- Sancta Sanctorum centrale: podio 3x3 in prismarino scuro a quota Y1..Y2 con al centro un blocco d'oro massiccio (`gold_block`) a quota Y3 e 2 forzieri sommersi (`chest` tipo="sommersa");
- Presidio guardiani: boss Guardiano Anziano (`elder_guardian`) e 4 guardiani d'élite.

Palette: **canonica monumentale sottomarina** (prismarino, prismarino scuro, mattoni di prismarino, lanterne marine, blocco d'oro). Nessuna sostituzione automatica per bioma.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA SALA SOMMERSA ALLAGATA (13 x 13, quota y+1):
  +---+---+---+---+---+---+---+---+---+---+---+---+---+
  | C | M | M | M | M | . | . | . | M | M | M | M | C |  C = Colonna angolare 1x1 H=10 (dark_prismarine + sea_lantern)
  | M | . | . | . | . | . | . | . | . | . | . | . | M |  M = Pareti perimetrali (prismarine_bricks)
  | M | . | . | . | . | . | . | . | . | . | . | . | M |  P = Pilastro interno H=4 con sea_lantern in cima (quota y+5)
  | M | . | . | P | . | . | . | . | . | P | . | . | M |  O = Podio cerimoniale con blocco d'oro (gold_block a Y+3)
  | M | . | . | . | . | . | . | . | . | . | . | . | M |  F = Forzieri del tempio sommerso (chest)
  | M | . | . | . | . | p | p | p | . | . | . | . | M |  p = Base podio 3x3 in dark_prismarine
  | . | . | . | . | . | F | O | F | . | . | . | . | . |  D = Ingressi aperti nell'acqua a Nord e Sud (larghi 3)
  | M | . | . | . | . | p | p | p | . | . | . | . | M |
  | M | . | . | . | . | . | . | . | . | . | . | . | M |
  | M | . | . | P | . | . | . | . | . | P | . | . | M |
  | M | . | . | . | . | . | . | . | . | . | . | . | M |
  | M | . | . | . | . | . | . | . | . | . | . | . | M |
  | C | M | M | M | M | . | . | . | M | M | M | M | C |
  +---+---+---+---+---+---+---+---+---+---+---+---+---+
                       fronte sud (+z)
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Fondale spianato | `prismarine` | basamento 15x15 di posa |
| Pareti perimetrali | `prismarine_bricks` | muratura marina regolare a mattoni |
| Colonne angolari (H=10) | `dark_prismarine`, `sea_lantern` | torrette d'angolo con luce marina in cima |
| Pilastri interni (H=4) | `prismarine`, `sea_lantern` | 4 sostegni con lanterna marina |
| Podio del tesoro | `dark_prismarine` | basamento 3x3 elevato di 2 blocchi |
| Blocco d'oro centrale | `gold_block` | cuore prezioso del tempio sommerso |
| Forzieri sommersi | `chest` | 2 casse con bottino oceanico |
| Fluido interno | `water` | interno completamente sommerso |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 4 come dungeon marino.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata alle coordinate esatte di `genworld/siti.py:disegna_sommersa` (sala 13x13x8, colonne H=10 con sea_lantern, podio 3x3 con blocco d'oro centrale e due forzieri).
