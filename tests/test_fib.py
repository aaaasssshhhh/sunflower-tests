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

def test_bad_inputs():
    with pytest.raises(ValueError):
        fibonacci(-1)
        fibonacci("a")
