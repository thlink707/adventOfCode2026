# leer el conjunto de letras y convertirlas en un arreglo

with open("list2.txt", "r") as f:
    texto = f.read().strip()
# Separar cada letra y convertirla en un arreglo
arreglo = list(texto)
# arreglo de prueba
prueba = [
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
]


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
    conteo = [0] * 6
    for x in array:
        conteo[x] += 1

    resultado = [0] * conteo[0]
    for valor in range(5, 0, -1):
        resultado += [valor] * conteo[valor]

    actual = 0
    pasos = 0
    for instr in resultado:
        d = (instr - actual) % 6
        pasos += d if d != 0 else 6
        actual = instr
    return pasos


a = convertir(arreglo)
print(pasos2(a))
