"""
BUG: un `except` demasiado amplio se traga la excepcion real y oculta la causa.

Sintoma:
    `cargar_config('config.json')` siempre devuelve `{}` y "todo parece OK",
    pero la aplicacion despues falla en otros lugares porque la config esta vacia.

Como debuggearlo:
    1. Breakpoint en la primera linea de `cargar_config`.
    2. Step Into hasta entrar en el `try`.
    3. Activar "Raised Exceptions" en el panel de breakpoints (VS Code:
       en el Breakpoints panel, tildar "Raised Exceptions" o "User Uncaught
       Exceptions"). Esto hace que el debugger se detenga en el momento en que
       una excepcion se LEVANTA, antes de que el except la capture.
    4. Cuando se detiene, leer el mensaje real: FileNotFoundError, JSONDecodeError, etc.

Fix:
    - No usar `except:` desnudo ni `except Exception` para todo.
    - Capturar solo lo que se sabe manejar (FileNotFoundError, json.JSONDecodeError).
    - Si se quiere "fallback silencioso", al menos LOGUEAR el error.
"""

import json


def cargar_config(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:  # noqa: E722  <-- el bug esta aca
        return {}


if __name__ == '__main__':
    # Llamamos con una ruta que NO existe.
    config = cargar_config('archivo_que_no_existe.json')

    print(f'Config cargada: {config}')
    print('La aplicacion sigue como si nada... pero la config esta vacia.')
    print()
    print('Sin el debugger no nos enteramos de QUE fallo: el archivo no existe?')
    print('El JSON esta mal formado? Hay problemas de permisos?')
