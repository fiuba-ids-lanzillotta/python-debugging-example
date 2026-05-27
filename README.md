# Python Debugging Example

> **Aviso:** repositorio didactico con bugs intencionales para practicar el uso del debugger en Python.

## Estructura

```
python-debugging-example/
├── demo/                         # Ejemplos anotados para usar en clase
│   ├── 01_mutable_default.py     # Mutable default argument
│   ├── 02_off_by_one.py          # Off-by-one en una ventana movil
│   ├── 03_referencia_vs_copia.py # Shallow vs deep copy
│   ├── 04_excepcion_tragada.py   # except generico que oculta el error real
│   ├── 05_breakpoint_condicional.py  # Bug que solo se manifiesta con 1 entre 1000 entradas
│   ├── 06_call_stack_recursion.py    # RecursionError + lectura del call stack
│   └── 07_logpoints.py           # Logpoints (mensajes sin detener la ejecucion)
├── ejercicios/                   # Bugs sin la solucion a la vista
│   ├── calculadora.py + test_calculadora.py
│   ├── palindromo.py   + test_palindromo.py
│   └── stats.py        + test_stats.py
├── INSTRUCTOR.md                 # Guion para el profe: que mostrar en cada demo
├── .vscode/launch.json           # Configuraciones de debug listas para F5
├── requirements.txt              # pytest
└── README.md
```

## Setup

**Opcion A — script automatico (recomendado):**

```bash
setup_virtualenv.bat        # Windows
./setup_virtualenv.sh       # Linux/macOS
```

Tambien estan `setup_pipenv.bat` / `.sh` si preferis pipenv.

**Opcion B — manual:**

```bash
python -m venv .venv
.venv\Scripts\activate           # Windows
source .venv/bin/activate        # Linux/macOS
pip install -r requirements.txt
```

## Demos

Cada archivo en `demo/` es autocontenido y tiene un docstring en la cabecera que
explica:

- El **sintoma** que se observa al correrlo.
- **Como debuggearlo paso a paso**.
- **El bug** subyacente.
- **El fix** correcto.

Para correrlos sin debugger:

```bash
python demo/01_mutable_default.py
python demo/02_off_by_one.py
# ...
```

Para debuggearlos: abrir el archivo en VS Code y presionar **F5**. La config
"Python: Archivo actual" lo levanta con `debugpy`.

## Ejercicios

Cada archivo en `ejercicios/` tiene una funcion con bug y su test pytest
correspondiente. La idea es que el alumno:

1. Corra los tests:

   ```bash
   pytest ejercicios/ -v
   ```

2. Vea cuales fallan.
3. Use el debugger para entender por que (la configuracion **"Pytest: archivo actual"**
   levanta el archivo de tests con `debugpy`, asi se puede frenar dentro del
   codigo de produccion **y** dentro de los tests).
4. Arregle el bug **sin tocar los tests**.

## Conceptos cubiertos

| Concepto del debugger          | Demo donde se usa                          |
|--------------------------------|--------------------------------------------|
| Breakpoint simple              | Todos                                      |
| Step Over / Step Into / Step Out | 02, 03, 06                               |
| Inspeccion de variables        | 01, 02, 03                                 |
| Debug Console (eval en vivo)   | 03 (`id(x)`)                               |
| Watch expression               | 02                                         |
| Call Stack                     | 06                                         |
| Raised Exceptions breakpoint   | 04                                         |
| Breakpoint condicional         | 05                                         |
| Logpoint                       | 07                                         |
| Restart Frame                  | (mencion al final de la clase)             |

## Ver tambien

- [`INSTRUCTOR.md`](INSTRUCTOR.md) — guion sugerido para el profe, con tiempos
  y orden de demos.
