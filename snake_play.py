import os
import time
import msvcrt
import random

altura = 10
largura = 50
velocidade = 0.2
direcao = "direita"
score = 0

campo_altura = (altura * 2) - 2
campo_largura = largura - 2


def limpar_tela():
    os.system("cls")


############ FUNÇÃO DE JANELA ############
def desenhar_janela(texto, mensagem=""):

    print(largura * "#")

    for i in range(altura - 3):
        print("#" + (largura - 2) * " " + "#")

    espacos_total = largura - 2 - len(texto)
    espacos_esquerda = espacos_total // 2
    espacos_direita = espacos_total - espacos_esquerda

    print("#" + (" " * espacos_esquerda) + texto + (" " * espacos_direita) + "#")

    espacos_total = largura - 2 - len(mensagem)
    espacos_esquerda = espacos_total // 2
    espacos_direita = espacos_total - espacos_esquerda

    print("#" + (" " * espacos_esquerda) + mensagem + (" " * espacos_direita) + "#")

    for i in range(altura - 3):
        print("#" + (largura - 2) * " " + "#")

    print(largura * "#")


############ CRIAR COMIDA ############
def criar_comida():

    while True:

        comida_linha = random.randint(0, campo_altura - 1)
        comida_coluna = random.randint(0, campo_largura - 1)

        if [comida_linha, comida_coluna] not in cobra:
            return comida_linha, comida_coluna


############ DESENHAR JOGO ############
def desenhar_jogo():

    print("Score:", score)
    print(largura * "#")

    for linha in range(campo_altura):

        texto_linha = "#"

        for coluna in range(campo_largura):

            if [linha, coluna] == cobra[0]:
                texto_linha += "O"

            elif [linha, coluna] in cobra:
                texto_linha += "o"

            elif linha == comida_linha and coluna == comida_coluna:
                texto_linha += "*"

            else:
                texto_linha += " "

        texto_linha += "#"
        print(texto_linha)

    print(largura * "#")
    print("")
    print("By Daerestski")



############ CAPTURAR TECLA ############
def capturar_tecla():

    global direcao

    if msvcrt.kbhit():

        tecla = msvcrt.getch()

        if tecla in [b"\xe0", b"\x00"]:

            tecla = msvcrt.getch()

            if tecla == b"H" and direcao != "baixo":
                direcao = "cima"

            elif tecla == b"P" and direcao != "cima":
                direcao = "baixo"

            elif tecla == b"K" and direcao != "direita":
                direcao = "esquerda"

            elif tecla == b"M" and direcao != "esquerda":
                direcao = "direita"


############ MOVIMENTO DA COBRA ############
def movimento_cobra():

    global cobra
    global direcao
    global comida_linha
    global comida_coluna
    global score

    capturar_tecla()

    cabeca_linha = cobra[0][0]
    cabeca_coluna = cobra[0][1]

    nova_linha = cabeca_linha
    nova_coluna = cabeca_coluna

    if direcao == "direita":
        nova_coluna += 1

    elif direcao == "esquerda":
        nova_coluna -= 1

    elif direcao == "cima":
        nova_linha -= 1

    elif direcao == "baixo":
        nova_linha += 1

    nova_cabeca = [nova_linha, nova_coluna]

    # Colisão com paredes
    if (
        nova_coluna >= campo_largura
        or nova_coluna < 0
        or nova_linha >= campo_altura
        or nova_linha < 0
    ):
        return False

    # Colisão com o próprio corpo
    if nova_cabeca in cobra:
        return False

    # Move a cobra
    cobra.insert(0, nova_cabeca)

    # Verifica se comeu
    if nova_linha == comida_linha and nova_coluna == comida_coluna:
        score += 1
        comida_linha, comida_coluna = criar_comida()
    else:
        cobra.pop()

    desenhar_jogo()

    time.sleep(velocidade)
    limpar_tela()

    return True


############ LOOP PRINCIPAL ############
while True:

    desenhar_janela("SNAKE GAME",
                    "By Daerestski")
    
    time.sleep(3)
    limpar_tela()

    desenhar_janela(
        "SNAKE GAME",
        "Pressione ENTER para iniciar"
    )

    input()
    limpar_tela()

    # Reinicia jogo
    cobra = [
        [4, 10],
        [4, 9],
        [4, 8]
    ]

    direcao = "direita"
    score = 0

    comida_linha, comida_coluna = criar_comida()

    ######## LOOP DO JOGO ########
    while True:

        jogo_rodando = movimento_cobra()

        if not jogo_rodando:

            limpar_tela()

            desenhar_janela(
                "GAME OVER!",
                f"Score: {score}. Pressione ENTER para jogar novamente"
            )

            input()
            limpar_tela()

            break