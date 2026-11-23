# Scheda: ingresso delle miniere

Comprende il portale d'ingresso, il piazzale con binari e carrello all'aperto, la rampa d'accesso inclinata e il sistema di gallerie a più livelli (`genworld/miniere.py`):
1. **Portale e piazzale esterno**: fronte 7 blocchi, piazzola frontale lunga 6 blocchi (`BINARIO_FUORI = 6`).
2. **Rampa di discesa**: galleria a volta alta 5 blocchi (`ALTEZZA_GALLERIA = 5`), pendenza 1 blocco ogni 3 celle di cammino (`PASSO_RAMPA = 3`), telai di legno ogni 4 blocchi (`PASSO_TRAVE_RAMPA = 4`).
3. **Gallerie interne e giacimenti**: fino a 3 livelli di profondità (`LIVELLI_MAX = 3`), svolte a 90°, telai ogni 6 blocchi e cameroni di giacimento minerario a fine braccio.

Palette: **canonica montano-mineraria**. Adattabile per roccia/legno di bioma in modo coerente.

---

## Pianta e rilievi geometrici (Metodo v3)

```
1. PIAZZALE ESTERNO E PORTALE NELLA ROCCIA:
  +---+---+---+---+---+---+---+
  | M | P | . | B | . | P | M |  P = Pali di tronco verticali del portale (log oak axis=y)
  | M | S | . | B | . | S | M |  M = Muretti laterali di contenimento in pietra (cobblestone + wall)
  |   |   | . | B | . |   |   |  S = Staccionate verticali di rinforzo ai lati dei pali (fence oak)
  |   |   | . | B | . |   |   |  B = Rotaia / binario (rail) che corre al centro del portale
  |   | C | . | K | . |   |   |  K = Carrello da miniera (minecart) fermo all'aperto sui binari
  |   |   | . | B | . |   |   |  C = Cassa delle provviste/attrezzi (chest) sul fianco
  +---+---+---+---+---+---+---+
      fronte all'aperto (-u)

   - Prospetto Portale d'Ingresso:
     * Luce utile passaggio: larghezza 3 blocchi (tra i due pali posizionati a k=-2 e k=+2);
     * Altezza libera utile: 4 blocchi fino all'architrave in tronco orizzontale posato a quota `fy+4`;
     * Copertura: tettuccio a capanna a quota `fy+5` con assi centrali (`planks oak`) e scale rovesciate (`stairs oak`) sui fianchi;
     * Illuminazione: 2 lanterne appese (`lantern hanging=true`) sotto l'architrave a quota `fy+3`;
     * Piazzale frontale: livellato con il terreno locale, binario dritto che prosegue all'aperto per 6 blocchi con carrello da miniera e cassa d'attrezzi.

2. RAMPA D'ACCESSO INCLINATA (DISCESA A SCALARE):
   - Sezione della galleria: larghezza 3 blocchi netti, altezza libera interna 5 blocchi (`ALTEZZA_GALLERIA = 5`);
   - Pendenza: discesa di 1 blocco di quota ogni 3 blocchi di cammino lineare;
   - Armatura in legname: telai completi ogni 4 blocchi (2 montanti in tronco, 1 architrave traversa e lanterna appesa al centro sotto la trave a quota +4 per non urtare la testa);
   - Binario: rotaie inclinate posate sui gradini di discesa.

3. GALLERIE INTERNE E GIACIMENTI (FINO A 3 LIVELLI):
   - Livello 1 (Superficiale, quota Y > 0): vene di carbone (`coal_ore`) e rame (`copper_ore`);
   - Livello 2 (Medio, quota Y da 0 a -30): vene di ferro (`iron_ore`), oro (`gold_ore`) e lapislazzuli (`lapis_ore`);
   - Livello 3 (Profondo / Deepslate, quota Y < -30): roccia d'ardesia (`deepslate`), vene di pietrarossa (`deepslate_redstone_ore`) e diamanti (`deepslate_diamond_ore`);
   - Camere terminali di giacimento: caverne a cupola (raggio 5) con filone concentrato e carrello con forziere (`chest_minecart`).
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Pali e architravi del portale | `log material=oak axis=y`, `log material=oak axis=x/z` | montanti e traverse massicce |
| Rinforzi e tettuccio | `fence material=oak`, `planks material=oak`, `stairs material=oak` | staccionate e falde di copertura |
| Muri di contenimento | `cobblestone`, `wall material=cobblestone` | muretti laterali contro franamenti |
| Binari | `rail`, `powered_rail` | rotaie centrali lungo tutto il percorso |
| Carrelli da miniera | `minecart`, `chest_minecart` | veicoli di trasporto materiale |
| Armatura gallerie | `log material=oak`, `fence material=oak` | telai di sicurezza ogni 4-6 blocchi |
| Forzieri e attrezzi | `chest`, `barrel`, `crafting_table`, `furnace` | scorte minatori e banco riparazioni |
| Illuminazione gallerie | `lantern hanging=true`, `torch` | lanterne appese alle traverse |
| Minerali superficiali | `coal_ore`, `copper_ore`, `iron_ore` | nei livelli alti in pietra comune |
| Minerali profondi | `deepslate_iron_ore`, `deepslate_gold_ore`, `deepslate_diamond_ore` | nei livelli bassi in ardesia |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 3.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata alle costanti di `genworld/miniere.py` (portale largo 7 con luce 3x4, piazzale con binari fuori 6 blocchi e carrello, rampa H=5 a passo 3, telai ogni 4 blocchi e 3 livelli di profondità con giacimenti).
