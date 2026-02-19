import random
from time import sleep

print("===============================")
print("--- Pedra, Papel ou Tesoura ---")
print("===============================")

jogador = int(input("""\nEscolha uma opção:
1 - Pedra
2 - Papel
3 - Tesoura
Opção: """))

'''um = 'Pedra'
dois = 'Papel'
tres = 'Tesoura'''

if jogador > 3:
    print("Só pode-se escolher opções de 1 à 3!")
    
else:
    lista = ['Pedra', 'Papel', 'Tesoura']

    print("\nPEDRA")
    sleep(0.4)
    print("PAPEL")
    sleep(0.4)
    print("TESOURA!!!")
    sleep(0.4)

if jogador == 1:
    jogada = random.choice(lista)
    if jogada == 'Pedra':
        print("========================")
        print("Computar escolheu pedra")
        print("Jogador escolheu pedra")
        print("========================")
        print("EMPATE")
        
    elif jogada == 'Papel':
        print("========================")
        print("Computar escolheu papel")
        print("Jogador escolheu pedra")
        print("========================")
        print("Computador ganhou")
        
    elif jogada == 'Tesoura':
        print("=========================")
        print("Computar escolheu tesoura")
        print("Jogador escolheu pedra")
        print("=========================")
        print("Jogador ganhou")
        
        
elif jogador == 2:
    jogada = random.choice(lista)
    if jogada == 'Papel':
        print("========================")
        print("Computar escolheu papel")
        print("Jogador escolheu papel")
        print("========================")
        print("EMPATE")
            
    elif jogada == 'Tesoura':
        print("=========================")
        print("Computar escolheu tesoura")
        print("Jogador escolheu papel")
        print("=========================")
        print("Computador ganhou")
        
    elif jogada == 'Pedra':
        print("========================")
        print("Computar escolheu pedra")
        print("Jogador escolheu papel")
        print("========================")
        print("Jogador ganhou")
        
elif jogador == 3:
    jogada = random.choice(lista)
    if jogada == 'Tesoura':
        print("========================")
        print("Computar escolheu tesoura")
        print("Jogador escolheu tesoura")
        print("========================")
        print("EMPATE")
            
    elif jogada == 'Pedra':
        print("========================")
        print("Computar escolheu pedra")
        print("Jogador escolheu tesoura")
        print("========================")
        print("Computador ganhou")
        
    elif jogada == 'Papel':
        print("========================")
        print("Computar escolheu papel")
        print("Jogador escolheu tesoura")
        print("========================")
        print("Jogador ganhou")
        