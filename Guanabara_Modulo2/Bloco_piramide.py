# Ler o número de blocos
blocos = int(input("Digite o número de blocos: "))

# Inicializar as variáveis
altura = 0
camada = 1

# Loop while para construir a pirâmide
while blocos >= camada:
    # Subtrair o número de blocos necessários para a camada atual
    blocos = blocos - camada
    # Incrementar a altura e a camada
    altura = altura + 1
    camada = camada + 1

# Imprimir a altura da pirâmide
print("A altura da pirâmide é:", altura)
