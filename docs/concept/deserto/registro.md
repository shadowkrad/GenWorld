# Registro di allineamento: dimora del deserto

## 2026-11-14 | Doppia Lettura preventiva (Gemini)
Rilettura dell'immagine `concept.jpg` contro `scheda.md`:
1. **Terrazza praticabile a gradoni**: il tetto non e' a falde ma piatto con parapetto sagomato a gradoni in arenaria (`sandstone variant=cut` / `stairs material=sandstone`).
2. **Scaletta esterna**: una rampa di scale esterne sul fianco sale dalla quota terra fino alla terrazza panoramica superiore.
3. **Baldacchino parasole**: tendalino a strisce di lana o tappeti rossi e gialli (`wool color=red` / `wool color=yellow`) sostenuto da staccionate di betulla chiara (`fence material=birch`).
4. **Vasi di cactus**: vasi in terracotta con cactus posizionati sulla terrazza e accanto all'ingresso.
5. **Viste ortografiche**: generate in `frontale.jpg` e `laterale.jpg` con griglia da 1 blocco e quote Y.

## 2026-11-18 (Claude): implementazione `_terrazza_deserto`

Palette `concept_deserto` (nessuna sostituzione per bioma), cubo 9 x 10 x 4 e tetto piano praticabile:
- pareti `sandstone variant=smooth`, cantonali e fascia in cima di `sandstone variant=cut`, niente montanti;
- **terrazza** di arenaria liscia a base + 4 su tutta la pianta; **parapetto a gradoni** (scale e lastre di `sandstone` a
  turno) con quattro cantonali di arenaria tagliata e una torcia ciascuno;
- **scaletta esterna** sul fianco destro: cinque gradini pieni dal suolo alla terrazza, con l'imbocco aperto nel parapetto;
- **baldacchino** 3 x 4 con quattro pali di `fence birch` alti 2, tendalino di `wool` rossa e gialla a strisce e tappeto
  a scacchi di `carpet` rosso e giallo sotto;
- **vasi di cactus** (`flower_pot plant=cactus`) sulla terrazza e accanto alla porta;
- **portale** con tettoia di lastre di betulla su due pali, lanterna appesa e porta `door birch`;
- **finestre** con vetro e persiane `trapdoor birch` aperte, due sul fronte e due sul fianco sinistro.
Test in `tests/test_concept.py` (palette per ogni stile e porta, terrazza, parapetto, scaletta, baldacchino, portale).

### Cosa NON coincide ancora
1. **Rilievi sulle pareti**: nel concept ci sono gradoni d'arenaria a rilievo sotto le finestre sul fianco sinistro e
   modanature cesellate sui cantonali (`chiseled`): qui solo la fascia tagliata in cima.
2. **Pergola dell'ingresso**: nel concept e' un tetto di assi inclinato con due montanti di pietra; qui lastre piane su pali.
3. **Terreno**: sabbia attorno con arbusti secchi (`dead_bush`), un cactus alto a terra e le macchie di terra rossa:
   non ancora (dipende dal terreno del luogo, non dalla casa).
4. **Parapetto**: nel concept le sporgenze sono pochi blocchi sagomati; qui una scala si' e una lastra no su tutto il giro.
5. **Tappeto**: nel concept e' un riquadro a strisce rosse e gialle sotto il baldacchino; qui a scacchi.
6. **Spalla della scaletta esterna**: nel concept la rampa a giorno e' affiancata da una spalla/corrimano protettivo in arenaria, mentre nel codice i gradini sono aperti verso l'esterno.

