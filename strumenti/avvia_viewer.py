"""Avvia il server locale per il 3D Voxel Viewer di GenWorld."""

import functools
import http.server
import os
import socketserver
import sys
import webbrowser

PORT = 8085
CARTELLA = os.path.dirname(os.path.abspath(__file__))


def main():
    os.chdir(CARTELLA)
    Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=CARTELLA)
    socketserver.TCPServer.allow_reuse_address = True

    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            url = f"http://localhost:{PORT}/viewer.html"
            print(f"=====================================================")
            print(f"  GenWorld 3D Voxel Viewer attivo!")
            print(f"  Apertura nel browser: {url}")
            print(f"  Premi CTRL+C nel terminale per arrestare.")
            print(f"=====================================================")
            webbrowser.open(url)
            httpd.serve_forever()
    except OSError:
        # Se la porta è occupata, prova direttamente con il file locale
        url_file = f"file:///{CARTELLA.replace(os.sep, '/')}/viewer.html"
        print(f"Porta {PORT} occupata, apertura diretta del file:")
        print(f"  {url_file}")
        webbrowser.open(url_file)


if __name__ == "__main__":
    main()
