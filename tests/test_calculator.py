from src.calculator import sum_negative, sum_positive


def test_sum_positive_scenario():
    assert sum_positive(10, 4) == 14
    assert sum_positive(-3, 8) == 5


def test_sum_negative_scenario_fails():
    # Expected sum is 14, but sum_negative returns 10 - 4 = 6
    assert sum_negative(10, 4) == 14
