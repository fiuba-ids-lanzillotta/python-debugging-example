"""
DEMOSTRACION DE LOGPOINTS (breakpoints que LOGUEAN sin detener la ejecucion).

Caso:
    Estamos procesando 1000 transacciones y queremos ver el valor de `total`
    en cada iteracion SIN llenar el codigo de `print` (que despues hay que
    borrar). Tampoco queremos detener el debugger 1000 veces.

Como hacerlo:
    1. Poner un breakpoint en la linea `total += transaccion['monto']`.
    2. CLICK DERECHO -> "Edit Breakpoint" -> "Log Message" (en VS Code; en
       PyCharm se llama "Evaluate and log").
    3. Escribir un mensaje con variables entre llaves, por ejemplo:
            iter {i}: monto={transaccion['monto']}, total={total}
    4. Correr con F5. El debugger imprime ese mensaje en la Debug Console
       cada vez que pasa por la linea, sin detenerse.

Caso bug oculto:
    Si activamos el logpoint, vamos a notar que en algunas iteraciones
    `transaccion['monto']` es un STRING en lugar de un numero, lo que hace
    que `total` se "concatene" como string y rompa todo en cuanto suma siguiente.

Fix:
    Castear / validar `monto` al recibirlo.
"""


TRANSACCIONES = [
    {'id': 1, 'monto': 100},
    {'id': 2, 'monto': 250},
    {'id': 3, 'monto': '50'},   # <-- viene del JSON como string, ojo!
    {'id': 4, 'monto': 75},
    {'id': 5, 'monto': 125},
]


def total_transacciones(transacciones):
    total = 0
    for i, transaccion in enumerate(transacciones):
        # Poner el logpoint aca con: "iter {i}: monto={transaccion['monto']!r}, total={total!r}"
        total += transaccion['monto']
    return total


if __name__ == '__main__':
    try:
        total = total_transacciones(TRANSACCIONES)
        print(f'Total: {total}')
    except TypeError as e:
        print(f'TypeError: {e}')
        print()
        print('Activar el logpoint sugerido arriba para ver en que iteracion')
        print('el tipo de `total` se rompe.')
