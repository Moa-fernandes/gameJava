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
import dados_provas
import interpretador_java

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def check_files():
    required = [
        "index.html",
        "styles.css",
        "ui_sidebar.js",
        "prova_gamificada.js",
        "app.js",
        "dados_aulas.py",
        "dados_provas.py",
        "interpretador_java.py",
        "atividades.py",
        "ExerciciosJava.java",
        ".gitignore",
        "README.md",
    ]
    missing = [f for f in required if not os.path.isfile(os.path.join(BASE_DIR, f))]
    if missing:
        return False, f"Arquivos ausentes: {', '.join(missing)}"
    return True, f"{len(required)} arquivos verificados (Java, Prova, .gitignore, README.md)"


def check_html_sidebars_and_accordions():
    html_path = os.path.join(BASE_DIR, "index.html")
    with open(html_path, encoding="utf-8-sig") as f:
        html = f.read()

    tokens = [
        'id="sidebar"',
        'id="rightSidebar"',
        'id="xpTotalBadge"',
        'id="examDateAddedSide"',
        'id="examDateDoneSide"',
        'id="examModalOverlay"',
        'class="site-footer"',
        'src="prova_gamificada.js"',
        "Moacir Fernandes Jr",
    ]
    missing = [t for t in tokens if t not in html]
    if missing:
        return False, f"Faltando no index.html: {', '.join(missing[:3])}"

    open_items = re.findall(r'class="accordion-item\s+open"', html)
    panels = re.findall(r'class="accordion-panel([^"]*)"', html)
    if open_items or any("hidden" not in p for p in panels):
        return False, "Algum accordion ainda inicia aberto no index.html"

    return True, f"Sidebars Esquerda+Direita, {len(panels)} accordions fechados e footer OK"


def check_exam_invariants():
    exam = dados_provas.EXAM_METADATA
    qs = exam.get("questions", [])
    if len(qs) != 15:
        return False, f"Esperadas 15 questões na prova, encontradas {len(qs)}"
    if not str(exam.get("date_added", "")).strip():
        return False, "Data de entrada da prova ausente"

    pts_unit = exam.get("points_per_question", 2)
    xp_unit = exam.get("xp_per_question", 20)
    seen_numbers = set()

    for q in qs:
        num = q.get("number")
        if num in seen_numbers:
            return False, f"Número de questão duplicado: {num}"
        seen_numbers.add(num)

        opts = q.get("options", [])
        keys = [o.get("key") for o in opts]
        if len(opts) != 4 or len(set(keys)) != 4:
            return False, f"Questão {num} deve ter exatamente 4 alternativas distintas"
        if q.get("correct") not in keys:
            return False, f"Gabarito '{q.get('correct')}' inválido na Questão {num}"
        if not str(q.get("prompt", "")).strip() or len(str(q.get("reason", "")).strip()) < 15:
            return False, f"Enunciado ou motivo técnico incompleto na Questão {num}"

    total_pts = len(qs) * pts_unit
    total_xp = len(qs) * xp_unit
    return True, f"15 questões íntegras ({total_pts} pts / {total_xp} XP · entrada {exam['date_added']})"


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
            return False, f"Falha na atividade {act['id']} ({act['title']})"
    return True, f"Todas as {total} fases (POO 02 a 06 e ArrayList) aprovadas"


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
        if len(data.get("activities", [])) != 16 or len(data.get("exam", {}).get("questions", [])) != 15:
            return False, "API retornou quantidade inesperada de fases ou questões da prova"
        return True, "API /api/activities respondeu 200 com 16 fases + 15 questões da prova"
    finally:
        server.shutdown()
        server.server_close()


def main():
    checks = [
        ("Arquivos, .gitignore & README", check_files),
        ("Sidebars & Accordions fechados", check_html_sidebars_and_accordions),
        ("Invariantes da Prova (15 Q)", check_exam_invariants),
        ("Lógica das 16 fases Java", check_activities_logic),
        ("Compilação e execução Java", check_java_compile_and_run),
        ("Servidor HTTP e API JSON", check_http_api),
    ]

    print("=" * 68)
    print("  GAMEJAVA — RELATÓRIO COMPLETO DE TESTES")
    print("=" * 68)

    passed_count = 0
    for idx, (label, fn) in enumerate(checks, start=1):
        t0 = time.perf_counter()
        ok, detail = fn()
        dt = (time.perf_counter() - t0) * 1000
        status = "[PASS]" if ok else "[FAIL]"
        if ok:
            passed_count += 1
        print(f"  {idx:02d}. {status} {label:<32} ({dt:6.1f} ms)")
        print(f"      -> {detail}")

    print("-" * 68)
    print(f"  Resumo: {passed_count}/{len(checks)} verificações aprovadas")
    print("=" * 68)

    sys.exit(0 if passed_count == len(checks) else 1)


if __name__ == "__main__":
    main()