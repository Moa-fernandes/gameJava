AUTHOR_INFO = {
    "name": "Moacir Fernandes Jr",
    "student_line": (
        "Programador Backend — Desenvolvimento de Sistemas -- Firjan/Senai Maracanã; "
        
    ),
    "copyright": "© Moacir Fernandes Jr"
}

LESSONS_ABOUT = {
    "poo_02": {
        "title": "Sobre = Matéria · POO 02: Sintaxe, Variáveis, Operadores, printf e Casting",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Aula POO 02 (09/12/2026 — Firjan SENAI):</strong> estrutura da classe <code>Main</code>, tipos primitivos, operadores e conversões.</p>"
            "<ul>"
            "<li><strong>Sintaxe e Tipos:</strong> <code>int</code>, <code>double</code>, <code>float</code>, <code>boolean</code>, <code>char</code> (aspas simples) e <code>String</code> (aspas duplas).</li>"
            "<li><strong>Saída Formatada:</strong> <code>System.out.printf(\"%.2f%n\", valor)</code> com <code>%s</code>, <code>%d</code>, <code>%.2f</code> e quebra <code>%n</code>.</li>"
            "<li><strong>Casting:</strong> divisão entre inteiros descarta decimais (<code>5 / 2 == 2</code>); use <code>(double) a / b</code> para resultado decimal.</li>"
            "</ul>"
        )
    },
    "poo_03": {
        "title": "Sobre = Matéria · POO 03: Scanner, Condicionais e Ternário",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Aula POO 03 (09/12/2026 — Firjan SENAI):</strong> leitura com <code>Scanner</code>, decisões e operador ternário.</p>"
            "<ul>"
            "<li><strong>Scanner:</strong> <code>nextInt()</code>, <code>nextDouble()</code>, <code>next()</code>, <code>nextLine()</code> e <code>entrada.close()</code>.</li>"
            "<li><strong>Decisões:</strong> <code>if / else if / else</code>, operadores relacionais e lógicos (<code>&amp;&amp;</code>, <code>||</code>, <code>!</code>), e <code>equals()</code> para textos.</li>"
            "<li><strong>Ternário:</strong> <code>condicao ? valorSeVerdadeiro : valorSeFalso</code>.</li>"
            "</ul>"
        )
    },
    "poo_04": {
        "title": "Sobre = Matéria · POO 04: Escolhas com switch / case",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Aula POO 04 (10/12/2026 — Firjan SENAI):</strong> seleção múltipla com <code>switch</code>, <code>case</code>, <code>break</code> e <code>default</code>.</p>"
            "<ul>"
            "<li><strong>Estrutura:</strong> <code>case</code> identifica uma opção; <code>break</code> encerra o bloco; <code>default</code> trata valores sem correspondência.</li>"
            "<li><strong>switch com String:</strong> compara o conteúdo exato diferenciando maiúsculas e minúsculas (<code>\"Santos\" != \"santos\"</code>) e permite agrupar casos.</li>"
            "</ul>"
        )
    },
    "poo_05": {
        "title": "Sobre = Matéria · POO 05: Estruturas de Repetição",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Aula POO 05 (10/12/2026 — Firjan SENAI):</strong> cada volta do laço é uma <em>iteração</em>.</p>"
            "<ul>"
            "<li><strong>for:</strong> repetição com contagem conhecida (<code>inicialização; condição; atualização</code>).</li>"
            "<li><strong>Contador e Acumulador:</strong> contador registra ocorrências; acumulador soma valores (ex.: <code>soma += valor</code>).</li>"
            "<li><strong>while:</strong> testa antes de executar e suporta <strong>sentinela</strong> (ex.: <code>999</code>).</li>"
            "<li><strong>do while:</strong> executa ao menos 1 vez e testa depois (ex.: senha <code>1234</code>).</li>"
            "</ul>"
        )
    },
    "poo_06": {
        "title": "Sobre = Matéria · POO 06: Vetores e ArrayList com Laços",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Aula POO 06 (11/12/2026 — Firjan SENAI):</strong> guardar valores em vetores e listas e percorrê-los com laços.</p>"
            "<ul>"
            "<li><strong>Vetor:</strong> tamanho fixo, acesso <code>v[i]</code>, tamanho <code>v.length</code>, impressão completa com <code>Arrays.toString()</code>.</li>"
            "<li><strong>ArrayList:</strong> tamanho dinâmico, <code>lista.get(i)</code>, <code>lista.size()</code>, laço por índice ou <code>for-each</code>.</li>"
            "<li><strong>Operações:</strong> <code>contains()</code>, <code>indexOf()</code>, <code>remove()</code>, <code>set()</code>, <code>isEmpty()</code> e <code>clear()</code>.</li>"
            "</ul>"
        )
    },
    "fase_1": {
        "title": "Sobre — Fase 1: Vetores (Arrays) & pt-BR",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>Vetores:</strong> tamanho fixo após criação; primeiro índice sempre <code>0</code>.</p>"
            "<ul>"
            "<li><code>double[] notas = new double[5];</code> cria 5 posições (índices <code>0</code> a <code>4</code>).</li>"
            "<li><code>notas.length</code> retorna o tamanho (sem parênteses).</li>"
            "<li><code>System.out.printf(\"%.2f%n\", valor)</code> formata com 2 casas decimais em <code>pt-BR</code>.</li>"
            "</ul>"
        )
    },
    "fase_2": {
        "title": "Sobre — Fase 2: Lista e ArrayList<String>",
        "html": (
            f"<p><strong>Autor / Estudante:</strong> {AUTHOR_INFO['student_line']}</p>"
            "<p><strong>ArrayList:</strong> implementação dinâmica de <code>List</code> em <code>java.util.ArrayList</code>.</p>"
            "<ul>"
            "<li><code>add()</code>, <code>get(i)</code>, <code>size()</code>, <code>set(i, val)</code>, <code>remove(obj/idx)</code>, <code>contains()</code>, <code>indexOf()</code>, <code>isEmpty()</code> e <code>clear()</code>.</li>"
            "<li>Comparações com <code>String</code> diferenciam maiúsculas e minúsculas.</li>"
            "</ul>"
        )
    }
}

ACTIVITIES = [
    {
        "id": 1,
        "group": "aula_1",
        "group_label": "Aula 1 · Vetores & ArrayList",
        "about_key": "fase_1",
        "title": "Fase 1: Notas da Turma (Vetor double[])",
        "goal": "Armazenar 5 notas (0 a 10), exibir cada uma com 2 casas decimais (pt-BR) e calcular a média somando e dividindo por 5.",
        "hint": "Carregue na ordem: VETOR[5] -> FOR LEITURA -> EXIBIR NOTAS -> MÉDIA TURMA.",
        "default_inputs": ["8,0", "6,0", "7,0", "9,0", "10,0"],
        "snippets": [
            {"id": "s1_arr", "label": "VETOR[5]", "code": "double[] notas = new double[5];\ndouble soma = 0;"},
            {"id": "s1_in", "label": "FOR LEITURA", "code": "for (int i = 0; i < notas.length; i++) {\n    notas[i] = entrada.nextDouble();\n    soma = soma + notas[i];\n}"},
            {"id": "s1_out", "label": "EXIBIR NOTAS", "code": "for (int i = 0; i < notas.length; i++) {\n    System.out.printf(\"Nota %d: %.2f%n\", i + 1, notas[i]);\n}"},
            {"id": "s1_avg", "label": "MÉDIA TURMA", "code": "System.out.printf(\"Média da turma: %.2f%n\", soma / notas.length);"}
        ],
        "expected_lines": [
            "Nota 1: 8,00", "Nota 2: 6,00", "Nota 3: 7,00", "Nota 4: 9,00", "Nota 5: 10,00",
            "Média da turma: 8,00"
        ]
    },
    {
        "id": 2,
        "group": "aula_1",
        "group_label": "Aula 1 · Vetores & ArrayList",
        "about_key": "fase_2",
        "title": "Fase 2: Lista de Nomes (ArrayList<String>)",
        "goal": "Ler 5 nomes, mostrar a lista inicial, remover apenas a 1ª ocorrência exata do nome informado (ou 'Nome não encontrado') e exibir a lista final.",
        "hint": "Carregue: ARRAYLIST -> LISTA INICIAL -> REMOVER NOME -> LISTA FINAL.",
        "default_inputs": ["Ana", "Bruno", "Carla", "Diego", "Eva", "Carla"],
        "snippets": [
            {"id": "s2_list", "label": "ARRAYLIST", "code": "ArrayList<String> nomes = new ArrayList<>();\nfor (int i = 0; i < 5; i++) {\n    nomes.add(entrada.nextLine());\n}"},
            {"id": "s2_init", "label": "LISTA INICIAL", "code": "System.out.println(\"Lista inicial: \" + nomes);"},
            {"id": "s2_rem", "label": "REMOVER NOME", "code": "String alvo = entrada.nextLine();\nif (nomes.contains(alvo)) {\n    nomes.remove(alvo);\n    System.out.println(\"Nome removido\");\n} else {\n    System.out.println(\"Nome não encontrado\");\n}"},
            {"id": "s2_final", "label": "LISTA FINAL", "code": "System.out.println(\"Lista final: \" + nomes);"}
        ],
        "expected_lines": [
            "Lista inicial: [Ana, Bruno, Carla, Diego, Eva]",
            "Nome removido",
            "Lista final: [Ana, Bruno, Diego, Eva]"
        ]
    },
    {
        "id": 13,
        "group": "poo_02",
        "group_label": "POO 02 · Sintaxe, printf & Casting (09/12/2026)",
        "about_key": "poo_02",
        "title": "POO 02 · Ex. 1 e 2: Mensagem e Desconto (printf)",
        "goal": "Exibir 'Meu nome é João e tenho 25 anos.' e calcular preço final de R$ 300,00 com desconto de R$ 45,00 usando %.2f.",
        "hint": "Use concatenação com String nome e int idade, e System.out.printf(\"%.2f%n\", ...) para os valores.",
        "default_inputs": ["João", "25", "300,00", "45,00"],
        "snippets": [
            {"id": "p02_1_var", "label": "NOME E IDADE", "code": "String nome = entrada.next();\nint idade = entrada.nextInt();\nSystem.out.println(\"Meu nome é \" + nome + \" e tenho \" + idade + \" anos.\");"},
            {"id": "p02_2_desc", "label": "DESCONTO %.2f", "code": "double precoProduto = entrada.nextDouble();\ndouble desconto = entrada.nextDouble();\ndouble precoFinal = precoProduto - desconto;\nSystem.out.printf(\"Preço original: R$ %.2f%nPreço final: R$ %.2f%n\", precoProduto, precoFinal);"}
        ],
        "expected_lines": [
            "Meu nome é João e tenho 25 anos.",
            "Preço original: R$ 300,00",
            "Preço final: R$ 255,00"
        ]
    },
    {
        "id": 14,
        "group": "poo_02",
        "group_label": "POO 02 · Sintaxe, printf & Casting (09/12/2026)",
        "about_key": "poo_02",
        "title": "POO 02 · Ex. 3: Operações e Casting (double)",
        "goal": "Ler dois inteiros a e b (ex.: 5 e 2), exibir Soma, Subtração, Multiplicação e Divisão decimal usando (double) a / b.",
        "hint": "Sem casting, 5 / 2 retorna 2. Com (double) a / b, retorna 2.5.",
        "default_inputs": ["5", "2"],
        "snippets": [
            {"id": "p02_3_in", "label": "LER A E B", "code": "int a = entrada.nextInt();\nint b = entrada.nextInt();"},
            {"id": "p02_3_op", "label": "OPERAÇÕES + CASTING", "code": "System.out.println(\"Soma = \" + (a + b));\nSystem.out.println(\"Subtração = \" + (a - b));\nSystem.out.println(\"Multiplicação = \" + (a * b));\nSystem.out.println(\"Divisão = \" + ((double) a / b));"}
        ],
        "expected_lines": [
            "Soma = 7",
            "Subtração = 3",
            "Multiplicação = 10",
            "Divisão = 2.5"
        ]
    },
    {
        "id": 3,
        "group": "poo_03",
        "group_label": "POO 03 · Scanner & Condicionais",
        "about_key": "poo_03",
        "title": "POO 03 · Ex. 1: Salário por Hora",
        "goal": "Ler matrícula, horas trabalhadas e valor por hora; exibir matrícula e salário com duas casas decimais.",
        "hint": "Leia matricula (next), horas (nextInt) e valorHora (nextDouble), depois calcule horas * valorHora.",
        "default_inputs": ["0012", "40", "25,50"],
        "snippets": [
            {"id": "p03_1_in", "label": "LER DADOS", "code": "String matricula = entrada.next();\nint horas = entrada.nextInt();\ndouble valorHora = entrada.nextDouble();"},
            {"id": "p03_1_calc", "label": "CALCULAR SALÁRIO", "code": "double salario = horas * valorHora;\nSystem.out.println(\"Matrícula: \" + matricula);\nSystem.out.printf(\"Salário: R$ %.2f%n\", salario);"}
        ],
        "expected_lines": ["Matrícula: 0012", "Salário: R$ 1020,00"]
    },
    {
        "id": 4,
        "group": "poo_03",
        "group_label": "POO 03 · Scanner & Condicionais",
        "about_key": "poo_03",
        "title": "POO 03 · Ex. 7: Par ou Ímpar (Ternário)",
        "goal": "Ler um inteiro e usar o operador ternário (numero % 2 == 0) para exibir 'Par' ou 'Ímpar'.",
        "hint": "Use String resultado = (numero % 2 == 0) ? \"Par\" : \"Ímpar\";",
        "default_inputs": ["8"],
        "snippets": [
            {"id": "p03_7_in", "label": "LER INTEIRO", "code": "int numero = entrada.nextInt();"},
            {"id": "p03_7_ter", "label": "TERNÁRIO % 2", "code": "String resultado = (numero % 2 == 0) ? \"Par\" : \"Ímpar\";\nSystem.out.println(resultado);"}
        ],
        "expected_lines": ["Par"]
    },
    {
        "id": 15,
        "group": "poo_04",
        "group_label": "POO 04 · Escolhas com switch/case (10/12/2026)",
        "about_key": "poo_04",
        "title": "POO 04 · Ex. 1: Meses e Times (switch/case)",
        "goal": "Usar switch para converter um número (1 a 4) no nome do mês e agrupar casos de String para identificar o estado do time.",
        "hint": "Lembre-se do break após cada bloco de casos e do default para opções fora da lista.",
        "default_inputs": ["3", "São Paulo"],
        "snippets": [
            {"id": "p04_1_mes", "label": "SWITCH MÊS (1-4)", "code": "int mes = entrada.nextInt();\nentrada.nextLine();\nswitch (mes) {\n    case 1: System.out.println(\"Janeiro\"); break;\n    case 2: System.out.println(\"Fevereiro\"); break;\n    case 3: System.out.println(\"Março\"); break;\n    case 4: System.out.println(\"Abril\"); break;\n    default: System.out.println(\"Escolha de 1 a 4\");\n}"},
            {"id": "p04_1_time", "label": "SWITCH STRING TIME", "code": "String time = entrada.nextLine();\nswitch (time) {\n    case \"Palmeiras\":\n    case \"Santos\":\n    case \"São Paulo\":\n        System.out.println(\"Time de São Paulo\");\n        break;\n    case \"Flamengo\":\n    case \"Botafogo\":\n        System.out.println(\"Time do Rio de Janeiro\");\n        break;\n    default:\n        System.out.println(\"Time não listado\");\n}"}
        ],
        "expected_lines": ["Março", "Time de São Paulo"]
    },
    {
        "id": 16,
        "group": "poo_04",
        "group_label": "POO 04 · Escolhas com switch/case (10/12/2026)",
        "about_key": "poo_04",
        "title": "POO 04 · Ex. 8: Conversor de Moedas (switch)",
        "goal": "Ler valor em reais e opção (1=USD 5,4082; 2=EUR 5,4548; 3=GBP 6,4125; 4=JPY 0,03905; 5=CHF 5,5402; 6=CAD 4,1514; 7=AUD 3,6732) e converter.",
        "hint": "Teste com R$ 540,82 e opção 1 para obter 'USD 100,00'. Rejeite reais < 0 ou opção fora de 1 a 7.",
        "default_inputs": ["540,82", "1"],
        "snippets": [
            {"id": "p04_8_in", "label": "LER REAIS E OPÇÃO", "code": "double reais = entrada.nextDouble();\nint opcao = entrada.nextInt();\ndouble taxa = 0;\nString moeda = \"\";"},
            {"id": "p04_8_sw", "label": "SWITCH TAXAS (1-7)", "code": "switch (opcao) {\n    case 1: taxa = 5.4082; moeda = \"USD\"; break;\n    case 2: taxa = 5.4548; moeda = \"EUR\"; break;\n    case 3: taxa = 6.4125; moeda = \"GBP\"; break;\n    case 4: taxa = 0.03905; moeda = \"JPY\"; break;\n    case 5: taxa = 5.5402; moeda = \"CHF\"; break;\n    case 6: taxa = 4.1514; moeda = \"CAD\"; break;\n    case 7: taxa = 3.6732; moeda = \"AUD\"; break;\n    default: System.out.println(\"Opção inválida\");\n}"},
            {"id": "p04_8_out", "label": "CALCULAR MOEDA", "code": "if (reais < 0) {\n    System.out.println(\"Valor inválido\");\n} else if (taxa > 0) {\n    double valor = reais / taxa;\n    System.out.printf(\"%s %.2f%n\", moeda, valor);\n}"}
        ],
        "expected_lines": ["USD 100,00"]
    },
    {
        "id": 5,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 1: Tabuada com for",
        "goal": "Receber um número inteiro e exibir sua tabuada de 1 a 10 no formato 'numero x i = produto'.",
        "hint": "Use for (int i = 1; i <= 10; i++) multiplicando numero * i.",
        "default_inputs": ["3"],
        "snippets": [
            {"id": "p5_in", "label": "LER NÚMERO", "code": "int numero = entrada.nextInt();"},
            {"id": "p5_for", "label": "FOR 1 A 10", "code": "for (int i = 1; i <= 10; i++) {\n    System.out.println(numero + \" x \" + i + \" = \" + (numero * i));\n}"}
        ],
        "expected_lines": [
            "3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9", "3 x 4 = 12", "3 x 5 = 15",
            "3 x 6 = 18", "3 x 7 = 21", "3 x 8 = 24", "3 x 9 = 27", "3 x 10 = 30"
        ]
    },
    {
        "id": 6,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 2: Intervalo [10, 20]",
        "goal": "Ler 10 inteiros e contar quantos estão dentro e fora de [10, 20].",
        "hint": "Teste valor >= 10 && valor <= 20 e incremente dentro ou fora.",
        "default_inputs": ["5", "10", "20", "21", "15", "0", "12", "30", "18", "9"],
        "snippets": [
            {"id": "p6_cnt", "label": "CONTADORES", "code": "int dentro = 0;\nint fora = 0;"},
            {"id": "p6_for", "label": "FOR 10 LEITURAS", "code": "for (int i = 1; i <= 10; i++) {\n    int valor = entrada.nextInt();\n    if (valor >= 10 && valor <= 20) {\n        dentro++;\n    } else {\n        fora++;\n    }\n}"},
            {"id": "p6_out", "label": "EXIBIR TOTAIS", "code": "System.out.println(\"Dentro: \" + dentro);\nSystem.out.println(\"Fora: \" + fora);"}
        ],
        "expected_lines": ["Dentro: 5", "Fora: 5"]
    },
    {
        "id": 7,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 3: Contagem com Incremento",
        "goal": "Ler início, fim e incremento (1 a 1000, início <= fim). Exibir 'Contagem: ... Acabou!' ou 'Dados inválidos'.",
        "hint": "Valide limites [1, 1000] e inicio <= fim antes do laço for.",
        "default_inputs": ["3", "10", "2"],
        "snippets": [
            {"id": "p7_in", "label": "LER LIMITES", "code": "int inicio = entrada.nextInt();\nint fim = entrada.nextInt();\nint incremento = entrada.nextInt();"},
            {"id": "p7_val", "label": "VALIDAR + FOR", "code": "if (inicio < 1 || inicio > 1000 || fim < 1 || fim > 1000 || incremento < 1 || incremento > 1000 || inicio > fim) {\n    System.out.println(\"Dados inválidos\");\n} else {\n    System.out.print(\"Contagem: \");\n    for (int valor = inicio; valor <= fim; valor = valor + incremento) {\n        System.out.print(valor + \" \");\n    }\n    System.out.println(\"Acabou!\");\n}"}
        ],
        "expected_lines": ["Contagem: 3 5 7 9 Acabou!"]
    },
    {
        "id": 8,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 4: Soma < 40 (while)",
        "goal": "Ler 10 inteiros usando while e somar apenas os valores menores que 40.",
        "hint": "Incremente i++ a cada leitura e some apenas quando valor < 40.",
        "default_inputs": ["10", "40", "5", "50", "-2", "0", "39", "41", "7", "60"],
        "snippets": [
            {"id": "p8_init", "label": "INIT WHILE", "code": "int i = 1;\nint soma = 0;"},
            {"id": "p8_loop", "label": "WHILE < 40", "code": "while (i <= 10) {\n    int valor = entrada.nextInt();\n    if (valor < 40) {\n        soma = soma + valor;\n    }\n    i++;\n}"},
            {"id": "p8_out", "label": "EXIBIR SOMA", "code": "System.out.println(\"Soma = \" + soma);"}
        ],
        "expected_lines": ["Soma = 59"]
    },
    {
        "id": 9,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 5: Idades (Sentinela 999)",
        "goal": "Ler idades até 999 (ignorar negativas com 'Idade inválida'). Exibir total de alunos e maior idade.",
        "hint": "999 encerra o while sem entrar na contagem nem na maior idade.",
        "default_inputs": ["18", "22", "17", "999"],
        "snippets": [
            {"id": "p9_init", "label": "INIT + 1ª IDADE", "code": "int totalAlunos = 0;\nint maiorIdade = 0;\nint idade = entrada.nextInt();"},
            {"id": "p9_loop", "label": "WHILE != 999", "code": "while (idade != 999) {\n    if (idade < 0) {\n        System.out.println(\"Idade inválida\");\n    } else {\n        if (totalAlunos == 0 || idade > maiorIdade) {\n            maiorIdade = idade;\n        }\n        totalAlunos++;\n    }\n    idade = entrada.nextInt();\n}"},
            {"id": "p9_out", "label": "RESULTADO TURMA", "code": "System.out.println(\"Total de alunos: \" + totalAlunos);\nif (totalAlunos > 0) {\n    System.out.println(\"Maior idade: \" + maiorIdade);\n} else {\n    System.out.println(\"Nenhuma idade registrada\");\n}"}
        ],
        "expected_lines": ["Total de alunos: 3", "Maior idade: 22"]
    },
    {
        "id": 10,
        "group": "poo_05",
        "group_label": "POO 05 · Repetição (for/while/do-while)",
        "about_key": "poo_05",
        "title": "POO 05 · Ex. 6: Senha (do while)",
        "goal": "Repetir até digitar senha 1234 usando do while; exibir erro se diferente de 1234 e 'Acesso permitido' ao acertar.",
        "hint": "Use do { ... } while (senha != 1234);",
        "default_inputs": ["1111", "1234"],
        "snippets": [
            {"id": "p10_do", "label": "DO WHILE SENHA", "code": "int senha;\ndo {\n    senha = entrada.nextInt();\n    if (senha != 1234) {\n        System.out.println(\"Senha incorreta! Tente novamente.\");\n    }\n} while (senha != 1234);"},
            {"id": "p10_ok", "label": "ACESSO PERMITIDO", "code": "System.out.println(\"Acesso permitido\");"}
        ],
        "expected_lines": ["Senha incorreta! Tente novamente.", "Acesso permitido"]
    },
    {
        "id": 11,
        "group": "poo_06",
        "group_label": "POO 06 · Vetores & ArrayList (11/12/2026)",
        "about_key": "poo_06",
        "title": "POO 06 · Ex. 1: Notas da Turma (Vetor)",
        "goal": "Armazenar 5 notas decimais em double[] e exibir cada nota e a média com duas casas decimais (pt-BR).",
        "hint": "Percorra notas.length no laço for e use %.2f para formatar.",
        "default_inputs": ["8,0", "6,0", "7,0", "9,0", "10,0"],
        "snippets": [
            {"id": "p11_arr", "label": "VETOR[5]", "code": "double[] notas = new double[5];\ndouble soma = 0;"},
            {"id": "p11_in", "label": "FOR LEITURA", "code": "for (int i = 0; i < notas.length; i++) {\n    notas[i] = entrada.nextDouble();\n    soma = soma + notas[i];\n}"},
            {"id": "p11_out", "label": "EXIBIR + MÉDIA", "code": "for (int i = 0; i < notas.length; i++) {\n    System.out.printf(\"Nota %d: %.2f%n\", i + 1, notas[i]);\n}\nSystem.out.printf(\"Média da turma: %.2f%n\", soma / notas.length);"}
        ],
        "expected_lines": [
            "Nota 1: 8,00", "Nota 2: 6,00", "Nota 3: 7,00", "Nota 4: 9,00", "Nota 5: 10,00",
            "Média da turma: 8,00"
        ]
    },
    {
        "id": 12,
        "group": "poo_06",
        "group_label": "POO 06 · Vetores & ArrayList (11/12/2026)",
        "about_key": "poo_06",
        "title": "POO 06 · Ex. 2: Lista de Nomes (ArrayList)",
        "goal": "Ler 5 nomes, mostrar lista inicial, remover apenas a 1ª ocorrência exata (ou 'Nome não encontrado') e mostrar lista final.",
        "hint": "Use ArrayList<String>, contains(alvo) e remove(alvo).",
        "default_inputs": ["Ana", "Bruno", "Carla", "Diego", "Eva", "Carla"],
        "snippets": [
            {"id": "p12_list", "label": "ARRAYLIST", "code": "ArrayList<String> nomes = new ArrayList<>();\nfor (int i = 0; i < 5; i++) {\n    nomes.add(entrada.nextLine());\n}"},
            {"id": "p12_init", "label": "LISTA INICIAL", "code": "System.out.println(\"Lista inicial: \" + nomes);"},
            {"id": "p12_rem", "label": "REMOVER + FINAL", "code": "String alvo = entrada.nextLine();\nif (nomes.contains(alvo)) {\n    nomes.remove(alvo);\n    System.out.println(\"Nome removido\");\n} else {\n    System.out.println(\"Nome não encontrado\");\n}\nSystem.out.println(\"Lista final: \" + nomes);"}
        ],
        "expected_lines": [
            "Lista inicial: [Ana, Bruno, Carla, Diego, Eva]",
            "Nome removido",
            "Lista final: [Ana, Bruno, Diego, Eva]"
        ]
    }
]