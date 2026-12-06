from jar import Jar
import pytest

def test_init():
    pote = Jar(10)
    assert pote._capacity == 10
    assert pote._size ==0

def test_init_invalido():
    with pytest.raises(ValueError):
        Jar(-5)
    with pytest.raises(ValueError):
        Jar("abc")


def test_capacity_0():
    pote = Jar(0)
    assert pote._capacity == 0


def test_str():
    pote = Jar(10)
    pote._size = 4
    assert str(pote) == "🍪🍪🍪🍪"

def test_str_vazio():
    pote = Jar(12)
    pote._size = 0
    assert str(pote) == ""

def test_deposit():
    pote = Jar(12)
    pote.deposit(5)
    assert pote._size == 5
    assert str(pote)== "🍪🍪🍪🍪🍪"

def test_oveflow():
    pote = Jar(12)
    pote._size = 10
    with pytest.raises(ValueError):
       pote.deposit(3)

def test_withdraw():
    pote = Jar(10)
    pote._size = 3
    pote.withdraw(2)
    assert pote._size == 1

def test_underflow():
    pote = Jar(10)
    pote._size = 5
    with pytest.raises (ValueError):
        pote.withdraw(7)
    assert pote._size == 5

def test_integration():
    pote = Jar(10)
    pote._size = 0
    pote.deposit(5)
    assert str(pote) == "🍪🍪🍪🍪🍪"
    pote.withdraw(5)
    assert str(pote) == ""

def test_insertion():
    pote = Jar(10)
    with pytest.raises(ValueError):
        pote.deposit(1000)
