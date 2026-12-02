import numpy as np

array = np.loadtxt('list.txt')
#values, counts = np.unique(array, return_counts=True)
#Valor relacionado a los 3 conteos más grandes
# top3 = values[np.argsort(counts)[-3:]]
# print("Los 3 valores más frecuentes son:", top3)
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
        maxVal, maxCount = None, -1
        for val, count in frecuencias.items():
            if count > maxCount:
                maxVal, maxCount = val, count
        resultado.append(maxVal)
        del frecuencias[maxVal]

    return resultado

print("Los 3 valores más frecuentes son:", top3(array))
