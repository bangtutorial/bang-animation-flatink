"""Serve a project folder so the production sheet can also copy FILES (the clay video clips) to the clipboard.

    python serve_sheet.py --dir path/to/project [--port 8791]
    then open  http://localhost:8791/sheet.html

Why a server: a web page may put text and PNG images on the clipboard, never a video file. This small local server does it
for the page: a click on a video tile asks it to place that file on the operating system's clipboard (as if it had been
copied in the file manager), and the user pastes it into the video tool with Ctrl+V.

Safety: listens on 127.0.0.1 only; copies only files that sit inside --dir and have a media extension. The request must
carry the header the served sheet sends (a page from another site cannot add it without a pre-flight this server refuses),
or come from the sheet opened as a file (Origin: null). The worst such a request can do is put one of the project's own
media files on the clipboard.
Windows uses PowerShell Set-Clipboard, macOS osascript, Linux wl-copy or xclip (text/uri-list) when installed.
"""
import argparse
import functools
import http.server
import json
import os
import shutil
import subprocess
import sys
import urllib.parse

ap = argparse.ArgumentParser()
ap.add_argument('--dir', default='.')
ap.add_argument('--port', type=int, default=8791)
a = ap.parse_args()
ROOT = os.path.realpath(a.dir)
MEDIA = {'.mp4', '.mov', '.webm', '.png', '.jpg', '.jpeg', '.webp', '.mp3', '.wav'}


def copy_file(path):
    """Put one file on the OS clipboard as a file. Returns (ok, message)."""
    if sys.platform == 'win32':
        env = dict(os.environ, SHEET_COPY_PATH=path)      # via the environment: spaces and quotes stay intact
        r = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                            'Set-Clipboard -LiteralPath $env:SHEET_COPY_PATH'], capture_output=True, text=True, timeout=20, env=env)
        return r.returncode == 0, (r.stderr or '').strip()
    elif sys.platform == 'darwin':
        cmd = ['osascript', '-e', 'on run argv', '-e', 'set the clipboard to (POSIX file (item 1 of argv))', '-e', 'end run', path]
    else:
        uri = 'file://' + urllib.parse.quote(path)
        tool = shutil.which('wl-copy') or shutil.which('xclip')
        if not tool:
            return False, 'install wl-copy or xclip'
        args = [tool, '-t', 'text/uri-list'] if tool.endswith('wl-copy') else [tool, '-selection', 'clipboard', '-t', 'text/uri-list']
        r = subprocess.run(args, input=uri.encode(), capture_output=True, timeout=10)
        return r.returncode == 0, r.stderr.decode(errors='ignore').strip()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    return r.returncode == 0, (r.stderr or '').strip()


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split('?')[0] == '/__sheet/ping':
            return self._json(200, {'ok': True, 'copy_file': True})
        return super().do_GET()

    def do_OPTIONS(self):                      # no cross-origin pre-flight is ever approved
        self.send_response(403)
        self.end_headers()

    def end_headers(self):                     # a rebuilt sheet must never come from the browser cache
        self.send_header('Cache-Control', 'no-store')
        if self.headers.get('Origin') == 'null':   # the sheet opened as a file may read the answer to its copy request
            self.send_header('Access-Control-Allow-Origin', 'null')
        super().end_headers()

    def do_POST(self):
        # allowed: the served sheet (same origin, custom header) or the sheet opened as a file (Origin: null). Either way the
        # server only ever puts a media file from inside --dir on the clipboard.
        from_file = self.headers.get('Origin') == 'null'
        if self.path != '/__sheet/copy-file' or not (self.headers.get('X-Sheet') == '1' or from_file):
            return self._json(403, {'ok': False, 'error': 'not allowed'})
        try:
            data = json.loads(self.rfile.read(int(self.headers.get('Content-Length', '0'))) or b'{}')
            rel = urllib.parse.unquote(str(data.get('path', ''))).lstrip('/')
            full = os.path.realpath(os.path.join(ROOT, rel))
            if os.path.commonpath([ROOT, full]) != ROOT or not os.path.isfile(full):
                return self._json(404, {'ok': False, 'error': 'no such file in the project'})
            if os.path.splitext(full)[1].lower() not in MEDIA:
                return self._json(403, {'ok': False, 'error': 'not a media file'})
            ok, msg = copy_file(full)
            print('copy-file', rel, 'ok' if ok else 'FAILED ' + msg, flush=True)
            return self._json(200 if ok else 500, {'ok': ok, 'error': msg, 'file': os.path.basename(full)})
        except Exception as e:                 # never take the server down for one bad request
            return self._json(500, {'ok': False, 'error': str(e)})


srv = http.server.ThreadingHTTPServer(('127.0.0.1', a.port), functools.partial(Handler, directory=ROOT))
print('serving %s  ->  http://localhost:%d/sheet.html' % (ROOT, a.port), flush=True)
srv.serve_forever()
