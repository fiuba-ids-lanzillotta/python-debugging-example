"""
BUG: argumento mutable como valor por defecto.

Sintoma:
    La segunda llamada a `agregar_tarea` mantiene la lista de la primera llamada,
    aunque cada vez se llama "sin pasar lista". El resultado se acumula en
    llamadas sucesivas.

Como debuggearlo:
    1. Poner un breakpoint en la primera linea de `agregar_tarea`.
    2. Inspeccionar `lista` en el panel "Variables" en cada llamada.
    3. Observar que en la SEGUNDA llamada `lista` NO esta vacia: ya tiene
       la tarea de la primera llamada.
    4. Razon: el default `[]` se evalua UNA SOLA VEZ cuando se define la funcion,
       no en cada llamada. Todas las llamadas comparten la MISMA lista.

Fix:
    Usar `lista=None` y dentro de la funcion: `if lista is None: lista = []`.
"""


def agregar_tarea(titulo, lista=[]):
    lista.append(titulo)
    return lista


if __name__ == '__main__':
    print('--- Primera llamada ---')
    primera = agregar_tarea('Comprar pan')
    print(f'Resultado esperado: ["Comprar pan"]')
    print(f'Resultado real:     {primera}')

    print('\n--- Segunda llamada (sin pasar lista) ---')
    segunda = agregar_tarea('Sacar al perro')
    print(f'Resultado esperado: ["Sacar al perro"]')
    print(f'Resultado real:     {segunda}')

    print('\n--- Ambas listas son el MISMO objeto en memoria ---')
    print(f'id(primera) == id(segunda) ? {id(primera) == id(segunda)}')
