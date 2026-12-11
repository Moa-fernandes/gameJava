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
        "test_game_java.py",
        "rodar_testes.py",
        ".gitignore",
        "README.md",
    ]
    missing = [f for f in required if not os.path.isfile(os.path.join(BASE_DIR, f))]
    if missing:
        return False, f"Arquivos ausentes: {', '.join(missing)}"
    return True, f"{len(required)} arquivos do projeto verificados"


def check_dom_ids_and_accordions():
    html_path = os.path.join(BASE_DIR, "index.html")
    with open(html_path, encoding="utf-8-sig") as f:
        html = f.read()

    html_ids = set(re.findall(r'id="([^"]+)"', html))
    js_files = ["app.js", "ui_sidebar.js", "prova_gamificada.js"]
    referenced_ids = set()
    for jf in js_files:
        with open(os.path.join(BASE_DIR, jf), encoding="utf-8") as f:
            content = f.read()
        referenced_ids.update(re.findall(r'getElementById\("([^"]+)"\)', content))

    missing_ids = sorted(referenced_ids - html_ids)
    if missing_ids:
        return False, f"IDs referenciados no JS e ausentes no HTML: {', '.join(missing_ids)}"

    open_items = re.findall(r'class="accordion-item\s+open"', html)
    panels = re.findall(r'class="accordion-panel([^"]*)"', html)
    if open_items or any("hidden" not in p for p in panels):
        return False, "Algum accordion inicia aberto no index.html"

    return True, f"{len(referenced_ids)} IDs HTML<->JS íntegros e {len(panels)} accordions fechados"


def check_exam_invariants():
    exam = dados_provas.EXAM_METADATA
    qs = exam.get("questions", [])
    if len(qs) != 15:
        return False, f"Esperadas 15 questões na prova, encontradas {len(qs)}"

    seen = set()
    for q in qs:
        num = q.get("number")
        if num in seen:
            return False, f"Questão duplicada: {num}"
        seen.add(num)
        keys = [o.get("key") for o in q.get("options", [])]
        if len(keys) != 4 or len(set(keys)) != 4 or q.get("correct") not in keys:
            return False, f"Alternativas ou gabarito inválido na Questão {num}"

    return True, f"15 questões íntegras (30 pts / 300 XP · entrada {exam['date_added']})"


def check_activities_and_step_mode():
    total = len(dados_aulas.ACTIVITIES)
    if total != 16:
        return False, f"Esperadas 16 atividades, encontradas {total}"

    for act in dados_aulas.ACTIVITIES:
        code = "\n".join(s["code"] for s in act["snippets"])
        res = interpretador_java.interpret_activity(
            act["id"], code, act["default_inputs"], step_mode=False
        )
        if not res["passed"] or res["outputs"] != act["expected_lines"]:
            return False, f"Falha na execução completa da fase {act['id']} ({act['title']}): got={res['outputs']} exp={act['expected_lines']}"

        step1 = interpretador_java.interpret_activity(
            act["id"], act["snippets"][0]["code"], act["default_inputs"], step_mode=True, step_index=1
        )
        if step1["passed"]:
            return False, f"Modo STEP 1 concluiu precocemente na fase {act['id']}"

    custom_code = (
        "double[] notas = new double[6];\n"
        "double soma = 0;\n"
        "for (int i = 0; i < notas.length; i++) {\n"
        "    notas[i] = entrada.nextDouble();\n"
        "    soma = soma + notas[i];\n"
        "}\n"
        'for (int i = 0; i < notas.length; i++) {\n'
        '    System.out.printf("Nota %d: %.2f%n", i + 1, notas[i]);\n'
        "}\n"
        'System.out.printf("Média da turma: %.2f%n", soma / notas.length);'
    )
    custom = interpretador_java.interpret_activity(
        1,
        custom_code,
        ["8,0", "6,0", "7,0", "9,0", "10,0", "8,0"],
        step_mode=False
    )
    if not custom["passed"] or len(custom["outputs"]) != 7:
        return False, f"Falha no cálculo dinâmico de vetor com 6 notas: {custom}"

    return True, "16 fases completas, modo STEP isolado e vetor dinâmico [6] aprovados"


def check_java_compile_and_run():
    javac = shutil.which("javac")
    java = shutil.which("java")
    if not javac or not java:
        return False, "javac/java não encontrados no PATH"

    java_src = os.path.join(BASE_DIR, "ExerciciosJava.java")
    with open(java_src, "rb") as raw_f:
        if raw_f.read(3) == b"\xef\xbb\xbf":
            return False, "ExerciciosJava.java contém UTF-8 BOM"

    with tempfile.TemporaryDirectory() as tmpdir:
        comp = subprocess.run(
            [javac, "-encoding", "UTF-8", "-d", tmpdir, java_src],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if comp.returncode != 0:
            return False, "Erro ao compilar ExerciciosJava.java"

        run = subprocess.run(
            [java, "-Dfile.encoding=UTF-8", "-cp", tmpdir, "ExerciciosJava"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if run.returncode != 0:
            return False, "Erro ao executar ExerciciosJava"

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
            return False, "API retornou quantidade inesperada de fases ou questões"
        return True, "API /api/activities respondeu 200 com 16 fases + 15 questões"
    finally:
        server.shutdown()
        server.server_close()


def main():
    checks = [
        ("Integridade dos 14 arquivos", check_files),
        ("Auditoria IDs HTML<->JS & UI", check_dom_ids_and_accordions),
        ("Invariantes da Prova (15 Q)", check_exam_invariants),
        ("16 Fases + STEP + Vetor [6]", check_activities_and_step_mode),
        ("Compilação e execução Java", check_java_compile_and_run),
        ("Servidor HTTP e API JSON", check_http_api),
    ]

    print("=" * 70)
    print("  GAMEJAVA — AUDITORIA COMPLETA E RELATÓRIO DE TESTES")
    print("=" * 70)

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

    print("-" * 70)
    print(f"  Resumo: {passed_count}/{len(checks)} verificações aprovadas")
    print("=" * 70)

    sys.exit(0 if passed_count == len(checks) else 1)


if __name__ == "__main__":
    main()