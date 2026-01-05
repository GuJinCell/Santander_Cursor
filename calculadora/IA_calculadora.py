def calculadora():
    while True:
        print("\n=== Calculadora ===")
        print("Selecione a opção desejada:")
        print("1. Adição")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Sair")
        
        opcao = input("\nDigite o número da opção: ")
        
        if opcao == "5":
            print("Saindo da calculadora. Até logo!")
            break
        
        if opcao not in ["1", "2", "3", "4"]:
            print("Opção inválida! Por favor, escolha uma opção de 1 a 5.")
            continue
        
        print(f"\nVocê selecionou a opção {opcao}")
        print("Escolha os números para a operação:")
        
        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: Por favor, digite apenas números válidos.")
            continue
        
        if opcao == "1":
            print("\nAdição")
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")
        
        elif opcao == "2":
            print("\nSubtração")
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")
        
        elif opcao == "3":
            print("\nMultiplicação")
            resultado = num1 * num2
            print(f"Resultado: {num1} × {num2} = {resultado}")
        
        elif opcao == "4":
            if num2 == 0:
                print("\nErro: Divisão por zero não é permitida!")
            else:
                print("\nDivisão")
                resultado = num1 / num2
                print(f"Resultado: {num1} ÷ {num2} = {resultado}")

if __name__ == "__main__":
    calculadora()

