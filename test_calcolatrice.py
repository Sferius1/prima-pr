import pytest
from calcolatrice import somma, sottrazione, moltiplicazione, divisione


def test_somma():
    assert somma(2, 3) == 5
    assert somma(-1, 1) == 0
    assert somma(0, 0) == 0


def test_sottrazione():
    assert sottrazione(5, 3) == 2
    assert sottrazione(0, 5) == -5


def test_moltiplicazione():
    assert moltiplicazione(3, 4) == 12
    assert moltiplicazione(-2, 3) == -6
    assert moltiplicazione(0, 100) == 0


def test_divisione():
    assert divisione(10, 2) == 5.0
    assert divisione(7, 2) == 3.5


def test_divisione_per_zero():
    with pytest.raises(ValueError):
        divisione(5, 0)
