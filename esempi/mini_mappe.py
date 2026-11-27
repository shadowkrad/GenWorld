"""Una mini mappa per ogni struttura, nella cartella dei salvataggi del client.

    python esempi/mini_mappe.py                      # tutte, in saves di "Oltre il Portale"
    python esempi/mini_mappe.py --solo piramide faro # solo alcune (chiavi del catalogo)
    python esempi/mini_mappe.py --uscita mondi/mini  # altra cartella
    python esempi/mini_mappe.py --rileggi "C:/.../saves/Piramide del deserto"   # cosa e' cambiato rispetto al codice

Un mondo che esiste gia' NON si tocca (ci puo' essere il lavoro fatto in gioco): si rigenera solo con --forza.
"""
import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from genworld import mini_mappe as MM  # noqa: E402

SAVES = r"C:\Users\Alessio Guidelli\curseforge\minecraft\Instances\Oltre il Portale\saves"
TERRENO = {"vulcano": ("Vulcano", MM.mappa_vulcano), "mura": ("Mura cittadine", MM.mappa_mura),
           "miniere": ("Miniera", MM.mappa_miniera)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--uscita", default=SAVES)
    ap.add_argument("--solo", nargs="*", default=[])
    ap.add_argument("--forza", action="store_true", help="rigenera anche i mondi che esistono gia'")
    ap.add_argument("--rileggi", default="", help="confronta una mini mappa col catalogo e basta")
    a = ap.parse_args()
    if a.rileggi:
        r = MM.rileggi_mini_mappa(a.rileggi)
        print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})
        for k in ("aggiunti", "tolti", "cambiati"):
            for riga in r[k][:40]:
                print(k, riga)
        return
    cat = MM.carica_catalogo()
    et = MM.nomi_dei_menu()
    lavori = [(k, et.get(k) or cat[k].get("nome") or k) for k in cat if not a.solo or k in a.solo]
    lavori += [(k, n) for k, (n, _) in TERRENO.items() if not a.solo or k in a.solo]
    os.makedirs(a.uscita, exist_ok=True)
    fatti = saltati = 0
    for chiave, etichetta in lavori:
        cartella = os.path.join(a.uscita, MM.nome_cartella(etichetta))
        if os.path.exists(cartella) and not a.forza:
            print(f"salto (esiste gia'): {cartella}")
            saltati += 1
            continue
        if os.path.exists(cartella) and not os.path.exists(os.path.join(cartella, "genworld_mini.json")):
            print(f"RIFIUTO: {cartella} esiste e non e' una mini mappa di GenWorld")
            saltati += 1
            continue
        t = time.time()
        if chiave in TERRENO:
            TERRENO[chiave][1](cartella, etichetta)
        else:
            MM.crea_mini_mappa(chiave, cat[chiave]["voxels"], etichetta, cartella)
        fatti += 1
        print(f"{chiave:22} -> {os.path.basename(cartella)}  ({time.time() - t:.1f} s)")
    print(f"fatte {fatti}, saltate {saltati}")


if __name__ == "__main__":
    main()
