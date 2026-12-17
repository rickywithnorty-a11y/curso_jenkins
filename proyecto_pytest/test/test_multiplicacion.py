import pytest 

def multiplicar(a,b):
    return a* b 

def test_multiplicar():
    assert multiplicar(1,3)==3
    assert multiplicar(1,2)==2