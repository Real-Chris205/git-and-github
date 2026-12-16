from app import calculate_revenue

def test_calculate_revenue():
    assert calculate_revenue(5, 2000) == 10000

def test_zero_quantity():
    assert calculate_revenue(0, 2000) == 0
