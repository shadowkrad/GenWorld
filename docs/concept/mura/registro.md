# Registro di Allineamento Metodo v3: Mura e Fortificazioni Urbane

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (export nel viewer e test)
- **Riferimento Codice**: `genworld/citta.py:412-560`, `genworld/motore.py:2209-2950`
- **Ultima Revisione**: 2026-11-25 (generato diorama `concept.jpg` con cortina spessore 3 H=7, scalinata interna a 7 gradini, portale ad arco con lanterna esterna e doppia porta/botole d'abete, ponte scuro sul fossato, torrione 5x5 con cuspide e pinnacolo e torretta 4x4)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Spessore Mura | `SPESSORE_MURA = 3` blocchi | 3 blocchi lineari | Conforme |
| Altezza Cortina | `ALTEZZA_MURA = 7` blocchi | 7 blocchi di salto | Conforme |
| Camminamento di Ronda | Quota `base + 7` largo 3 blocchi | Quota `base + 7` largo 3 blocchi | Conforme |
| Merlatura Rettilinea | Alternanza dente 1 blocco sì / 1 no a `base + 7` | Dente alterno in mattoni | Conforme |
| Parapetto Cinte Curve | `stone_brick_wall` continuo a `base + 7` | Muretto di mattoni di pietra continuo | Conforme |
| Scalinate d'Accesso | 7 gradini a salire lungo l'interno cinta (`LUNGHEZZA_SCALA = 7`) | 7 gradini in `stone_brick_stairs` | Conforme |
| Portale (Varco) | Luce 3, larghezza 5, profondità 3, arco con scale rovesciate | Portale 5 x 3 con arco | Conforme |
| Chiusura Varco | Porta d'abete + pannello di botole d'abete aperte verso interno | Porta e botole d'abete | Conforme |
| Accessori Varco | Lanterna appesa a sbalzo esterno + mola agganciata a soffitto | Lanterna e mola aerea | Conforme |
| Ponte sul Fossato | Lungo 5 blocchi (fossato 3 + 2 sponde), largo 3, quercia scura | Ponte carrabile 5 x 3 | Conforme |
| Torrette 4 x 4 | 4 x 4 su cinte curve, alte fino a dy=16 con cuspide piramidale | Torrette 4 x 4 con tetto a piramide | Conforme |
| Torrioni 5 x 5 | Anello 5 x 5, mensole a beccatello a dy=6, tettoia con montanti a dy=12..14, cuspide fino a dy=19 | Torrioni monumentali H=19 | Conforme |

---

## 3. Note Costruttive
- Il sistema difensivo delle città unisce la solidità della maglia ortogonale e curvilinea con una continuità impeccabile: il camminamento di ronda attraversa le torri da parte a parte senza costringere a scendere a terra.
- Le differenze tra cinte rettilinee e cinte curve (merli contro muretto continuo, torri quadrangolari contro torrette 4x4 centrate su 22.5°) sono perfettamente codificate e armonizzate con le texture universali di Minecraft Java 1.20.4.

## Arricchimenti di Claude, 2026-11-27
Torre di guardia (`motore._torre_canon`, dy = 12): sul soppalco una cassa e due barili della ronda, lontano dal foro della scala. La torre piccola 4 x 4 non cambia.
