"""
BUG: shallow copy de un dict que contiene listas.

Sintoma:
    `usuario_original` queda modificado despues de actualizar `usuario_modificado`,
    aunque "hicimos una copia" al principio.

Como debuggearlo:
    1. Breakpoint despues de `usuario_modificado = dict(usuario_original)`.
    2. Inspeccionar las dos variables en el panel: parecen distintas.
    3. PERO, evaluar en la "Debug Console": `id(usuario_original['hobbies'])`
       y `id(usuario_modificado['hobbies'])`. Son el MISMO objeto.
    4. Avanzar paso a paso y observar como el `.append` muta la lista compartida.

Fix:
    Usar `copy.deepcopy()` cuando hay objetos anidados mutables.
"""

import copy


def clonar_usuario(usuario):
    return dict(usuario)


def agregar_hobby(usuario, hobby):
    usuario['hobbies'].append(hobby)


if __name__ == '__main__':
    usuario_original = {
        'nombre': 'Alice',
        'hobbies': ['leer', 'correr'],
    }

    usuario_modificado = clonar_usuario(usuario_original)
    agregar_hobby(usuario_modificado, 'pintar')

    print(f'Original:   {usuario_original}')
    print(f'Modificado: {usuario_modificado}')
    print()
    print('Se esperaba que `usuario_original` no cambie.')
    print(f'Cambio?  {"si" in str(usuario_original) or "pintar" in usuario_original["hobbies"]}')

    print('\n--- Con deepcopy ---')
    usuario_original_v2 = {
        'nombre': 'Bob',
        'hobbies': ['leer', 'correr'],
    }
    usuario_modificado_v2 = copy.deepcopy(usuario_original_v2)
    agregar_hobby(usuario_modificado_v2, 'pintar')
    print(f'Original:   {usuario_original_v2}')
    print(f'Modificado: {usuario_modificado_v2}')
