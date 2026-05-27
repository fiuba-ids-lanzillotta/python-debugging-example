import pytest
from ejercicios.stats import media, mediana, moda


def test_media():
    assert media([1, 2, 3, 4, 5]) == 3


def test_media_negativos():
    assert media([-10, 0, 10]) == 0


def test_mediana_impar():
    assert mediana([7, 1, 3, 9, 5]) == 5


def test_mediana_par():
    assert mediana([1, 2, 3, 4]) == 2.5


def test_mediana_par_2():
    assert mediana([10, 20, 30, 40, 50, 60]) == 35


def test_moda_unica():
    assert moda([1, 2, 2, 3, 4]) == 2


def test_moda_empate_devuelve_menor():
    # Tanto el 1 como el 2 aparecen 2 veces. Debe devolver el menor (1).
    assert moda([1, 1, 2, 2, 3]) == 1


def test_moda_todos_distintos():
    # Si todos aparecen 1 vez, debe devolver el menor de la lista.
    assert moda([5, 3, 1, 2, 4]) == 1
