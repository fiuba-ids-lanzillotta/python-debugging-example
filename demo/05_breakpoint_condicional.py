"""
BUG ideal para mostrar BREAKPOINTS CONDICIONALES.

Sintoma:
    `calcular_descuento` se llama 1000 veces con productos distintos. En UNO
    de esos productos da un resultado raro (descuento negativo, o > precio).
    Buscar ese producto a mano es inviable.

Como debuggearlo:
    1. Poner un breakpoint en la linea del `return descuento_final`.
    2. CLICK DERECHO sobre el breakpoint (icono rojo) -> "Edit Breakpoint" ->
       "Expression" y escribir:
            descuento_final < 0 or descuento_final > producto['precio']
    3. Correr el script con F5. El debugger se detendra SOLO cuando la
       condicion sea verdadera, sobre el producto problematico.
    4. Inspeccionar `producto` y `descuento_final` para ver la causa.

Bug subyacente:
    Cuando `producto['tipo']` no esta en `MULTIPLICADORES`, se usa el default 1.5
    (en lugar de 1.0). Combinado con un descuento alto, produce un descuento mayor
    al precio.

Fix:
    El default deberia ser 1.0 (sin penalidad/bonus). Cambiar a `.get(tipo, 1.0)`.
"""

import random


MULTIPLICADORES = {
    'comida':       1.0,
    'electronica':  0.8,
    'ropa':         1.2,
}


def calcular_descuento(producto, porcentaje):
    precio = producto['precio']
    tipo = producto['tipo']
    multiplicador = MULTIPLICADORES.get(tipo, 1.5)  # <-- bug aca

    descuento_base = precio * (porcentaje / 100)
    descuento_final = descuento_base * multiplicador

    return descuento_final


def generar_productos(n=1000):
    tipos = ['comida', 'electronica', 'ropa', 'libros', 'juguetes']
    random.seed(42)
    return [
        {'id': i, 'tipo': random.choice(tipos), 'precio': random.randint(100, 1000)}
        for i in range(n)
    ]


if __name__ == '__main__':
    productos = generar_productos()
    porcentaje = 50

    for p in productos:
        descuento = calcular_descuento(p, porcentaje)
        if descuento < 0 or descuento > p['precio']:
            print(f'PROBLEMA producto {p["id"]} (tipo={p["tipo"]}, precio={p["precio"]}): descuento={descuento}')
