def procesar_lista(numeros):
    sin_negativos = [n for n in numeros if n >= 0]
    sin_repetidos = set(sin_negativos)
    return sorted(sin_repetidos)


if __name__ == "__main__":
    ejemplo = [4, -1, 2, 4, 3, -5, 2]
    print("Lista original: ", ejemplo)
    print("Lista procesada:", procesar_lista(ejemplo))
