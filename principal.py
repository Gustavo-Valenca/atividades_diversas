import meu_modulo as mm
import math

def menu():
    print("\n=== Calculadora ===")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Potenciação")
    print("6. Raiz quadrada")
    print("7. Seno")
    print("8. Cosseno")
    print("9. Tangente")
    print("0. Sair")

while True:
    menu()
    opcao = input("Escolha a operação (0-9): ")

    if opcao == '0':
        print("Saindo...")
        break

    if opcao in ['1', '2', '3', '4', '5']:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))

        if opcao == '1':
            print("Resultado:", mm.soma(a, b))
        elif opcao == '2':
            print("Resultado:", mm.subtracao(a, b))
        elif opcao == '3':
            print("Resultado:", mm.multiplicacao(a, b))
        elif opcao == '4':
            print("Resultado:", mm.divisao(a, b))
        elif opcao == '5':
            print("Resultado:", mm.potenciacao(a, b))

    elif opcao == '6':
        num = float(input("Digite o número: "))
        print("Resultado:", mm.raiz_quadrada(num))

    elif opcao in ['7', '8', '9']:
        angulo_graus = float(input("Digite o ângulo em graus: "))
        angulo_rad = math.radians(angulo_graus)

        if opcao == '7':
            print(f"Seno de {angulo_graus}°:", mm.seno(angulo_rad))
        elif opcao == '8':
            print(f"Cosseno de {angulo_graus}°:", mm.cosseno(angulo_rad))
        elif opcao == '9':
            print(f"Tangente de {angulo_graus}°:", mm.tangente(angulo_rad))
    else:
        print("Opção inválida! Tente novamente.")
