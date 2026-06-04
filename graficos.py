import os

from menu import limpar, pausar, cabecalho
from calculo import (
    risco_por_agua,
    risco_por_chuva,
    risco_por_solo,
    risco_por_mes,
    calcular_risco
)

try:
    import matplotlib.pyplot as plt
    tem_grafico = True
except ImportError:
    tem_grafico = False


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

    pasta = os.path.join("graficos_chuva_viva", "funcoes")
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
        os.path.join(pasta, "01_risco_agua.png")
    )

    criar_grafico(
        chuvas,
        [risco_por_chuva(c) for c in chuvas],
        "Risco pela chuva acumulada",
        "Chuva em mm",
        "Risco",
        os.path.join(pasta, "02_risco_chuva.png")
    )

    criar_grafico(
        solos,
        [risco_por_solo(s) for s in solos],
        "Risco pela umidade do solo",
        "Solo umido",
        "Risco",
        os.path.join(pasta, "03_risco_solo.png")
    )

    criar_grafico(
        meses,
        [risco_por_mes(m) for m in meses],
        "Risco pelo mes do ano",
        "Mes",
        "Risco",
        os.path.join(pasta, "04_risco_mes.png")
    )

    criar_grafico(
        aguas,
        [calcular_risco(a, 60, 80, 1)[0] for a in aguas],
        "Indice final por nivel da agua",
        "Nivel da agua",
        "Indice",
        os.path.join(pasta, "05_indice_final.png")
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

    pasta = os.path.join("graficos_chuva_viva", "historico")
    os.makedirs(pasta, exist_ok=True)

    analises = list(range(1, len(historico) + 1))
    indices = [dado["indice"] for dado in historico]

    risco_atual = indices[-1]
    limite_alerta = 75

    plt.figure(figsize=(8, 5))

    plt.plot(
        analises,
        indices,
        marker="o",
        label="Risco das analises"
    )

    plt.axhline(
        y=limite_alerta,
        linestyle="--",
        label="Limite de risco alto"
    )

    plt.axhline(
        y=risco_atual,
        linestyle=":",
        label=f"Risco atual: {risco_atual:.2f}"
    )

    plt.scatter(
        analises[-1],
        risco_atual,
        s=80,
        label="Ultima analise"
    )

    plt.title("Historico de risco com limite e risco atual")
    plt.xlabel("Analise")
    plt.ylabel("Indice de risco")
    plt.ylim(0, 100)
    plt.xticks(analises)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(pasta, "06_historico.png"))
    plt.close()

    ultimo = historico[-1]["partes"]

    plt.figure(figsize=(8, 5))
    plt.bar(list(ultimo.keys()), list(ultimo.values()))
    plt.axhline(
        y=limite_alerta,
        linestyle="--",
        label="Limite de risco alto"
    )
    plt.title("Ultima analise por fator de risco")
    plt.ylabel("Risco")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(pasta, "07_ultima_analise.png"))
    plt.close()

    print("Graficos do historico gerados.")
    print("Pasta:", pasta)
    pausar()