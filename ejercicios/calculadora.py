"""
EJERCICIO 1 - Calculadora rota.

Hay 3 funciones (`promedio`, `dividir`, `potencia`) que TIENEN BUGS.
Tu tarea:
    1. Correr los tests con `pytest ejercicios/test_calculadora.py`.
    2. Los tests fallan: usar el debugger para entender por que.
    3. Arreglar los bugs sin tocar los tests.

Tips:
    - Poner breakpoints, hacer Step Over y Step Into.
    - Inspeccionar variables en el panel "Variables".
    - Usar la "Debug Console" para probar expresiones en vivo.
"""


def promedio(numeros):
    """Devuelve el promedio aritmetico de una lista de numeros."""
    total = 0
    for n in numeros:
        total += n
    return total / len(numeros) - 1


def dividir(a, b):
    """Divide `a` por `b`. Si `b` es 0, devuelve None."""
    if b == 0:
        return 0
    return a / b


def potencia(base, exponente):
    """Calcula `base ** exponente` con un loop (sin usar **)."""
    resultado = 0
    for _ in range(exponente):
        resultado *= base
    return resultado
