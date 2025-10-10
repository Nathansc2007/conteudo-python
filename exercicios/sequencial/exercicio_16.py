import math

area = float(input("informe a área a ser pintada: "))

cob _por_metro = 3
qtd_tinta_lata = 18
valor_lata = 80.0

litros_necessarios = area / cob_por_metro
print("são necessários",litros_necessarios,"l de tinta")

qtd_latas = litros_necessário / qtd_tinta_lata
print("são necessários",qtd_latas,"latas de tinta")

print("### com quantidades inteiras de latas ###")