# Chuva Viva

## Projeto de Modelagem Matemática Aplicada ao Risco de Enchentes

O **Chuva Viva** é um projeto desenvolvido em Python com o objetivo de aplicar conceitos de funções matemáticas em uma situação real: a análise do risco de enchentes.

O sistema permite que o usuário informe dados ambientais, como nível da água, chuva acumulada, umidade do solo e mês do ano. A partir desses valores, o programa calcula um índice de risco entre **0 e 100**, classifica o nível de perigo e gera gráficos para auxiliar na interpretação matemática dos resultados.

Este projeto pode ser utilizado em sala de aula para demonstrar a aplicação prática de funções **polinomiais, exponenciais, logarítmicas e trigonométricas**.

---

# Objetivo do Projeto

O objetivo principal do projeto é mostrar como diferentes tipos de funções matemáticas podem ser usados para representar fenômenos relacionados ao risco de enchentes.

O sistema analisa quatro fatores principais:

- Nível da água
- Chuva acumulada
- Umidade do solo
- Mês do ano

Cada fator é associado a uma função matemática diferente. Depois, os resultados são combinados em uma fórmula final ponderada, gerando um índice geral de risco.

---

# Conceitos Matemáticos Aplicados

## 1. Função Polinomial

A função polinomial é usada para calcular o risco relacionado ao **nível da água**.

A ideia é que, quanto maior o nível da água, maior será o risco. Como a função usa uma potência ao quadrado, o risco cresce de forma mais intensa quando o nível da água se aproxima do limite máximo.

Fórmula utilizada:

```txt
R(h) = 100 * (h / H)²
```

Onde:

```txt
h = nível atual da água
H = altura máxima considerada
R(h) = risco pelo nível da água
```

No projeto, a altura máxima considerada é de **100 cm**.

---

## 2. Função Exponencial

A função exponencial é usada para calcular o risco relacionado à **chuva acumulada**.

A chuva acumulada pode aumentar rapidamente o risco de enchente. Por isso, a função exponencial é adequada, pois representa um crescimento acelerado.

Quanto maior a quantidade de chuva em milímetros, maior será o risco calculado.

---

## 3. Função Logarítmica

A função logarítmica é usada para calcular o risco relacionado à **umidade do solo**.

Quando o solo está muito seco, ele ainda consegue absorver parte da água da chuva. Porém, quando o solo já está muito úmido, sua capacidade de absorção diminui.

A função logarítmica representa esse comportamento, pois cresce rapidamente no início e depois passa a crescer de forma mais lenta.

Fórmula utilizada:

```txt
R(s) = 100 * log(s + 1) / log(101)
```

Onde:

```txt
s = umidade do solo em porcentagem
R(s) = risco pela umidade do solo
```

---

## 4. Função Trigonométrica

A função trigonométrica é usada para representar o risco relacionado ao **mês do ano**.

Como os períodos de chuva podem seguir ciclos ao longo do ano, foi usada uma função cosseno para representar essa variação sazonal.

Fórmula utilizada:

```txt
R(m) = 50 + 50 * cos(2π * (m - 1) / 12)
```

Onde:

```txt
m = mês do ano
R(m) = risco relacionado ao mês
```

---

# Fórmula Final do Índice de Risco

Depois de calcular os riscos separados, o sistema combina todos em uma fórmula ponderada.

Fórmula final:

```txt
IRE = 0.45 * água + 0.30 * chuva + 0.15 * solo + 0.10 * mês
```

Onde:

```txt
IRE = Índice de Risco de Enchente
```

Pesos utilizados:

```txt
Água: 45%
Chuva: 30%
Solo: 15%
Mês: 10%
```

O nível da água recebe o maior peso, pois é o fator mais diretamente relacionado ao risco de enchente.

---

# Classificação do Risco

O índice final calculado fica entre **0 e 100**.

A classificação é feita da seguinte forma:

```txt
0 a 25    -> Baixo
26 a 50   -> Moderado
51 a 75   -> Alto
76 a 100  -> Crítico
```

Cada classificação também gera uma orientação:

```txt
Baixo     -> Monitoramento normal.
Moderado  -> Acompanhar pontos de alagamento.
Alto      -> Emitir alerta para a região.
Crítico   -> Acionar plano de emergência.
```

---

# Estrutura do Projeto

O projeto foi dividido em arquivos para facilitar a organização do código.

```txt
projeto/
├── main.py
├── calculo.py
├── graficos.py
└── menu.py
```

---

## main.py

Arquivo principal do projeto.

É responsável por iniciar o sistema, exibir as opções principais e chamar as funções dos outros arquivos.

Para executar o projeto, este é o arquivo que deve ser iniciado.

---

## calculo.py

Arquivo responsável pelos cálculos matemáticos do projeto.

Contém as funções:

```txt
risco_por_agua()
risco_por_chuva()
risco_por_solo()
risco_por_mes()
calcular_risco()
classificar()
orientar()
```

---

## graficos.py

Arquivo responsável pela geração dos gráficos.

Ele gera gráficos das funções matemáticas e também gráficos com base no histórico das análises cadastradas pelo usuário.

---

## menu.py

Arquivo responsável pelo menu interativo do sistema.

O menu permite que o usuário navegue usando as setas do teclado ou as teclas W e S.

---

# Bibliotecas Utilizadas

O projeto utiliza algumas bibliotecas do Python.

## Bibliotecas padrão

As bibliotecas abaixo já vêm instaladas com o Python:

```txt
os
math
msvcrt
```

A biblioteca `math` é usada para os cálculos matemáticos, como exponencial, logaritmo, cosseno e pi.

A biblioteca `os` é usada para limpar a tela do terminal.

A biblioteca `msvcrt` é usada para capturar as teclas pressionadas no menu interativo. Essa biblioteca funciona em sistemas Windows.

---

## Biblioteca externa

Para gerar os gráficos, o projeto usa a biblioteca:

```txt
matplotlib
```

Observação: o nome correto da biblioteca é `matplotlib`.

---

# Como Instalar o Matplotlib

Antes de executar o projeto, é recomendado instalar o `matplotlib`.

Abra o terminal dentro da pasta do projeto e digite:

```bash
pip install matplotlib
```

Caso o comando acima não funcione, use:

```bash
python -m pip install matplotlib
```

---

# Como Executar o Projeto

Para executar o projeto, abra o terminal dentro da pasta onde estão os arquivos:

```txt
main.py
calculo.py
graficos.py
menu.py
```

Depois, digite:

```bash
python main.py
```

O sistema será iniciado no terminal.

---

# Como Usar o Sistema

Após executar o comando:

```bash
python main.py
```

Será exibido um menu interativo.

Use as teclas:

```txt
Seta para cima   -> mover para cima
Seta para baixo  -> mover para baixo
Enter            -> selecionar uma opção
Q                -> sair
```

Também é possível usar:

```txt
W -> mover para cima
S -> mover para baixo
```

---

# Opções do Menu

## Sobre o projeto

Mostra uma explicação resumida sobre o funcionamento do Chuva Viva.

---

## Cadastrar análise manual

Permite inserir os dados ambientais para calcular o risco de enchente.

O usuário deve informar:

```txt
Nível da água em cm
Chuva acumulada em mm
Umidade do solo em %
Mês do ano
```

Exemplo:

```txt
Nível da água em cm: 80
Chuva acumulada em mm: 60
Solo úmido em %: 70
Mês do ano: 1
```

Depois disso, o sistema calcula o índice final, mostra a classificação e exibe uma orientação.

---

## Ver histórico

Mostra todas as análises feitas durante a execução do programa.

O histórico é mantido enquanto o programa estiver aberto.

---

## Gerar gráficos das funções

Gera gráficos mostrando o comportamento das funções matemáticas usadas no projeto.

Os gráficos mostram como o risco varia conforme:

```txt
Nível da água
Chuva acumulada
Umidade do solo
Mês do ano
```

---

## Gerar gráficos do histórico

Gera gráficos com base nas análises cadastradas pelo usuário.

O gráfico do histórico mostra a evolução dos índices de risco calculados.

Também pode mostrar linhas de referência, como:

```txt
Limite de risco alto
Risco atual
Última análise
```

---

## Ver funções matemáticas

Mostra no terminal as funções matemáticas utilizadas no projeto.

---

## Sair

Encerra o sistema.

---

# Entrada de Dados

Durante a análise manual, os valores esperados são:

```txt
Nível da água: 0 a 100 cm
Chuva acumulada: 0 ou mais mm
Umidade do solo: 0 a 100%
Mês do ano: 1 a 12
```

O sistema valida os dados para evitar valores inválidos.

---

# Saída de Dados

Após o cadastro de uma análise, o sistema mostra:

```txt
Nível da água
Chuva acumulada
Umidade do solo
Mês informado
Riscos separados
Índice final
Classificação
Orientação
```

Exemplo de saída:

```txt
RESULTADO

Nível da água: 80.0 cm
Chuva acumulada: 60.0 mm
Solo úmido: 70.0%
Mês: 1

Riscos separados:
Água: 64.00
Chuva: 39.00
Solo: 92.31
Mês: 100.00

Índice final: 64.35/100
Classificação: Alto
Orientação: Emitir alerta para a região.
```

---

# Geração dos Gráficos

Os gráficos são salvos automaticamente na pasta:

```txt
graficos_chuva_viva
```

Arquivos gerados:

```txt
01_risco_agua.png
02_risco_chuva.png
03_risco_solo.png
04_risco_mes.png
05_indice_final.png
06_historico.png
07_ultima_analise.png
```

---

# Aplicação em Sala de Aula

Este projeto pode ser usado pelo professor de matemática para demonstrar a aplicação prática das funções estudadas em sala.

## Possíveis atividades

O professor pode pedir aos alunos que:

```txt
1. Alterem os valores de entrada e observem como o índice final muda.
2. Comparem o crescimento da função polinomial com a função exponencial.
3. Analisem o comportamento da função logarítmica.
4. Interpretem o ciclo da função trigonométrica.
5. Observem os gráficos gerados pelo sistema.
6. Discutam por que cada função foi escolhida para representar cada fator.
7. Modifiquem os pesos da fórmula final e comparem os resultados.
```

---

# Perguntas para Discussão Matemática

Algumas perguntas que podem ser usadas em sala:

```txt
1. Por que o risco da água foi modelado com uma função polinomial?
2. Por que a chuva acumulada pode ser representada por uma função exponencial?
3. Qual é o comportamento da função logarítmica usada na umidade do solo?
4. Como a função trigonométrica representa ciclos ao longo do ano?
5. O que acontece com o índice final se o peso da chuva for aumentado?
6. O que acontece se o solo estiver muito úmido, mas o nível da água estiver baixo?
7. Qual fator tem maior influência no resultado final?
8. Como os gráficos ajudam na interpretação do problema?
```

---

# Objetivo Pedagógico

O projeto permite trabalhar os seguintes conteúdos:

```txt
Funções polinomiais
Funções exponenciais
Funções logarítmicas
Funções trigonométricas
Interpretação de gráficos
Modelagem matemática
Programação aplicada à matemática
Análise de dados
Tomada de decisão com base em números
```

---

# Requisitos para Rodar o Projeto

Para executar o projeto, é necessário ter:

```txt
Python instalado
Arquivos do projeto na mesma pasta
Biblioteca matplotlib instalada
Terminal ou prompt de comando
Sistema Windows para usar o menu com msvcrt
```

---

# Comandos Principais

Instalar a biblioteca de gráficos:

```bash
pip install matplotlib
```

Executar o projeto:

```bash
python main.py
```

---

# Observação Sobre o Sistema Operacional

O projeto foi feito para rodar no Windows, pois utiliza a biblioteca `msvcrt` para capturar as teclas do menu interativo.

---

# Conclusão

O projeto **Chuva Viva** mostra como a matemática pode ser aplicada em problemas reais, como o monitoramento do risco de enchentes.

Por meio do uso de funções polinomiais, exponenciais, logarítmicas e trigonométricas, o sistema transforma dados ambientais em um índice de risco fácil de interpretar.

Além disso, os gráficos gerados ajudam a visualizar o comportamento das funções, tornando o projeto útil tanto para a programação quanto para o estudo da matemática aplicada.

---

# Integrantes

```txt
Bruno Guilherme Gonçalves - RM573697
João Lucas Magordo - RM572419
Gabriel Cardoso - RM571846
Gabriel Luna - RM570982
Murilo Vieira dos Reis - RM573764
```