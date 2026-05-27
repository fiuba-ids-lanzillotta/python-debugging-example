"""
EJERCICIO 3 - Estadisticas basicas.

Implementaciones de media, mediana y moda. Tienen bugs subtiles.

Tip:
    El bug de `moda` es perfecto para usar un BREAKPOINT CONDICIONAL: solo se
    manifiesta cuando hay empate en la frecuencia (dos elementos aparecen
    la misma cantidad de veces). Probar con `[1, 1, 2, 2, 3]`.
"""


def media(numeros):
    """Promedio aritmetico."""
    return sum(numeros) / len(numeros)


def mediana(numeros):
    """Valor del medio (o promedio de los dos del medio si la cantidad es par)."""
    n = len(numeros)
    ordenados = sorted(numeros)
    if n % 2 == 1:
        return ordenados[n // 2]
    else:
        return (ordenados[n // 2] + ordenados[n // 2 + 1]) / 2


def moda(numeros):
    """Devuelve el valor que mas se repite. Si hay empate, devuelve el menor."""
    conteo = {}
    for n in numeros:
        conteo[n] = conteo.get(n, 0) + 1

    max_freq = max(conteo.values())
    candidatos = [n for n, c in conteo.items() if c == max_freq]
    return candidatos[0]
