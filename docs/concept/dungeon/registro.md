# Registro: rovina con cripta (dungeon sotterraneo)

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata alla logica di `genworld/dungeon.py`: rovina in superficie 9x9 (`RUINA = 4`), scala di discesa H=14 (`PROFONDITA = 14`), catena di sale e corridoi snodati fino a `LUNGHEZZA = 67` lungo l'asse `+u` articolata sui 5 tratti: anticamera (u=15..23), corridoio snodo 1 con trappole procedurali (dardi, fossa, magma, ragnatele, TNT a u=24..36), sala dello spawner con due forzieri (u=37..45), corridoio snodo 2 con cunicoli segreti laterali (u=46..56), camera del tesoro finale con forziere aureo e 2 forzieri-trappola sopra TNT (u=57..65). | **aperta per Claude** |
| 2026-11-24 | Gemini | Generati e posizionati render 3D `concept.jpg` (diorama assonometrico della rovina con pozzo di discesa e sale ipogee) e `interno.jpg` (spaccato architettonico ortogonale a tutta lunghezza con le 5 camere sotterranee illuminate). | **concept.jpg e interno.jpg presenti** |

## Note per Claude (costruzione, arredi e verifiche)
1. **Rispondenza 1:1 con i parametri di `genworld/dungeon.py`:**
   - La rovina in superficie ha mezza larghezza `RUINA = 4` (totale 9 x 9);
   - La discesa ha profondità `PROFONDITA = 14`, con almeno 3 blocchi di copertura rocciosa naturale (`COPERTURA = 3`) sopra il soffitto delle sale;
   - La scansione delle scatole e degli snodi lungo `+u` e l'asse perpendicolare `v` rispetta rigorosamente:
     * `U_ANTICAMERA = (15, 23)`
     * `U_CORR1 = (24, 36)` con le trappole ponderate (`TIPI_TRAPPOLA = ("dardi", "fossa", "ragnatele", "magma", "infestati", "tnt")`)
     * `U_SPAWNER = (37, 45)` con la gabbia del mob (`MOB = ("zombie", "skeleton", "spider")`) e compagni occasionali
     * `U_CORR2 = (46, 56)` con cunicoli bassi
     * `U_TESORO = (57, 65)` con forziere vero + 2 `trapped_chest` con TNT sottostante.

## Confronto di Claude con concept.jpg e interno.jpg, 2026-11-24
Agganciato al viewer. Corrispondono: rovina 9 x 9, pozzo e scala, cinque camere (anticamera, trappole con filo e distributori, spawner con forzieri, corridoio con lanterne dell'anima, tesoro con TNT sotto i forzieri). **Aggiunti** (test `TestDalConcept`): due sarcofagi di `blackstone` e torce alle pareti dell'anticamera. **Restano differenze:** la scala a pioli accanto alla rampa, il forziere dorato del tesoro (nel codice e' un forziere normale), polvere di redstone sul pavimento delle trappole. Le tre fasce di strati (terra, pietra, ardesia) nell'immagine sono di terreno, non di struttura.
