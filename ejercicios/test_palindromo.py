import pytest
from ejercicios.palindromo import es_palindromo


def test_palabra_palindromo():
    assert es_palindromo('reconocer') is True


def test_palabra_no_palindromo():
    assert es_palindromo('python') is False


def test_frase_con_espacios():
    assert es_palindromo('anita lava la tina') is True


def test_frase_con_puntuacion():
    assert es_palindromo('A man, a plan, a canal: Panama') is True


def test_frase_que_no_es_palindromo():
    assert es_palindromo('Yo soy') is False


def test_string_vacio():
    assert es_palindromo('') is True


def test_un_solo_caracter():
    assert es_palindromo('a') is True
