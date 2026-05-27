"""
BUG: error de "off-by-one" clasico en una funcion que calcula el promedio
movil de los ultimos N valores.

Sintoma:
    Para `valores=[10, 20, 30, 40, 50]` y `ventana=3`, esperamos los promedios
    de las "ventanas" [10,20,30], [20,30,40], [30,40,50], o sea [20, 30, 40].
    El codigo devuelve algo distinto.

Como debuggearlo:
    1. Breakpoint en la linea del `for i in range(...)`.
    2. Step Over linea por linea, inspeccionando `i`, `inicio`, `fin` y `ventana_actual`.
    3. Para `i=0`, observar que `ventana_actual` tiene MENOS de 3 elementos.
    4. Conclusion: el `range(len(valores) - ventana)` se queda corto en 1.

Fix:
    `range(len(valores) - ventana + 1)`.
"""


def promedio_movil(valores, ventana):
    resultado = []
    for i in range(len(valores) - ventana):
        inicio = i
        fin = i + ventana
        ventana_actual = valores[inicio:fin]
        resultado.append(sum(ventana_actual) / len(ventana_actual))
    return resultado


if __name__ == '__main__':
    valores = [10, 20, 30, 40, 50]
    ventana = 3
    esperado = [20.0, 30.0, 40.0]
    obtenido = promedio_movil(valores, ventana)
    print(f'Valores:   {valores}')
    print(f'Ventana:   {ventana}')
    print(f'Esperado:  {esperado}')
    print(f'Obtenido:  {obtenido}')
    print(f'OK?        {esperado == obtenido}')
