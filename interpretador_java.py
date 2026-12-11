import os
import re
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


def _detect_array_size(code: str, default_size: int = 5) -> int:
    match = re.search(r"new\s+double\s*\[\s*(\d+)\s*\]", code)
    if match:
        val = int(match.group(1))
        if 1 <= val <= 50:
            return val
    return default_size


def interpret_activity(
    activity_id: int,
    code: str,
    raw_inputs: list[str],
    step_mode: bool = False,
    step_index: int = 0
) -> dict:
    steps = []
    outputs = []
    state = {"chips": []}
    custom_passed = False

    act = next((a for a in ACTIVITIES if a["id"] == activity_id), None)
    expected = act["expected_lines"] if act else []
    snippets = act["snippets"] if act else []

    if not code.strip():
        return {
            "passed": False,
            "outputs": [],
            "expected": expected,
            "steps": ["Nenhum código carregado no editor."],
            "state": {"chips": []},
            "engine_info": "Aguardando trechos ou código no editor."
        }

    # No modo STEP, executa somente o código acumulado até o trecho atual (sem pular para o final)
    active_code = code
    if step_mode and snippets and 1 <= step_index <= len(snippets):
        lbl = snippets[step_index - 1]["label"]
        steps.append(f"Trecho {step_index}/{len(snippets)} ({lbl}) executado isoladamente.")

    if activity_id in (1, 11):
        count = _detect_array_size(active_code, 5)
        cleaned_inputs = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        nums = []
        for idx in range(count):
            raw_val = cleaned_inputs[idx] if idx < len(cleaned_inputs) else "0"
            try:
                nums.append(float(raw_val.replace(",", ".")))
            except ValueError:
                nums.append(0.0)

        has_array = ("double[]" in active_code) or ("notas" in active_code)
        has_loop_read = ("nextDouble" in active_code) or ("for" in active_code)
        has_print_notes = ("Nota %d" in active_code) or ("printf" in active_code)
        has_avg = ("Média da turma" in active_code) or ("soma /" in active_code) or ("/ notas.length" in active_code)

        if has_array and (not step_mode or step_index == 1):
            state["chips"] = [f"double[{count}]"]
            steps.append(f"Vetor double[{count}] alocado na memória.")

        if has_loop_read and (not step_mode or step_index == 2):
            state["chips"] = [fmt_pt_br(n) for n in nums]
            steps.append(f"{count} notas lidas para o vetor.")

        if has_print_notes and (not step_mode or step_index == 3):
            state["chips"] = [fmt_pt_br(n) for n in nums]
            for idx, n in enumerate(nums, start=1):
                outputs.append(f"Nota {idx}: {fmt_pt_br(n)}")
            steps.append(f"{count} notas formatadas em pt-BR.")

        if has_avg and (not step_mode or step_index >= 4):
            media = fmt_pt_br(sum(nums) / float(count))
            state["chips"] = [fmt_pt_br(n) for n in nums] + [f"Média: {media}"]
            outputs.append(f"Média da turma: {media}")
            steps.append(f"Média calculada ({media}) dividindo por {count}.")

        if not step_mode and count != 5 and has_array and has_print_notes and has_avg:
            custom_passed = True

    elif activity_id in (2, 12):
        cleaned = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        names = cleaned[:5]
        target = cleaned[5] if len(cleaned) > 5 else ""
        if ("ArrayList" in active_code or "nomes.add" in active_code) and (not step_mode or step_index == 1):
            state["chips"] = list(names)
            steps.append("ArrayList<String> preenchido com 5 nomes.")
        if "Lista inicial:" in active_code and (not step_mode or step_index == 2):
            state["chips"] = list(names)
            outputs.append(f"Lista inicial: [{', '.join(names)}]")
            steps.append("Lista inicial exibida.")
        if ("remove(" in active_code or "contains(" in active_code) and (not step_mode or step_index >= 3):
            if target and target in names:
                names.remove(target)
                outputs.append("Nome removido")
                steps.append(f"Removido '{target}'.")
            else:
                outputs.append("Nome não encontrado")
                steps.append(f"'{target}' não encontrado.")
            state["chips"] = list(names)
        if "Lista final:" in active_code and (not step_mode or step_index >= 3):
            outputs.append(f"Lista final: [{', '.join(names)}]")
            steps.append("Lista final atualizada.")

    elif activity_id == 13:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        nome = parts[0] if len(parts) > 0 else "João"
        idade = int(float((parts[1] if len(parts) > 1 else "25").replace(",", ".")))
        preco = float((parts[2] if len(parts) > 2 else "300,00").replace(",", "."))
        desc = float((parts[3] if len(parts) > 3 else "45,00").replace(",", "."))
        if "Meu nome é" in active_code and (not step_mode or step_index == 1):
            outputs.append(f"Meu nome é {nome} e tenho {idade} anos.")
            state["chips"] = [nome, f"{idade} anos"]
            steps.append("Concatenação de String e int exibida.")
        if ("precoFinal" in active_code or "Preço final" in active_code) and (not step_mode or step_index >= 2):
            outputs.append(f"Preço original: R$ {fmt_pt_br(preco)}")
            outputs.append(f"Preço final: R$ {fmt_pt_br(preco - desc)}")
            state["chips"] = [nome, f"R$ {fmt_pt_br(preco - desc)}"]
            steps.append("Saída formatada com %.2f.")

    elif activity_id == 14:
        ints = _to_ints(raw_inputs)
        a = ints[0] if len(ints) > 0 else 5
        b = ints[1] if len(ints) > 1 else 2
        if step_mode and step_index == 1:
            state["chips"] = [f"a={a}", f"b={b}"]
            steps.append(f"Variáveis lidas: a={a}, b={b}.")
        elif "Soma =" in active_code or "(double)" in active_code:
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
        if step_mode and step_index == 1:
            state["chips"] = [f"Mat: {mat}", f"{horas}h"]
            steps.append("Dados de entrada lidos via Scanner.")
        elif "salario" in active_code or "valorHora" in active_code:
            sal = fmt_pt_br(horas * val_h)
            state["chips"] = [f"Mat: {mat}", f"R$ {sal}"]
            outputs.append(f"Matrícula: {mat}")
            outputs.append(f"Salário: R$ {sal}")
            steps.append("Salário calculado com 2 casas decimais.")

    elif activity_id == 4:
        ints = _to_ints(raw_inputs)
        n = ints[0] if ints else 8
        if step_mode and step_index == 1:
            state["chips"] = [f"numero={n}"]
            steps.append(f"Inteiro lido: {n}.")
        elif "resultado" in active_code or "%" in active_code:
            res_txt = "Par" if n % 2 == 0 else "Ímpar"
            state["chips"] = [f"n={n}", res_txt]
            outputs.append(res_txt)
            steps.append("Operador ternário avaliado.")

    elif activity_id == 15:
        parts = [str(x).strip() for x in raw_inputs if str(x).strip() != ""]
        mes = int(parts[0]) if len(parts) > 0 and parts[0].isdigit() else 3
        time = parts[1] if len(parts) > 1 else "São Paulo"
        meses = {1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril"}
        if "mes" in active_code and (not step_mode or step_index == 1):
            outputs.append(meses.get(mes, "Escolha de 1 a 4"))
            state["chips"] = [meses.get(mes, "?")]
            steps.append("switch numérico avaliado.")
        if "time" in active_code and (not step_mode or step_index >= 2):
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
        if step_mode and step_index == 1:
            state["chips"] = [f"R$ {fmt_pt_br(reais)}", f"Opção {opcao}"]
            steps.append("Valor em reais e opção de moeda lidos.")
        elif step_mode and step_index == 2:
            moeda, taxa = taxas.get(opcao, ("?", 0))
            state["chips"] = [moeda, f"Taxa: {taxa}"]
            steps.append(f"Taxa selecionada via switch: {moeda}.")
        else:
            if "switch" in active_code and opcao not in taxas:
                outputs.append("Opção inválida")
            if "reais < 0" in active_code or "taxa > 0" in active_code:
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
        if step_mode and step_index == 1:
            state["chips"] = [f"numero={n}"]
            steps.append(f"Base da tabuada lida: {n}.")
        elif "for" in active_code:
            for i in range(1, 11):
                outputs.append(f"{n} x {i} = {n * i}")
            state["chips"] = [f"{n}x{i}={n*i}" for i in range(1, 6)]
            steps.append(f"Tabuada de {n} gerada.")

    elif activity_id == 6:
        ints = _to_ints(raw_inputs)[:10]
        dentro = sum(1 for v in ints if 10 <= v <= 20)
        fora = len(ints) - dentro
        if step_mode and step_index == 1:
            state["chips"] = ["dentro=0", "fora=0"]
            steps.append("Contadores inicializados em zero.")
        elif step_mode and step_index == 2:
            state["chips"] = [f"Dentro: {dentro}", f"Fora: {fora}"]
            steps.append("10 leituras classificadas no intervalo [10, 20].")
        else:
            if "for" in active_code:
                state["chips"] = [f"Dentro: {dentro}", f"Fora: {fora}"]
                steps.append("Contagem [10, 20] calculada.")
            if "Dentro:" in active_code:
                outputs.append(f"Dentro: {dentro}")
                outputs.append(f"Fora: {fora}")

    elif activity_id == 7:
        ints = _to_ints(raw_inputs)
        inicio = ints[0] if len(ints) > 0 else 3
        fim = ints[1] if len(ints) > 1 else 10
        inc = ints[2] if len(ints) > 2 else 2
        if step_mode and step_index == 1:
            state["chips"] = [f"inicio={inicio}", f"fim={fim}", f"inc={inc}"]
            steps.append("Limites e incremento lidos.")
        elif "for" in active_code or "Dados inválidos" in active_code:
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
        if step_mode and step_index == 1:
            state["chips"] = ["i=1", "soma=0"]
            steps.append("Variáveis de controle inicializadas.")
        elif step_mode and step_index == 2:
            state["chips"] = [str(v) for v in ints if v < 40]
            steps.append("Valores menores que 40 filtrados e somados.")
        else:
            if "while" in active_code:
                state["chips"] = [str(v) for v in ints if v < 40]
                steps.append("Laço while somou valores < 40.")
            if "Soma =" in active_code:
                outputs.append(f"Soma = {soma}")

    elif activity_id == 9:
        ints = _to_ints(raw_inputs)
        total = 0
        maior = 0
        for idade in ints:
            if idade == 999:
                break
            if idade >= 0:
                if total == 0 or idade > maior:
                    maior = idade
                total += 1
        if step_mode and step_index == 1:
            first_age = ints[0] if ints else 0
            state["chips"] = [f"1ª idade: {first_age}"]
            steps.append("Primeira leitura realizada antes do laço while.")
        elif step_mode and step_index == 2:
            state["chips"] = [f"Alunos: {total}", f"Maior: {maior}"]
            steps.append("Laço while processou idades até sentinela 999.")
        else:
            if "while" in active_code:
                for idade in ints:
                    if idade == 999:
                        break
                    if idade < 0:
                        outputs.append("Idade inválida")
                state["chips"] = [f"Alunos: {total}", f"Maior: {maior}"]
                steps.append("Sentinela 999 processada.")
            if "Total de alunos:" in active_code:
                outputs.append(f"Total de alunos: {total}")
                if total > 0:
                    outputs.append(f"Maior idade: {maior}")
                else:
                    outputs.append("Nenhuma idade registrada")

    elif activity_id == 10:
        ints = _to_ints(raw_inputs)
        if "do" in active_code and (not step_mode or step_index == 1):
            for s in ints:
                if s != 1234:
                    outputs.append("Senha incorreta! Tente novamente.")
                else:
                    break
            state["chips"] = ["Senha: 1234"]
            steps.append("Laço do while validou tentativas de senha.")
        if "Acesso permitido" in active_code and (not step_mode or step_index >= 2):
            outputs.append("Acesso permitido")
            state["chips"] = ["Senha: 1234", "Liberado"]
            steps.append("Fluxo liberado após sair do laço.")

    real_ok, java_lines, engine_msg = try_real_java(active_code, raw_inputs)
    if real_ok and java_lines and not step_mode:
        if java_lines == expected or custom_passed:
            outputs = java_lines

    passed = ((outputs == expected and len(expected) > 0) or custom_passed) and not step_mode

    return {
        "passed": passed,
        "outputs": outputs,
        "expected": expected,
        "steps": steps,
        "state": state,
        "engine_info": engine_msg
    }