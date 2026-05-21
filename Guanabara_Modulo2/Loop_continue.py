# break - example

print("A quebra da instrução:")
for i in range(1, 6):
    if i == 3:
        break
    print("Começa o loop.", i)
print("Termina o loop.")


# continue - example

print("\ncontinua a instrução:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Inicia o loop.", i)
print("Termina o loop.")