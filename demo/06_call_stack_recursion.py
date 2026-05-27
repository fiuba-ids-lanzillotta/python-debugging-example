"""
BUG ideal para mostrar el CALL STACK (pila de llamadas) en una funcion recursiva.

Sintoma:
    `aplanar([1, [2, [3, [4]]]])` deberia devolver `[1, 2, 3, 4]`, pero levanta
    `TypeError: 'int' object is not iterable`.

    (Si Python pudiera iterar sobre un int, esto seria un `RecursionError`
    en cambio. Es interesante mostrar como la senal de error depende del lenguaje.)

Como debuggearlo:
    1. Breakpoint en la primera linea de `aplanar`.
    2. Step Into en cada recursion. Mirar el panel "Call Stack" como crece.
    3. Inspeccionar `lista` en cada nivel. Notar que para el caso de un int
       (no lista), el codigo ENTRA igual en el bucle, lo que dispara una
       recursion sin fin.
    4. La condicion base esta mal escrita.

Fix:
    Chequear `isinstance(item, list)` antes de recurrir.

Bonus didactico:
    Mostrar como cada frame del Call Stack tiene sus propias variables locales
    (`lista`, `resultado`). Permite ver "la maquina de pila" en accion.
"""


def aplanar(lista):
    resultado = []
    for item in lista:
        # Bug: recurrimos siempre, sin chequear si `item` es una lista.
        resultado.extend(aplanar(item))
    return resultado


if __name__ == '__main__':
    entrada = [1, [2, [3, [4]]]]
    esperado = [1, 2, 3, 4]

    print(f'Entrada:  {entrada}')
    print(f'Esperado: {esperado}')

    try:
        obtenido = aplanar(entrada)
        print(f'Obtenido: {obtenido}')
    except RecursionError as e:
        print(f'RecursionError: {e}')
        print('Mirar el Call Stack en el debugger para entender por que.')
