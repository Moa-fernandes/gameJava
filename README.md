# GameJava — Plataforma Interativa de POO Java

[![GameJava CI](https://github.com/Moa-fernandes/gameJava/actions/workflows/ci.yml/badge.svg)]
(https://github.com/Moa-fernandes/gameJava/actions/workflows/ci.yml)


Aplicacao educacional gamificada desenvolvida para estudo pratico de **Programacao Orientada a Objetos em Java** (Firjan SENAI Maracana — Programador Backend / Desenvolvimento de Sistemas).

## Funcionalidades

- **Sidebar Esquerda (Aulas em Accordion fechados por padrao):**
  - 1. Vetores & ArrayList (Fases 1 e 2 + resumo Sobre)
  - 2. POO 02 (Sintaxe, Variaveis, Operadores, printf e Casting)
  - 3. POO 03 (Scanner, Estruturas Condicionais e Operador Ternario)
  - 4. POO 04 (switch / case, switch com String e Conversor de Moedas)
  - 5. POO 05 (Lacos for, while, do-while, contadores, acumuladores e sentinela)
  - 6. POO 06 (Vetores e ArrayList com lacos)
- **Palco Central Interativo:**
  - Montagem de codigo por blocos (TOOLBOX + SLOTS), modo passo a passo (STEP) e execucao real com **JDK 21 (javac + java)** e fallback em Python.
- **Sidebar Direita (XP & Provas):**
  - Painel de nivel, barra de XP e progresso.
  - **Prova Oficial POO Java (15 questoes / 30 pontos / 300 XP)** com correcao imediata mostrando alternativa correta, alternativa errada e o motivo tecnico, alem da data de entrada (11/12/2026) e data/hora de realizacao.

## Como Executar

1. Rodar os testes automatizados:
   python .\rodar_testes.py

2. Iniciar o servidor e abrir no navegador:
   Start-Process "[http://127.0.0.1:8080](http://127.0.0.1:8080)"
   python .\atividades.py

---
Autoria: Moacir Fernandes Jr
