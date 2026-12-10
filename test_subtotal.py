from subtotal import subtotal


def test_subtotal_normal():
    assert subtotal([1000, 2000, 3000]) == 7000


def test_subtotal_zero():
    assert subtotal([0, 0, 0]) == 0


def test_subtotal_negative():
    assert subtotal([-1000, 2000]) == 1000
