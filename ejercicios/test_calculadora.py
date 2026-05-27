import pytest
from ejercicios.calculadora import promedio, dividir, potencia


def test_promedio_simple():
    assert promedio([1, 2, 3, 4, 5]) == 3


def test_promedio_un_numero():
    assert promedio([10]) == 10


def test_promedio_negativos():
    assert promedio([-2, -1, 0, 1, 2]) == 0


def test_dividir_normal():
    assert dividir(10, 2) == 5


def test_dividir_por_cero_devuelve_none():
    assert dividir(10, 0) is None


def test_potencia_base_2():
    assert potencia(2, 3) == 8


def test_potencia_exponente_cero():
    assert potencia(5, 0) == 1


def test_potencia_uno():
    assert potencia(7, 1) == 7
