# Scheda Tecnica v3: Locomotiva a Vapore con Tender (Fase 6)

Locomotiva ferroviaria a vapore d'epoca procedurale a blocchi (in sostituzione del vecchio template esterno `Steamtrain`), dotata di caldaia in blocchi di carbone con fasce di ferro, ciminiera alta con fumo permanente, faro a lanterna, vomere cacciapietre in scale d'abete, 10 ruote motrici in ferro, cabina di guida arredata, tender porta-carbone e convoglio di carrelli.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py:975-1006` (in `_disegna_stazione_a_blocchi`)
- **Ingombro Asse Lineare ($u$)**: da $u = -10$ (vomere anteriore) a $u = +7$ (coda tender), esteso a $u = +12$ con i due carrelli rimorchiati (lunghezza motrice 18 blocchi, convoglio 23 blocchi).
- **Ingombro Trasversale ($v$)**: da $v = 3$ a $v = 7$ (larghezza 5 blocchi compreso ingombro delle ruote, asse del binario a $v = 5$).
- **Altezza Complessiva ($h$)**: 9 blocchi (da $h = 0$ piano rotaie a $h = 8$ fumo ciminiera):
  - Caldaia: quota $h = 1 .. 3$.
  - Cupola superiore: quota $h = 4$.
  - Ciminiera: colonna da $h = 4$ a $h = 7$, con fuoco/fumo a $h = 8$.
  - Cabina di guida: quota $h = 1 .. 5$.

---

## 2. Anatomia Meccanica a Blocchi

### A. Caldaia, Fasce di Pressione e Ciminiera
- **Corpo Caldaia**: Parallelepipedo massiccio 9 x 3 x 3 in blocchi di carbone (`coal_block`) da $u = -9$ a $u = -1$ per $v \in [4, 6], h \in [1, 3]$.
- **Fascia e Cupola in Ferro**: Fasce orizzontali in blocchi di ferro (`iron_block`) a $h = 2$ e cupola d'espansione a $h = 4$ per $u \in [-9, -1], v = 5$.
- **Ciminiera Verticale**: Colonna in blocchi di carbone a $u = -8, v = 5$ da $h = 4$ a $h = 7$.
- **Effetto Fumo Permanente**: Blocco di fuoco (`fire`) a $h = 8$ sopra la ciminiera, simulante l'emissione continua di fumo denso.
- **Fanale Frontale di Marcia**: Lanterna (`lantern`) posta in testa alla caldaia a $u = -9, v = 5, h = 2$.

### B. Carrello Ruote e Cacciapietre
- **Ruote Ferrate (10 ruote)**: Blocchi di ferro a quota $h = 0$ disposti a $u \in \{-7, -5, -3, 0, 2\}$ sui due fianchi $v = 3$ e $v = 7$.
- **Cacciapietre / Vomere Frontale**: Serie di scale d'abete (`spruce_stairs`) inclinate a $u = -10, v \in [4, 6]$ a quota $h = 0$.

### C. Cabina del Macchinista
- **Struttura**: Vano 4 x 3 x 4 in assi d'abete (`spruce_planks`) da $u = 0$ a $u = 3$ per $v \in [4, 6], h \in [1, 4]$.
- **Spazio Interno di Guida**: Cavo ad aria da $u = 1$ a $u = 2$ a $v = 5, h \in [1, 3]$ con lanterna a sospensione a $h = 3$.
- **Vetrate d'Ispezione**: Blocchi di vetro laterali a $u = 1, 2$ su $v = 4$ e $v = 6$ a quota $h = 2$.
- **Tettoia della Cabina**: Lastre d'abete (`spruce_slab`) 4 x 3 a quota $h = 5$.

### D. Tender e Vagoni
- **Tender Porta-Combustibile**: Cassone da $u = 4$ a $u = 7$ per $v \in [4, 6], h \in [1, 2]$ con sponde in assi d'abete e carico di carbone a $h = 3$.
- **Carrelli Ferroviari**: 2 entità `minecart` posizionate sulle rotaie a $u = 10$ e $u = 12$.

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Meccanica | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Caldaia e ciminiera | `carbone` | `minecraft:coal_block` | Blocchi metallici/combustibili neri |
| Fasce, cupola e ruote motrici | `ferro` | `minecraft:iron_block` | Parti meccaniche in ferro forgiato |
| Vomere cacciapietre anteriore | `scala_ab` | `minecraft:spruce_stairs` | `[facing=east]` (o direzione opposta) |
| Canna fumaria fumo | `fuoco` | `minecraft:fire` | Fumo e fiamma in cima a ciminiera |
| Fanale frontale | `lanterna` | `minecraft:lantern` | `[hanging=false]` a prua |
| Cabina di guida e tender | `assi_ab`, `lastra_ab` | `minecraft:spruce_planks`, `minecraft:spruce_slab` | Carpenteria in legno d'abete |
| Vetrate cabina | `vetro` | `minecraft:glass` | Finestre d'ispezione laterali |
| Illuminazione interna cabina | `lanterna_app` | `minecraft:lantern` | `[hanging=true]` a intradosso |
| Vagoni convoglio | entità | `minecraft:minecart` | 2 carrelli su rotaia |
