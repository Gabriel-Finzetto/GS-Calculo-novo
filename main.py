from menu import limpar, pausar, cabecalho, menu
from calculo import calcular_risco, classificar, orientar
from graficos import graficos_funcoes, graficos_historico


def ler_decimal(texto, minimo=None, maximo=None):
    while True:
        try:
            numero = float(input(texto).replace(",", "."))

            if minimo is not None and numero < minimo:
                print("Valor muito baixo.")
                continue

            if maximo is not None and numero > maximo:
                print("Valor muito alto.")
                continue

            return numero

        except ValueError:
            print("Digite apenas numeros.")


def ler_inteiro(texto, minimo=None, maximo=None):
    while True:
        try:
            numero = int(input(texto))

            if minimo is not None and numero < minimo:
                print("Valor muito baixo.")
                continue

            if maximo is not None and numero > maximo:
                print("Valor muito alto.")
                continue

            return numero

        except ValueError:
            print("Digite apenas numeros inteiros.")


def sobre(historico):
    limpar()
    cabecalho("SOBRE O PROJETO")

    print("Chuva Viva calcula o risco de enchente.")
    print("O usuario informa dados de agua, chuva, solo e mes.")
    print("O sistema gera um indice de risco entre 0 e 100.")
    print("Tambem cria graficos das funcoes e dos dados digitados.")

    pausar()


def mostrar_resultado(dado):
    print("\n" + "-" * 55)
    print("RESULTADO")
    print("-" * 55)

    print(f"Nivel da agua: {dado['agua']:.1f} cm")
    print(f"Chuva acumulada: {dado['chuva']:.1f} mm")
    print(f"Solo umido: {dado['solo']:.1f}%")
    print(f"Mes: {dado['mes']}")

    print("\nRiscos separados:")
    for nome, valor in dado["partes"].items():
        print(f"{nome}: {valor:.2f}")

    print("\nIndice final:", f"{dado['indice']:.2f}/100")
    print("Classificacao:", dado["classe"])
    print("Orientacao:", dado["orientacao"])


def cadastrar_dados(historico):
    limpar()
    cabecalho("ANALISE MANUAL")

    nivel_agua = ler_decimal("Nivel da agua em cm (0 a 100): ", 0, 100)
    chuva_mm = ler_decimal("Chuva acumulada em mm: ", 0)
    solo_umido = ler_decimal("Solo umido em % (0 a 100): ", 0, 100)
    mes_chuva = ler_inteiro("Mes do ano (1 a 12): ", 1, 12)

    indice, partes = calcular_risco(nivel_agua, chuva_mm, solo_umido, mes_chuva)
    classe = classificar(indice)

    dado = {
        "agua": nivel_agua,
        "chuva": chuva_mm,
        "solo": solo_umido,
        "mes": mes_chuva,
        "indice": indice,
        "classe": classe,
        "orientacao": orientar(classe),
        "partes": partes
    }

    historico.append(dado)
    mostrar_resultado(dado)
    pausar()


def ver_historico(historico):
    limpar()
    cabecalho("HISTORICO")

    if len(historico) == 0:
        print("Nenhuma analise cadastrada.")

    for i, dado in enumerate(historico, 1):
        print(f"\nAnalise {i}")
        print(f"Agua: {dado['agua']:.1f} cm")
        print(f"Chuva: {dado['chuva']:.1f} mm")
        print(f"Solo: {dado['solo']:.1f}%")
        print(f"Mes: {dado['mes']}")
        print(f"Indice: {dado['indice']:.2f}/100")
        print(f"Classe: {dado['classe']}")

    pausar()


def ver_matematica(historico):
    limpar()
    cabecalho("FUNCOES USADAS")

    print("1. Polinomial")
    print("Usada para medir o risco pelo nivel da agua.")
    print("Quanto maior o nivel da agua, maior sera o risco.")
    print("Como a funcao usa potencia ao quadrado, o risco cresce mais rapido quando a agua se aproxima do limite.")
    print("Formula:")
    print("R(h) = 100 * (h / H)^2")
    print("h = nivel atual da agua")
    print("H = altura maxima considerada")

    print("\n2. Exponencial")
    print("Usada para medir o risco pela chuva acumulada.")
    print("A chuva pode aumentar rapidamente o risco de enchente.")
    print("Por isso, a funcao exponencial representa um crescimento acelerado.")
    print("Formula:")
    print("R(c) = 100 * (1 - e^(-c / C))")
    print("c = chuva acumulada em mm")
    print("C = valor de referencia da chuva")

    print("\n3. Logaritmica")
    print("Usada para medir o risco pela umidade do solo.")
    print("Quando o solo ja esta muito umido, ele perde capacidade de absorver mais agua.")
    print("A funcao logaritmica representa esse crescimento do risco de forma controlada.")
    print("Formula:")
    print("R(s) = 100 * log(s + 1) / log(101)")
    print("s = umidade do solo em porcentagem")

    print("\n4. Trigonometrica")
    print("Usada para representar o ciclo dos meses.")
    print("Como as chuvas podem variar ao longo do ano, a funcao trigonometrica simula essa sazonalidade.")
    print("Formula:")
    print("R(m) = 50 + 50 * cos(2π * (m - 1) / 12)")
    print("m = mes do ano, de 1 a 12")

    print("\nFormula final:")
    print("Usada para combinar todos os riscos em um unico indice.")
    print("Cada fator recebe um peso de acordo com sua importancia no risco de enchente.")
    print("IRE = 0.45 * agua + 0.30 * chuva + 0.15 * solo + 0.10 * mes")
    print("IRE = Indice de Risco de Enchente")
    print("agua = risco calculado pela funcao polinomial")
    print("chuva = risco calculado pela funcao exponencial")
    print("solo = risco calculado pela funcao logaritmica")
    print("mes = risco calculado pela funcao trigonometrica")

    pausar()


def sair(historico):
    limpar()
    cabecalho("CHUVA VIVA")
    print("Sistema encerrado.")
    return False


def main():
    historico = []

    opcoes = [
        ("Sobre o projeto", sobre),
        ("Cadastrar analise manual", cadastrar_dados),
        ("Ver historico", ver_historico),
        ("Gerar graficos das funcoes", graficos_funcoes),
        ("Gerar graficos do historico", graficos_historico),
        ("Ver funcoes matematicas", ver_matematica),
        ("Sair", sair)
    ]

    rodando = True

    while rodando:
        acao = menu(opcoes)

        if acao(historico) is False:
            rodando = False


if __name__ == "__main__":
    main()


# Integrantes:
# Bruno Guilherme Goncalves - RM573697
# Joao Lucas Magordo - RM572419
# Gabriel Cardoso - RM571846
# Gabriel Luna - RM570982
# Murilo Vieira dos Reis - RM573764

