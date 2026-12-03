import numpy as np

array = np.loadtxt('list.txt')

def top3(datos):
    # contar frecuencias
    frecuencias = {}
    for x in datos:
        frecuencias[x] = frecuencias.get(x, 0) + 1
    #sacar los 3 más frecuentes
    resultado = []
    for _ in range(3):
        if not frecuencias:
            break
        minVal, minCount = None, -1
        for val, count in frecuencias.items():
            if count < minCount or minCount == -1:
                minVal, minCount = val, count
        resultado.append(minVal)
        del frecuencias[minVal]

    return resultado

print("Los 3 valores menos frecuentes son:", top3(array))
