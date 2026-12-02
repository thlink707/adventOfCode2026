import numpy as np

array = np.loadtxt('list.txt')
values, counts = np.unique(array, return_counts=True)
#Valor relacionado a los 3 conteos más grandes
top3 = values[np.argsort(counts)[-3:]]
print("Los 3 valores más frecuentes son:", top3)