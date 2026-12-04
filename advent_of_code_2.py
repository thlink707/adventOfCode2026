# leer el conjunto de letras y convertirlas en un arreglo
with open("list2.txt", "r") as f:
    texto = f.read().strip()

# Separar cada letra y convertirla en un arreglo
arreglo = list(texto)

# arreglo de prueba
prueba = ["v", "v", "v", "v", "v", "v"]


# convertir las letras a numeros
def convertir(array):
    mapa = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    return [mapa[c] for c in array]


# Parte1
# tomar el arreglo numerico y contar los pasos
def pasos1(array):
    pasos = 0

    # El robot empieza en rojo (indice 0)
    pasoInicial = array[0] % 6
    if pasoInicial == 0:
        pasoInicial = 6
    pasos += pasoInicial

    for x in range(len(array) - 1):
        paso = (array[x + 1] - array[x]) % 6
        if paso == 0:
            paso = 6
        pasos += paso

    return pasos


prueba = convertir(prueba)
print(pasos1(prueba))
