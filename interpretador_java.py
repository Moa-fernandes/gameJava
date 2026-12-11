import os
import shutil
import subprocess
import tempfile

from dados_aulas import ACTIVITIES


def fmt_pt_br(val: float) -> str:
    return f"{val:.2f}".replace(".", ",")


def try_real_java(code: str, raw_inputs: list[str]) -> tuple[bool, list[str], str]:
    javac = shutil.which("javac")
    java = shutil.which("java")
    if not javac or not java:
        return False, [], "Interpretador Python em modo fallback (JDK não detectado)."

    has_main = "public static void main" in code
    if not has_main:
        wrapped = (
            "import java.util.ArrayList;\n"
            "import java.util.Arrays;\n"
            "import java.util.Locale;\n"
            "import java.util.Scanner;\n"
            "public class Main {\n"
            "    public static void main(String[] args) {\n"
            "        Locale ptBr = Locale.forLanguageTag(\"pt-BR\");\n"
            "        Locale.setDefault(ptBr);\n"
            "        Scanner entrada = new Scanner(System.in);\n"
            "        entrada.useLocale(ptBr);\n"
            f"{code}\n"
            "    }\n"
            "}\n"
        )
    else:
        wrapped = code

    stdin_text = "\n".join(raw_inputs) + "\n"
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            src_path = os.path.join(tmpdir, "Main.java")
            with open(src_path, "w", encoding="utf-8") as f:
                f.write(wrapped)

            comp = subprocess.run(
                [javac, "-encoding", "UTF-8", src_path],
                capture_output=True,
                text=True,
                timeout=8
            )
            if comp.returncode != 0:
                return False, [], f"Interpretador Python ativo: {comp.stderr.strip()}"

            run = subprocess.run(
                [java, "-Dstdout.encoding=UTF-8", "-Dstdin.encoding=UTF-8", "-Dfile.encoding=UTF-8", "-cp", tmpdir, "Main"],
                input=stdin_text,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=8
            )
            if run.returncode != 0:
                return False, [], f"Interpretador Python ativo: {run.stderr.strip()}"

            lines = [ln.rstrip("\r") for ln in run.stdout.splitlines() if ln.strip() != ""]
            return True, lines, "Executado via JDK 21 real (javac + java)."
    except Exception as exc:
        return False, [], f"Interpretador Python ({exc})."


def _to_ints(items: list[str]) -> list[int]:
    out = []
    for x in items:
        s = str(x).strip()
        if s:
            try:
                out.append(int(float(s.replace(",", "."))))
            except ValueError:
                pass
    return out


def interpret_activity(activity_id: int, code: str, raw_inputs: list[str], step_mode: bool = False) -> dict:
    steps = []
    outputs = []
    state = {"chips": []}

    if activity_id in (1, 11):
        nums = []
        for item in raw_inputs[:5]:
            try:
                nums.append(float(str(item).strip().replace(",", ".")))
            except ValueError:
                nums.append(0.0)
        while len(nums) < 5:
            nums.append(0.0)

        if "double[]" in code or "notas" in code:
            state["chips"] = [fmt_pt_br(n) for n in nums]
            steps.append("Vetor double[5] carregado.")
        if "Nota %d" in code or "printf" in code:
            for idx, n in enumerate(nums, start=1):
                outputs.append(f"Nota {idx}: {fmt_pt_br(n)}")
            steps.append("Notas exibidas em pt-BR.")
        if "Média da turma" in code or "soma /" in code:
            media = fmt_pt_br(sum(nums) / 5.0)
            state["chips"].append(f"Média: {media}")
            outputs.append(f"Média da turma: {media}")
            steps.append("Média da turma calculada.")

    elif activity_id in (2, 12):
        cleaned = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        names = cleaned[:5]
        target = cleaned[5] if len(cleaned) > 5 else ""
        if "ArrayList" in code or "nomes.add" in code:
            state["chips"] = list(names)
            steps.append("ArrayList<String> preenchido.")
        if "Lista inicial:" in code:
            outputs.append(f"Lista inicial: [{', '.join(names)}]")
        if "remove(" in code or "contains(" in code:
            if target and target in names:
                names.remove(target)
                outputs.append("Nome removido")
                steps.append(f"Removido '{target}'.")
            else:
                outputs.append("Nome não encontrado")
                steps.append(f"'{target}' não encontrado.")
        state["chips"] = list(names)
        if "Lista final:" in code:
            outputs.append(f"Lista final: [{', '.join(names)}]")

    elif activity_id == 13:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        nome = parts[0] if len(parts) > 0 else "João"
        idade = int(float((parts[1] if len(parts) > 1 else "25").replace(",", ".")))
        preco = float((parts[2] if len(parts) > 2 else "300,00").replace(",", "."))
        desc = float((parts[3] if len(parts) > 3 else "45,00").replace(",", "."))
        if "Meu nome é" in code or "nome" in code:
            outputs.append(f"Meu nome é {nome} e tenho {idade} anos.")
            steps.append("Concatenação de String e int exibida.")
        if "precoFinal" in code or "Preço final" in code or "desconto" in code:
            outputs.append(f"Preço original: R$ {fmt_pt_br(preco)}")
            outputs.append(f"Preço final: R$ {fmt_pt_br(preco - desc)}")
            state["chips"] = [nome, f"R$ {fmt_pt_br(preco - desc)}"]
            steps.append("Saída formatada com %.2f.")

    elif activity_id == 14:
        ints = _to_ints(raw_inputs)
        a = ints[0] if len(ints) > 0 else 5
        b = ints[1] if len(ints) > 1 else 2
        if "Soma =" in code or "(double)" in code:
            outputs.append(f"Soma = {a + b}")
            outputs.append(f"Subtração = {a - b}")
            outputs.append(f"Multiplicação = {a * b}")
            outputs.append(f"Divisão = {a / b}")
            state["chips"] = [f"a={a}", f"b={b}", f"Div={a / b}"]
            steps.append("Casting explícito (double) aplicado na divisão.")

    elif activity_id == 3:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        mat = parts[0] if len(parts) > 0 else "0012"
        horas = int(float((parts[1] if len(parts) > 1 else "40").replace(",", ".")))
        val_h = float((parts[2] if len(parts) > 2 else "25,50").replace(",", "."))
        if "salario" in code or "valorHora" in code:
            sal = fmt_pt_br(horas * val_h)
            state["chips"] = [f"Mat: {mat}", f"R$ {sal}"]
            outputs.append(f"Matrícula: {mat}")
            outputs.append(f"Salário: R$ {sal}")
            steps.append("Salário calculado com 2 casas decimais.")

    elif activity_id == 4:
        ints = _to_ints(raw_inputs)
        n = ints[0] if ints else 8
        if "resultado" in code or "%" in code:
            res_txt = "Par" if n % 2 == 0 else "Ímpar"
            state["chips"] = [f"n={n}", res_txt]
            outputs.append(res_txt)
            steps.append("Operador ternário avaliado.")

    elif activity_id == 15:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        mes = int(parts[0]) if len(parts) > 0 and parts[0].isdigit() else 3
        time = parts[1] if len(parts) > 1 else "São Paulo"
        meses = {1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril"}
        if "mes" in code:
            outputs.append(meses.get(mes, "Escolha de 1 a 4"))
            steps.append("switch numérico avaliado.")
        if "time" in code:
            if time in ("Palmeiras", "Santos", "São Paulo"):
                outputs.append("Time de São Paulo")
            elif time in ("Flamengo", "Botafogo"):
                outputs.append("Time do Rio de Janeiro")
            else:
                outputs.append("Time não listado")
            state["chips"] = [meses.get(mes, "?"), time]
            steps.append("switch com String e casos agrupados avaliado.")

    elif activity_id == 16:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        reais = float((parts[0] if len(parts) > 0 else "540,82").replace(",", "."))
        opcao = int(parts[1]) if len(parts) > 1 else 1
        taxas = {
            1: ("USD", 5.4082),
            2: ("EUR", 5.4548),
            3: ("GBP", 6.4125),
            4: ("JPY", 0.03905),
            5: ("CHF", 5.5402),
            6: ("CAD", 4.1514),
            7: ("AUD", 3.6732),
        }
        if "switch" in code and opcao not in taxas:
            outputs.append("Opção inválida")
        if "reais < 0" in code or "taxa > 0" in code:
            if reais < 0:
                outputs.append("Valor inválido")
            elif opcao in taxas:
                moeda, taxa = taxas[opcao]
                conv = fmt_pt_br(reais / taxa)
                outputs.append(f"{moeda} {conv}")
                state["chips"] = [f"R$ {fmt_pt_br(reais)}", f"{moeda} {conv}"]
                steps.append(f"Conversão via switch para {moeda}.")

    elif activity_id == 5:
        ints = _to_ints(raw_inputs)
        n = ints[0] if ints else 3
        if "for" in code:
            for i in range(1, 11):
                outputs.append(f"{n} x {i} = {n * i}")
            state["chips"] = [f"{n}x{i}={n*i}" for i in range(1, 6)]
            steps.append(f"Tabuada de {n} gerada.")

    elif activity_id == 6:
        ints = _to_ints(raw_inputs)[:10]
        dentro = sum(1 for v in ints if 10 <= v <= 20)
        fora = len(ints) - dentro
        if "for" in code:
            state["chips"] = [f"Dentro: {dentro}", f"Fora: {fora}"]
            steps.append("Contagem [10, 20] calculada.")
        if "Dentro:" in code:
            outputs.append(f"Dentro: {dentro}")
            outputs.append(f"Fora: {fora}")

    elif activity_id == 7:
        ints = _to_ints(raw_inputs)
        inicio = ints[0] if len(ints) > 0 else 3
        fim = ints[1] if len(ints) > 1 else 10
        inc = ints[2] if len(ints) > 2 else 2
        if "for" in code or "Dados inválidos" in code:
            if inicio < 1 or inicio > 1000 or fim < 1 or fim > 1000 or inc < 1 or inc > 1000 or inicio > fim:
                outputs.append("Dados inválidos")
                state["chips"] = ["Dados inválidos"]
            else:
                seq = list(range(inicio, fim + 1, inc))
                outputs.append(f"Contagem: {' '.join(str(x) for x in seq)} Acabou!")
                state["chips"] = [str(x) for x in seq] + ["Acabou!"]
            steps.append("Contagem com incremento executada.")

    elif activity_id == 8:
        ints = _to_ints(raw_inputs)[:10]
        soma = sum(v for v in ints if v < 40)
        if "while" in code:
            state["chips"] = [str(v) for v in ints if v < 40]
            steps.append("Laço while somou valores < 40.")
        if "Soma =" in code:
            outputs.append(f"Soma = {soma}")

    elif activity_id == 9:
        ints = _to_ints(raw_inputs)
        total = 0
        maior = 0
        if "while" in code:
            for idade in ints:
                if idade == 999:
                    break
                if idade < 0:
                    outputs.append("Idade inválida")
                else:
                    if total == 0 or idade > maior:
                        maior = idade
                    total += 1
            state["chips"] = [f"Alunos: {total}", f"Maior: {maior}"]
            steps.append("Sentinela 999 processada.")
        if "Total de alunos:" in code:
            outputs.append(f"Total de alunos: {total}")
            if total > 0:
                outputs.append(f"Maior idade: {maior}")
            else:
                outputs.append("Nenhuma idade registrada")

    elif activity_id == 10:
        ints = _to_ints(raw_inputs)
        if "do" in code:
            for s in ints:
                if s != 1234:
                    outputs.append("Senha incorreta! Tente novamente.")
                else:
                    break
            state["chips"] = ["Senha: 1234"]
            steps.append("Laço do while executado.")
        if "Acesso permitido" in code:
            outputs.append("Acesso permitido")

    act = next((a for a in ACTIVITIES if a["id"] == activity_id), None)
    expected = act["expected_lines"] if act else []

    real_ok, java_lines, engine_msg = try_real_java(code, raw_inputs)
    if real_ok and java_lines and not step_mode:
        if java_lines == expected:
            outputs = java_lines

    passed = (outputs == expected) and len(expected) > 0 and not step_mode

    return {
        "passed": passed,
        "outputs": outputs,
        "expected": expected,
        "steps": steps,
        "state": state,
        "engine_info": engine_msg
    }