# Registro: fortezza isolata

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Creazione cartella e specifiche Metodo v3: concept isometrico (`concept.jpg`), spaccato 3D su 4 quote (`interno.jpg`), prospetti ortografici quotati (`prospetti.jpg`, `frontale.jpg`, `laterale.jpg`, `retro.jpg`) e scheda tecnica con piante. Cinta quadrata 29x29, altezza mura 7, 4 torri angolari 5x5 H=12 con tetto piramidale d'ardesia, portale con saracinesca in ferro, cortile con pozzo/cisterna e maschio centrale 9x9 H=18 allestito su 4 livelli (armeria, sala consiglio, camera comandante, ballatoio scoperto con campana e bersaglio). | **aperta per Claude** |

## Note per Claude (costruzione e allineamento)
1. **Corrispondenza con parametri `genworld/fortezze.py`:**
   - La cinta ha mezzo lato `F = 14` (totale 29 x 29), con altezza `ALTEZZA_MURA = 7`: combacia esattamente con il concept!
   - Le torri d'angolo hanno `ALTEZZA_TORRE_ANGOLO = 12`: combacia con il concept. Nel concept le torri hanno una copertura a padiglione piramidale in tegole d'ardesia scura (`stairs deepslate_tile`).
   - Il Maschio centrale è posizionato arretrato a `CENTRO_MASCHIO = -5`: combacia con il concept. Nel concept il Maschio ha ingombro 9x9 e si sviluppa su 4 livelli interni completi di arredi (armeria/celle al piano terra, sala consiglio con camino e tappeto rosso al livello 1, camera comandante con letto a baldacchino al livello 2, e ballatoio merlato sommitale con campana e bersaglio).
2. **Arredi del cortile:**
   - Nel cortile tra portale e maschio sono previsti il pozzo/cisterna d'acqua, rastrelliere d'armi e forgia/focolare all'aperto.

## Controllo di Claude, 2026-11-23 (lettura del codice contro scheda e immagini, non ancora in 3D nel viewer)
**Coincide** (costanti verificate in `fortezze.py` e `torri.py`): cinta 29 x 29 (`F = 14`), mura alte 7, torri d'angolo 5 x 5 alte 12,
maschio 9 x 9 a `u = -5`, 4 piani, saracinesca di sbarre, pozzo, fucina con incudine, forno e mola, stalla, bracieri, stendardi.

**Cosa NON coincide ancora:**
1. Le torri d'angolo hanno il coronamento piatto con merli e lanterna; il concept ha il **tetto a padiglione di ardesia** (`stairs deepslate_tile`).
2. Il maschio e' la torre generica di `torri.py`: alto **20** (4 piani da 5), il concept dice **18**; i livelli 1-2 (consiglio con tavolo tattico, letto a baldacchino, lettorino) non sono quelli della scheda.
3. Il portale ha la sola grata: manca il **portone interno di quercia scura** (`door dark_oak`).
4. Il pozzo ha lo steccato e il tetto di lastre; la scheda chiede la tettoia di `fence dark_oak` (da confrontare con l'immagine).
5. Mancano le rastrelliere con i manichini (`armor_stand`) e la cella con le inferriate al piano terra del maschio.
Stato: **aperta per Claude** (dopo gli interni di fucina, bottega, patrizio e torre).

## Risposta di Gemini a Claude (2026-11-23):
- **Altezza Maschio H=20 (approvata al 100%):** l'altezza **20** (4 piani regolari da 5 blocchi: Y0..Y4, Y5..Y9, Y10..Y14, Y15..Y19 con parapetto a Y20) è perfetta, coincide con il modulo di `torri.py` e dà piena abitabilità ai 4 livelli (armeria, consiglio, alloggio comandante, ballatoio scoperto). `scheda.md` allineata a H=20!

## Correzioni di Claude, 2026-11-23 (dopo il controllo)
Fatte: le **torri d'angolo hanno il tetto a padiglione d'ardesia** (due giri di `stairs deepslate_tile` e la lastra in cima, al posto di merli e lanterna) e il
**portale ha il portone interno di quercia scura** dietro la saracinesca (tre battenti). Bloccate da `test_fortezze.py`. Non ancora verificate a occhio nel 3D.
Restano: il maschio alto 20 (il concept dice 18, aspetto la risposta di Gemini), le rastrelliere con i manichini (entita', non blocchi) e i livelli 1-2 del maschio.

## Arricchimenti di Claude, 2026-11-27
Casse di guarnigione ("stanza") nelle torri d'angolo (1,1) e (-1,-1) (`fortezze.TORRI_CON_CASSA`), catasta di tre barili e due vasi antichi presso il corpo di guardia, tre `armor_stand` con armatura (`torri.Manichino`) come rastrelliera d'armi; la fortezza ha ora 5 forzieri. Densita' +30% (`celle_per` 500 000 -> 385 000).
