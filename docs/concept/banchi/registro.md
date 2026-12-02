# Registro banchi del mercato (Claude, 2026-11-20)

`edifici.costruisci_banco` (bloccato da `tests/test_banchi.py`): pali d'abete (prima di quercia), tendone a scacchi **bianco
e un colore** (rosso per frutta e carne, blu per pesce, giallo per verdura; prima tre colori), bancone d'abete con la merce,
botti agli estremi, forziere e botte dietro, lanterna sotto il tendone. Voce "Banco del mercato" nel viewer.

## Non coincide ancora
- il tendone ora scende dal retro (y + 4) verso il cliente (y + 3) in due livelli: nel concept sono piu' gradini e le travi
  di lastre d'abete lo incorniciano;
- vasetto di papaveri e cornice con spiga sul bancone, meloni e fieno sul fianco, lato dei libri sul retro;
- pavimento misto erba e ciottoli attorno.

## Modifica dal gioco, 2026-11-28
Il proprietario ha rifatto il banco nella mini mappa "Banco del mercato" e l'ho riportato nel codice: ora il banco ha un disegno a mano, `genworld/banchi.py` (`disegna`), con test in `tests/test_banchi.py`. Il codice riproduce il suo mondo blocco per blocco (1147 uguali, 0 aggiunti, 0 tolti, 0 cambiati). Il chiosco e' piu' grande di quello della scheda:

- **Ingombro 6 x 5** (prima 5 x 3): un banco di 5 x 5 e a fianco un cavalletto di 1 x 3 con la merce; pavimento di ciottoli (anche una fila e tre celle davanti al bancone).
- **Struttura:** quattro pali di abete alti 3, parete di fondo di lastre doppie di abete con tre librerie incise, bancone di assi di **quercia** con il vasetto di papaveri, due botti e un forziere dietro, lanterna appesa sotto la trave.
- **Tendone a due falde:** scale di lana a righe (rosso e bianco, blu per il pesce, giallo per la verdura) che scendono da una trave centrale di lastre di abete coperta da lastre di lana; gronda davanti di scale di abete. Non e' piu' un tendone inclinato in un solo senso.
- **Cavalletto del fianco:** per la frutta balla di fieno, due meloni impilati e una botte; per carne, pesce e verdura ho scelto io i blocchi (fuoco da campo e affumicatoio, botte e calderone, composter e fieno): **da confermare**.
- **Venditore:** sta nel corridoio dietro il bancone (`Banco.posto_venditore`).

**Adattamento:** il disegno non si stira, si gira (i quattro versi). Il banco piu' grande occupa piu' spazio: nei lotti e sulla piazza ne entrano di meno nei posti stretti. **Aperta:** prova in gioco.
- **Cornice con la merce:** sul davanti del bancone, al centro, c'e' una cornice (`item_frame`) con la merce dentro: grano per la frutta, carne cruda, merluzzo, carota. E' un'entita', non un blocco: l'ho letta dai file delle entita' del tuo mondo e la scrivo con gli abitanti (`banchi.Cornice`). **Nel viewer non si vede** (il catalogo ha solo blocchi).


### Correzione, 2026-12-02: il bancone verso il cliente

Segnalato da Alessio in Italia v5: i chioschi della piazza davano le spalle al centro. `Banco.verso` e' il lato del cliente, ma il disegno veniva girato di `verso` giri a partire dal bancone a sud, cioe' al contrario. Ora si gira di `verso + 2` (`banchi._quarti`): in piazza i banconi guardano la fontana, nei lotti vuoti guardano la strada.