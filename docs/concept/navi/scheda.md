# Scheda Tecnica v3: Veliero d'Alto Mare Procedurale (Fase 6)

Grande imbarcazione a vela d'alto mare procedurale (in sostituzione dei vecchi modelli `.schem` di navi), dotata di scafo affusolato in legno scuro con linea di galleggiamento corretta, ponte di coperta in abete, stiva di carico sottocoperta, due alberi maestri con grandi vele spiegate di lana bianca, bompresso di prua, timone di poppa e cabina del capitano arredata con forzieri.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/monumenti.py` (`pianifica_navi`), `genworld/porti.py` (`_barche_al_largo`)
- **Ingombro Pianta**: 25 blocchi di lunghezza (asse prua-poppa) x 7 blocchi di larghezza massima (baglio maestro).
- **Altezza Totale**: 18 blocchi:
  - Opera viva (scafo immerso sotto `livello_mare`): pescaggio di 3 blocchi (quota $-3 .. 0$).
  - Opera morta (bordo libero e castelli): 4 blocchi sopra il mare (quota $1 .. 4$).
  - Alberatura velica: 14 blocchi di altezza dal ponte di coperta fino alla coffa e al vertice dell'albero di maestra (quota $4 .. 18$).
- **Posizionamento**: Solo in acque marine profonde (`mare vero`), con margine libero d'acqua circolare.

---

## 2. Anatomia della Nave e Allestimento

### A. Scafo, Prua e Cassero di Poppa
- **Chiglia e Rota**: Tronchi di quercia scura scortecciati (`stripped_dark_oak_log`) lungo l'asse centrale.
- **Fasciame dello Scafo**: Assi e scale di quercia scura (`dark_oak_planks`, `dark_oak_stairs`) modellate per conferire idrodinamicità:
  - Prua rastremata con scale rovesciate verso la chiglia e bompresso aggettante in tronchi d'abete lungo 4 blocchi.
  - Cassero di poppa rialzato di 1 blocco con cabina di comando, timone a ruota e lanterna di poppa appesa a sbalzo.
- **Ponte di Coperta**: Tavolato in assi d'abete (`spruce_planks`) con parapetto in staccionate d'abete (`spruce_fence`).
- **Stiva di Carico Sottocoperta**: Boccaporto centrale 2 x 2 con scala a pioli per scendere tra barili di provviste, sacchi di grano e forziere di bordo.

### B. Alberatura, Pennoni e Velatura
- **Due Alberi Verticali**:
  - Albero di trinchetto (prua): colonna in tronchi d'abete alta 11 blocchi.
  - Albero di maestra (centro-poppa): colonna in tronchi d'abete alta 14 blocchi con coffa di vedetta a botole.
- **Pennoni Orizzontali**: Staccionate d'abete estese trasversalmente per 5 e 7 blocchi.
- **Vele Spiegate al Vento**: Ampie superfici curve a campana in blocchi di lana bianca (`white_wool`) con sfumature inferiori in lana grigio chiaro (`light_gray_wool`).
- **Sartiame**: Corde e stralli realizzati con catene di ferro (`chain`) e ragnatele/staccionate tese tra gli alberi e i bordi dello scafo.

### C. Allestimenti di Bordo e Cabina del Capitano
- **Cabina di Poppa**: Tavolo cartografico, leggio con carte nautiche, letto e forziere del capitano (`pescatore` o `tesoro`).
- **Ormeggio**: Ancora di tribordo realizzata con catene e incudine di ferro.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Navale | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Chiglia e costolature | `tronco_ds_s` | `minecraft:stripped_dark_oak_log` | `[axis=x]` o `[axis=z]` |
| Fasciame scafo esterno | `assi_ds`, `scala_ds` | `minecraft:dark_oak_planks`, `minecraft:dark_oak_stairs` | Sagomatura idrodinamica |
| Ponte di coperta | `assi_ab` | `minecraft:spruce_planks` | Tavolato calpestabile a quota mare + 1 |
| Alberi maestri | `tronco_ab` | `minecraft:spruce_log` | `[axis=y]` fino a quota +18 |
| Pennoni e ringhiere | `recinto_ab` | `minecraft:spruce_fence` | Carpenteria leggera d'abete |
| Vele gonfie di vento | `lana_bianca` | `minecraft:white_wool` | Superfici veliche a vela quadra |
| Stralli e sartie | `catena` | `minecraft:chain` | `[axis=y]` tese sui pennoni |
| Lanterna di poppa e stiva | `lanterna_app` | `minecraft:lantern` | `[hanging=true]` sul cassero e sottocoperta |
| Boccaporto e discesa stiva | `botola_ab`, `pioli` | `minecraft:spruce_trapdoor`, `minecraft:ladder` | Boccaporto centrale 2x2 e scala per la stiva |
| Carico della stiva | `barile`, `fieno`, `forziere` | `minecraft:barrel`, `minecraft:hay_block`, `minecraft:chest` | Provviste, balle di grano e cassa di stiva |
| Cabina del Capitano (poppa) | `cartografia`, `leggio`, `letto`, `forziere` | `minecraft:cartography_table`, `minecraft:lectern`, `minecraft:red_bed`, `minecraft:chest` | Carte nautiche, cuccetta e forziere del capitano |

---

## 4. Bottino e Carte Nautiche
- **Tabella Loot**: `tesoro` / `shipwreck_treasure`
- **Contenuto tipico**: Pepite d'oro (8-24), smeraldi (2-6), bussola (1), orologio (1), mappe del tesoro sepolto, bottiglie d'esperienza, lingotti di ferro e cannocchiale.
