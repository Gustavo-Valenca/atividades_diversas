class radarSystem:

    def __init__(self):
        self.limite = 80
        self.margem = 7

        self.fora_limite = []
        self.dentro_limite = []
        self.dentro_margem = []
        

    def registrar(self):
        placa = input("Digite a placa do veículo: ")
        velocidade = int(input("Digite a velocidade: "))

        if velocidade <= self.limite:
            self.dentro_limite.append([placa, velocidade])
            print("🟢 Dentro do limite!")

        elif velocidade > self.limite and velocidade <= self.limite + self.margem:
            self.dentro_margem.append([placa, velocidade])
            print("🟡 Acima do limite, mas dentro da folga do radar!")

        else:
            self.fora_limite.append([placa, velocidade])
            print("🔴 Veículo multado!")
            

    def listar_limite(self):
        print("\nVEÍCULOS DENTRO DO LIMITE\n")
        if not self.dentro_limite:
            print("Ainda não teve adição de veículos!")
        
        else:
            for veiculo in self.dentro_limite:
                print("Placa:", veiculo[0], "| Velocidade:", veiculo[1], "km/h")
            

    def listar_margem(self):
        print("\nVEÍCULOS DENTRO DA MARGEM\n")
        if not self.dentro_margem:
            print("Ainda não teve adição de veículos!")
        
        else:
            for veiculo in self.dentro_margem:
                print("\nPlaca:", veiculo[0], "| Velocidade:", veiculo[1], "km/h")
            

    def listar_multados(self):
        print("\nVEÍCULOS MULTADOS\n")
        if not self.fora_limite:
            print("Ainda não teve adição de veículos!")
        
        else:
            for veiculo in self.fora_limite:
                print("Placa:", veiculo[0], "| Velocidade:", veiculo[1], "km/h")
                

    def buscar(self):
        placa = input("Digite a placa que deseja buscar: ")

        for veiculo in self.dentro_limite:
            if veiculo[0] == placa:
                print("🟢 Veículo encontrado: dentro do limite.")
                print("Velocidade:", veiculo[1], "km/h")
                return

        for veiculo in self.dentro_margem:
            if veiculo[0] == placa:
                print("🟡 Veículo encontrado: dentro da margem.")
                print("Velocidade:", veiculo[1], "km/h")
                return

        for veiculo in self.fora_limite:
            if veiculo[0] == placa:
                print("🔴 Veículo encontrado: MULTADO.")
                print("Velocidade:", veiculo[1], "km/h")
                return

        print("Veículo não encontrado.")
        
radar = radarSystem()

while True:

    print("\n===== SISTEMA DE RADAR =====")
    print("1 - Registrar veículo")
    print("2 - Listar veículos dentro do limite")
    print("3 - Listar veículos dentro da margem")
    print("4 - Listar veículos multados")
    print("5 - Buscar veículo")
    print("0 - Sair")

    opcao = input("Digite a ação: ")

    if opcao == "1":
        radar.registrar()

    elif opcao == "2":
        radar.listar_limite()

    elif opcao == "3":
        radar.listar_margem()

    elif opcao == "4":
        radar.listar_multados()

    elif opcao == "5":
        radar.buscar()

    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")