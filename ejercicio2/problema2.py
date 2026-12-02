def contar_palabras(palabras, ruta_fichero):
    fichero = open(ruta_fichero, "r", encoding="utf-8")
    texto = fichero.read()
    fichero.close()

    texto = texto.lower()

    signos = ".,;:¿?¡!\"'()-"
    for signo in signos:
        texto = texto.replace(signo, "")

    palabras_texto = texto.split()

    frecuencias = {}
    for palabra in palabras:
        palabra = palabra.lower()
        frecuencias[palabra] = 0
        for p in palabras_texto:
            if p == palabra:
                frecuencias[palabra] = frecuencias[palabra] + 1

    return frecuencias


lista = ["python", "datos", "inteligencia", "artificial", "java"]
resultado = contar_palabras(lista, "texto.txt")

for palabra in sorted(resultado):
    print(palabra, ":", resultado[palabra])
