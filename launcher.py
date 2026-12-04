import os, sys, threading, time, webbrowser
from streamlit.web import cli as stcli

# Dentro del .exe, Streamlit arranca en modo desarrollo (su config.py
# queda fuera de site-packages al desempaquetar PyInstaller) y en ese
# modo NO se le puede fijar el puerto: ni por bandera --server.port ni
# por variable de entorno, en ambos casos se queja igual. El puerto por
# defecto ya es 8501, asi que no se fija nada.
# Ademas se apaga el modo desarrollo con su variable correcta
# (STREAMLIT_GLOBAL_DEVELOPMENT_MODE, con guion bajo antes de MODE).
os.environ["STREAMLIT_GLOBAL_DEVELOPMENT_MODE"] = "false"
os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
os.environ["STREAMLIT_BROWSER_GATHERUSAGESTATS"] = "false"

def _base():
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

def _open_browser():
    url = "http://localhost:8501"
    for _ in range(60):
        try:
            import urllib.request
            urllib.request.urlopen(url, timeout=1)
            break
        except Exception:
            time.sleep(1)
    webbrowser.open(url)

if __name__ == "__main__":
    main_py = os.path.join(_base(), "main.py")
    threading.Thread(target=_open_browser, daemon=True).start()
    sys.argv = ["streamlit", "run", main_py]
    sys.exit(stcli.main())
