# Registro di Allineamento Metodo v3: Piramide del Deserto

- **Stato**: `concept.jpg`, `interno.jpg` e `scheda.md` pronti e verificati — **aperta per Claude** (nuova struttura Fase 7).
- **Misure bloccate**: piramide 23 × 23 H=13 con 2 piloni frontali, sala ipostila con mosaico terracotta, scheletri/`husk` e filo d'inciampo con `dispenser`, cripta sotterranea 9×9 a quota `y - 10` con scala perimetrale, sarcofago, trappola `stone_pressure_plate` + 3×3 `tnt` e 5 forzieri complessivi (1 sopra + 4 in cripta).

## Costruzione di Claude, 2026-11-27
Piramide (`piramidi.py`, tipo `piramide`, deserto), test in `tests/test_siti.py`, nel viewer. 23 x 23, alta 13, gradoni da un blocco con fasce di terracotta arancio e tasselli blu, due torri-pilone con il fregio e i bracieri, pronao col portale; sala ipostila 15 x 15 (soffitto a gradoni) con quattro colonne, mosaico a stella, pozzo 3 x 3, vasi, teschi, ragnatele, forziere dietro il filo d'inciampo con due distributori di frecce (riempiti da `entita_blocco`), 2 scheletri e 2 husk; rampa lungo la parete ovest fino alla cripta 9 x 9 con sarcofago, 4 forzieri, cataste d'oro e piastra a pressione sul TNT 3 x 3 al centro. Tabella `piramide` in `bauli.py`.
**Differenze note:** il pozzo e' aperto (non e' coperto da un blocco centrale) e chi ci cade finisce sulla piastra; la rampa e' una sola, non una spirale perimetrale; manca lo `spawner` opzionale in nicchia. **Aperta:** prova in gioco.
