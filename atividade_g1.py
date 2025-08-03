#Questão 1
'''
vendas = [[cliente1, valor1],[cliente2, valor2],[cliente3, valor3]]

def comprou150(clientes):
    qt_clientes_150 = 0
    for cliente in clientes:
        if cliente[1] > 1000:
            qt_clientes_150 += 1
    return qt_clientes_150

def vendas_total_vendas(clientes):
    valor_total = 0
    for cliente in clientes:
        valor_total += cliente[1]
    return valor_total

def maior_compra_dia(clientes):
    maior_cmp = 0
    for cliente in clientes:
        if cliente[1] > maior_cmp:
            maior_cmp = cliente[1]
            maior_cliente = cliente[0]
    return f"Valor da maior compra: {maior_cmp}; cliente: {maior_cliente}"
'''
#Questão 2
'''
import random

def gerar_cod_patrimonio(nome, ano, departamento):
    parte_nome = nome[:3].upper()
    parte_ano = str(ano)[-2:]
    parte_departamento = departamento[:2].lower()
    parte_aleatoria = f"{random.randint(0, 9)}{random.randint(0, 9)}"
    
    codigo = parte_nome + parte_ano + parte_departamento + parte_aleatoria
    return codigo

patrimonios = []

while True:
    nome = input("Digite o nome do equipamento (ou 'encerrar' para sair): ").strip()
    if nome.lower() == "encerrar":
        break
    
    ano = input("Digite o ano de aquisição (ex: 2023): ").strip()
    while not (ano.isdigit() and len(ano) == 4):
        print("Ano inválido. Digite um ano no formato numérico de 4 dígitos.")
        ano = input("Digite o ano de aquisição (ex: 2023): ").strip()
    ano = int(ano)

    departamento = input("Digite o departamento a que se destina: ").strip()
    
    codigo = gerar_cod_patrimonio(nome, ano, departamento)
    patrimonios.append([codigo, nome, ano, departamento])

print("\nA) Lista de patrimônio:")
for item in patrimonios:
    print(item)
print("\nB) Informações detalhadas:")
for item in patrimonios:
    print(f"Equipamento: {item[1]}; Patrimônio: {item[0]}")
'''
#Questão 3

rios = [
    ["Araguaia", 1945],
    ["Tocantins", 1932],
    ["Javaés", 1978],
    ["Formoso", 1985]
]

def imprimir_rios():
    for rio in rios:
        print(f"Rio: {rio[0]}; Ano de catalogação: {rio[1]}")

def verificar_catalogacao(ano):
    for rio in rios:
        nome, ano_catalogado = rio
        if ano_catalogado < ano:
            print(f"O rio {nome} foi catalogado antes de {ano}")
        elif ano_catalogado > ano:
            print(f"O rio {nome} foi catalogado depois de {ano}")
        else:
            print(f"O rio {nome} foi catalogado exatamente em {ano}")

while True:
    print("\nMenu:")
    print("1: Exibir todos os rios catalogados")
    print("2: Verificar se os rios foram catalogados antes ou depois de um ano informado")
    print("3: Sair do programa")
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        imprimir_rios()
    elif opcao == "2":
        ano_input = input("Informe o ano para verificação: ").strip()
        if ano_input.isdigit():
            ano = int(ano_input)
            verificar_catalogacao(ano)
        else:
            print("Ano inválido. Digite um número inteiro.")
    elif opcao == "3":
        print("Encerrando o programa.")
        break
    else:
        print("Opção inválida. Escolha 1, 2 ou 3.")
