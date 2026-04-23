compras = 0
while True:
    valor = float(input("Digite o valor da compra: "))
    compras += valor
    resposta = input("Deseja continuar? (s/n): ")
    if resposta.lower() != 's':
        break
print(f"O total gasto nas compras é: R${compras:.2f}")