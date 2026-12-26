from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from functools import partial
import webbrowser
handler=partial(SimpleHTTPRequestHandler,directory=str(Path(__file__).resolve().parent))
with ThreadingHTTPServer(('127.0.0.1',8765),handler) as server:
    url=f'http://127.0.0.1:{server.server_port}/'
    print('One Sky',url,'Ctrl+C to stop')
    webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
