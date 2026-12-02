"""Cruscotto della generazione: una pagina nel browser che mostra a che punto e' la generazione
del mondo (barra di avanzamento, tempo che manca), i processi attivi e le ultime righe del log,
con i pulsanti per mettere in pausa e riprendere.

    C:\\venvs\\genworld\\Scripts\\python.exe strumenti\\cruscotto.py

poi http://localhost:8086 . Funziona anche su una generazione gia' partita: non le parla, guarda
da fuori (i processi di Windows, i file region gia' salvati dai lavoratori, i file di log).
L'avanzamento e' quello dei chunk scritti su disco: amulet salva a blocchi, quindi la barra
avanza a scatti di qualche centinaio di chunk."""

import ctypes
import glob
import json
import os
import re
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, RADICE)
from genworld.parallelo import chunk_presenti, coordinate_chunk  # noqa: E402

PORTA = 8086
MONDI = os.path.join(RADICE, "mondi")

_storia: list[tuple[float, int]] = []      # (istante, chunk fatti) per stimare la velocita'
_cpu_prima: dict[int, tuple[float, float]] = {}
_in_pausa: set[int] = set()
_totali: dict[int, int] = {}
_blocco = threading.Lock()


# ---------------------------------------------------------------- processi

def _processi() -> list[dict]:
    """Tutti i processi di Windows con padre, riga di comando, tempo di CPU e memoria."""
    ps = ("Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,"
          "CommandLine,KernelModeTime,UserModeTime,WorkingSetSize,CreationDate | "
          "ConvertTo-Json -Compress")
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True,
                       text=True, encoding="utf-8", errors="replace",
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    try:
        dati = json.loads(r.stdout or "[]")
    except json.JSONDecodeError:
        return []
    return dati if isinstance(dati, list) else [dati]


def _albero_generazione() -> tuple[dict | None, list[dict]]:
    """Il processo `genera_mappa.py` (il piu' recente) e tutti i suoi discendenti."""
    tutti = _processi()
    radici = [p for p in tutti if "genera_mappa.py" in (p.get("CommandLine") or "")
              and (p.get("Name") or "").lower().startswith("python")]
    if not radici:
        return None, []
    # il launcher del venv avvia a sua volta il python vero: si tiene il piu' in alto
    ids = {p["ProcessId"] for p in radici}
    radici = [p for p in radici if p["ParentProcessId"] not in ids] or radici
    radice = max(radici, key=lambda p: p.get("CreationDate") or "")
    albero, frontiera = [radice], {radice["ProcessId"]}
    while frontiera:
        figli = [p for p in tutti if p["ParentProcessId"] in frontiera
                 and p["ProcessId"] not in {q["ProcessId"] for q in albero}]
        albero += figli
        frontiera = {p["ProcessId"] for p in figli}
    return radice, albero


def _argomento(riga: str, nome: str) -> str | None:
    m = re.search(rf'{nome}\s+("([^"]+)"|(\S+))', riga)
    return (m.group(2) or m.group(3)) if m else None


def _sospesi(ids: list[int]) -> set[int]:
    """I processi fra `ids` con TUTTI i thread sospesi (ThreadWaitReason 5 = Suspended), cioe'
    messi in pausa da qualcuno (questo cruscotto, o a mano)."""
    if not ids:
        return set()
    ps = ("@(foreach ($i in @(" + ",".join(str(i) for i in ids) + ")) { "
          "$p = Get-Process -Id $i -ErrorAction SilentlyContinue; if ($p) { "
          "[pscustomobject]@{pid=$i; n=$p.Threads.Count; "
          "s=@($p.Threads | Where-Object { \"$($_.WaitReason)\" -eq 'Suspended' }).Count} } }) "
          "| ConvertTo-Json -Compress")
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True,
                       text=True, encoding="utf-8", errors="replace",
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    try:
        dati = json.loads(r.stdout or "[]")
    except json.JSONDecodeError:
        return set()
    dati = dati if isinstance(dati, list) else [dati]
    # basta che quasi tutti siano sospesi: un thread appena nato puo' non esserlo ancora
    return {int(d["pid"]) for d in dati if d.get("n") and d["s"] >= max(1, d["n"] - 1)}


def _sospendi(ids: list[int], pausa: bool) -> None:
    ntdll, k32 = ctypes.WinDLL("ntdll"), ctypes.WinDLL("kernel32")
    k32.OpenProcess.restype = ctypes.c_void_p
    sospesi = _sospesi(ids)
    for i in ids:
        # ogni sospensione va tolta una per una (Windows le conta): per riprendere si insiste
        # finche' non resta nessun thread sospeso; per mettere in pausa si sospende una volta sola
        if pausa and i in sospesi:
            continue
        h = k32.OpenProcess(0x0800, False, i)          # PROCESS_SUSPEND_RESUME
        if not h:
            continue
        if pausa:
            ntdll.NtSuspendProcess(ctypes.c_void_p(h))
        else:
            for _ in range(20):
                ntdll.NtResumeProcess(ctypes.c_void_p(h))
                if i not in _sospesi([i]):
                    break
        k32.CloseHandle(ctypes.c_void_p(h))
    if pausa:
        _in_pausa.update(ids)
    else:
        _in_pausa.difference_update(ids)


# ---------------------------------------------------------------- stato

def _coda(percorso: str, righe: int, salta=None) -> list[str]:
    try:
        with open(percorso, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 200_000))
            testo = f.read().decode("utf-8", errors="replace")
    except OSError:
        return []
    out = [r.rstrip() for r in testo.splitlines() if r.strip()]
    if salta:
        out = [r for r in out if not salta.search(r)]
    return [r if len(r) <= 400 else r[:400] + " ..." for r in out[-righe:]]


def stato() -> dict:
    radice, albero = _albero_generazione()
    ora = time.time()
    s: dict = {"ora": time.strftime("%H:%M:%S"), "attiva": radice is not None, "processi": []}

    # i log: il .log piu' recente in mondi/ e il suo .err
    logs = sorted(glob.glob(os.path.join(MONDI, "gen_*.log")), key=os.path.getmtime)
    if logs:
        log = logs[-1]
        s["log_nome"] = os.path.basename(log)
        s["log"] = _coda(log, 40)
        rumore = re.compile(r"Saving changes|Finished saving|PyMCTranslate Version|Loading level")
        s["errori"] = _coda(log[:-4] + ".err", 15, rumore)

    if radice is None:
        s["fase"] = "nessuna generazione in corso"
        return s

    riga = radice.get("CommandLine") or ""
    lato = int(_argomento(riga, "--lato") or 0)
    uscita = _argomento(riga, "--uscita") or ""
    nether = "--sottosopra" in riga
    s["mondo"] = os.path.basename(uscita.rstrip("\\/"))
    s["lato"] = lato

    # chi e' sospeso lo si chiede a Windows, non lo si ricorda: vale anche per le pause fatte a mano
    _in_pausa.clear()
    _in_pausa.update(_sospesi([p["ProcessId"] for p in albero
                               if "conhost" not in (p.get("CommandLine") or "").lower()]))
    # processi: CPU in percentuale di un core, dal tempo di CPU tra due letture
    for p in albero:
        pid = p["ProcessId"]
        cpu = ((p.get("KernelModeTime") or 0) + (p.get("UserModeTime") or 0)) / 1e7
        prima = _cpu_prima.get(pid)
        perc = None if not prima else max(0.0, 100 * (cpu - prima[1]) / max(0.1, ora - prima[0]))
        _cpu_prima[pid] = (ora, cpu)
        cmd = p.get("CommandLine") or ""
        if "conhost" in cmd.lower():
            ruolo = "console"
        elif "resource_tracker" in cmd:
            ruolo = "controllo risorse"
        elif "spawn_main" in cmd:
            ruolo = "lavoratore"
        elif pid == radice["ProcessId"] and any(q["ParentProcessId"] == pid and "genera_mappa" in
                                                (q.get("CommandLine") or "") for q in albero):
            ruolo = "avvio (venv)"
        else:
            ruolo = "principale"
        s["processi"].append({
            "pid": pid,
            "ruolo": ruolo,
            "cpu": None if perc is None else round(perc),
            "ram_mb": round((p.get("WorkingSetSize") or 0) / 2**20),
            "pausa": pid in _in_pausa,
        })
    s["in_pausa"] = bool(_in_pausa)
    s["sospesi"] = sorted(_in_pausa)

    # la fase: c'e' una cartella di lavoro genworld_* con i mondi w0, w1... -> scrittura
    cartella = os.path.dirname(uscita) or MONDI
    lavori = [d for d in glob.glob(os.path.join(glob.escape(cartella), "genworld_*"))
              if glob.glob(os.path.join(glob.escape(d), "w*"))]
    lavori = [d for d in lavori if os.path.getmtime(d) >= _avvio_processo(radice)]
    if lavori and lato:
        base = max(lavori, key=os.path.getmtime)
        if lato not in _totali:
            _totali[lato] = len(coordinate_chunk(lato))
        totale = _totali[lato]
        fatti = 0
        for w in glob.glob(os.path.join(glob.escape(base), "w*")):
            try:
                fatti += len(chunk_presenti(w, nether))
            except OSError:
                pass
        with _blocco:
            if not _storia or _storia[-1][1] != fatti:
                _storia.append((ora, fatti))
            del _storia[:-200]
            finestra = [x for x in _storia if x[0] >= ora - 1800] or _storia
        s["fase"] = "scrittura dei chunk"
        s["fatti"], s["totale"] = fatti, totale
        s["percento"] = round(100 * fatti / totale, 1)
        # fermo: nessun chunk nuovo da 15 minuti (amulet salva al massimo ogni pochi minuti)
        if _storia and ora - _storia[-1][0] > 900:
            s["fermo_min"] = round((ora - _storia[-1][0]) / 60)
        if len(finestra) >= 2 and finestra[-1][1] > finestra[0][1]:
            v = (finestra[-1][1] - finestra[0][1]) / (finestra[-1][0] - finestra[0][0])
            s["chunk_al_minuto"] = round(v * 60)
            s["mancano_min"] = round((totale - fatti) / v / 60)
    elif uscita and os.path.exists(os.path.join(uscita, "level.dat")):
        s["fase"] = "passaggi finali (unione delle regioni, villaggi, Nether)"
    else:
        s["fase"] = "preparazione (terreno, piano delle citta', modelli)"
    return s


def _avvio_processo(p: dict) -> float:
    """L'istante di avvio del processo (CreationDate di CIM, formato /Date(ms)/)."""
    m = re.search(r"(\d{10,})", str(p.get("CreationDate") or ""))
    return int(m.group(1)) / 1000 - 120 if m else 0.0


# ---------------------------------------------------------------- server

class Gestore(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def _manda(self, corpo: bytes, tipo: str) -> None:
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if self.path.startswith("/stato"):
            self._manda(json.dumps(stato()).encode(), "application/json")
        else:
            with open(os.path.join(QUI, "cruscotto.html"), "rb") as f:
                self._manda(f.read(), "text/html; charset=utf-8")

    def do_POST(self):
        if self.path in ("/pausa", "/riprendi"):
            _, albero = _albero_generazione()
            _sospendi([p["ProcessId"] for p in albero], self.path == "/pausa")
        self._manda(b"{}", "application/json")


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORTA), Gestore)
    url = f"http://localhost:{PORTA}"
    print(f"Cruscotto della generazione: {url}  (CTRL+C per chiudere)")
    if "--senza-browser" not in sys.argv:
        webbrowser.open(url)
    srv.serve_forever()


if __name__ == "__main__":
    main()
