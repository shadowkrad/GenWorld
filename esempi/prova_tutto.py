"""Tutti i test, un file per processo (i file lenti una classe per processo), piu' processi insieme.

    python esempi/prova_tutto.py             # tutto
    python esempi/prova_tutto.py --veloci    # solo i file che l'ultima volta sono durati meno di 20 secondi
    python esempi/prova_tutto.py citta case  # solo i file col nome che contiene una di queste parole

I tempi restano in `mondi/tempi_test.json` (non versionato): i file lenti partono per primi, cosi' alla fine nessun
processo resta solo ad aspettarne uno."""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPI = os.path.join(RADICE, "mondi", "tempi_test.json")
VELOCE = 20.0
LENTO = 30.0              # oltre questi secondi un file si divide


def pezzi(file: str) -> list[str]:
    """Le classi di un file lento, chieste a pytest (cosi' non ne resta fuori nessuna); se qualcosa non torna, il file."""
    r = subprocess.run([sys.executable, "-m", "pytest", file, "--collect-only", "-q", "-p", "no:cacheprovider"],
                       cwd=RADICE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    nodi = [riga.strip().replace("\\", "/") for riga in r.stdout.splitlines() if "::" in riga]
    if r.returncode or not nodi or any(n.count("::") < 2 for n in nodi):
        return [file]
    return sorted({file + "::" + n.split("::")[1] for n in nodi})


def prova(file: str) -> tuple[str, float, int, str]:
    t = time.time()
    r = subprocess.run([sys.executable, "-m", "pytest", file, "-q", "-p", "no:cacheprovider", "--tb=short"],
                       cwd=RADICE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return file, time.time() - t, r.returncode, r.stdout + r.stderr


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("parole", nargs="*")
    ap.add_argument("--veloci", action="store_true")
    ap.add_argument("--processi", type=int, default=max(1, min(6, (os.cpu_count() or 2) // 2)))
    a = ap.parse_args()
    tempi = {}
    if os.path.exists(TEMPI):
        with open(TEMPI, encoding="utf8") as f:
            tempi = json.load(f)
    file = [os.path.relpath(f, RADICE).replace("\\", "/") for f in glob.glob(os.path.join(RADICE, "tests", "test_*.py"))]
    if a.parole:
        file = [f for f in file if any(p in os.path.basename(f) for p in a.parole)]
    saltati = [f for f in file if a.veloci and tempi.get(f, 0) >= VELOCE]
    file = [f for f in file if f not in saltati]
    t0, passati, rossi, somma = time.time(), 0, [], {}
    with ThreadPoolExecutor(a.processi) as ex:
        lenti = [f for f in file if tempi.get(f, 0) >= LENTO]
        lavori = [f for f in file if f not in lenti] + [p for g in ex.map(pezzi, lenti) for p in g]
        lavori.sort(key=lambda f: -tempi.get(f, 1e9))
        for fu in as_completed([ex.submit(prova, f) for f in lavori]):
            f, dt, codice, testo = fu.result()
            tempi[f] = round(dt, 1)
            somma[f.split("::")[0]] = somma.get(f.split("::")[0], 0.0) + dt
            passati += sum(int(n) for n in re.findall(r"(\d+) passed", testo))
            if codice not in (0, 5):                    # 5: nessun test nel file
                rossi.append(f)
                print(f"\n### {f}\n" + "\n".join(testo.splitlines()[-40:]), flush=True)
    tempi.update({f: round(t, 1) for f, t in somma.items()})
    os.makedirs(os.path.dirname(TEMPI), exist_ok=True)
    with open(TEMPI, "w", encoding="utf8") as f:
        json.dump(tempi, f, indent=0, sort_keys=True)
    print(f"\n{passati} test passati, {len(rossi)} rossi su {len(file)} file ({len(lavori)} pezzi), {time.time() - t0:.0f} secondi"
          + (f" ({len(saltati)} file lenti saltati)" if saltati else ""))
    for f in rossi:
        print("ROSSO", f)
    return 1 if rossi else 0


if __name__ == "__main__":
    sys.exit(main())
