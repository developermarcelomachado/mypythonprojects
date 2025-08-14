from datetime import datetime
while True:
    try:
        nome = input("Qual o seu nome?")
        if not nome.isalpha():
            print("O nome inserido deve ser válido")
        else:
            break
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

while True:
    try:
        faculdade = input("Em qual instituição você estuda?")
        if not faculdade.isalpha():
            print("O nome da instituição deve ser válido")
        else:
            break
    except Exception as e:
        print("Ocorreu um erro: {e}")

while True:
    try:
        curso = input("Qual o curso você está realizando??")
        if not curso.isalpha():
            print("O nome inserido deve ser válido")
        else:
            break
    except Exception as e:
        print("Ocorreu um erro: {e}")

while True:
    nascimento = input("Por favor insira o ano do seu nascimento.(ex:2000):")
    try:
        ano_nascimento = int(nascimento)
        ano_atual = datetime.now() .year
        idade = ano_atual - ano_nascimento
        break
    except ValueError:
        print("A sua data de nascimento deve conter apenas números(AAAA):")

print(f"Olá {nome.capitalize()}, você tem {idade} anos, está estudando na faculdade {faculdade.capitalize()} e realizando o curso de {curso.capitalize()}.")