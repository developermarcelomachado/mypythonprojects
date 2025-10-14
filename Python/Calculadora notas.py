# Programa que calcula a média do aluno
while True:
    try:
        nota1=float(input("Qual é a sua primeira nota?"))
        if 0 <= nota1 <= 10:
            break
        else:
            print("Erro: A nota deve ser de 0 a 10.")
    except ValueError:
        print("Erro: Digite um valor válido para a nota.")

while True:
    try:
        nota2 = float(input("Qual é a sua segunda nota?"))
        if 0 <= nota2 <= 10:
            break
        else:
            print("Erro: A nota deve ser de 0 a 10.")
    except ValueError:
        print("Erro: Digite um valor válido para a nota.")

while True:
    try:
        nota3 = float(input("Qual é a sua terceira nota?"))
        if 0 <= nota3 <= 10:
            break
        else:
            print("Erro: A nota deve ser de 0 a 10.")
    except ValueError:
        print("Erro: Digite um valor válido para a nota.")

media = (nota1 + nota2 + nota3) / 3
print(f"A sua média é {media:.2f}")