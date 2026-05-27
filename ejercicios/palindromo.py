"""
EJERCICIO 2 - Detector de palindromos.

Un palindromo es una palabra/frase que se lee igual al derecho y al reves,
ignorando mayusculas, espacios y signos de puntuacion.

Ejemplos:
    'anita lava la tina'       -> True
    'Yo soy'                   -> False
    'A man, a plan, a canal: Panama' -> True
    ''                         -> True (caso borde)

La funcion tiene UN bug. Arreglalo.
"""


def es_palindromo(texto):
    """Devuelve True si `texto` es un palindromo."""
    # Limpieza: bajar a minusculas y dejar solo letras y numeros.
    limpio = ''.join(c.lower() for c in texto if c.isalnum)

    # Comparar con su reverso.
    return limpio == limpio[::-1]
