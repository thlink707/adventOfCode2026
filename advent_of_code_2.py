# leer el conjunto de letras y convertirlas en un arreglo
with open("list2.txt", "r") as f:
    texto = f.read().strip()
# Separar cada letra y convertirla en un arreglo
arreglo = list(texto)
# arreglo de prueba
prueba = ["r", "y", "b", "r", "y", "b"]


# convertir las letras a numeros
def convertir(array):
    mapa = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    return [mapa[c] for c in array]


# Parte1
# tomar el arreglo numerico y contar los pasos
def pasos1(array):
    pasos = 0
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


def pasos2(array):
    pasos = 0
    pasoInicial = array[0] % 6
    if pasoInicial == 0:
        pasoInicial = 6
    # buscar la posicion del primer 0
    idx = array.index(0)
    antes = array[:idx]  # anterior al primer 0
    cola = array[idx:]  # desde el primer 0

    resultado = []

    # juntar los 0
    resultado.extend(x for x in cola if x == 0)
    # ordenar por distancias
    for valor in range(5, 0, -1):
        resultado.extend(x for x in cola if x == valor)

    return antes + resultado


arreglo = convertir(arreglo)
print(pasos2(arreglo))
