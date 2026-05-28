# Guion para el instructor

> **Aviso:** este archivo tiene las soluciones a la vista. Si los alumnos lo van
> a leer, considerar moverlo a un branch `instructor` o a un repo privado.

## Orden sugerido (45-60 min)

### 1. Setup (5 min)

- Abrir el repo en VS Code.
- Mostrar la sidebar de **"Run and Debug"** (icono del bug+play, o `Ctrl+Shift+D`).
- Para correr un script con debugger: abrir el archivo y presionar **F5** →
  seleccionar **"Python Debugger: Debug Python File"** la primera vez.
- Recordar que los shortcuts universales son: **F5** (run/continue), **F10**
  (step over), **F11** (step into), **Shift+F11** (step out), **F9** (toggle
  breakpoint).

### 2. Demo 01 — Mutable default argument (5 min)

- Abrir `demo/01_mutable_default.py`.
- Breakpoint en `lista.append(titulo)`.
- F5. Inspeccionar `lista` en el panel Variables: la primera llamada esta vacia.
- Continuar (F5). En la segunda llamada, **`lista` no esta vacia**: ya tiene
  `'Comprar pan'`.
- Explicar: el `[]` se evalua una sola vez cuando se DEFINE la funcion, no en
  cada llamada.
- Fix: `lista=None` + `if lista is None: lista = []`.

### 3. Demo 02 — Off-by-one (5 min)

- Abrir `demo/02_off_by_one.py`.
- Breakpoint dentro del `for`.
- **Antes** de correr: poner una **Watch expression** sobre
  `len(valores) - ventana` y otra sobre `i`.
- Step Over linea por linea. Mostrar que el loop hace 2 iteraciones en lugar de 3.
- Fix: `range(len(valores) - ventana + 1)`.

### 4. Demo 03 — Referencia vs copia (5 min)

- Breakpoint despues de `dict(usuario_original)`.
- Inspeccionar las dos variables en Variables: parecen distintas.
- Abrir la **Debug Console** y escribir:
  ```python
  id(usuario_original['hobbies'])
  id(usuario_modificado['hobbies'])
  ```
- Mostrar que devuelven el **mismo numero** = mismo objeto.
- Fix: `copy.deepcopy()`.

### 5. Demo 04 — Excepcion tragada (5 min)

- Abrir `demo/04_excepcion_tragada.py`.
- Correr **sin** debugger: imprime `{}` y no muestra ningun error.
- Activar el breakpoint especial **"Raised Exceptions"** en el panel
  Breakpoints.
- F5 con debugger. Ahora se detiene en `open(...)` con `FileNotFoundError`.
- Moraleja: `except:` o `except Exception:` sin loguear ocultan bugs reales.

### 6. Demo 05 — Breakpoint condicional (10 min)

- Abrir `demo/05_breakpoint_condicional.py`.
- Correrlo sin debugger: imprime VARIOS productos con problema (no util a mano).
- Explicar: hay 1000 productos, queremos parar SOLO cuando el descuento sea
  invalido.
- Click izquierdo en el numero de linea del `return descuento_final` para
  poner un breakpoint normal.
- Click derecho sobre el icono rojo -> "Edit Breakpoint" -> "Expression":
  ```python
  descuento_final < 0 or descuento_final > producto['precio']
  ```
- F5. Se detiene en el primer producto problematico.
- Inspeccionar `producto['tipo']`: es un tipo que NO esta en
  `MULTIPLICADORES`. El default `.get(tipo, 1.5)` esta mal.
- Fix: cambiar el default a `1.0`.

### 7. Demo 06 — Call Stack en recursion (5 min)

- Abrir `demo/06_call_stack_recursion.py`.
- Breakpoint en la primera linea de `aplanar`.
- F11 (Step Into) varias veces. Mirar el panel **Call Stack** crecer.
- Hacer click en cada frame para ver las variables locales de ESE nivel.
- Mostrar que para `item = 1` (no lista), entra igual en el `for` y recurre
  con un int, lo que rompe.
- Fix: chequear `isinstance(item, list)`.

### 8. Demo 07 — Logpoints (5 min)

- Abrir `demo/07_logpoints.py`.
- Breakpoint en `total += transaccion['monto']`.
- Click derecho -> "Edit Breakpoint" -> Modo "Log Message".
- Escribir:
  ```
  iter {i}: monto={transaccion['monto']!r} (tipo={type(transaccion['monto']).__name__}), total={total!r}
  ```
- F5. La ejecucion **no se detiene**, pero la Debug Console imprime una linea
  por iteracion.
- Observar que en `id=3` el `monto` es `'50'` (string), y a partir de ahi
  `total` se convierte en string.
- Moraleja: logpoints permiten "printf debugging" sin tocar el codigo y sin
  dejar `print` olvidados.

### 9. Ejercicios (15-20 min, si hay tiempo)

- Que los alumnos abran `ejercicios/` y corran:
  ```bash
  pytest ejercicios/ -v
  ```
- 8 tests fallan en `calculadora.py`, 7 en `palindromo.py`, 8 en `stats.py`.
- Pista para `palindromo.py`: hay un bug **muy** subtil — `isalnum` sin
  parentesis (referencia al metodo, no llamada). El debugger lo revela rapido
  si se pone un breakpoint en la linea de `limpio = ...` y se inspecciona
  `limpio` en la Debug Console.

## Soluciones de los ejercicios

### `calculadora.py`

- `promedio`: tiene un `- 1` colgado al final. Fix: `return total / len(numeros)`.
- `dividir`: cuando `b == 0` devuelve `0` en lugar de `None`. Fix:
  `return None`.
- `potencia`: arranca en `0` en lugar de `1`. Y multiplica `0 * base = 0`
  siempre. Fix: `resultado = 1`.

### `palindromo.py`

- `c.isalnum` deberia ser `c.isalnum()`. Sin los parentesis es el metodo (truthy),
  asi que la comprension deja TODOS los caracteres, incluyendo espacios y
  signos.

### `stats.py`

- `mediana`: cuando `n` es par, hace `ordenados[n // 2] + ordenados[n // 2 + 1]`.
  El indice correcto es `ordenados[n // 2 - 1] + ordenados[n // 2]`.
- `moda`: cuando hay empate, devuelve `candidatos[0]` en el orden en que se
  insertaron en `conteo`, no el menor. Fix: `return min(candidatos)`.

## Tips de presentacion

- Antes de cada demo, **correr el archivo sin debugger** para que los alumnos
  vean el sintoma. Despues prender el debugger.
- Pedir a los alumnos que adivinen "que esta mal" antes de mostrar el fix.
- Cerrar todos los breakpoints entre demos (`Ctrl+Shift+F9` -> "Remove all
  breakpoints").
