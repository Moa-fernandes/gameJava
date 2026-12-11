import json
import os
import threading
import unittest
import urllib.request

import atividades
import dados_aulas
import interpretador_java

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class TestAllGameJavaModules(unittest.TestCase):
    def test_01_all_project_files_exist(self):
        files = [
            "index.html",
            "styles.css",
            "ui_sidebar.js",
            "app.js",
            "dados_aulas.py",
            "interpretador_java.py",
            "atividades.py"
        ]
        for fname in files:
            fpath = os.path.join(BASE_DIR, fname)
            self.assertTrue(os.path.isfile(fpath), f"Arquivo ausente: {fname}")
            self.assertGreater(os.path.getsize(fpath), 150)

    def test_02_author_info_and_footer_tokens(self):
        self.assertIn("Moacir Fernandes Jr", dados_aulas.AUTHOR_INFO["name"])
        self.assertIn("Firjan SENAI Maracanã", dados_aulas.AUTHOR_INFO["student_line"])
        self.assertIn("Desenvolvimento de Sistemas", dados_aulas.AUTHOR_INFO["student_line"])
        self.assertIn("©", dados_aulas.AUTHOR_INFO["copyright"])
        self.assertIn("Moacir Fernandes Jr", dados_aulas.AUTHOR_INFO["copyright"])

        with open(os.path.join(BASE_DIR, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for token in ['id="sidebar"', 'class="accordion-trigger"', 'class="site-footer"', 'src="ui_sidebar.js"']:
            self.assertIn(token, html)

    def test_03_all_activities_pass_across_poo03_poo05_poo06(self):
        self.assertEqual(len(dados_aulas.ACTIVITIES), 12)
        for act in dados_aulas.ACTIVITIES:
            full_code = "\n".join(s["code"] for s in act["snippets"])
            res = interpretador_java.interpret_activity(
                act["id"], full_code, act["default_inputs"], step_mode=False
            )
            self.assertTrue(res["passed"], f"Falhou na atividade {act['id']}: {res}")
            self.assertEqual(res["outputs"], act["expected_lines"])

    def test_04_http_api_returns_activities_about_and_author(self):
        server = atividades.http.server.ThreadingHTTPServer(
            ("127.0.0.1", 0), atividades.GameHandler
        )
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/activities", timeout=5) as resp:
                self.assertEqual(resp.status, 200)
                payload = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(len(payload["activities"]), 12)
                for key in ["fase_1", "fase_2", "poo_03", "poo_05", "poo_06"]:
                    self.assertIn(key, payload["about"])
                self.assertIn("Moacir Fernandes Jr", payload["author"]["copyright"])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
