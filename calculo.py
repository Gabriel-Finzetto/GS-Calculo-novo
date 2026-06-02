import math


altura_maxima = 100
chuva_critica = 100

peso_agua = 0.45
peso_chuva = 0.30
peso_solo = 0.15
peso_mes = 0.10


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