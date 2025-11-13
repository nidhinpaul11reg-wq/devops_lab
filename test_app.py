import pytest
from app import add

def test_1():
    assert add(1, 2) == 3

def test_2():
    assert add(0, 5) == 5

