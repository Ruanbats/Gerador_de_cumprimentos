from random import *

def cumprimento(nome):
    
    adjetivos = [ "maravilhoso(a)", "acima da média", "excelente", "incrível", "muito bom" ]
    hobbies = ["fazer piadas", "corrida", "pilotar carro", "jogar video game", "cozinhar"]

    return f"{nome} você é {choice(adjetivos)} em {choice(hobbies)}"    

def main():
    print("Gerador de Cumprimentos")
    print("--------------------")
    
    #Entrada de dados.
    #Solicita ao usuário que insira um valor string para a variável nome.
    nome = input("Qual é o seu nome?: ")
    
    #Processamento.
    #Solicita a função, que realiza o processo de gerar um cumprimento.
    cump = cumprimento(nome)

    #Saida de dados.
    #Mostra ao usuário o cumprimento gerado.
    print ("Aqui está seu cumprimento", nome,":")
    print(cump)
    print("De nada!")

if __name__ == '__main__':
    main()
