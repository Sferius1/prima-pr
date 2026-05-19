def somma(a, b):
    """Restituisce la somma di due numeri."""
    return a + b


def sottrazione(a, b):
    """Restituisce la differenza tra due numeri."""
    return a - b


def moltiplicazione(a, b):
    """Restituisce il prodotto di due numeri."""
    return a * b


def divisione(a, b):
    """Restituisce il quoziente di due numeri. Lancia ValueError se b è zero."""
    if b == 0:
        raise ValueError("Impossibile dividere per zero")
    return a / b
