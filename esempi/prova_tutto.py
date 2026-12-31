"""Tutti i test, un file per processo, piu' processi insieme.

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
    file = sorted((f for f in file if f not in saltati), key=lambda f: -tempi.get(f, 1e9))
    t0, passati, rossi = time.time(), 0, []
    with ThreadPoolExecutor(a.processi) as ex:
        for fu in as_completed([ex.submit(prova, f) for f in file]):
            f, dt, codice, testo = fu.result()
            tempi[f] = round(dt, 1)
            passati += sum(int(n) for n in re.findall(r"(\d+) passed", testo))
            if codice not in (0, 5):                    # 5: nessun test nel file
                rossi.append(f)
                print(f"\n### {f}\n" + "\n".join(testo.splitlines()[-40:]), flush=True)
    os.makedirs(os.path.dirname(TEMPI), exist_ok=True)
    with open(TEMPI, "w", encoding="utf8") as f:
        json.dump(tempi, f, indent=0, sort_keys=True)
    print(f"\n{passati} test passati, {len(rossi)} file rossi su {len(file)}, {time.time() - t0:.0f} secondi"
          + (f" ({len(saltati)} file lenti saltati)" if saltati else ""))
    for f in rossi:
        print("ROSSO", f)
    return 1 if rossi else 0


if __name__ == "__main__":
    sys.exit(main())
