import os, sys, threading, time, webbrowser
from streamlit.web import cli as stcli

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
    sys.argv = ["streamlit", "run", main_py, "--server.port", "8501", "--server.headless", "true", "--browser.gatherUsageStats", "false"]
    sys.exit(stcli.main())
