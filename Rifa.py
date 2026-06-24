import random

compradores = []

while True:
    nome = input("Digite o nome do comprador (ou 'sair' para sortear): ")

    if nome.lower() == "sair":
        break

    compradores.append(nome)
  
if compradores:
    ganhador = random.choice(compradores)
    print(f"\nO ganhador da rifa foi: {ganhador}!")
else:
    print("\nNinguém comprou a rifa.")