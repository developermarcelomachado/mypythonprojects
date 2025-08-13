def calculadora():
    """
    Uma calculadora simples que realiza as quatro operações básicas
    """
    print("Bem-vindo à Calculadora Simples!")

    while True:
        print("\nSelecione a operação:")
        print("1. Adição")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Sair")

        operacao = input("Digite o número da operação (1/2/3/4/5): ")

       
        if operacao == '5':
            print("Obrigado por usar a calculadora! Até mais.")
            break

        
        if operacao not in ('1', '2', '3', '4'):
            print("Opção de operação inválida. Por favor, escolha uma opção entre 1 e 5.")
            continue  

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Entrada inválida. Por favor, digite apenas números.")
            continue  

        if operacao == '1':
            resultado = num1 + num2
            print(f"O resultado de {num1} + {num2} é: {resultado}")
        elif operacao == '2':
            resultado = num1 - num2
            print(f"O resultado de {num1} - {num2} é: {resultado}")
        elif operacao == '3':
            resultado = num1 * num2
            print(f"O resultado de {num1} * {num2} é: {resultado}")
        elif operacao == '4':
            if num2 != 0:
                resultado = num1 / num2
                print(f"O resultado de {num1} / {num2} é: {resultado}")
            else:
                print("Erro! Divisão por zero não é permitida.")


calculadora()