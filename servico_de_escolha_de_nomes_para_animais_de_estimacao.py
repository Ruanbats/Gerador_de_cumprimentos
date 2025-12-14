from random import *

def main():
    executa = True

    diferentes_tipos = ["Bolinha", "Bibi", "Cacau", "Charllie", "Pipoca" ]
    machos = ["Spike", "Bily", "Chocolate", "floki", "Bob"]
    femeas = ["Lulu", "Nilah", "Biriba", "Princesa", "Mel"]

    #Entrada de dados.
    print("Serviço de escolha de nome para animais de estimação")
    print("--------------------")
    Qnts = input("Quantos animais você possui?: ")

    #Processamento e saída de dados.
    while executa == True:
        
        print('''
Menu
  c = Diferentes nomes para animais
  a = Adicionar nome para diferentes tipos de animais
  d = Remover nome de diferentes tipos de animais
  p = Nomes para machos
  b = Adicionar nome para animais machos
  f = Remover nome de animais machos
  g = Nomes para femêas
  h = Adicionar nome para animais fêmeas
  i = Remover nome de animais fêmeas
  q = sair
  ''')
        menuChoice = input("\n>_").lower()
        if menuChoice == 'c':
            print("você deve chamar seu animal de estimação de", choice(diferentes_tipos))
        elif menuChoice == 'a':
            itemToAdd = input("Adicione o nome: ")
            if itemToAdd in diferentes_tipos:
                print("Este nome já existe na lista!")
            else:
                diferentes_tipos.append(itemToAdd)
        elif menuChoice == 'd':
            itemToDelete = input("Insira o nome a ser removido: ")
            if itemToDelete in diferentes_tipos:
                diferentes_tipos.remove(itemToDelete)
            else:
                print("O nome não está na lista!")
        elif menuChoice == 'p':
            print("você deve chamar seu animal de estimação de", choice(machos))
        elif menuChoice == 'b':
            itemToAdd = input("Adicione o nome: ")
            if itemToAdd in machos:
                print("Este nome já existe na lista!")
            else:
                machos.append(itemToAdd)
        elif menuChoice == 'f':
            itemToDelete = input("Insira o nome a ser removido: ")
            if itemToDelete in machos:
                machos.remove(itemToDelete)
            else:
                print("O nome não está na lista!")
        elif menuChoice == 'g':
            print("você deve chamar seu animal de estimação de", choice(femeas))
        elif menuChoice == 'h':
            itemToAdd = input("Adicione o nome: ")
            if itemToAdd in femeas:
                print("Este nome já existe na lista!")
            else:
                femeas.append(itemToAdd)
        elif menuChoice == 'i':
            itemToDelete = input("Insira o nome a ser removido: ")
            if itemToDelete in femeas:
                femeas.remove(itemToDelete)
            else:
                print("O nome não está na lista!")
        elif menuChoice == 'q':
            executa = False
        else:
            print("Escolha uma opção válida!")

if __name__ == '__main__':
    main()
