def calculadora():
    print("Calculadora: \n selecione a opção desejada:\n 1. Adição\n 2. Subtração\n 3. Multiplicação\n 4. Divisão\n 5. Sair")
    opcao = int(input("Digite o número da opção: "))
    print(f"Voce selecionou a opção {opcao}")
    print("Escolha os números para a operação:")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    if opcao == 1:
        print("Adição")
        print(f"Resultado:{num1 + num2}")
    elif opcao == 2:
        print("Subtração")
        print(f"Resultado:{num1 - num2}")
    elif opcao == 3:
        print("Multiplicação")
        print(f"Resultado:{num1 * num2}")
    elif opcao == 2:
        print("Divisão")
        if num1 and num2 == 0:
            print("Operação impossível")
            calculadora()
        else:
            print(f"Resultado:{num1 / num2}")
    elif opcao == 5:
        print("Sair")
    else:
        print("Opção inválida")
        calculadora()
    resposta = input(print("Deseja fazer outra operação? (s/n)"))
    if (resposta.lower()) == "s":
        calculadora()
    else:
        print("Operação finalizada")

if __name__ == "__main__":
    calculadora()