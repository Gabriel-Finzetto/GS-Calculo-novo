# Chuva Viva

## Modelagem Matemática Aplicada ao Risco de Enchentes

O **Chuva Viva** é um projeto desenvolvido em Python com o objetivo de calcular e analisar o risco de enchentes a partir de dados ambientais informados pelo usuário.

O sistema recebe valores como **nível da água**, **chuva acumulada**, **umidade do solo** e **mês do ano**. Com esses dados, calcula um índice de risco entre **0 e 100**, classifica o nível de perigo e gera gráficos para facilitar a interpretação dos resultados.

---

## Objetivo do Projeto

O objetivo do projeto é aplicar funções matemáticas em uma situação real, mostrando como a modelagem pode auxiliar na análise de riscos ambientais.

O sistema utiliza diferentes tipos de funções para representar fatores relacionados a enchentes:

- **Função polinomial:** risco pelo nível da água;
- **Função exponencial:** risco pela chuva acumulada;
- **Função logarítmica:** risco pela umidade do solo;
- **Função trigonométrica:** risco sazonal pelo mês do ano.

---

## Fórmula do Índice de Risco

O índice final é calculado por uma média ponderada:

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

## Classificação do Risco

```txt
0 a 25    -> Baixo
26 a 50   -> Moderado
51 a 75   -> Alto
76 a 100  -> Crítico
```

Orientações exibidas pelo sistema:

```txt
Baixo     -> Monitoramento normal.
Moderado  -> Acompanhar pontos de alagamento.
Alto      -> Emitir alerta para a região.
Crítico   -> Acionar plano de emergência.
```

---

## Estrutura do Projeto

```txt
projeto/
├── main.py
├── calculo.py
├── graficos.py
└── menu.py
```

### main.py

Arquivo principal do projeto. Ele inicia o sistema e conecta as funções dos outros módulos.

### calculo.py

Arquivo responsável pelos cálculos matemáticos, classificação do risco e geração das orientações.

Principais funções:

```txt
risco_por_agua()
risco_por_chuva()
risco_por_solo()
risco_por_mes()
calcular_risco()
classificar()
orientar()
```

### graficos.py

Arquivo responsável pela geração dos gráficos das funções matemáticas e do histórico de análises.

### menu.py

Arquivo responsável pelo menu interativo do sistema no terminal.

---

## Funcionalidades

O sistema permite:

- Ver uma explicação resumida do projeto;
- Cadastrar uma análise manual;
- Calcular o índice de risco de enchente;
- Visualizar a classificação e a orientação;
- Consultar o histórico de análises;
- Gerar gráficos das funções matemáticas;
- Gerar gráficos do histórico;
- Visualizar as funções usadas no projeto.

---

## Entrada de Dados

Durante a análise manual, o usuário deve informar:

```txt
Nível da água: 0 a 100 cm
Chuva acumulada: 0 ou mais mm
Umidade do solo: 0 a 100%
Mês do ano: 1 a 12
```

O sistema valida os valores para evitar entradas inválidas.

---

## Exemplo de Resultado

```txt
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

## Gráficos Gerados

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

## Tecnologias Utilizadas

Bibliotecas padrão do Python:

```txt
os
math
msvcrt
```

Biblioteca externa:

```txt
matplotlib
```

O projeto foi desenvolvido para execução no **Windows**, pois utiliza a biblioteca `msvcrt` para capturar as teclas do menu interativo.

---

## Como Instalar

Abra o terminal na pasta do projeto e instale o `matplotlib`:

```bash
pip install matplotlib
```

Caso o comando acima não funcione, use:

```bash
python -m pip install matplotlib
```

---

## Como Executar

Com todos os arquivos na mesma pasta, execute:

```bash
python main.py
```

---

## Como Usar o Menu

```txt
Seta para cima   -> mover para cima
Seta para baixo  -> mover para baixo
Enter            -> selecionar
Q                -> sair
```

Também é possível usar:

```txt
W -> mover para cima
S -> mover para baixo
```

---

## Aplicação Matemática

O projeto demonstra, de forma prática, os seguintes conteúdos:

```txt
Funções polinomiais
Funções exponenciais
Funções logarítmicas
Funções trigonométricas
Interpretação de gráficos
Modelagem matemática
Programação aplicada
Análise de dados
Tomada de decisão
```

---

## possiveis duvidas

### O que o projeto faz?

O projeto calcula o risco de enchente com base em dados ambientais informados pelo usuário, como nível da água, chuva acumulada, umidade do solo e mês do ano.

### Por que o índice vai de 0 a 100?

A escala de 0 a 100 facilita a interpretação do risco, permitindo classificar o resultado como baixo, moderado, alto ou crítico.

### Por que o nível da água tem maior peso?

Porque o nível da água é o fator mais direto para identificar a possibilidade de enchente. Por isso, ele representa 45% do cálculo final.

### Para que servem os gráficos?

Os gráficos ajudam a visualizar o comportamento das funções matemáticas e mostram como cada variável influencia o risco de enchente.

### O histórico fica salvo depois que o programa fecha?

Não. O histórico fica armazenado apenas durante a execução do programa. Ao fechar o sistema, os dados são apagados.

### O projeto funciona em qualquer sistema operacional?

O projeto foi desenvolvido para Windows, pois usa a biblioteca `msvcrt` para controlar o menu interativo com o teclado.

### Qual biblioteca precisa ser instalada?

Apenas a biblioteca `matplotlib`, usada para gerar os gráficos.

### O projeto usa dados reais?

O projeto trabalha com dados informados manualmente pelo usuário. Ele simula uma análise de risco com base em modelagem matemática.

---

## Conclusão

O **Chuva Viva** mostra como a matemática e a programação podem ser aplicadas na análise de um problema real. Por meio de funções matemáticas e gráficos, o sistema transforma dados ambientais em um índice de risco simples de entender e útil para tomada de decisão.

---

## Integrantes

```txt
Bruno Guilherme Gonçalves - RM573697
João Lucas Magordo - RM572419
Gabriel Cardoso - RM571846
Gabriel Luna - RM570982
Murilo Vieira dos Reis - RM573764
```
