import http.server, os, sys, time
ROOT, PORT = sys.argv[1], int(sys.argv[2])
OUT = os.path.join(ROOT, 'out'); os.makedirs(OUT, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def do_POST(s):
        if not s.path.startswith('/upload'): s.send_response(404); s.end_headers(); return
        ext = 'mp4' if 'ext=mp4' in s.path else ('json' if 'ext=json' in s.path else 'webm')
        n = int(s.headers.get('Content-Length', 0)); data = s.rfile.read(n)
        fn = os.path.join(OUT, 'run-%d.%s' % (int(time.time()), ext))
        open(fn, 'wb').write(data); print('saved', fn, len(data), flush=True)
        s.send_response(200); s.end_headers(); s.wfile.write(b'ok')
http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
