Valor_Hora = float(input("Digite o valor bruto do produto: "))
horas = int(input("Digite a estimativa de horas para o serviço: "))
Valor_Bruto = Valor_Hora * horas
Impostos = Valor_Bruto * 0.15
Valor_Liquido = Valor_Bruto - Impostos

print(f"Valor bruto: R${Valor_Bruto:.2f}")
print(f"Valor dos impostos: R${Impostos:.2f}")
print(f"Valor líquido: R${Valor_Liquido:.2f}")