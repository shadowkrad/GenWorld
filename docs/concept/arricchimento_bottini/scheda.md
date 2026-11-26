# Scheda Trasversale v3: Arricchimento Castelli, Forzieri e Accessori (Fase 7)

Specifica contrattuale per arricchire di vita, ricompense esplorative, armerie e dettagli scenografici i **3 Castelli** (`fortezza`, `castello`, `castello_monumentale`, aumentandone anche leggermente la presenza sulla mappa) e le strutture d'esplorazione esistenti.

---

## 1. Potenziamento dei 3 Castelli (Densità + Dotazione Interna)

1. **Frequenza sulla mappa (`motore.py`)**:
   - Aumentare del **+25%..+35%** la densità/quota di piazzamento di `fortezze`, `castelli_rovina` e `castello_monumentale` sulle mappe grandi (riducendo leggermente il passo `celle_per` pur mantenendo la distanza minima di sicurezza dagli abitati), così il giocatore incontri rocche e castelli in ogni regione storica.
2. **Fortezza Militare (`genworld/fortezze.py`, 29×29)**:
   - Aggiungere **1 forziere di guarnigione** in almeno 2 delle 4 torri angolari 5×5 (`armeria` / frecce / viveri);
   - Nel cortile e nell'armeria del maschio: aggiungere rastrelliere con **2–4 `armor_stand`**, cataste di `barrel` e `hay_block` presso il corpo di guardia, `grindstone`, `anvil` e vasi (`decorated_pot`).
3. **Castello in Rovina (`genworld/castello.py`, 39×39)**:
   - Aggiungere **forzieri secondari nascosti** tra le macerie di una torre angolare diroccata e dietro il trono del Re Spettro, più `decorated_pot`, `skeleton_skull`, `chain` pendenti e `barrel` marciti nelle celle delle prigioni.
4. **Castello Monumentale Regio (`genworld/monumenti.py`, 45×45)**:
   - Oltre ai 2 forzieri della corona nel caveau del 3° piano del mastio, aggiungere **forzieri di servizio e d'armeria** nell'atrio a scacchi (1° piano), nella dispensa sotto il porticato del chiostro e nella camera del capitano in uno dei 4 torrioni cilindrici d'angolo, insieme a `armor_stand`, `decorated_pot`, `barrel`, `bookshelf` e `lectern`.

---

## 2. Arricchimento Forzieri e Accessori nelle Altre Strutture

| Struttura / Modulo | Forzieri & Accessori da Aggiungere / Arricchire |
|---|---|
| **`megaliti` (`ruderi.py`)** | Aggiungere 1 vaso antico (`decorated_pot`) o **1 forziere sepolto** (1 blocco sotto `moss_carpet`/`coarse_dirt`) sotto l'altare del `cromlech` e sotto la lastra del `dolmen`, così scavare nei siti megalitici premi sempre l'esploratore! |
| **`miniere` (`miniere.py`)** | Nelle camerate di giacimento dei 3 livelli sotterranei: aggiungere 1 `chest` dei minatori + 2 `barrel`, `lantern` e `tnt` (casse da mina) accanto alle vene. |
| **`cimitero` (`avamposti.py`)** | Dentro la nuova cripta 5×5 a gradoni: aggiungere **1 forziere sepolcrale** dietro/sotto la ragnatela centrale e 2 `decorated_pot` / `skeleton_skull` negli angoli. |
| **`mura` (`motore.py`)** | Nei grandi torrioni di guardia 5×5 (sul soppalco a `dy = 11`): aggiungere `barrel` di frecce/viveri o `chest` della ronda dove compatibile col chunk. |
| **`stazione` (`siti.py`)** | Nella sala d'attesa aggiungere **1 forziere bagagli/merci** (`chest` con carbone, rotaie, bussola, pane, smeraldi) accanto ai barili, e 1 `chest_minecart` tra i vagoncini! |

---

## 3. Nuove Tabelle Bottino da Registrare in `genworld/bauli.py`
- `relitto_tesoro`, `relitto_provviste`, `relitto_mappe`
- `rovine_sommerse`
- `piramide_tesoro`
- `tempio_giungla`
- `casa_fungo`
- `porto`
- `stonehenge`
- `stazione_bagagli` / `cripta_cimitero`
