from opsarch.metrics.calculators import calculate_mttr


def test_calculate_mttr():
    assert calculate_mttr([10, 20, 30]) == 20
