# Programa que irá calcular seu IMC de acordo com tamanho e peso (Pesquise a tabela de IMC no google)
nome = input('Digite seu nome:')

if not nome.isalpha():
    print('Entrada inválida. O nome não pode conter números ou caracteres especiais.')
else:
    print(f"Olá {nome.capitalize()}, vamos calcular seu IMC?")

    try:
        peso = float(input('Digite seu peso em KG:'))
        altura = float(input("Qual é a sua altura em metros?"))

        if altura <= 0:
            print('A altura não pode ser zero ou negativa. Por favor, insira um valor válido.')
        elif peso <= 0:
            print('O peso não pode ser zero ou negativo. Por favor, insira um valor válido.')
        else:
            imc = peso / (altura * altura)
            print(f"O resultado do cálculo do seu IMC é {imc:.2f}.")

    except ValueError:
        print('Entrada inválida. Por favor, digite apenas números para peso e altura.')