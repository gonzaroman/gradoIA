def operaciones_conjuntos(lista1, lista2):
    conjunto1 = set(lista1)
    conjunto2 = set(lista2)

    resultado = {}
    resultado["interseccion"] = conjunto1 & conjunto2
    resultado["union"] = conjunto1 | conjunto2
    resultado["diferencia_simetrica"] = conjunto1 ^ conjunto2

    return resultado


lista1 = [1, 2, 3, 4, 4, 5]
lista2 = [4, 5, 6, 7, 7]

resultado = operaciones_conjuntos(lista1, lista2)

print("Interseccion:", resultado["interseccion"])
print("Union:", resultado["union"])
print("Diferencia simetrica:", resultado["diferencia_simetrica"])
