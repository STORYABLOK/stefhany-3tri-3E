
# Descrição: Lê uma distância em metros e mostra as conversões em várias unidades.

# Entrada de dados
distancia = float(input("Digite uma distância em metros: "))

# Processamento
km = distancia / 1000         # quilômetros
hm = distancia / 100           # hectômetros
dam = distancia / 10           # decâmetros
dm = distancia * 10            # decímetros
cm = distancia * 100           # centímetros
mm = distancia * 1000          # milímetros

# Saída de dados
print("\nA medida de {:.2f} metros corresponde a:".format(distancia))
print("{} km".format(km))
print("{} hm".format(hm))
print("{} dam".format(dam))
print("{} dm".format(dm))
print("{} cm".format(cm))
print("{} mm".format(mm))
