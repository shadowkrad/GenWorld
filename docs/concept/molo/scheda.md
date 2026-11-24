# Scheda Tecnica v3: Molo Portuale Procedurale (Fase 6)

Infrastruttura portuale marittima/fluviale procedurale su palafitte sommerse, tavolato continuo in assi, ringhiere laterali con imbocco libero e lanterne marittime su pali d'ormeggio.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/porti.py` (`molo`, `_lunghezza_molo`)
- **Ingombro Pianta**:
  - Lunghezza: parametrica tra 8 e 18 blocchi lungo l'asse longitudinale ($x = 0$ lato terraferma, $x = L-1$ testata al largo).
  - Larghezza: 3 blocchi fissi ($z \in [0, 2]$).
- **Altezza Totale**: 8 blocchi (da quota fondale $y = 0$ a quota lanterne $y = 7$):
  - Pali sommersi: 5 blocchi di altezza da quota $y = 0$ a quota $y = 4$ (`PALI = 5`).
  - Tavolato di calpestio: quota $y = 5$.
  - Ringhiera laterale: quota $y = 6$.
  - Lanterne di segnalazione: quota $y = 7$.
- **Legno regionale**: Adattato al bioma d'appartenenza (`spruce` per climi freddi/temperati, `oak` per pianure, o legni autoctoni).

---

## 2. Pianta Quotata e Disposizione Modulare

```
               [Fianco Nord: z = 0]
       x=0   x=1   x=2   x=3   x=4   x=5 ... x=L-1 (Testata)
      +-----+-----+-----+-----+-----+-----+-----+
z = 0 |  T  |  T  | P/L |  R  | P/L |  R  | P/L |  (Pali e lanterne ogni 4 blocchi)
z = 1 |  T  |  T  |  T  |  T  |  T  |  T  |  T  |  (Corsia centrale libera)
z = 2 |  T  |  T  | P/L |  R  | P/L |  R  | P/L |
      +-----+-----+-----+-----+-----+-----+-----+
               [Fianco Sud: z = 2]

Legenda:
T = Tavolato in assi (y = 5)
R = Ringhiera in staccionata (y = 6)
P/L = Palo montante sommerso (y = 0..4) con ringhiera (y = 6) e Lanterna (y = 7)
x = 0..1: Imbocco da terraferma privo di ringhiere per agevole accesso carrelli/pedoni
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Componente Strutturale | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Tavolato del molo | `assi` | `minecraft:spruce_planks` (o `oak_planks`) | Quota $y = 5$ su $z \in [0, 2]$ |
| Pali portanti sommersi | `tronco` | `minecraft:spruce_log` (o `oak_log`) | `[axis=y]` da $y = 0$ a $y = 4$ a $x \pmod 4 == 0$ e $x = L-1$ su $z \in \{0, 2\}$ |
| Ringhiera di sicurezza | `recinto` | `minecraft:spruce_fence` (o `oak_fence`) | Quota $y = 6$ lungo $z \in \{0, 2\}$ per $x \ge 2$ |
| Lanterne di segnalazione | `lanterna` | `minecraft:lantern` | `[hanging=false,waterlogged=false]` a quota $y = 7$ sui pali montanti ($x \ge 2$) |

---

## 4. Note d'Installazione & Ormeggio
- L'imbocco a terra ($x < 2$) è mantenuto volutamente privo di staccionate per consentire il raccordo continuo con la banchina stradale urbana o costiera.
- La testata al largo garantisce ormeggio per barche e battelli procedurali ai due fianchi.
