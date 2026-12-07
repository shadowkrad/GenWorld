# Registro mulino (Claude, 2026-11-18)

Costruzione dedicata `_costruisci_mulino`: torre 7x7 con piano terra di mattoni di pietra (cantonali e zoccolo di
ciottoli, qualche mattone crepato) e piano alto di assi e tronchi di quercia scura, tetto a piramide di scale di
quercia scura con guglia di tronco e bandiera bianca, albero d'abete sul fianco sinistro con croce di staccionata e vele
di lana bianca (raggio 5, fuori dal lotto). Con lotto largo >= 13: granaio d'abete 5x5 aperto davanti, con tetto a
due falde, balle di fieno, baule, barile e scala a pioli. Con >= 5 blocchi davanti alla torre: campicello di grano
con acqua e recinto d'abete. Sentiero di ciottoli dalla porta. Bloccato da `TestMulino`.

## Non coincide ancora
- ringhiera sul cornicione e finestre ad arco; tetto con cornicione piu' ampio e gradoni irregolari;
- lanterna su palo e pozzetto a destra; orto con carote e fiori; muschio sulla pietra; colline a terrazze e alberi;
- vele piu' larghe (ora una striscia per braccio).

## Rifatto a mano da Alessio, 2026-12-07 (`genworld/mulini.py`)
Il mulino abitativo e' ora il disegno di Alessio dal mondo "Mulino Abitativo": 20 x 17, torre tonda di mattoni su base
di ciottoli, pale di lana sul davanti (fino a y+20), annesso di legno a ovest, campo di grano con l'acqua, sentiero,
lampione, forzieri, barili, fumatoio, banco da fabbro, pioli. Ritorno dal suo mondo: 1172 blocchi uguali, 0 mancanti,
0 in piu', 0 cambiati. Erba alta, fiori e l'albero stanno solo nel diorama. Nei villaggi il lotto si progetta 20 x 20;
nei lotti piu' piccoli resta il mulino parametrico di prima (le note sopra valgono per quello). Nessuna entita'.
Test: `tests/test_mulini.py`.
