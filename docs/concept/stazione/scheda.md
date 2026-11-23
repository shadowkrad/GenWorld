# Scheda Tecnica v3: Stazione Ferroviaria con Locomotiva (Sito d'Esplorazione)

Stazione ferroviaria d'epoca in legno d'abete con banchina su palafitte, pensilina coperta, sala d'attesa arredata, binario d'accosto e binario morto con locomotiva a vapore storica dettagliata (caldaia di carbone, ciminiera fumante, ruote in ferro, cabina, tender e carrelli ferroviari).

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_stazione`, `_disegna_stazione_a_blocchi`)
- **Sistema di Coordinate Locali**:
  - Asse $u$ lungo la rotaia: da $u = -12$ a $u = +12$ (lunghezza 25 blocchi).
  - Asse $v$ trasversale alla linea: da $v = -10$ (retro sala d'attesa) a $v = +9$ (fronte scalo).
  - Quota $h$: dislivello relativo al piano del binario ($h = 0 \Rightarrow y$, sede del piano stradale a $h = -1$).
- **Altezza Totale**: 15 blocchi (da $h = -6$ palafitte a $h = +8$ fumo ciminiera).
- **Volume Aereo Libero**: Svuotamento ad aria da $u \in [-12, 12], v \in [-10, 9], h \in [0, 8]$.

---

## 2. Componenti Architettoniche

### A. Banchina Passeggeri e Pensilina ($v \in [-4, -2]$)
- **Tavolato Banchina**: 19 x 3 in assi d'abete ($u \in [-9, 9], v \in [-4, -2]$) a quota $h = -1$.
- **Palafitte di Sostegno**: Pali verticali in tronchi d'abete da $h = -6$ a $h = -2$ posizionati a $u \in \{-8, -4, 0, 4, 8\}$ lungo i due bordi $v = -4$ e $v = -2$.
- **Ringhiera Banchina**: Parapetto in staccionata d'abete su $v = -4$ da $u = -9$ a $u = 9$ (varco porta aperto per $|u| \le 1$).
- **Pensilina a Tettoia**: Falda 19 x 3 in lastre d'abete a $h = 4$ sorretta da 4 montanti di staccionata a $u \in \{-9, -4, 4, 9\}$ con lanterne appese a $h = 3$.

### B. Sala d'Attesa Viaggiatori ($u \in [-6, 6], v \in [-9, -5]$)
- **Ingombro Pianta**: 13 x 5 blocchi.
- **Pareti**: Assi d'abete da $h = 0$ a $h = 4$, con pilastri d'angolo in tronchi d'abete scortecciati da $h = 0$ a $h = 4$.
- **Tetto a Sbalzo**: Copertura 15 x 7 in lastre d'abete a quota $h = 5$.
- **Porta d'Accesso**: Varco centrale luce 3 ad aria ($u \in [-1, 1], v = -5, h \in [0, 2]$).
- **Finestrature**: Vetrate a $u \in \{-4, 4\}$ su pareti Nord e Sud a $h = 2$.
- **Arredi**: Lanterna appesa centrale a $h = 4$, barili di deposito, banco da lavoro (`crafting_table`).

### C. Binario e Respingente ($v = 5$)
- **Massicciata**: Assi d'abete a $h = -1$ da $u = -11$ a $u = +12$.
- **Rotaia Continua**: Tratta ferrata da $u = -11$ a $u = +12$ a quota $h = 0$.
- **Respingente**: Tronco d'abete scortecciato a $u = -12, v = 5, h = 0$ con lanterna sommitale a $h = 1$.

### D. Locomotiva a Vapore e Tender ($v \in [3, 7]$)
- **Caldaia**: Blocco massiccio di carbone ($u \in [-9, -1], v \in [4, 6], h \in [1, 3]$) rinforzato da fasce di blocchi di ferro a $h = 2$ e cupola di ferro a $h = 4$.
- **Ciminiera Fumante**: Colonna di carbone a $u = -8, v = 5$ da $h = 4$ a $h = 7$, sormontata da blocco di fuoco a $h = 8$ per il fumo permanente.
- **Fanale della Motrice**: Lanterna frontale a $u = -9, v = 5, h = 2$.
- **Ruote Ferrate**: 10 blocchi di ferro a quota $h = 0$ ($u \in \{-7, -5, -3, 0, 2\}$ su $v = 3$ e $v = 7$).
- **Cacciapietre**: Scale d'abete inclinate frontali a $u = -10, v \in [4, 6], h = 0$.
- **Cabina di Guida**: Corpo 4 x 3 ($u \in [0, 3], v \in [4, 6], h \in [1, 4]$) in assi d'abete con vetrate laterali, tetto in lastre a $h = 5$ e lanterna interna.
- **Tender Carbone**: Cassone $u \in [4, 7]$ con carico di blocchi di carbone.
- **Carrelli Ferroviari**: 2 entità `minecart` posizionate sulle rotaie a $u = 10$ e $u = 12$.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Tavolato banchina e sala | `assi_ab` | `minecraft:spruce_planks` | Pavimentazione a $h = -1$ |
| Pilastri banchina | `tronco_ab` | `minecraft:spruce_log` | `[axis=y]` da $h = -6$ a $h = -2$ |
| Pilastri sala d'attesa | `tronco_ab_s` | `minecraft:stripped_spruce_log` | `[axis=y]` da $h = 0$ a $h = 4$ |
| Parapetto e montanti tettoia | `recinto_ab` | `minecraft:spruce_fence` | Recinzioni d'abete |
| Tettoie e coperture a sbalzo | `lastra_ab` | `minecraft:spruce_slab` | `[type=bottom]` a $h = 4$ e $h = 5$ |
| Caldaia e ciminiera treno | `carbone` | `minecraft:coal_block` | Blocchi neri metallici/combustibili |
| Fasce caldaia e ruote motrici | `ferro` | `minecraft:iron_block` | Parti meccaniche in ferro |
| Cacciapietre vomere treno | `scala_ab` | `minecraft:spruce_stairs` | `[facing=east]` (o opposto secondo asse) |
| Canna fumaria fumo treno | `fuoco` | `minecraft:fire` | Fumo e fiamma in cima a ciminiera |
| Tratta ferroviaria | `rotaia` | `minecraft:rail` | `[shape=east_west]` o `[shape=north_south]` |
| Finestre sala e cabina | `vetro` | `minecraft:glass` | Trasparenza vetrata |
| Illuminazione diffusa | `lanterna` / `lanterna_app` | `minecraft:lantern` | Fanale, banchina e interni |
| Arredi sala d'attesa | `barile`, `banco` | `minecraft:barrel`, `minecraft:crafting_table` | Stoccaggio e banco di lavoro |
| Convoglio posteriore | entità | `minecraft:minecart` | 2 vagoncini su rotaia |
