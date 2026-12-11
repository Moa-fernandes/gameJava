import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

import atividades
import dados_aulas
import interpretador_java

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def check_files():
    required = [
        "index.html",
        "styles.css",
        "ui_sidebar.js",
        "app.js",
        "dados_aulas.py",
        "interpretador_java.py",
        "atividades.py",
        "ExerciciosJava.java",
    ]
    missing = [f for f in required if not os.path.isfile(os.path.join(BASE_DIR, f))]
    if missing:
        return False, f"Arquivos ausentes: {', '.join(missing)}"
    return True, f"{len(required)} arquivos verificados (incluindo ExerciciosJava.java)"


def check_html_and_author():
    html_path = os.path.join(BASE_DIR, "index.html")
    with open(html_path, encoding="utf-8-sig") as f:
        html = f.read()

    tokens = [
        'id="sidebar"',
        'class="accordion-trigger"',
        'id="acc_poo_02"',
        'id="acc_poo_03"',
        'id="acc_poo_04"',
        'id="acc_poo_05"',
        'id="acc_poo_06"',
        'class="site-footer"',
        'src="ui_sidebar.js"',
        "Moacir Fernandes Jr",
        "Firjan SENAI Maracanã",
    ]
    missing = [t for t in tokens if t not in html]
    if missing:
        return False, f"Faltando no index.html: {', '.join(missing[:3])}"

    open_items = re.findall(r'class="accordion-item\s+open"', html)
    panels = re.findall(r'class="accordion-panel([^"]*)"', html)
    if open_items or any("hidden" not in p for p in panels):
        return False, "Algum accordion ainda inicia aberto no index.html"

    return True, f"{len(panels)} accordions fechados por padrão, Sobre e footer OK"


def check_activities_logic():
    total = len(dados_aulas.ACTIVITIES)
    if total != 16:
        return False, f"Esperadas 16 atividades, encontradas {total}"

    for act in dados_aulas.ACTIVITIES:
        code = "\n".join(s["code"] for s in act["snippets"])
        res = interpretador_java.interpret_activity(
            act["id"], code, act["default_inputs"], step_mode=False
        )
        if not res["passed"] or res["outputs"] != act["expected_lines"]:
            return False, (
                f"Ativ. {act['id']} ({act['title']}) -> "
                f"esperado: {act['expected_lines']} | obtido: {res['outputs']}"
            )
    return True, f"Todas as {total} fases (POO 02, 03, 04, 05, 06 e ArrayList) aprovadas"


def check_java_compile_and_run():
    javac = shutil.which("javac")
    java = shutil.which("java")
    if not javac or not java:
        return False, "javac/java não encontrados no PATH"

    java_src = os.path.join(BASE_DIR, "ExerciciosJava.java")
    with open(java_src, "rb") as raw_f:
        if raw_f.read(3) == b"\xef\xbb\xbf":
            return False, "ExerciciosJava.java contém UTF-8 BOM (\\ufeff)"

    with tempfile.TemporaryDirectory() as tmpdir:
        comp = subprocess.run(
            [javac, "-encoding", "UTF-8", "-d", tmpdir, java_src],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if comp.returncode != 0:
            err = (comp.stderr or comp.stdout).strip().splitlines()[0]
            return False, f"Erro ao compilar ExerciciosJava.java: {err}"

        run = subprocess.run(
            [java, "-Dfile.encoding=UTF-8", "-cp", tmpdir, "ExerciciosJava"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if run.returncode != 0:
            err = (run.stderr or run.stdout).strip().splitlines()[0]
            return False, f"Erro ao executar ExerciciosJava: {err}"

    return True, "ExerciciosJava.java sem BOM, compilado e executado com JDK 21"


def check_http_api():
    import urllib.request

    server = atividades.http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), atividades.GameHandler
    )
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/activities", timeout=5) as resp:
            if resp.status != 200:
                return False, f"HTTP {resp.status} em /api/activities"
            data = json.loads(resp.read().decode("utf-8"))
        if len(data.get("activities", [])) != 16:
            return False, "API retornou quantidade inesperada de atividades"
        return True, f"API /api/activities respondeu 200 na porta {port}"
    finally:
        server.shutdown()
        server.server_close()


def main():
    checks = [
        ("Arquivos do projeto", check_files),
        ("Accordions fechados & Footer", check_html_and_author),
        ("Lógica das 16 atividades", check_activities_logic),
        ("Compilação e execução Java", check_java_compile_and_run),
        ("Servidor HTTP e API JSON", check_http_api),
    ]

    print("=" * 64)
    print("  GAMEJAVA — RELATÓRIO DE TESTES")
    print("=" * 64)

    passed_count = 0
    for idx, (label, fn) in enumerate(checks, start=1):
        t0 = time.perf_counter()
        ok, detail = fn()
        dt = (time.perf_counter() - t0) * 1000
        status = "[PASS]" if ok else "[FAIL]"
        if ok:
            passed_count += 1
        print(f"  {idx:02d}. {status} {label:<30} ({dt:6.1f} ms)")
        print(f"      -> {detail}")

    print("-" * 64)
    print(f"  Resumo: {passed_count}/{len(checks)} verificações aprovadas")
    print("=" * 64)

    sys.exit(0 if passed_count == len(checks) else 1)


if __name__ == "__main__":
    main()