import http.server
import json
import os
import urllib.parse

from dados_aulas import ACTIVITIES, AUTHOR_INFO, LESSONS_ABOUT
from dados_provas import EXAM_METADATA
from interpretador_java import interpret_activity

PORT = 8080
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class GameHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        super().end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/activities":
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            payload = {
                "activities": ACTIVITIES,
                "about": LESSONS_ABOUT,
                "author": AUTHOR_INFO,
                "exam": EXAM_METADATA
            }
            self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
            return
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/run":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            payload = json.loads(body or "{}")
            act_id = int(payload.get("activity_id", 1))
            code = payload.get("code", "")
            inputs = payload.get("inputs", [])
            step_mode = bool(payload.get("step_mode", False))
            step_index = int(payload.get("step_index", 0))

            result = interpret_activity(
                act_id,
                code,
                inputs,
                step_mode=step_mode,
                step_index=step_index
            )
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(result, ensure_ascii=False).encode("utf-8"))
            return

        self.send_response(404)
        self.end_headers()


if __name__ == "__main__":
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), GameHandler) as httpd:
        print(f"GameJava rodando em http://127.0.0.1:{PORT}")
        httpd.serve_forever()