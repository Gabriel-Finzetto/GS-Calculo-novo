import os
import math
import msvcrt

try:
    import matplotlib.pyplot as plt
    tem_grafico = True
except ImportError:
    tem_grafico = False


altura_maxima = 100
chuva_critica = 100

peso_agua = 0.45
peso_chuva = 0.30
peso_solo = 0.15
peso_mes = 0.10


def limpar():
    os.system("cls")


def pausar():
    input("\nPressione Enter para voltar...")


def cabecalho(titulo):
    print("=" * 55)
    print(titulo.center(55))
    print("=" * 55)


def ler_tecla():
    tecla = msvcrt.getch()

    if tecla in (b"\x00", b"\xe0"):
        seta = msvcrt.getch()

        if seta == b"H":
            return "cima"

        if seta == b"P":
            return "baixo"

    if tecla == b"\r":
        return "enter"

    if tecla.lower() == b"q":
        return "sair"

    if tecla.lower() == b"w":
        return "cima"

    if tecla.lower() == b"s":
        return "baixo"

    return ""


def menu(opcoes):
    escolha = 0

    while True:
        limpar()
        cabecalho("CHUVA VIVA")

        print("Use as setas ou W/S para mover.")
        print("Enter seleciona. Q sai.\n")

        for i, item in enumerate(opcoes):
            if i == escolha:
                print(">> " + item[0])
            else:
                print("   " + item[0])

        tecla = ler_tecla()

        if tecla == "cima":
            escolha = (escolha - 1) % len(opcoes)

        elif tecla == "baixo":
            escolha = (escolha + 1) % len(opcoes)

        elif tecla == "enter":
            return opcoes[escolha][1]

        elif tecla == "sair":
            return sair


def limitar(valor, minimo=0, maximo=100):
    if valor < minimo:
        return minimo

    if valor > maximo:
        return maximo

    return valor


def risco_por_agua(nivel_agua):
    nivel_agua = limitar(nivel_agua, 0, altura_maxima)
    parte_ocupada = nivel_agua / altura_maxima
    risco = 100 * parte_ocupada ** 2
    return limitar(risco)


def risco_por_chuva(chuva_mm):
    chuva_mm = max(0, chuva_mm)
    crescimento = 0.035

    topo = math.exp(crescimento * chuva_mm) - 1
    base = math.exp(crescimento * chuva_critica) - 1

    risco = 100 * topo / base
    return limitar(risco)


def risco_por_solo(solo_umido):
    solo_umido = limitar(solo_umido)
    risco = 100 * math.log(solo_umido + 1) / math.log(101)
    return limitar(risco)


def risco_por_mes(mes_chuva):
    mes_chuva = int(limitar(mes_chuva, 1, 12))
    risco = 50 + 50 * math.cos(2 * math.pi * (mes_chuva - 1) / 12)
    return limitar(risco)


def calcular_risco(nivel_agua, chuva_mm, solo_umido, mes_chuva):
    risco_agua = risco_por_agua(nivel_agua)
    risco_chuva = risco_por_chuva(chuva_mm)
    risco_solo = risco_por_solo(solo_umido)
    risco_mes = risco_por_mes(mes_chuva)

    indice = (
        peso_agua * risco_agua +
        peso_chuva * risco_chuva +
        peso_solo * risco_solo +
        peso_mes * risco_mes
    )

    partes = {
        "Agua": risco_agua,
        "Chuva": risco_chuva,
        "Solo": risco_solo,
        "Mes": risco_mes
    }

    return limitar(indice), partes


def classificar(indice):
    if indice <= 25:
        return "Baixo"

    if indice <= 50:
        return "Moderado"

    if indice <= 75:
        return "Alto"

    return "Critico"


def orientar(classe):
    if classe == "Baixo":
        return "Monitoramento normal."

    if classe == "Moderado":
        return "Acompanhar pontos de alagamento."

    if classe == "Alto":
        return "Emitir alerta para a regiao."

    return "Acionar plano de emergencia."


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


def criar_grafico(x, y, titulo, nome_x, nome_y, arquivo):
    plt.figure(figsize=(8, 5))
    plt.plot(x, y)
    plt.title(titulo)
    plt.xlabel(nome_x)
    plt.ylabel(nome_y)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(arquivo)
    plt.close()


def graficos_funcoes(historico):
    limpar()
    cabecalho("GRAFICOS DAS FUNCOES")

    if not tem_grafico:
        print("Instale o matplotlib com:")
        print("pip install matplotlib")
        pausar()
        return

    pasta = "graficos_chuva_viva"
    os.makedirs(pasta, exist_ok=True)

    aguas = list(range(0, 101))
    chuvas = list(range(0, 121))
    solos = list(range(0, 101))
    meses = list(range(1, 13))

    criar_grafico(
        aguas,
        [risco_por_agua(a) for a in aguas],
        "Risco pelo nivel da agua",
        "Nivel da agua",
        "Risco",
        pasta + "/01_risco_agua.png"
    )

    criar_grafico(
        chuvas,
        [risco_por_chuva(c) for c in chuvas],
        "Risco pela chuva acumulada",
        "Chuva em mm",
        "Risco",
        pasta + "/02_risco_chuva.png"
    )

    criar_grafico(
        solos,
        [risco_por_solo(s) for s in solos],
        "Risco pela umidade do solo",
        "Solo umido",
        "Risco",
        pasta + "/03_risco_solo.png"
    )

    criar_grafico(
        meses,
        [risco_por_mes(m) for m in meses],
        "Risco pelo mes do ano",
        "Mes",
        "Risco",
        pasta + "/04_risco_mes.png"
    )

    criar_grafico(
        aguas,
        [calcular_risco(a, 60, 80, 1)[0] for a in aguas],
        "Indice final por nivel da agua",
        "Nivel da agua",
        "Indice",
        pasta + "/05_indice_final.png"
    )

    print("Graficos das funcoes gerados.")
    print("Pasta:", pasta)
    pausar()


def graficos_historico(historico):
    limpar()
    cabecalho("GRAFICOS DO HISTORICO")

    if not tem_grafico:
        print("Instale o matplotlib com:")
        print("pip install matplotlib")
        pausar()
        return

    if len(historico) == 0:
        print("Cadastre uma analise primeiro.")
        pausar()
        return

    pasta = "graficos_chuva_viva"
    os.makedirs(pasta, exist_ok=True)

    analises = list(range(1, len(historico) + 1))
    indices = [dado["indice"] for dado in historico]

    criar_grafico(
        analises,
        indices,
        "Risco nas analises manuais",
        "Analise",
        "Indice",
        pasta + "/06_historico.png"
    )

    ultimo = historico[-1]["partes"]

    plt.figure(figsize=(8, 5))
    plt.bar(list(ultimo.keys()), list(ultimo.values()))
    plt.title("Ultima analise por fator de risco")
    plt.ylabel("Risco")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(pasta + "/07_ultima_analise.png")
    plt.close()

    print("Graficos do historico gerados.")
    print("Pasta:", pasta)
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
    print("R(h) = 100 * (h / H)^2")

    print("\n2. Exponencial")
    print("Usada para medir o risco pela chuva acumulada.")

    print("\n3. Logaritmica")
    print("Usada para medir o risco pela umidade do solo.")

    print("\n4. Trigonometrica")
    print("Usada para representar o ciclo dos meses.")

    print("\nFormula final:")
    print("IRE = 0.45 agua + 0.30 chuva + 0.15 solo + 0.10 mes")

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