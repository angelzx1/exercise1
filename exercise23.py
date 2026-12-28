def avaliar_guerreiros():
    poderes = [9000, 3500, 8000, 2000, 7500]
    aprovados = 0
    soma = 0

    for i in poderes:
        if i >= 7000:
            aprovados = aprovados + 1
            soma = soma + i

    return aprovados, soma

aprovado = avaliar_guerreiros()
print(aprovado)
