import pytest
from sunflower.maker import fibonacci 

@pytest.mark.parametrize(
    "a,expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
    ],
)

def test_expected_inputs(a,expected):
    assert fibonacci(a) == expected

@pytest.mark.parametrize(
    "a",
    [ -1, 6],
)
def test_bad_inputs(a):
    with pytest.raises(ValueError):
        fibonacci(a)
