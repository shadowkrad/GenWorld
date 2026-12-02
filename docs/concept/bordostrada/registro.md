# Registro bordostrada (Claude, 2026-11-21)

`genworld/bordostrada.py` rifatto dal concept, bloccato da `tests/test_bordostrada.py`; voce "Bordo strada" nel viewer:
- **pietra miliare** 1x4x1: piede di mattoni muschiosi, due corsi di mattoni, lanterna accesa in cima;
- **santella** 3x5x3, aperta verso la strada: gradini di ciottoli davanti, zoccolo muschioso, tre lati di mattoni, altare
  scolpito con due candele, vasi di papaveri sui lati, tetto a lastre con il colmo d'abete, lanterna appesa;
- **carovana** 7x5x4: carro coperto con pianale d'abete, ruote di botole di quercia, baule, fieno e botte, tendone a botte di
  lana bianca e gialla con la lanterna sotto, e davanti il fuoco con i ceppi (invariato: serve alla logica del mercante).

## Non coincide ancora
- il cartello di quercia della miliare (non sta in una cella sola); le stanghe di traino e la lanterna a braccio sul retro
  della carovana; il tendone e' a due livelli, non curvo; il sentiero a lastre attorno alla santella.


## Modifica dal gioco, 2026-12-02

Alessio ha rifatto i tre pezzi nel suo mondo; riportati in `genworld/bordostrada.py` (ritorno: 0 blocchi aggiunti o tolti, restano 6 giunture di staccionata verso botole e fieno che il gioco ricalcola).

- **Miliare:** piede di mattoni muschiosi, un corso di mattoni, la lanterna in cima e un cartello di quercia sul lato della strada (1 x 3 x 2; il cartello del concept ora c'e').
- **Santella:** edicola bassa larga 5: fondo e fianchi di mattoni alti due con la candela nella nicchia, piano di ciottoli con gradini davanti e ai lati, un vaso di papaveri sul fianco, tetto di gradini di mattoni con la lastra d'abete.
- **Carovana:** solo il carro, senza il fuoco: ruote di botole di quercia sui mozzi di staccionata, pianale di lastre d'abete con le sponde di botole, la panca del carrettiere, baule, botte e fieno, tendone a righe di gradini e lastre di lana bianca e gialla, lanterna appesa a un braccio davanti.

**Nel codice:** i pezzi sono dati in un riferimento fisso e si girano con `_gira` (celle e proprieta'): prima la carovana girata a +z/-z era specchiata. Il miliare ha un verso (il cartello guarda la strada) e la posa lo mette a tre celle dalla strada con il cartello a due; la santella occupa 5 x 3. I gradini e le lastre di lana si scrivono col nome universale (`u:`).