EXAM_METADATA = {
    "id": "prova_poo_01",
    "title": "Prova Oficial · POO Java (15 Questões)",
    "date_added": "11/12/2026",
    "points_per_question": 2,
    "xp_per_question": 20,
    "questions": [
        {
            "number": 1,
            "topic": "Questão 1 — Tipos de dados",
            "points": 2,
            "prompt": "Um programa precisa armazenar o nome de um aluno, sua idade, sua média e uma informação indicando se ele foi aprovado.\n\nQual alternativa apresenta os tipos de dados mais adequados, respectivamente?",
            "options": [
                {"key": "A", "text": "String, double, int, boolean"},
                {"key": "B", "text": "char, int, double, String"},
                {"key": "C", "text": "String, int, double, boolean"},
                {"key": "D", "text": "String, int, boolean, double"}
            ],
            "correct": "C",
            "reason": "Nome usa texto (String), idade usa número inteiro (int), média usa decimal (double) e aprovado usa valor lógico verdadeiro/falso (boolean)."
        },
        {
            "number": 2,
            "topic": "Questão 2 — Operadores aritméticos",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint a = 15;\nint b = 4;\n\nSystem.out.println(a / b);\nSystem.out.println(a % b);\n\nQuais valores serão exibidos, respectivamente?",
            "options": [
                {"key": "A", "text": "3 e 3"},
                {"key": "B", "text": "3,75 e 3"},
                {"key": "C", "text": "4 e 3"},
                {"key": "D", "text": "3 e 0"}
            ],
            "correct": "A",
            "reason": "Na divisão entre dois inteiros (15 / 4), o Java descarta a parte decimal e retorna 3. O operador % calcula o resto da divisão inteira: 15 = 4 * 3 + 3 (resto 3)."
        },
        {
            "number": 3,
            "topic": "Questão 3 — Conversão de tipos",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint a = 7;\nint b = 2;\n\ndouble resultado = (double) a / b;\n\nSystem.out.println(resultado);\n\nQual será o resultado exibido?",
            "options": [
                {"key": "A", "text": "3.0"},
                {"key": "B", "text": "4.0"},
                {"key": "C", "text": "3"},
                {"key": "D", "text": "3.5"}
            ],
            "correct": "D",
            "reason": "O casting explícito (double) a converte 7 para 7.0 antes da divisão, realizando divisão em ponto flutuante (7.0 / 2 = 3.5)."
        },
        {
            "number": 4,
            "topic": "Questão 4 — Entrada de dados com Scanner",
            "points": 2,
            "prompt": "Um programa precisa realizar a leitura da idade de uma pessoa e, em seguida, de seu nome completo.\nConsidere que o usuário digita a idade, pressiona Enter e depois informa o nome completo.\n\nA) int idade = entrada.nextInt(); String nome = entrada.next();\nB) int idade = entrada.nextInt(); entrada.nextLine(); String nome = entrada.nextLine();\nC) int idade = entrada.nextInt(); String nome = entrada.nextLine();\nD) int idade = entrada.nextInt(); String nome = entrada.nextInt();\n\nQual código realiza corretamente essas leituras?",
            "options": [
                {"key": "A", "text": "Código A"},
                {"key": "B", "text": "Código B"},
                {"key": "C", "text": "Código C"},
                {"key": "D", "text": "Código D"}
            ],
            "correct": "B",
            "reason": "nextInt() lê apenas o número e deixa o Enter (\\n) pendente no buffer. É necessário chamar entrada.nextLine() para consumir a quebra de linha antes de ler o nome completo com nextLine()."
        },
        {
            "number": 5,
            "topic": "Questão 5 — Estruturas condicionais",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\ndouble media = 6.5;\n\nif (media >= 7) {\n    System.out.println(\"Aprovado\");\n} else if (media >= 5) {\n    System.out.println(\"Recuperação\");\n} else {\n    System.out.println(\"Reprovado\");\n}\n\nQual mensagem será exibida?",
            "options": [
                {"key": "A", "text": "Recuperação"},
                {"key": "B", "text": "Aprovado"},
                {"key": "C", "text": "Reprovado"},
                {"key": "D", "text": "Nenhuma mensagem será exibida."}
            ],
            "correct": "A",
            "reason": "6.5 >= 7 é falso, então o fluxo avalia o else if (6.5 >= 5), que é verdadeiro, exibindo \"Recuperação\"."
        },
        {
            "number": 6,
            "topic": "Questão 6 — Operadores lógicos",
            "points": 2,
            "prompt": "Uma empresa permite que uma pessoa alugue um veículo somente quando possuir idade igual ou superior a 18 anos e possuir uma CNH válida.\n\nint idade = 20;\nboolean cnhValida = true;\n\nQual condição representa corretamente essa regra?",
            "options": [
                {"key": "A", "text": "idade >= 18 || cnhValida"},
                {"key": "B", "text": "idade > 18 && !cnhValida"},
                {"key": "C", "text": "idade <= 18 || cnhValida"},
                {"key": "D", "text": "idade >= 18 && cnhValida"}
            ],
            "correct": "D",
            "reason": "Ambas as exigências precisam ser verdadeiras ao mesmo tempo (operador E lógico &&): idade >= 18 e cnhValida == true."
        },
        {
            "number": 7,
            "topic": "Questão 7 — Operador ternário",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint numero = 9;\n\nString resultado = numero % 2 == 0\n        ? \"Par\" : \"Ímpar\";\n\nSystem.out.println(resultado);\n\nQual será a saída do programa?",
            "options": [
                {"key": "A", "text": "Par"},
                {"key": "B", "text": "1"},
                {"key": "C", "text": "false"},
                {"key": "D", "text": "Ímpar"}
            ],
            "correct": "D",
            "reason": "9 % 2 resulta em 1, tornando a condição 9 % 2 == 0 falsa; logo o operador ternário retorna a segunda expressão: \"Ímpar\"."
        },
        {
            "number": 8,
            "topic": "Questão 8 — Estrutura de repetição for",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nfor (int i = 2; i <= 10; i += 2) {\n    System.out.print(i + \" \");\n}\n\nQual será a saída do programa?",
            "options": [
                {"key": "A", "text": "2 4 6 8"},
                {"key": "B", "text": "0 2 4 6 8 10"},
                {"key": "C", "text": "2 3 4 5 6 7 8 9 10"},
                {"key": "D", "text": "2 4 6 8 10"}
            ],
            "correct": "D",
            "reason": "O laço inicia em i = 2, incrementa de 2 em 2 (i += 2) e continua enquanto i <= 10, imprimindo 2, 4, 6, 8 e 10."
        },
        {
            "number": 9,
            "topic": "Questão 9 — Estrutura de repetição while",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint contador = 1;\n\nwhile (contador <= 4) {\n    System.out.println(contador);\n}\n\nO que acontecerá durante a execução?",
            "options": [
                {"key": "A", "text": "O programa exibirá os números de 1 a 4."},
                {"key": "B", "text": "O programa continuará exibindo o número 1, pois a variável não é atualizada."},
                {"key": "C", "text": "O programa exibirá o número 1 apenas uma vez."},
                {"key": "D", "text": "O programa não será compilado, pois o while exige um contador declarado dentro da estrutura."}
            ],
            "correct": "B",
            "reason": "Como não existe contador++ dentro do bloco while, contador permanece sempre igual a 1 e a condição (1 <= 4) nunca se torna falsa (loop infinito)."
        },
        {
            "number": 10,
            "topic": "Questão 10 — Estrutura de repetição do-while",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint numero = 10;\n\ndo {\n    System.out.println(numero);\n    numero++;\n} while (numero < 5);\n\nO que será exibido?",
            "options": [
                {"key": "A", "text": "O número 10, apenas uma vez."},
                {"key": "B", "text": "Nenhum valor."},
                {"key": "C", "text": "Os números 10 e 11."},
                {"key": "D", "text": "O número 11, apenas uma vez."}
            ],
            "correct": "A",
            "reason": "O laço do-while executa o bloco antes de testar a condição: imprime 10, incrementa para 11 e só então testa (11 < 5), que é falso, encerrando o laço."
        },
        {
            "number": 11,
            "topic": "Questão 11 — Contadores e acumuladores",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint soma = 0;\n\nfor (int i = 1; i <= 5; i++) {\n    soma += i;\n}\n\nSystem.out.println(soma);\n\nQual será o valor exibido ao final da execução?",
            "options": [
                {"key": "A", "text": "5"},
                {"key": "B", "text": "15"},
                {"key": "C", "text": "10"},
                {"key": "D", "text": "20"}
            ],
            "correct": "B",
            "reason": "O acumulador soma recebe 1 + 2 + 3 + 4 + 5 = 15."
        },
        {
            "number": 12,
            "topic": "Questão 12 — Vetores",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint[] numeros = {10, 20, 30, 40};\n\nSystem.out.println(numeros[2]);\nSystem.out.println(numeros.length);\n\nQuais valores serão exibidos, respectivamente?",
            "options": [
                {"key": "A", "text": "30 e 4"},
                {"key": "B", "text": "20 e 4"},
                {"key": "C", "text": "30 e 3"},
                {"key": "D", "text": "40 e 4"}
            ],
            "correct": "A",
            "reason": "Os índices começam em 0 (0->10, 1->20, 2->30, 3->40), então numeros[2] vale 30. Já numeros.length retorna o total de elementos: 4."
        },
        {
            "number": 13,
            "topic": "Questão 13 — Percorrendo vetores",
            "points": 2,
            "prompt": "Um aluno precisa calcular a soma de todos os elementos do vetor:\n\nint[] numeros = {5, 10, 15, 20};\nint soma = 0;\n\nA) for (int i = 1; i < numeros.length; i++) { soma += numeros[i]; }\nB) for (int i = 0; i <= numeros.length; i++) { soma += numeros[i]; }\nC) for (int i = 0; i < numeros.length; i++) { soma += numeros[i]; }\nD) for (int i = 0; i < numeros.length; i++) { soma += i; }\n\nQual código percorre corretamente todas as posições e acumula seus valores?",
            "options": [
                {"key": "A", "text": "Código B"},
                {"key": "B", "text": "Código A"},
                {"key": "C", "text": "Código D"},
                {"key": "D", "text": "Código C"}
            ],
            "correct": "D",
            "reason": "O Código C começa no índice 0, vai até i < numeros.length (evitando ArrayIndexOutOfBoundsException) e soma o conteúdo numeros[i]."
        },
        {
            "number": 14,
            "topic": "Questão 14 — ArrayList",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nArrayList<String> nomes = new ArrayList<>();\n\nnomes.add(\"Ana\");\nnomes.add(\"Bruno\");\nnomes.add(\"Carla\");\n\nnomes.remove(0);\nnomes.set(1, \"Daniel\");\n\nSystem.out.println(nomes);\n\nQual será a saída do programa?",
            "options": [
                {"key": "A", "text": "[Bruno, Daniel]"},
                {"key": "B", "text": "[Ana, Daniel, Carla]"},
                {"key": "C", "text": "[Bruno, Carla, Daniel]"},
                {"key": "D", "text": "[Daniel, Carla]"}
            ],
            "correct": "A",
            "reason": "Após adicionar [Ana, Bruno, Carla], remove(0) remove \"Ana\", sobrando [Bruno, Carla] (índices 0 e 1). Depois set(1, \"Daniel\") substitui \"Carla\" por \"Daniel\", resultando em [Bruno, Daniel]."
        },
        {
            "number": 15,
            "topic": "Questão 15 — Tratamento de exceções",
            "points": 2,
            "prompt": "Analise o código abaixo:\n\nint[] numeros = {10, 20, 30};\n\ntry {\n    System.out.println(numeros[5]);\n    System.out.println(\"Consulta realizada\");\n} catch (ArrayIndexOutOfBoundsException e) {\n    System.out.println(\"Índice inválido\");\n}\n\nSystem.out.println(\"Programa finalizado\");\n\nSaídas: A) Consulta realizada / Programa finalizado | B) Índice inválido / Consulta realizada / Programa finalizado | C) Índice inválido | D) Índice inválido / Programa finalizado",
            "options": [
                {"key": "A", "text": "Saída A"},
                {"key": "B", "text": "Saída B"},
                {"key": "C", "text": "Saída C"},
                {"key": "D", "text": "Saída D"}
            ],
            "correct": "D",
            "reason": "numeros[5] lança ArrayIndexOutOfBoundsException, desviando imediatamente para o catch (pulando \"Consulta realizada\"), imprime \"Índice inválido\" e segue executando \"Programa finalizado\"."
        }
    ]
}