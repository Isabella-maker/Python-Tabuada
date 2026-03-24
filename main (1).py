while True:
    numero = int(input("Digite um número para ver a tabuada: "))

    print(f"\nTabuada do {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

    opcao = int(input("\nDeseja ver a tabuada de outro número? (1 = Sim, 0 = Não): "))

    if opcao == 0:
        print("Programa encerrado.")
        break