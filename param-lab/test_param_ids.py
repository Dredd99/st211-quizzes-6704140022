import pytest
from discount import apply_discount

@pytest.mark.parametrize("price, percent,expected",[
    pytest.param(100, 0, 100),
    pytest.param(100, 50, 50),
    pytest.param(100, 100, 0),
])
def test_discount_calculation(price, percent, expected):
    assert apply_discount(price, percent) == expected