def selecionar_guerreiros(nomes, poderes):
    aprovados = []

    for i in range(len(poderes)):
        if poderes[i] > 7000:
            aprovados.append(nomes[i])
    return aprovados

guerreiros = selecionar_guerreiros(["Goku", "Vegeta", "Gohan", "Piccolo", "Trunks"], [9000, 3500, 8000, 2000, 7500])
print(guerreiros)
