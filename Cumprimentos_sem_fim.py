from random import *

def main():
    executa = True

    adjetivos = [ "maravilhoso(a)", "acima da média", "excelente" ]
    hobbies = [ "andar de bicicleta", "programar", "fazer chá" ]

    #Entrada de dados.
    print("Gerador de cumprimentos")
    print("--------------------")
    nome = input("Qual é o seu nome?: ")
    print('''
Menu
  c = obter cumprimento
  q = sair
  ''')

    #Processamento e saida de dados.
    while executa == True:
        menuChoice = input("\n>_").lower()

        if menuChoice == 'c':
            print("Aqui está o seu cumprimento", nome, ":" )
            print(nome,"você é", choice(adjetivos), "em", choice(hobbies))
            print("De nada!")
        elif menuChoice == 'q':
            executa = False
        else:
            print("Escolha uma opção válida!")

if __name__ == '__main__':
    main()
