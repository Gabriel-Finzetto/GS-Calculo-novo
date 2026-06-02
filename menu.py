import os
import msvcrt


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
            return opcoes[-1][1]