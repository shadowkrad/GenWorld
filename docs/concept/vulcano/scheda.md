# Scheda: caldera del vulcano

Comprende il cono montuoso vulcanico, il cratere sommitale con lago di lava, le fumarole attive e le colate laviche solidificate lungo i valloni (`genworld/vulcani.py` e `genworld/pietre.py`):
1. **Geometria del cono**: raggio alla base R = 30..52 blocchi (estensione 60..100 blocchi), altezza H = 42..78 blocchi sopra la base, profilo concavo naturale.
2. **Cratere sommitale**: raggio cratere `rc = R // 5` (almeno 4 blocchi), profondità invasata 8..15 blocchi.
3. **Lago magmatico**: lago di lava attiva (`lava`) sul fondo del cratere a quota `quota_orlo - profondita_cratere * 0.45`.
4. **Fumarole e colate**: fumarole fumanti sull'orlo con colonne di fumo persistente altissimo, sponde di ossidiana e ossidiana piangente (`obsidian`, `crying_obsidian`), pendici scanalate con basalto, pietra nera lucida (`polished_blackstone`), venature dorate (`gilded_blackstone`) e magma (`magma_block`).

Palette: **canonica vulcanica / nether-adjacent geologica**. Nessuna sostituzione automatica per bioma.

---

## Pianta e rilievi geologici (Metodo v3)

```
1. CRATERE E LAGO MAGMATICO (SEZIONE VERTICALE CIMA):
   Quota Orlo: sommità del cono (H=42..78 sopra quota base)
   
        [Fumarola]                                      [Fumarola]
         (fumo alto)                                     (fumo alto)
           /\    \                                     /    /\
          /  \    \___   --- ORLO DEL CRATERE ---  ___/    /  \
         /    \_______ \                         / _______/    \
        /      (ossidiana)                     (ossidiana)      \
       /                \   [LAGO DI LAVA]    /                  \
      /                  \~~~~~~~~~~~~~~~~~~~/                    \
     /                    \  LAVA ARDENTE   /                      \
    /                      \_______________/                        \
   /                                                                 \
  /                PENDICI DI PIETRA NERA E BASALTO                   \

   - Elementi dell'Orlo Sommitale:
     * Fumarole attive: blocchi di fuoco da campo (`campfire signal_fire=true`) posati su balla di fieno (`hay_block axis=y`) nascosta sotto la roccia per emettere una colonna di fumo denso visibile a chilometri;
     * Ossidiana e lacrime viola: corone di `obsidian` e `crying_obsidian` (9% sul cratere) lungo il bordo del cratere;
     * Lago magmatico: vasca di lava ardente (`lava`) con blocchi incandescenti di magma (`magma_block`) sul fondale.

2. PENDICI, VALLONI E COLATE BASALTICHE:
   - Pendio concavo: pendenza dolce alla base che si impenna verso l'orlo;
   - Colate laviche canalizzate: la lava trabocca dai varchi più bassi dell'orlo e scende lungo i valloni di massima pendenza fino a raffreddarsi;
   - Roccia vulcanica (`genworld/pietre.py` e `motore.py`):
     * Pietra nera levigata (`polished_blackstone`, ~7% sui fianchi) che simula la crosta lavica basaltica liscia;
     * Pietra nera dorata (`gilded_blackstone`, ~0.5% sui fianchi) con venature auree generate dal calore magmatico;
     * Blocchi di basalto (`basalt`, `smooth_basalt`), `blackstone` e tufo (`tuff`).
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Lago di lava | `lava` | fluido magmatico attivo nel cratere e nei canali |
| Fondali e crosta magmatica | `magma_block` | roccia incandescente che scotta al calpestio |
| Orlo e sponde del cratere | `obsidian`, `crying_obsidian` | roccia vetrosa vulcanica e ossidiana piangente (~9%) |
| Fumarole attive | `campfire signal_fire=true`, `hay_block axis=y` | colonna di fumo denso verticale permanente (~3% cratere) |
| Pendici vulcaniche | `polished_blackstone`, `blackstone`, `basalt`, `smooth_basalt` | roccia nera basaltica e crosta lucida |
| Venature auree | `gilded_blackstone` | minerale d'oro nativo nelle scorie vulcaniche (~0.5%) |
| Ceneri e detriti | `basalt`, `tuff`, `gravel` | detriti e sfasciume lavico |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 3 come culmine paesaggistico montano.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata alle formule geometriche e litologiche di `genworld/vulcani.py` e `genworld/pietre.py` (profilo concavo R=30..52 H=42..78, cratere con lago di lava, fumarole di fumo alto con fieno, ossidiana piangente e pendici in pietra nera lucida e dorata).
