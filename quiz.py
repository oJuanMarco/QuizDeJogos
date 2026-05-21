import os

def main():
    while True:
        print("""Bem vindo(a) ao:
        ███████████████████████████████████████████████████████▀████████████
        █─▄▄▄─█▄─██─▄█▄─▄█░▄▄░▄███▄─▄▄▀█▄─▄▄─█████▄─▄█─▄▄─█─▄▄▄▄█─▄▄─█─▄▄▄▄█
        █─██▀─██─██─███─███▀▄█▀████─██─██─▄█▀███─▄█─██─██─█─██▄─█─██─█▄▄▄▄─█
        ▀───▄▄▀▀▄▄▄▄▀▀▄▄▄▀▄▄▄▄▄▀▀▀▄▄▄▄▀▀▄▄▄▄▄▀▀▀▄▄▄▀▀▀▄▄▄▄▀▄▄▄▄▄▀▄▄▄▄▀▄▄▄▄▄▀
            """)
        try:
            comecar = input("Digite 'Jogar' para começar:\n")
            if comecar.lower() =="jogar":
                input("\nVamos jogar!\n")
                quiz()
            else:
                if tela_sair():
                    sair()
                    break
        except:
            if tela_sair():
                sair()
                break

def limpa_tela():
    os.system("cls" if os.name == "nt" else "clear")

def sair():
    limpa_tela()
    input("Saindo...")
    limpa_tela()

def tela_sair():
    limpa_tela()
    try:
        saida = int(input("Deseja sair?\n1.Sim\n2.Não\n"))
        if saida != 2:
            return True
        else:
            limpa_tela()
            return False
    except:
        return True

def quiz():
    perguntas = {
        "pergunta_1":{
        "pergunta":"Qual das opções abaixo não é uma franquia da Nintendo?",
        "altenativas":"a)Zelda\nb)Pokemon\nc)Star Fox\nd)Doom\ne)Mario\n",
        "resposta":"d"
    },"pergunta_2":{
        "pergunta":"Quantos pokémons totalizam a pokédex da 1º geração?",
        "altenativas":"a)151\nb)251\nc)1010\nd)493\ne)150\n",
        "resposta":"a"
    },"pergunta_3":{
        "pergunta":"Qual das opções abaixo é o jogo FPS desenvolvido pela Valve?",
        "altenativas":"a)Overwatch\nb)Battlefield\nc)CS:GO\nd)Fortnite\ne)Rainbow Six\n",
        "resposta":"c"
    },"pergunta_4":{
        "pergunta":"Qual dos seguintes jogos não é um jogo de luta?",
        "altenativas":"a)Street Fighter\nb)Tekken\nc)Mortal Kombat\nd)King of Fighters\ne)Sekiro\n",
        "resposta":"e"
    },"pergunta_5":{
        "pergunta":"Qual a data oficial de lançamento de Minecraft?",
        "altenativas":"a)2000\nb)2009\nc)2012\nd)2008\ne)2005\n",
        "resposta":"b"
    }}
    
    numero = 1
    acertos = 0

    for pergunta in perguntas:
        limpa_tela()

        borda("*")
        print()
        print(f"Pergunta {numero}".center(20))
        print()
        borda("*")

        print(perguntas[pergunta]["pergunta"]+"\n")
        print(perguntas[pergunta]["altenativas"])
        resposta = validar_resposta()

        if resposta==perguntas[pergunta]["resposta"] and numero==5:
            acertos+=1
            input("Boa,acertou!Vamos ver seu resultado!")
        elif resposta==perguntas[pergunta]["resposta"]:
            acertos+=1
            input("Boa,acertou!Continua assim!")
        else:
            input(f"Que pena!A resposta era: {perguntas[pergunta]["resposta"]})")
        numero += 1

    pontuacao_final(acertos)

def validar_resposta():
    resposta = input().lower()
    while resposta not in ["a", "b", "c", "d", "e"]:
        if len(resposta)>1:
            resposta = input("Digite somente a letra da alternativa!:\n").lower()
        elif resposta == "":
            resposta = input("Informe ao menos uma alternativa:\n").lower()
        elif not resposta.isalpha():
            resposta = input("Sem números!:\n").lower()
        else:
            resposta = input("Informe uma alternativa válida:\n").lower()
    return resposta

def pontuacao_final(pontos):
    limpa_tela()
    
    borda("=")
    print("PONTUAÇÃO FINAL".center(20))
    borda("=")

    print(f"{pontos}/5".center(20))
    match pontos:
        case 1:
            input("\nUma pelo menos! Que bom que você tem vida social ;)\n")
        case 2:
            input("\nTa faltando jogar um pouquinho mais, recomendo começar pelos jogas citados\n")
        case 3:
            input("\nRelaxa, o quiz tava difícil mesmo! Tenta denovo e sei que vai tirar uma nota melhor!\n")
        case 4:
            input("\nUau! Você conhece bastante mesmo! Foi só um deslize, certeza!\n")
        case 5:
            input("\nParabéns! Acertar todas não é pra qualquer um!\n")
        case _:
            input("\nF\n")
    limpa_tela()

def borda(simbolo):
    print(simbolo*20)

if __name__=="__main__":
    main()