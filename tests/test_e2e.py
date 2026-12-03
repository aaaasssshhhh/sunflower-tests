import pytest
import os
from sunflower.maker import make_sunflower


def test_image_output():
    '''
    Tests output image against pre-existing image in data.
    '''
    sunflower = make_sunflower(0)

    with open("tests/data/sunflower-expected.svg", "r") as filein:
        assert (sunflower == filein.read())
